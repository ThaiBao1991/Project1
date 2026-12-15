import os
import sys
import json
import re
import time
import base64
import ctypes
import threading
import urllib.parse
from datetime import datetime
import requests
import concurrent.futures
from adaptive_learning import (
    LESSON_RESPONSE_SCHEMA,
    build_day_context,
    lesson_to_markdown,
    load_profile,
    load_state,
    parse_lesson_response,
    profile_questions,
    record_generated_lesson,
    save_state,
    validate_lesson,
)
from gemini_image_pipeline import generate_visual_assets
from chunk_merge import split_text, dedup_merge, PartStore
from verified_knowledge import (
    build_fact_context,
    evidence_for_claims,
    load_pack,
    pack_path_for_course,
    validate_fact_claims,
    validate_pack,
)

STOP_REQUESTED = False

# Warning codes that indicate a genuinely broken/incomplete/mismatched lesson requiring regeneration.
# Editorial reminders (e.g. W_SAFETY_RISK, W_JURISDICTION_DATE, W_MISSING_EXAMPLE) must NEVER cause
# Auto-Resume (`force=False`) to discard a full completed lesson and restart from Day 1.
BROKEN_LESSON_WARNING_CODES = frozenset({
    "W_POLICY_REFUSAL",
    "W_TRUNCATED_OR_BAD_ENC",
    "W_TOPIC_MISMATCH",
    "W_NO_EXTERNAL_SOURCE",
})


def is_canonical_day_complete(existing: dict | None, meta_row: dict | None = None) -> bool:
    """Return True when an on-disk `day_XXXX.json` is valid and complete (even if it carries minor editorial notes)."""
    if not existing or not isinstance(existing, dict):
        return False
    md_txt = str(existing.get("markdown") or "").strip()
    html_txt = str(existing.get("html") or "").strip()
    if len(md_txt) < 250 and len(html_txt) < 250:
        return False
    prov_status = str(((existing.get("provenance") or {}).get("status")) or (meta_row or {}).get("status") or "")
    if prov_status in ("error", "refused"):
        return False
    warn_list = existing.get("warnings")
    if isinstance(warn_list, list):
        codes = {str(w.get("code")) for w in warn_list if isinstance(w, dict) and w.get("code")}
    else:
        codes = set((meta_row or {}).get("warning_codes") or [])
    if codes & BROKEN_LESSON_WARNING_CODES:
        return False
    return True

# Win32 Execution State flags (prevent Sleep S3 & 2-min VIDEOIDLE Display Off while generating)
_ES_CONTINUOUS = 0x80000000
_ES_SYSTEM_REQUIRED = 0x00000001
_ES_DISPLAY_REQUIRED = 0x00000002


def _disable_windows_ecoqos() -> bool:
    """Disable Windows 11 EcoQoS / ProcessPowerThrottling on the current Python process."""
    if sys.platform != "win32":
        return False
    try:
        class _PROCESS_POWER_THROTTLING_STATE(ctypes.Structure):
            _fields_ = [
                ("Version", ctypes.c_ulong),
                ("ControlMask", ctypes.c_ulong),
                ("StateMask", ctypes.c_ulong),
            ]

        state = _PROCESS_POWER_THROTTLING_STATE(Version=1, ControlMask=0x1, StateMask=0x0)
        k32 = ctypes.windll.kernel32
        proc = k32.GetCurrentProcess()
        # ProcessPowerThrottling = 4
        res = k32.SetProcessInformation(proc, 4, ctypes.byref(state), ctypes.sizeof(state))
        return bool(res)
    except Exception:
        return False


class WindowsPowerGuard:
    """Thread-bound Win32 WakeLock keeping System & Display session awake during AI course generation.

    Note: `SetThreadExecutionState` is per-OS-thread on Windows, so acquire, periodic
    refresh (every 45s), and release (`ES_CONTINUOUS`) MUST run on the same thread.
    """

    def __init__(self, enabled: bool = True, keep_display: bool = True, log_fn=None):
        self.enabled = bool(enabled) and (sys.platform == "win32")
        self.keep_display = bool(keep_display)
        self._log_fn = log_fn
        self._stop_ev = threading.Event()
        self._ready_ev = threading.Event()
        self._thread: threading.Thread | None = None
        self.active = False

    def _worker(self) -> None:
        try:
            k32 = ctypes.windll.kernel32
            k32.SetThreadExecutionState.argtypes = [ctypes.c_uint]
            k32.SetThreadExecutionState.restype = ctypes.c_uint
            flags = _ES_CONTINUOUS | _ES_SYSTEM_REQUIRED | (_ES_DISPLAY_REQUIRED if self.keep_display else 0)
            prev = k32.SetThreadExecutionState(flags)
            self.active = bool(prev)
            self._ready_ev.set()
            while not self._stop_ev.wait(timeout=45.0):
                k32.SetThreadExecutionState(flags)
            k32.SetThreadExecutionState(_ES_CONTINUOUS)
        except Exception:
            self._ready_ev.set()
        finally:
            self.active = False

    def __enter__(self):
        if self.enabled:
            _disable_windows_ecoqos()
            self._stop_ev.clear()
            self._ready_ev.clear()
            self._thread = threading.Thread(target=self._worker, name="AskCplWinPowerGuard", daemon=True)
            self._thread.start()
            self._ready_ev.wait(timeout=2.0)
            if self.active and self._log_fn:
                try:
                    self._log_fn("⚡ Đã bật chế độ chống tắt màn hình & chống ngủ Windows (WakeLock + tắt EcoQoS) suốt phiên chạy.")
                except Exception:
                    pass
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._thread is not None:
            self._stop_ev.set()
            self._thread.join(timeout=2.0)
            self._thread = None
        return False

def _ts():
    """Trở về timestamp hiện tại dạng [HH:MM:SS]"""
    return datetime.now().strftime("[%H:%M:%S]")

def run_auto_ai(api_keys_list, roadmap_path, doc_dir, out_dir, log_callback, 
                force=False, update_keys_cb=None, enable_followup=True, max_followup=3, start_day=0,
                adaptive_mode=True, generate_visuals=False, image_model="gemini-2.5-flash-image"):
    """
    Chạy tự động phân tích lộ trình học bằng Gemini API.
    Tham số mới:
      - enable_followup: Bật/tắt hỏi bổ sung (YC5)
    """
    global STOP_REQUESTED
    def log(msg):
        log_callback(f"{_ts()} {msg}")
        
    def update_key_on_disk(k_obj):
        try:
            from settings import load_settings, update_gemini_settings
            st = load_settings()
            disk_keys = st.get("gemini", {}).get("api_keys", [])
            for dk in disk_keys:
                if dk.get("key") == k_obj.get("key"):
                    dk["status"] = k_obj.get("status", "active")
                    dk["reset_time"] = k_obj.get("reset_time", 0)
                    dk["next_check_time"] = k_obj.get("next_check_time", 0)
                    dk["last_check_time"] = k_obj.get("last_check_time", 0)
                    break
            update_gemini_settings(api_keys=disk_keys)
            if update_keys_cb:
                update_keys_cb(disk_keys)
        except Exception as e:
            log(f"Lỗi đồng bộ key: {e}")

    def get_active_key():
        try:
            from settings import load_settings
            st = load_settings()
            current_keys = st.get("gemini", {}).get("api_keys", [])
        except Exception:
            current_keys = api_keys_list
            
        now = int(time.time())
        for k in current_keys:
            status = k.get("status", "active")
            reset_time = k.get("reset_time", 0)
            next_check = k.get("next_check_time", 0)
            
            # YC3: Xử lý key đang bị cạn hạn ngạch (exhausted)
            if status == "exhausted":
                # Nếu đã đến kỳ hạn hồi phục hoàn toàn (24h)
                if reset_time > 0 and now > reset_time:
                    k["status"] = "active"
                    k["reset_time"] = 0
                    k["next_check_time"] = 0
                    update_key_on_disk(k)
                    return k
                
                # Nếu chưa đến kỳ hạn check lại (3 tiếng) -> Bỏ qua
                if next_check > 0 and now < next_check:
                    continue
                
                # Nếu đã quá 3 tiếng -> Cho phép thử lại 1 lần
                return k
                
            if status == "invalid":
                continue
                
            if status == "active":
                return k
        return None
        
    def mark_key_exhausted(k):
        now = int(time.time())
        k["status"] = "exhausted"
        k["reset_time"] = now + 86400          # Thời hạn hồi phục hoàn toàn là 24h sau
        k["next_check_time"] = now + 10800     # 3 tiếng sau mới check lại (3h * 3600 = 10800s)
        k["last_check_time"] = now
        log(f"⚠ Key {k.get('email')} (Project: {k.get('project_id', 'N/A')}) bị đánh dấu Exhausted. Sẽ check lại sau 3 tiếng.")
        update_key_on_disk(k)
        
    def mark_key_invalid(k):
        now = int(time.time())
        k["status"] = "invalid"
        k["last_check_time"] = now
        log(f"✗ Key {k.get('email')} (Project: {k.get('project_id', 'N/A')}) bị đánh dấu Invalid.")
        update_key_on_disk(k)

    def call_gemini_api(prompt_text, log_prefix="", response_schema=None):
        """Gọi Gemini REST API qua gemini_safe (pacing toàn cục, xoay key theo account, phân loại lỗi chuẩn)."""
        from gemini_safe import GeminiCoordinator, ErrorKind

        def _status_cb(key_obj, status, error_msg):
            try:
                now = int(time.time())
                key_obj["status"] = status
                key_obj["error_msg"] = error_msg
                key_obj["last_check_time"] = now
                if status == "exhausted":
                    key_obj["reset_time"] = now + 86400
                    key_obj["next_check_time"] = now + 10800
                elif status in ("active", "invalid"):
                    key_obj["reset_time"] = 0
                    key_obj["next_check_time"] = 0
                update_key_on_disk(key_obj)
            except Exception as e:
                log(f"{log_prefix}⚠ Lỗi đồng bộ key: {e}")

        def _loader():
            try:
                from settings import load_settings
                return load_settings().get("gemini", {}).get("api_keys", [])
            except Exception:
                return api_keys_list

        coord = GeminiCoordinator(
            log_fn=lambda m: log(f"{log_prefix}{m}"),
            on_key_status=_status_cb,
            key_loader=_loader,
            stop_check=lambda: STOP_REQUESTED,
            temperature=0.7,
            max_output_tokens=8192,
            timeout=180,
        )

        result = coord.request(prompt_text, response_schema=response_schema)
        if result.get("ok"):
            return result["text"], True, False

        error = result.get("error", {})
        kind = error.get("kind")
        if kind == ErrorKind.NO_KEY:
            log(f"{log_prefix}⚠ KHÔNG tìm thấy API Key nào khả dụng!")
            return None, False, True  # daily_quota_hit = True
        if kind == ErrorKind.STOPPED:
            log(f"{log_prefix}🛑 Nhận lệnh dừng khi đang chờ API...")
            return None, False, False
        if response_schema and kind == ErrorKind.REQUEST_BAD:
            log(f"{log_prefix}⚠ Model không nhận structured output; chuyển sang render text tương thích, không vô hiệu hóa key.")
            return call_gemini_api(prompt_text, log_prefix=log_prefix, response_schema=None)
        log(f"{log_prefix}⚠ Lỗi Gemini ({kind}): {error.get('message', '')[:120]}")
        return None, False, False
    try:
        import fitz  # PyMuPDF
    except ImportError:
        log_callback("⚠ Lỗi: Thư viện PyMuPDF chưa được cài đặt.")
        return
        
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)

    profile = load_profile(out_dir) if adaptive_mode else {}
    learner_state = load_state(out_dir) if adaptive_mode else {}
    knowledge_pack = load_pack(pack_path_for_course(out_dir, profile)) if adaptive_mode else {}
    knowledge_errors = validate_pack(knowledge_pack) if adaptive_mode and knowledge_pack.get("sources") else []
    missing_profile = profile_questions(profile) if adaptive_mode else []
    adaptive_ready = adaptive_mode and not missing_profile
    if adaptive_mode and not adaptive_ready:
        log("ℹ Hồ sơ học chưa đủ; chạy tương thích legacy. Cần bổ sung: " + "; ".join(item["field"] for item in missing_profile))
    elif adaptive_ready:
        log(f"🧠 Adaptive mode: đã nạp hồ sơ '{profile.get('domain')}' và trạng thái người học.")
        if knowledge_errors:
            log("⚠ Knowledge Pack không hợp lệ; không dùng fact từ pack: " + "; ".join(knowledge_errors[:3]))
        elif knowledge_pack.get("sources"):
            log(f"📚 Knowledge Pack: {len(knowledge_pack.get('sources', []))} nguồn đã nạp; fact phải có entity/source hợp lệ.")
        else:
            log("⚠ Chưa có Knowledge Pack: AI chỉ được tạo quy trình học, không được coi chi tiết game là fact đã kiểm chứng.")

    log("Đang đọc file roadmap...")
    try:
        with open(roadmap_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        log(f"⚠ Lỗi đọc roadmap: {e}")
        return
        
    # Tách theo Day X
    # Only accept a real top-level roadmap heading.  Generated prompt content
    # may itself mention "## Day" as an example; treating that as a new lesson
    # created phantom days (45 real days were parsed as 55).
    days_blocks = re.split(r'\n## (Day \d+[a-z]?\s+—\s+[^\n]+)\n', "\n" + content)
    days_parsed = []
    
    for i in range(1, len(days_blocks), 2):
        day_title = days_blocks[i].strip()
        day_content = days_blocks[i+1]
        
        pdf_filename = None
        url_match = re.search(r'\(http.*?/([^/]+\.pdf)\)', day_content, re.IGNORECASE)
        if url_match:
            pdf_filename = url_match.group(1)
        else:
            # Roadmaps generated from local reference files store the relevant
            # PDF name as metadata; this keeps the Markdown readable while the
            # loader can still extract the matching source document.
            source_match = re.search(r'<!--\s*sources:\s*([^>]+)\s*-->', day_content, re.IGNORECASE)
            if source_match:
                candidates = [part.strip() for part in source_match.group(1).split(',')]
                pdf_filename = next((part for part in candidates if part.lower().endswith('.pdf')), None)
            
        page_start = 0
        page_end = None
        pages_match = re.search(r'<!--\s*pages:\s*(\d+)-(\d+)\s*-->', day_content)
        if pages_match:
            page_start = int(pages_match.group(1)) - 1
            page_end = int(pages_match.group(2))
            
        prompt_text = ""
        prompt_match = re.search(r'\*\*Prompt:\*\*(.*?)(?=\*\*Bài tập:\*\*|\*\*Tags:\*\*|\Z)', day_content, re.DOTALL)
        if prompt_match:
            prompt_text = prompt_match.group(1).strip()
            
        if prompt_text:
            days_parsed.append({
                "title": f"## {day_title}",
                "pdf": pdf_filename,
                "prompt": prompt_text,
                "page_start": page_start,
                "page_end": page_end
            })
            
    log(f"✓ Đã tìm thấy {len(days_parsed)} Days trong roadmap.")
    
    # === AUTO-RESUME ===
    def get_day_num(title_str):
        import re as _re
        m = _re.search(r'Day\s+(\d+)', title_str, _re.IGNORECASE)
        if m: return int(m.group(1))
        return -1

    completed_days = set()
    incomplete_days_refs = {}
    session_data = []
    session_file = os.path.join(out_dir, "session.json")
    
    if os.path.exists(session_file) and force:
        log("🗑 Force Restart: Xóa session cũ và chạy lại từ Day 1...")
        os.remove(session_file)
    elif os.path.exists(session_file):
        try:
            with open(session_file, 'r', encoding='utf-8') as f:
                content = f.read().strip()
                if content:
                    if content.startswith('"') and content.endswith('"'):
                        content = content[1:-1]
                        decoded_bytes = base64.b64decode(content)
                        json_str = decoded_bytes.decode('utf-8')
                        session_data = json.loads(json_str)
                    else:
                        session_data = json.loads(content)
                        
                    if start_day > 0:
                        session_data = [item for item in session_data if get_day_num(item.get("day", "")) < start_day]
                        log(f"⏭ Đã lọc bỏ các Day >= {start_day} trong session do bạn chọn Bắt đầu từ Day {start_day}")

                    for item in session_data:
                        if item.get("completed"):
                            if enable_followup and not item.get("followup_complete", True):
                                if item.get("raw_responses"):
                                    incomplete_days_refs[item["day"].strip()] = item
                                    continue
                            completed_days.add(item["day"].strip())
            log(f"↩ Auto-Resume: Đã khôi phục {len(completed_days)} Days đã hoàn thành từ trước.")
            if session_data:
                create_viewer(out_dir, session_data)
                log(f"✓ Đã tạo lại index.html với {len(session_data)} Days hiện có.")
        except Exception as e:
            log(f"⚠ Không thể đọc session.json cũ, sẽ chạy lại từ đầu: {e}")
            session_data = []
    
    for idx, day in enumerate(days_parsed):
        if STOP_REQUESTED:
            log("🛑 Đã dừng tiến trình theo yêu cầu (Stop).")
            break
            
        day_clean_title = day['title'].replace("## ", "").strip()
        
        if start_day > 0 and get_day_num(day['title']) > 0 and get_day_num(day['title']) < start_day:
            continue
            
        if day_clean_title in completed_days:
            log(f"⏭ Bỏ qua [{idx+1}/{len(days_parsed)}]: {day_clean_title} (Đã hoàn thành)")
            continue
            
        log(f"\n--- Đang xử lý [{idx+1}/{len(days_parsed)}]: {day['title']} ---")
        prompt = day['prompt']
        
        is_resume_followup = day_clean_title in incomplete_days_refs
        
        pdf_text = ""
        if day['pdf'] and not is_resume_followup:
            pdf_path = find_file(doc_dir, day['pdf'])
            if pdf_path:
                log(f"📖 Đang đọc PDF: {day['pdf']} ...")
                try:
                    doc = fitz.open(pdf_path)
                    p_start = day.get('page_start', 0)
                    p_end_meta = day.get('page_end', None)
                    total_pages = len(doc)
                    if p_end_meta is not None:
                        p_end = min(p_end_meta, total_pages)
                    else:
                        p_end = min(p_start + 10, total_pages)
                    
                    for i in range(p_start, p_end):
                        pdf_text += doc[i].get_text() + "\n"
                    doc.close()
                    log(f"Trích xuất trang {p_start+1}-{p_end} / {total_pages} ({p_end - p_start} trang).")
                except Exception as e:
                    log(f"⚠ Lỗi đọc PDF: {e}")
            else:
                log(f"⚠ KHÔNG tìm thấy file '{day['pdf']}' trong thư mục!")
        
# Gắn text vào prompt chính
        day_clean_title = day['title'].replace("## ", "").strip()
        if adaptive_ready:
            base_prompt = build_day_context(profile, learner_state, day_clean_title, prompt, [day['pdf']] if day['pdf'] else [])
            if knowledge_pack.get("sources") and not knowledge_errors:
                fact_context, coverage = build_fact_context(knowledge_pack, prompt)
                base_prompt += "\n\n" + fact_context
            else:
                coverage = None
        else:
            base_prompt = f"LƯU Ý: Đây là nội dung cho '{day_clean_title}'.\n\n{prompt}"

        # Chia nhỏ input lớn để tránh lỗi 503/UNAVAILABLE
        MAX_INPUT = 30000
        pdf_parts = []
        if pdf_text:
            if adaptive_ready:
                pdf_text = pdf_text[:MAX_INPUT]
                pdf_parts = [pdf_text]
            elif len(pdf_text) > MAX_INPUT:
                pdf_parts = split_text(pdf_text, max_chars=MAX_INPUT)
            else:
                pdf_parts = [pdf_text]

        # Lượt 1: Gửi câu hỏi chính
        daily_quota_hit = False
        day_success = False
        all_responses = []
        got_complete = False
        lesson_result = None

        if day_clean_title in incomplete_days_refs:
            session_item = incomplete_days_refs[day_clean_title]
            all_responses = list(session_item.get("raw_responses", []))
            log(f"↪ Tiếp tục hỏi bổ sung cho {day_clean_title} (từ lượt {len(all_responses) + 1})...")
        elif len(pdf_parts) > 1:
            # Chunk-and-merge: gọi từng phần nhỏ, checkpoint từng phần, nối lại sau cùng
            store = PartStore(os.path.join(out_dir, "lesson_parts.json"))
            part_texts = []
            total_parts = len(pdf_parts)
            for pi, part_txt in enumerate(pdf_parts):
                if STOP_REQUESTED:
                    log("🛑 Đã dừng tiến trình theo yêu cầu (Stop) khi đang gửi phần nội dung.")
                    break
                saved = store.get(day_clean_title, pi)
                if saved:
                    part_texts.append(saved)
                    log(f"  [Lượt 1 • Phần {pi+1}/{total_parts}] Dùng checkpoint đã lưu ({len(saved)} ký tự).")
                    continue
                if pi == 0:
                    part_prompt = (
                        f"## {day_clean_title}\n\n{base_prompt}\n\n"
                        f"NGUỒN CỤC BỘ ĐÃ TRÍCH XUẤT (phần 1/{total_parts}; chỉ dùng phần liên quan, không bịa trích dẫn):\n"
                        f"{part_txt}"
                    )
                else:
                    part_prompt = (
                        f"Tiếp tục nội dung cho '{day_clean_title}' (phần {pi+1}/{total_parts}). "
                        f"TUYỆT ĐỐI không viết lại heading '## ...', không lặp lại nội dung đã trả lời ở các phần trước, "
                        f"chỉ tiếp tục bổ sung nội dung còn thiếu từ tài liệu sau:\n\n{part_txt}"
                    )
                log(f"💬 [Lượt 1 • Phần {pi+1}/{total_parts}] Gửi câu hỏi ({len(part_prompt)} ký tự)...")
                text_p, ok_p, quota_hit_p = call_gemini_api(
                    part_prompt, log_prefix=f"  [Lượt 1 • Phần {pi+1}/{total_parts}] "
                )
                if quota_hit_p:
                    daily_quota_hit = True
                    break
                if not ok_p or not text_p:
                    log(f"✗ Phần {pi+1}/{total_parts} thất bại. Các phần đã lưu sẽ resume ở lần chạy sau.")
                    break
                store.save_part(day_clean_title, pi, text_p)
                part_texts.append(text_p)
            if STOP_REQUESTED:
                break
            if daily_quota_hit:
                break
            if not part_texts:
                log(f"✗ Lượt 1 thất bại cho {day_clean_title}. Dừng!")
                break
            text1 = dedup_merge(part_texts, heading_pattern=r"^##\s+Day\s+\d+")
            ok1 = True
            quota_hit = False
            store.clear(day_clean_title)
            all_responses = [text1]
            log(f"🧩 Đã nối {len(part_texts)} phần thành bài học ({len(text1)} ký tự).")
        else:
            full_prompt = base_prompt
            if pdf_parts:
                full_prompt = f"{full_prompt}\n\nNGUỒN CỤC BỘ ĐÃ TRÍCH XUẤT (chỉ dùng phần liên quan, không bịa trích dẫn):\n{pdf_parts[0]}"
            log(f"💬 [Lượt 1] Gửi câu hỏi chính ({len(full_prompt)} ký tự)...")
            text1, ok1, quota_hit = call_gemini_api(
                full_prompt,
                log_prefix="  [Lượt 1] ",
                response_schema=LESSON_RESPONSE_SCHEMA if adaptive_ready else None,
            )
            
            if quota_hit:
                daily_quota_hit = True
                break
            if not ok1 or not text1:
                log(f"✗ Lượt 1 thất bại cho {day_clean_title}. Dừng!")
                break
                
            if adaptive_ready:
                lesson_result = parse_lesson_response(text1)
                errors = validate_lesson(lesson_result) if lesson_result else ["JSON bài học"]
                if not errors and knowledge_pack.get("sources") and not knowledge_errors:
                    if "factual_claims" not in lesson_result:
                        errors.append("factual_claims bắt buộc khi dùng Knowledge Pack")
                    else:
                        errors.extend(validate_fact_claims(lesson_result, knowledge_pack))
                if errors:
                    # Never discard a usable lesson because the provider/model
                    # ignored a schema.  Preserve it, flag it, and keep legacy
                    # rendering so a user can still read the result.
                    log("⚠ Gemini trả bài adaptive chưa đạt schema: " + ", ".join(errors) + ". Dùng nội dung thô và không cập nhật state.")
                    if knowledge_pack.get("sources") and not knowledge_errors:
                        all_responses = [
                            "## Bài học bị chặn để bảo vệ độ chính xác\n\n"
                            "Gemini không trả được tham chiếu entity/source hợp lệ từ Knowledge Pack. "
                            "Hệ thống không hiển thị nội dung thô để tránh đưa thông tin game chưa kiểm chứng. "
                            "Hãy bổ sung nguồn hoặc chạy lại Day này."
                        ]
                        lesson_result = None
                    else:
                        all_responses = [text1]
                else:
                    if knowledge_pack.get("sources") and not knowledge_errors:
                        lesson_result["verified_evidence"] = evidence_for_claims(lesson_result, knowledge_pack)
                        lesson_result["coverage_report"] = coverage
                    if generate_visuals and lesson_result.get("visual_plan", {}).get("needed"):
                        visual_prompts = lesson_result["visual_plan"].get("prompts", [])
                        key_object = get_active_key()
                        try:
                            assets = generate_visual_assets(
                                key_object.get("key", "") if key_object else "", image_model,
                                visual_prompts, out_dir, day_clean_title,
                            )
                            lesson_result["visual_assets"] = assets
                            log(f"🖼 Đã lưu {len(assets)} ảnh minh họa cho {day_clean_title}.")
                        except Exception as exc:
                            lesson_result["visual_assets"] = []
                            log(f"⚠ Không tạo được ảnh minh họa: {str(exc)[:180]}. Bài học văn bản vẫn được lưu.")
                    all_responses = [lesson_to_markdown(lesson_result)]
                    record_generated_lesson(learner_state, day_clean_title, lesson_result)
                    save_state(out_dir, learner_state)
                    log("✅ Bài học có schema hợp lệ; đã lưu đầu ra và câu hỏi cần xác nhận (nếu có).")
            else:
                all_responses = [text1]
            
        # YC5: Vòng lặp bổ sung (Multi-turn follow-up)
        
        if adaptive_ready:
            # The structured lesson already carries bounded questions for the
            # learner. Generic self-follow-up produces repetition and cannot
            # improve the saved learner state.
            got_complete = True
        elif enable_followup:
            FOLLOWUP_PROMPT = (
                "Bạn có thấy còn điều gì cần bổ sung thêm để tôi hiểu rõ và đầy đủ hơn không?\n"
                "→ Nếu CÓ: hãy bổ sung ngay bên dưới.\n"
                "→ Nếu KHÔNG còn gì cần thêm: hãy chỉ trả lời đúng 1 dòng ở CUỐI phản hồi của bạn là:\n"
                "Đã đầy đủ"
            )
            
            for turn in range(max_followup):
                if STOP_REQUESTED:
                    log("🛑 Đã dừng tiến trình theo yêu cầu (Stop) khi đang follow-up.")
                    break
                    
                log(f"💬 [Lượt {turn + 2}] Hỏi bổ sung ({turn + 1}/{max_followup})...")
                context_prompt = ""
                for idx_resp, resp_t in enumerate(all_responses):
                    context_prompt += f"--- [Phản hồi lượt {idx_resp+1}] ---\n{resp_t}\n\n"
                context_prompt += f"Dựa trên các nội dung bạn đã trả lời ở trên:\n{FOLLOWUP_PROMPT}"
                
                text_n, ok_n, quota_hit_n = call_gemini_api(context_prompt, log_prefix=f"  [Lượt {turn + 2}] ")
                
                if quota_hit_n:
                    log("⚠ Hết quota khi đang hỏi follow-up. Lưu nội dung hiện có.")
                    daily_quota_hit = True
                    break
                if not ok_n or not text_n:
                    log(f"⚠ Lượt {turn + 2} thất bại. Lưu nội dung hiện có.")
                    break
                    
                all_responses.append(text_n)
                
                # Kiểm tra xem dòng cuối cùng của phản hồi có chứa "Đã đầy đủ" không
                last_line = text_n.strip().split("\n")[-1].strip()
                if "Đã đầy đủ" in last_line or text_n.strip().endswith("Đã đầy đủ"):
                    log(f"  ✅ AI xác nhận đầy đủ ở lượt {turn + 2}. Dừng hỏi bổ sung.")
                    got_complete = True
                    break
                else:
                    log("  ➕ AI vẫn bổ sung nội dung mới, hỏi tiếp ở lượt sau...")
                    time.sleep(2)
            
            if not got_complete and not daily_quota_hit:
                log(f"  ⚠ Đã hỏi tối đa {max_followup} lần mà AI chưa xác nhận 'Đã đầy đủ'. Vẫn lưu file.")
        else:
            got_complete = True
            
        # Gộp tất cả phản hồi thành HTML đẹp mắt
        section_labels = ["📖 Nội dung chính"] + [f"➕ Bổ sung lần {i}" for i in range(1, len(all_responses))]
        combined_html_parts = []
        for i, (resp_text, label) in enumerate(zip(all_responses, section_labels)):
            html_part = markdown_to_html(resp_text)
            section_class = "main-section" if i == 0 else "supplement-section"
            combined_html_parts.append(
                f'<div class="{section_class}">\n'
                f'  <div class="section-label">{label}</div>\n'
                f'  {html_part}\n'
                f'</div>'
            )
        html_res = "\n".join(combined_html_parts)
        
        if day_clean_title in incomplete_days_refs:
            session_item = incomplete_days_refs[day_clean_title]
            session_item["html"] = html_res
            session_item["timestamp"] = int(time.time() * 1000)
            session_item["followup_turns"] = len(all_responses) - 1
            session_item["followup_complete"] = got_complete
            session_item["raw_responses"] = all_responses
            if adaptive_ready and lesson_result:
                session_item["adaptive_lesson"] = lesson_result
        else:
            session_data.append({
                "day": day['title'].replace("## ", ""),
                "html": html_res,
                "timestamp": int(time.time() * 1000),
                "completed": True,
                "followup_turns": len(all_responses) - 1,
                "followup_complete": got_complete,
                "raw_responses": all_responses
            })
            if adaptive_ready and lesson_result:
                session_data[-1]["adaptive_lesson"] = lesson_result
        day_success = True
        
        if daily_quota_hit:
            break
            
        save_session(session_data, out_dir)
        create_viewer(out_dir, session_data)
        
        # Chờ 3s giữa các ngày học
        time.sleep(3)
        if STOP_REQUESTED:
            log("🛑 Đã dừng tiến trình theo yêu cầu (Stop) khi đang chờ giữa các ngày.")
            break
        
    log(f"\n✓ Hoàn tất! Đã xử lý {len(session_data)} Days.")
    save_session(session_data, out_dir)
    create_viewer(out_dir, session_data)
    log(f"📁 index.html đã được tạo tại {out_dir}")

def find_file(root_dir, filename):
    for dirpath, _, filenames in os.walk(root_dir):
        for f in filenames:
            if f.lower() == filename.lower():
                return os.path.join(dirpath, f)
    return None

def markdown_to_html(md_text):
    try:
        import markdown
        return markdown.markdown(md_text, extensions=['tables', 'fenced_code'])
    except:
        return md_text

def save_session(data_list, out_dir):
    """Rule 3.5 / Skill 12.6: Strip raw HTML and completed raw_responses to prevent RAM bloat."""
    slim_list = []
    for item in (data_list or []):
        if not isinstance(item, dict):
            continue
        slim = {k: v for k, v in item.items() if k not in ("html", "raw_responses")}
        # Only retain raw_responses if followup is genuinely unfinished so resume can continue
        if not item.get("followup_complete", True) and item.get("raw_responses"):
            slim["raw_responses"] = item["raw_responses"]
        slim_list.append(slim)
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "session.json")
    tmp_file = out_file + ".tmp"
    with open(tmp_file, 'w', encoding='utf-8') as f:
        f.write(json.dumps(slim_list, ensure_ascii=False))
    os.replace(tmp_file, out_file)


def _recover_html_from_disk(html_path):
    """Recover inner lesson HTML from an existing standalone day HTML file on disk."""
    if not os.path.isfile(html_path):
        return ""
    try:
        with open(html_path, "r", encoding="utf-8", errors="replace") as fh:
            raw = fh.read()
    except OSError:
        return ""
    marker = '<div class="content">'
    start = raw.find(marker)
    if start < 0:
        return ""
    body_start = start + len(marker)
    # Find matching closing </div> using depth tracking so nested divs stay intact
    depth = 1
    pos = body_start
    end_idx = len(raw)
    while pos < len(raw):
        nxt_open = raw.find("<div", pos)
        nxt_close = raw.find("</div>", pos)
        if nxt_close == -1:
            break
        if nxt_open != -1 and nxt_open < nxt_close:
            depth += 1
            pos = nxt_open + 4
        else:
            depth -= 1
            if depth == 0:
                end_idx = nxt_close
                break
            pos = nxt_close + 6
    return raw[body_start:end_idx].strip()

def create_viewer(out_dir, session_data=None):
    if session_data is None:
        return
        
    day_css = """
    body { font-family: 'Segoe UI', Arial, sans-serif; max-width: 860px; margin: 40px auto; padding: 0 20px; background: #f9f9f9; color: #1a1a1a; }
    header { background: #0078d4; color: #fff; padding: 16px 24px; border-radius: 8px; margin-bottom: 24px; }
    header h1 { margin: 0; font-size: 1.4em; }
    header p { margin: 4px 0 0; font-size: 0.85em; opacity: 0.85; }
    .content { background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; padding: 24px; line-height: 1.7; }
    a.back { display: inline-block; margin-top: 20px; color: #0078d4; text-decoration: none; font-size: 0.9em; }
    a.back:hover { text-decoration: underline; }
    h2, h3 { color: #005a9e; margin-top: 1.5em; }
    code { background: #f0f0f0; padding: 2px 6px; border-radius: 3px; font-size: 0.9em; }
    pre { background: #f0f0f0; padding: 12px; border-radius: 6px; overflow-x: auto; }
    table { border-collapse: collapse; width: 100%; margin: 15px 0; }
    th, td { border: 1px solid #ddd; padding: 8px 12px; text-align: left; }
    th { background: #0078d4; color: #fff; }
    tr:nth-child(even) { background: #f5f5f5; }
    /* Loại bỏ CSS navbar cũ để thay bằng css của addon */
    body { padding-top: 52px !important; }
    """
    
    index_css = """
    * { box-sizing: border-box; }
    body { margin:0; font-family:'Segoe UI',Arial,sans-serif; background:#f4f7fb; color:#162033; }
    .header { background:linear-gradient(135deg,#14213d,#345995); color:#fff; padding:18px 24px; }
    .header h1 { margin:0 0 5px; font-size:1.35rem; } .header p { margin:0; color:#dbeafe; }
    .dashboard { display:grid; grid-template-columns:minmax(270px,340px) minmax(0,1fr); min-height:calc(100vh - 85px); }
    .sidebar { padding:16px; background:#101827; color:#e5e7eb; border-right:1px solid #263247; }
    .search-box { width:100%; padding:10px 12px; border:1px solid #46536b; border-radius:8px; background:#182235; color:#fff; margin:0 0 12px; }
    .course-note { color:#aab8d3; font-size:.82rem; margin:0 0 12px; line-height:1.45; }
    .day-list { display:flex; flex-direction:column; gap:6px; max-height:calc(100vh - 185px); overflow:auto; padding-right:3px; }
    .day-item { width:100%; text-align:left; border:1px solid #263247; border-radius:8px; background:#182235; color:#e5e7eb; padding:10px; cursor:pointer; }
    .day-item:hover,.day-item.active { background:#263d69; border-color:#78a6ff; }
    .day-num { display:block; color:#93c5fd; font-weight:700; font-size:.8rem; margin-bottom:3px; }
    .day-title { display:block; font-size:.88rem; line-height:1.3; }
    .main { padding:24px; max-width:1050px; width:100%; margin:0 auto; }
    .lesson-card { background:#fff; border:1px solid #d9e1ee; border-radius:12px; padding:24px; box-shadow:0 3px 12px rgba(15,23,42,.06); line-height:1.7; }
    .lesson-card h1,.lesson-card h2,.lesson-card h3 { color:#153e75; } .lesson-card pre { overflow:auto; background:#f1f5f9; padding:12px; border-radius:7px; }
    .lesson-card table { border-collapse:collapse; width:100%; } .lesson-card th,.lesson-card td { border:1px solid #cbd5e1; padding:8px; text-align:left; }
    .lesson-card img { max-width:100%; border-radius:8px; border:1px solid #d9e1ee; }
    .lesson-meta { display:flex; flex-wrap:wrap; gap:8px; margin:12px 0 18px; } .badge { padding:4px 9px; border-radius:999px; font-size:.8rem; }
    .badge.ok { background:#dcfce7; color:#166534; } .badge.warn { background:#fef3c7; color:#92400e; } .badge.info { background:#dbeafe; color:#1d4ed8; }
    .source-box,.question-box { border-left:4px solid #f59e0b; background:#fffbeb; padding:10px 14px; margin:16px 0; } .source-box ul,.question-box ul { margin:6px 0 0; padding-left:20px; }
    .open-page { float:right; font-size:.86rem; color:#1d4ed8; text-decoration:none; } .empty { color:#64748b; text-align:center; padding:80px 20px; }
    @media (max-width:800px) { .dashboard { grid-template-columns:1fr; } .sidebar { border-right:0; } .day-list { max-height:220px; } .main { padding:14px; } }
    """
    
    import re
    from html import escape as html_escape
    def safe_filename(name):
        return re.sub(r'[\\/*?:"<>|]', "", name).strip()
        
    for idx, item in enumerate(session_data):
        day_title = item.get("day", f"Day {idx+1}")
        safe_title_file = safe_filename(day_title)
        if len(safe_title_file) > 50:
            safe_title_file = safe_title_file[:50]
        item['file_name'] = f"{idx+1:03d}_{safe_title_file}.html"
        item['day_title'] = day_title
        
    items_html = ""
    dashboard_items = []
    for idx, item in enumerate(session_data):
        day_title = item['day_title']
        file_name = item['file_name']
        
        day_num_match = re.search(r'Day\s*([\w]+)', day_title)
        day_num_str = day_num_match.group(1) if day_num_match else str(idx+1)
        
        # NAV-BAR giống hệt Addon Word Export
        total_days_num = len(session_data)
        nav_bar = f"""<!-- NAV-BAR-V2 -->
<style>
#askcpl-nav{{position:fixed;top:0;left:0;right:0;z-index:9999;display:flex;align-items:center;justify-content:space-between;background:linear-gradient(135deg,#0f0c29,#302b63,#24243e);color:#fff;padding:8px 16px;box-shadow:0 2px 12px rgba(0,0,0,.5);font-family:'Segoe UI',Arial,sans-serif;font-size:14px;box-sizing:border-box;height:48px;}}
#askcpl-nav button{{background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.3);color:#fff;padding:6px 14px;border-radius:6px;cursor:pointer;font-size:15px;transition:background .2s;flex-shrink:0;}}
#askcpl-nav button:hover:not([disabled]){{background:rgba(255,255,255,.3);}}
#askcpl-nav button[disabled]{{opacity:.3;cursor:default;}}
#askcpl-nav-title{{flex:1;text-align:center;cursor:pointer;padding:4px 12px;border-radius:6px;transition:background .2s;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:600;color:#e0d0ff;}}
#askcpl-nav-title:hover{{background:rgba(255,255,255,.15);}}
#askcpl-nav-home{{background:rgba(46,160,67,0.3);text-decoration:none;border:1px solid rgba(46,160,67,0.5);color:#fff;padding:6px 12px;border-radius:6px;font-size:14px;transition:background .2s;display:flex;align-items:center;}}
#askcpl-nav-home:hover{{background:rgba(46,160,67,0.5);}}
#askcpl-toc{{display:none;position:fixed;top:52px;left:50%;transform:translateX(-50%);background:#1e1e2e;border:1px solid rgba(167,139,250,.3);border-radius:10px;padding:8px 4px;min-width:320px;max-height:400px;overflow-y:auto;z-index:9998;box-shadow:0 8px 32px rgba(0,0,0,.7);}}
#askcpl-toc a{{display:block;padding:7px 16px;color:#a0a0c0;text-decoration:none;border-radius:6px;margin:1px 4px;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}}
#askcpl-toc a:hover{{background:rgba(167,139,250,.15);color:#e0d0ff;}}
#askcpl-toc a.cur{{background:linear-gradient(90deg,#7c3aed,#4f46e5)!important;color:#fff!important;font-weight:bold;}}
</style>
<div id="askcpl-nav">
  <button id="nav-prev" onclick="askcplNav(-1)">◀ Prev</button>
  <a id="askcpl-nav-home" href="index.html" title="Quay lại Menu Tổng">🏠 Menu</a>
  <span id="askcpl-nav-title" onclick="askcplToggleToc()" title="Click xem Mục Lục">Day ... ▼</span>
  <button id="nav-next" onclick="askcplNav(1)">Next ▶</button>
</div>
<div id="askcpl-toc"></div>
<script>
(function(){{
  var MAX_DAYS = {total_days_num};
  var m = window.location.pathname.match(/(\\d+)_.*\\.html/i) 
       || window.location.href.match(/(\\d+)_.*\\.html/i);
  var cur = m ? parseInt(m[1]) : {idx + 1};
  
  document.getElementById('askcpl-nav-title').textContent = 'Day ' + cur + ' ▼';
  document.getElementById('askcpl-nav-home').href = 'index.html#day-' + cur;

  if(cur <= 1) document.getElementById('nav-prev').disabled = true;
  if(cur >= MAX_DAYS) document.getElementById('nav-next').disabled = true;
  
  window.askcplNav = function(d){{
    var n = cur + d;
    if(n < 1 || n > MAX_DAYS) return;
    // Tìm file tương ứng với số n
    var allFiles = {json.dumps([s["file_name"] for s in session_data])};
    if (n-1 >= 0 && n-1 < allFiles.length) {{
        window.location.href = allFiles[n-1];
    }}
  }};

  var toc = document.getElementById('askcpl-toc');
  window.askcplToggleToc = function(){{
    if(toc.style.display === 'block'){{ toc.style.display='none'; return; }}
    if(!toc.innerHTML){{
      var html = '';
      var lo = Math.max(1, cur-10), hi = Math.min(MAX_DAYS, cur+10);
      var allFiles = {json.dumps([s["file_name"] for s in session_data])};
      for(var i=lo; i<=hi; i++){{
        var cls = (i===cur) ? 'cur' : '';
        var mark = (i===cur) ? ' ← Hôm nay' : '';
        var link = allFiles[i-1];
        html += '<a class="'+cls+'" href="'+link+'">Day '+i+mark+'</a>';
      }}
      toc.innerHTML = html;
    }}
    toc.style.display = 'block';
    var c = toc.querySelector('.cur');
    if(c) c.scrollIntoView({{block:'center'}});
  }};

  document.addEventListener('click', function(e){{
    var nav=document.getElementById('askcpl-nav');
    if(!nav.contains(e.target) && !toc.contains(e.target)){{
      toc.style.display='none';
    }}
  }});
  document.addEventListener('keydown', function(e){{
    if(e.target.tagName==='INPUT'||e.target.tagName==='TEXTAREA') return;
    if(e.key==='ArrowLeft') askcplNav(-1);
    if(e.key==='ArrowRight') askcplNav(1);
    if(e.key==='Escape') toc.style.display='none';
  }});
}})();
</script>
<!-- END-NAV-BAR-V2 -->"""
        
        followup_turns = item.get('followup_turns', 0)
        lesson = item.get("adaptive_lesson") if isinstance(item.get("adaptive_lesson"), dict) else {}
        verified_evidence = lesson.get("verified_evidence", []) if isinstance(lesson.get("verified_evidence", []), list) else []
        evidence_html = ""
        if verified_evidence:
            cards = []
            for evidence in verified_evidence:
                entity = evidence.get("entity", {}) if isinstance(evidence, dict) else {}
                sources = evidence.get("sources", []) if isinstance(evidence, dict) else []
                label = html_escape(str(entity.get("name") or entity.get("id") or "Dữ kiện"))
                claim = html_escape(str(evidence.get("claim", "")))
                links = " ".join(
                    f'<a href="{html_escape(str(src.get("url", "")), quote=True)}" target="_blank" rel="noreferrer">{html_escape(str(src.get("title") or src.get("id") or "Nguồn"))}</a>'
                    for src in sources if isinstance(src, dict) and src.get("url")
                ) or "Nguồn cục bộ đã đính kèm"
                cards.append(f"<li><b>{label}</b>: {claim}<br><small>{links}</small></li>")
            evidence_html = '<section class="verified-facts"><h2>Dữ kiện đã kiểm chứng</h2><ul>' + "".join(cards) + "</ul></section>"
        coverage = lesson.get("coverage_report", {}) if isinstance(lesson.get("coverage_report"), dict) else {}
        if coverage.get("requested_all") and not coverage.get("complete"):
            evidence_html = '<section class="coverage-warning"><b>Chưa đủ dữ liệu để khẳng định “toàn bộ”.</b> Bài này chỉ hiển thị quy trình và các dữ kiện đã có bằng chứng.</section>' + evidence_html
        existing_day_path = os.path.join(out_dir, file_name)
        item_html = item.get('html', '')
        if not item_html and os.path.isfile(existing_day_path):
            item_html = _recover_html_from_disk(existing_day_path)
        content_html = item_html + evidence_html
        followup_badge = (
            f'<span class="followup-badge">✓ Đã đầy đủ ({followup_turns} lượt bổ sung)</span>'
            if item.get('followup_complete') else
            (f'<span class="followup-badge incomplete">⚠ {followup_turns} lượt bổ sung (chưa xác nhận)</span>'
             if followup_turns > 0 else '')
        )
        day_html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{day_title}</title>
  <style>
  {day_css}
  .main-section {{ margin-bottom: 24px; }}
  .supplement-section {{ margin-bottom: 24px; border-left: 4px solid #a78bfa; padding-left: 16px; }}
  .section-label {{ font-weight: bold; font-size: 0.95em; color: #005a9e; margin-bottom: 10px;
                    padding: 4px 10px; background: #e8f0fe; border-radius: 4px; display: inline-block; }}
  .followup-badge {{ display: inline-block; margin-top: 6px; padding: 3px 10px;
                     border-radius: 12px; font-size: 0.82em; background: #d1fae5; color: #065f46; }}
  .followup-badge.incomplete {{ background: #fef3c7; color: #92400e; }}
  .verified-facts {{ margin:24px 0; padding:14px; background:#ecfdf5; border-left:4px solid #16a34a; }}
  .coverage-warning {{ margin:20px 0; padding:14px; background:#fff7ed; border-left:4px solid #ea580c; }}
  </style>
</head>
<body>
  <header>
    <h1>{day_title}</h1>
    <p>Tóm tắt &amp; Dịch tự động bởi AI · {datetime.now().strftime('%d/%m/%Y %H:%M')} {followup_badge}</p>
  </header>
  <div class="content">{content_html}</div>
  {nav_bar}
</body>
</html>"""
        
        if item_html or not os.path.isfile(existing_day_path):
            with open(existing_day_path, 'w', encoding='utf-8') as f:
                f.write(day_html)
            
        safe_title = day_title.replace('<', '&lt;').replace('>', '&gt;')
        items_html += (
            f'    <a class="day-item" id="day-{day_num_str}" href="{file_name}">\n'
            f'      <span class="day-num">Day {day_num_str}</span>\n'
            f'      <span class="day-title">{safe_title}</span>\n'
            f'    </a>\n'
        )
        raw_html = content_html
        # The dashboard is a local learner view.  Remove script tags from model
        # output before embedding it in the index page.
        safe_lesson_html = re.sub(r"(?is)<script[^>]*>.*?</script>", "", raw_html)
        plain_summary = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", safe_lesson_html)).strip()
        dashboard_items.append({
            "day": day_num_str,
            "title": day_title,
            "file": file_name,
            "html": safe_lesson_html,
            "summary": plain_summary[:220],
            "sources": [str(src.get("title") or src.get("id")) for row in verified_evidence for src in row.get("sources", []) if isinstance(src, dict)],
            "questions": lesson.get("clarifying_questions", []) if isinstance(lesson.get("clarifying_questions", []), list) else [],
            "visual_assets": lesson.get("visual_assets", []) if isinstance(lesson.get("visual_assets", []), list) else [],
            "structured": bool(lesson),
        })

    folder_name = os.path.basename(os.path.abspath(out_dir)) or "Tài liệu Sinh bởi AI"
    total_days = len(session_data)
    dashboard_json = json.dumps(dashboard_items, ensure_ascii=False).replace("</", "<\\/")
    
    index_html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>📚 {folder_name} ─ Mục Lục</title>
  <style>{index_css}</style>
</head>
<body>
  <div class="header">
    <h1>📚 {folder_name}</h1>
    <p>Tổng cộng {total_days} phần đã xử lý</p>
  </div>
  <div class="dashboard">
    <aside class="sidebar">
      <input class="search-box" type="text" id="searchInput" placeholder="Tìm Day hoặc chủ đề..." oninput="filterDays()">
      <p class="course-note">Chọn một Day để đọc bài chi tiết ngay tại đây. Menu chỉ định hướng; nội dung thực hành nằm ở khung bên phải.</p>
      <div class="day-list" id="dayList"></div>
    </aside>
    <main class="main"><div id="lesson" class="lesson-card"></div></main>
  </div>
  <script>
    const lessons = {dashboard_json};
    const escapeHtml = (text) => String(text || '').replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
    function renderDay(index) {{
      const item = lessons[index]; if (!item) return;
      document.querySelectorAll('.day-item').forEach((node, i) => node.classList.toggle('active', i === index));
      const sources = item.sources.length ? '<div class="source-box"><b>Nguồn AI khai báo:</b><ul>' + item.sources.map(x => '<li>' + escapeHtml(x) + '</li>').join('') + '</ul></div>' : '<div class="source-box"><b>Chưa có nguồn kiểm chứng đính kèm.</b> Nội dung này chỉ dùng làm khung học, không nên coi là thông số/sự thật đầy đủ.</div>';
      const questions = item.questions.length ? '<div class="question-box"><b>Cần bạn xác nhận trước Day tiếp theo:</b><ul>' + item.questions.map(x => '<li>' + escapeHtml(x) + '</li>').join('') + '</ul></div>' : '';
      const evidence = item.sources.length ? '<span class="badge info">Có khai báo nguồn</span>' : '<span class="badge warn">Cần dữ liệu nguồn</span>';
      const visual = item.visual_assets.length ? '<span class="badge ok">' + item.visual_assets.length + ' ảnh đã lưu</span>' : '<span class="badge warn">Chưa có ảnh thật</span>';
      document.getElementById('lesson').innerHTML = '<a class="open-page" href="' + encodeURI(item.file) + '">Mở trang riêng ↗</a><h1>Day ' + escapeHtml(item.day) + ' — ' + escapeHtml(item.title.replace(/^Day\\s+[^—]+—\\s*/, '')) + '</h1><div class="lesson-meta">' + evidence + visual + (item.structured ? '<span class="badge ok">Bài học có cấu trúc</span>' : '<span class="badge warn">Bản legacy</span>') + '</div>' + sources + questions + item.html;
      history.replaceState(null, '', '#day-' + item.day);
    }}
    function buildList() {{
      const list = document.getElementById('dayList');
      list.innerHTML = lessons.map((item, i) => '<button class="day-item" onclick="renderDay(' + i + ')"><span class="day-num">Day ' + escapeHtml(item.day) + '</span><span class="day-title">' + escapeHtml(item.title.replace(/^Day\\s+[^—]+—\\s*/, '')) + '</span></button>').join('');
    }}
    function filterDays() {{
      var q = document.getElementById('searchInput').value.toLowerCase();
      document.querySelectorAll('.day-item').forEach(function(item, index) {{
        var data = lessons[index];
        item.style.display = (data.title + ' ' + data.summary).toLowerCase().includes(q) ? 'block' : 'none';
      }});
    }}
    buildList();
    const requested = (location.hash.match(/#day-([^&]+)/) || [])[1];
    const initial = Math.max(0, lessons.findIndex(x => String(x.day) === String(requested)));
    if (lessons.length) renderDay(initial);
  </script>
</body>
</html>"""

    with open(os.path.join(out_dir, "index.html"), 'w', encoding='utf-8') as f:
        f.write(index_html)


def run_unified_course_builder(
    roadmap_path,
    out_dir,
    log_callback,
    *,
    doc_dir="",
    transport_mode="web_addon",
    preferred_platforms=None,
    api_keys_list=None,
    update_keys_cb=None,
    bridge=None,
    bridge_port=5688,
    bridge_token=None,
    start_day=0,
    end_day=0,
    force=False,
    enable_visuals=True,
    enable_wikimedia=True,
    repair_warning_codes=None,
    fill_visuals_only=False,
    transport_override=None,
    worker_offline_wait_sec=900.0,
    keep_awake=True,
    self_heal_wait_sec=15.0,
    priority_browser_exe="auto",
    enable_mcp_fallback=True,
):
    """Unified V2 Offline Course Builder (0-API Web Gemini/Grok <-> Gemini API seamless).

    Reads either V6 `curriculum.json`, V5 `.skeleton`/`.reviewed.json`, or legacy `.md`.
    Writes every day into Canonical Course Store (`data/days/day_XXXX.json` +
    lightweight `data/state/session_meta.json`), enriches visuals via the 4-tier
    pipeline, runs post-gen 11-rule audit, and exports the Offline Knowledge Studio.
    """
    global STOP_REQUESTED
    from ai_transport import AITransport, is_response_truncated
    from curriculum_auditor import audit_curriculum, audit_lesson_content
    from curriculum_schema import atomic_write_json, flatten_days, load_curriculum, save_curriculum
    from domain_profiles import (
        DOMAIN_ARCHETYPES,
        detect_archetype,
        get_archetype_spec,
        is_cultural_storytelling_domain,
        resolve_pedagogy_mode,
    )
    from lesson_schema import (
        load_canonical_day,
        load_session_meta,
        parse_structured_lesson,
        recover_lesson_visual_metadata,
        save_canonical_day,
    )
    from prompt_adapter import build_continuation_prompt, build_lesson_prompt
    from visual_pipeline import enrich_lesson_visuals, is_junk_image_meta

    def log(msg):
        if log_callback:
            log_callback(f"{_ts()} {msg}")

    power_guard = WindowsPowerGuard(
        enabled=bool(keep_awake and not fill_visuals_only and transport_override is None),
        keep_display=True,
        log_fn=log,
    )
    power_guard.__enter__()
    try:
        return _run_unified_course_builder_inner(
            roadmap_path,
            out_dir,
            log,
            doc_dir=doc_dir,
            transport_mode=transport_mode,
            preferred_platforms=preferred_platforms,
            api_keys_list=api_keys_list,
            update_keys_cb=update_keys_cb,
            bridge=bridge,
            bridge_port=bridge_port,
            bridge_token=bridge_token,
            start_day=start_day,
            end_day=end_day,
            force=force,
            enable_visuals=enable_visuals,
            enable_wikimedia=enable_wikimedia,
            repair_warning_codes=repair_warning_codes,
            fill_visuals_only=fill_visuals_only,
            transport_override=transport_override,
            worker_offline_wait_sec=worker_offline_wait_sec,
            self_heal_wait_sec=self_heal_wait_sec,
            priority_browser_exe=priority_browser_exe,
            enable_mcp_fallback=enable_mcp_fallback,
        )
    finally:
        power_guard.__exit__(None, None, None)


def _run_unified_course_builder_inner(
    roadmap_path,
    out_dir,
    log,
    *,
    doc_dir="",
    transport_mode="web_addon",
    preferred_platforms=None,
    api_keys_list=None,
    update_keys_cb=None,
    bridge=None,
    bridge_port=5688,
    bridge_token=None,
    start_day=0,
    end_day=0,
    force=False,
    enable_visuals=True,
    enable_wikimedia=True,
    repair_warning_codes=None,
    fill_visuals_only=False,
    transport_override=None,
    worker_offline_wait_sec=900.0,
    self_heal_wait_sec=15.0,
    priority_browser_exe="auto",
    enable_mcp_fallback=True,
):
    from ai_transport import AITransport, is_response_truncated
    from curriculum_auditor import audit_curriculum, audit_lesson_content
    from curriculum_schema import atomic_write_json, flatten_days, load_curriculum, save_curriculum
    from domain_profiles import (
        DOMAIN_ARCHETYPES,
        detect_archetype,
        get_archetype_spec,
        is_cultural_storytelling_domain,
        resolve_pedagogy_mode,
    )
    from lesson_schema import (
        load_canonical_day,
        load_session_meta,
        parse_structured_lesson,
        recover_lesson_visual_metadata,
        save_canonical_day,
    )
    from prompt_adapter import build_continuation_prompt, build_lesson_prompt
    from visual_pipeline import enrich_lesson_visuals, is_junk_image_meta

    os.makedirs(out_dir, exist_ok=True)
    log(f"📚 Đang nạp giáo trình: {os.path.basename(roadmap_path)}")
    if str(roadmap_path).lower().endswith(".md"):
        _sib_v6 = os.path.splitext(str(roadmap_path))[0] + ".v6.json"
        if os.path.isfile(_sib_v6):
            log(f"✨ Phát hiện bản chuẩn V6 đi kèm ({os.path.basename(_sib_v6)}) — tự ưu tiên nạp để giữ đủ Unit Contracts & Kiểm định.")
    curriculum = load_curriculum(roadmap_path)
    days = flatten_days(curriculum)
    if not days:
        log("⚠ Giáo trình không có Day nào hợp lệ.")
        return {"ok": False, "processed": 0, "error": "empty_curriculum"}

    save_curriculum(os.path.join(out_dir, "data", "curriculum.json"), curriculum)
    profile = load_profile(out_dir)
    course_meta = curriculum.get("course") or {}
    dp_meta = curriculum.get("domain_profile") or {}
    if not profile.get("domain"):
        profile["domain"] = course_meta.get("domain") or course_meta.get("title") or dp_meta.get("domain") or ""
    explicit_arch = str(course_meta.get("archetype") or dp_meta.get("archetype") or "").strip()
    if explicit_arch and explicit_arch in DOMAIN_ARCHETYPES:
        archetype_id = explicit_arch
    else:
        archetype_id = detect_archetype(str(profile.get("domain") or ""))
    profile["archetype"] = archetype_id
    explicit_pedagogy = str(course_meta.get("pedagogy_mode") or dp_meta.get("pedagogy_mode") or "").strip()
    if explicit_pedagogy:
        profile["pedagogy_mode"] = explicit_pedagogy
    resolved_track = resolve_pedagogy_mode(
        course_profile={**course_meta, **dp_meta, **profile},
        domain=str(profile.get("domain") or ""),
        archetype_id=archetype_id,
    )
    if not profile.get("pedagogy_mode"):
        profile["pedagogy_mode"] = resolved_track
    allow_svg_fallback = resolved_track != "literary_anthology"
    archetype = get_archetype_spec(archetype_id)

    log(
        f"✅ Nạp thành công {len(curriculum.get('chapters', []))} Chương · {len(days)} Ngày "
        f"(Nhóm ngành: {archetype['label_vi']} | Khuôn: {resolved_track} | Chế độ AI: {transport_mode})."
    )

    def _status_cb(key_obj, status, error_msg):
        try:
            from settings import load_settings, update_gemini_settings
            now = int(time.time())
            st = load_settings()
            disk_keys = st.get("gemini", {}).get("api_keys", [])
            for dk in disk_keys:
                if dk.get("key") == key_obj.get("key"):
                    dk["status"] = status
                    dk["error_msg"] = error_msg
                    dk["last_check_time"] = now
                    if status == "exhausted":
                        dk["reset_time"] = now + 86400
                        dk["next_check_time"] = now + 10800
                    elif status in ("active", "invalid"):
                        dk["reset_time"] = 0
                        dk["next_check_time"] = 0
                    break
            update_gemini_settings(api_keys=disk_keys)
            if update_keys_cb:
                update_keys_cb(disk_keys)
        except Exception:
            pass

    transport = transport_override or AITransport(
        mode=transport_mode,
        preferred_platforms=preferred_platforms or ["gemini", "deepseek", "grok", "chatgpt", "copilot", "claude"],
        bridge=bridge,
        bridge_port=bridge_port,
        bridge_token=bridge_token,
        key_loader=(lambda: api_keys_list) if api_keys_list is not None else None,
        on_key_status=_status_cb,
        stop_check=lambda: STOP_REQUESTED,
        log_fn=log,
    )

    repair_set = {str(c).strip() for c in (repair_warning_codes or []) if str(c).strip()}
    meta = load_session_meta(out_dir)
    processed = 0
    skipped = 0
    failed_days = []
    recent_summaries = []
    consecutive_worker_timeouts = 0
    paused_due_to_offline = False
    import importlib
    import memory_governor as _mem_gov_mod
    if not hasattr(_mem_gov_mod, "check_and_heal_browser_network_service") or not hasattr(
        _mem_gov_mod, "boost_browser_priority_and_disable_ecoqos"
    ):
        try:
            _mem_gov_mod = importlib.reload(_mem_gov_mod)
        except Exception:
            pass
    SystemMemoryGovernor = _mem_gov_mod.SystemMemoryGovernor
    trim_self_working_set = _mem_gov_mod.trim_self_working_set
    _heal_net_fn = getattr(_mem_gov_mod, "check_and_heal_browser_network_service", lambda **_kw: [])
    _boost_browser_fn = getattr(
        _mem_gov_mod,
        "boost_browser_priority_and_disable_ecoqos",
        lambda *_a, **_kw: {"boosted_pids": [], "demoted_before_count": 0, "needs_renderer_reload": False},
    )
    mem_governor = SystemMemoryGovernor(
        min_free_mb=520.0,
        ai_tab_headroom_mb=240.0,
        warm_free_mb=1150.0,
        min_commit_mb=2200.0,
        tight_commit_mb=3600.0,
        warm_commit_mb=5200.0,
    )
    trim_self_working_set()
    last_priority_log_ts = 0.0
    last_cpp_reload_processed = -15

    def _is_worker_timeout_error(err_str: str) -> bool:
        e = str(err_str or "").lower()
        return (
            e == "no_web_worker"
            or e.startswith("addon_timeout")
            or e.startswith("worker_unresponsive_pickup")
            or e.startswith("no_response_started")
            or e.startswith("max_total_timeout")
            or e == "send_not_triggered"
        )

    for d_spec in days:
        if STOP_REQUESTED or paused_due_to_offline:
            if STOP_REQUESTED:
                log("🛑 Nhận lệnh dừng tiến trình.")
            break
        dnum = int(d_spec["day"])
        if start_day and dnum < int(start_day):
            continue
        if end_day and dnum > int(end_day):
            continue

        existing = load_canonical_day(out_dir, dnum)
        meta_row = (meta.get("days") or {}).get(str(dnum)) or {}
        disk_status = str(((existing or {}).get("provenance") or {}).get("status") or meta_row.get("status") or "")
        disk_codes = {
            str(w.get("code"))
            for w in ((existing or {}).get("warnings") or [])
            if isinstance(w, dict) and w.get("code")
        } | set(meta_row.get("warning_codes") or [])

        # Visual-only backfill mode: recover unfenced Mermaid/code/KaTeX/glossary/queries + top up clean visuals (< 2 images)
        if fill_visuals_only:
            if not existing:
                continue
            if disk_status in ("error", "refused"):
                continue
            recovered_meta = recover_lesson_visual_metadata(existing, day_meta=d_spec)
            cur_assets = list(existing.get("visual_assets") or [])
            clean_assets = [
                a for a in cur_assets
                if not is_junk_image_meta(alt=str(a.get("alt") or ""), url=str(a.get("source_url") or ""))
            ]
            removed_junk = len(clean_assets) != len(cur_assets)
            if removed_junk:
                existing["visual_assets"] = clean_assets
            need_assets = len(clean_assets) < 2 or "W_MISSING_VISUAL" in disk_codes
            if recovered_meta or removed_junk or need_assets:
                if need_assets:
                    existing["keywords"] = list(d_spec.get("keywords") or [])
                    enrich_lesson_visuals(
                        out_dir,
                        existing,
                        enable_wikimedia=enable_wikimedia,
                        enable_svg_card_fallback=allow_svg_fallback,
                        log_fn=log,
                    )
                    existing.pop("keywords", None)
                existing["warnings"] = audit_lesson_content(dnum, existing, day_meta=d_spec, archetype=archetype)
                if not any(w["code"] in BROKEN_LESSON_WARNING_CODES for w in existing["warnings"]):
                    existing.setdefault("provenance", {})["status"] = "complete"
                save_canonical_day(out_dir, existing)
                processed += 1
                log(
                    f"🖼️ Bù minh họa & dữ liệu Day {dnum}: {len(existing.get('visual_assets') or [])} ảnh/card · "
                    f"{len(existing.get('mermaid_blocks') or [])} sơ đồ · {len(existing.get('glossary') or [])} thuật ngữ · "
                    f"{len(existing['warnings'])} cảnh báo."
                )
            continue

        # Repair mode: ONLY re-run days that already exist and match target warning codes (or untagged error/refused)
        if repair_set:
            if not existing:
                skipped += 1
                continue
            matches_codes = bool(disk_codes & repair_set)
            untagged_fail = (not disk_codes) and disk_status in ("error", "refused")
            if not matches_codes and not untagged_fail:
                skipped += 1
                if existing.get("summary") and "W_TOPIC_MISMATCH" not in disk_codes:
                    recent_summaries.append(f"Day {dnum}: {existing['summary'][:100]}")
                continue
        elif (
            not force
            and is_canonical_day_complete(existing, meta_row)
            and not is_response_truncated(
                str((existing or {}).get("markdown") or ""),
                require_end_marker=((existing.get("provenance") or {}).get("backend") == "web_addon"),
            )
        ):
            # Auto-heal `session_meta.json` & `provenance.status` if out-of-sync or downgraded by legacy editorial warnings
            if disk_status != "complete" or meta_row.get("status") != "complete":
                existing.setdefault("provenance", {})["status"] = "complete"
                save_canonical_day(out_dir, existing)
            skipped += 1
            if existing.get("summary") and "W_TOPIC_MISMATCH" not in disk_codes:
                recent_summaries.append(f"Day {dnum}: {existing['summary'][:100]}")
            continue

        # ── Bộ điều phối RAM chủ động 4 mức + Nâng ưu tiên CPU/Tắt EcoQoS cho trình duyệt AI ──
        cur_mem_info = {"throttle_level": 0, "recommended_cooldown_sec": 1.5}
        if not fill_visuals_only:
            active_bridge_ref = getattr(transport, "_bridge", None) or bridge
            if transport_override is None and transport_mode in ("web_addon", "hybrid"):
                try:
                    b_info = _boost_browser_fn(priority_browser_exe, top_renderers=3)
                    now_b = time.time()
                    demoted_cnt = int(b_info.get("demoted_before_count") or 0)
                    boosted_cnt = len(b_info.get("boosted_pids") or [])
                    ren_ws_mb = float(b_info.get("max_renderer_ws_mb") or 0.0)
                    ren_commit_mb = float(b_info.get("max_renderer_commit_mb") or 0.0)
                    tot_commit_mb = float(b_info.get("total_browser_commit_mb") or 0.0)
                    if (last_priority_log_ts == 0.0 and boosted_cnt > 0) or (demoted_cnt > 0 and (now_b - last_priority_log_ts) >= 120.0):
                        last_priority_log_ts = now_b
                        log(
                            f"⚡ [Ưu tiên Trình duyệt] Đã gỡ chế độ Idle/EcoQoS & cấp quyền ưu tiên cao cho "
                            f"{max(boosted_cnt, demoted_cnt)} tiến trình trình duyệt "
                            f"(Tab AI WS: {ren_ws_mb:.0f} MB · Commit: {ren_commit_mb:.0f} MB · Tổng Browser Commit: {tot_commit_mb:.0f} MB)."
                        )
                    # Tái chế hủy PID renderer cũ ngay khi Commit vượt trần 3.6 GB (hoặc khẩn cấp >= 4.6 GB kể cả vừa mở app!)
                    min_lessons_gap = 3 if b_info.get("emergency_renderer_reload") else 12
                    if (
                        b_info.get("needs_renderer_reload")
                        and (processed - last_cpp_reload_processed) >= min_lessons_gap
                        and active_bridge_ref is not None
                        and hasattr(active_bridge_ref, "request_worker_reload")
                    ):
                        last_cpp_reload_processed = processed
                        old_wids = {
                            w.get("worker_id")
                            for w in (active_bridge_ref.active_workers() if hasattr(active_bridge_ref, "active_workers") else [])
                            if w.get("worker_id")
                        }
                        reloaded_p = active_bridge_ref.request_worker_reload()
                        if reloaded_p:
                            reason_lbl = b_info.get("reload_reason") or f"commit={ren_commit_mb:.0f}MB"
                            log(
                                f"🧹 [Tái chế Tiến trình Tab AI · {reason_lbl}] Đóng tab cũ & mở tab sạch để hủy PID C++ phình bộ nhớ ảo "
                                f"(Commit Tab AI: {ren_commit_mb:.0f} MB · WS: {ren_ws_mb:.0f} MB) — chờ tab mới khởi tạo..."
                            )
                            # Chờ worker_id MỚI của tab vừa mở đăng ký xong (tối đa 24s) thay vì nhận nhầm TTL của worker cũ!
                            t_r_end = time.time() + 24.0
                            while time.time() < t_r_end and not STOP_REQUESTED:
                                time.sleep(0.5)
                                if hasattr(active_bridge_ref, "active_workers") and (time.time() - now_b) >= 4.0:
                                    cur_wids = {
                                        w.get("worker_id")
                                        for w in active_bridge_ref.active_workers()
                                        if w.get("worker_id")
                                    }
                                    if cur_wids - old_wids:
                                        break
                except Exception:
                    pass
            cur_mem_info = mem_governor.ensure_headroom(
                bridge=active_bridge_ref,
                stop_check=lambda: STOP_REQUESTED,
                log_fn=log,
            )
            if STOP_REQUESTED:
                log("🛑 Nhận lệnh dừng tiến trình.")
                break

        # ── Smart Tail Continuation Repair: if an existing lesson already has >= 3,000 chars of good content
        # and ONLY suffers from truncation at the end (e.g. Day 2 with 18k chars missing [HOÀN_TẤT_BÀI]),
        # complete its missing tail in 1 short call instead of discarding 95% of the lesson! ──
        existing_md = str((existing or {}).get("markdown") or "").strip()
        if (
            not force
            and existing
            and len(existing_md) >= 3000
            and disk_status not in ("error", "refused")
            and "W_POLICY_REFUSAL" not in disk_codes
            and is_response_truncated(existing_md, require_end_marker=(transport_mode != "gemini_api"))
        ):
            log(
                f"\n🩹 [Smart Tail Repair · Day {dnum}/{len(days)}] Bài đã có {len(existing_md):,} ký tự tốt — "
                "gửi lệnh viết nối phần đuôi còn thiếu thay vì xóa trắng làm lại..."
            )
            tail_prompt = build_continuation_prompt(d_spec["title"], existing_md, standalone_new_chat=True)
            tail_res = transport.generate(
                tail_prompt,
                day=dnum,
                day_title=f"{d_spec['title']} (Nối đuôi)",
                want_images=False,
                new_chat=True,
                require_end_marker=(transport_mode != "gemini_api"),
                allow_continuation=False,
            )
            tail_txt = str(tail_res.get("text") or "").strip()
            if tail_res.get("ok") and tail_txt:
                merged_md = dedup_merge([existing_md, tail_txt])
                if not is_response_truncated(merged_md, require_end_marker=(transport_mode != "gemini_api")):
                    kept_assets = [
                        a for a in (existing.get("visual_assets") or [])
                        if not is_junk_image_meta(alt=str(a.get("alt") or ""), url=str(a.get("source_url") or ""))
                    ]
                    rec = parse_structured_lesson(
                        merged_md,
                        day_meta=d_spec,
                        raw_html="",
                        visual_assets=kept_assets,
                        provenance={
                            "backend": tail_res.get("backend") or transport_mode,
                            "provider": tail_res.get("provider") or (existing.get("provenance") or {}).get("provider", "unknown"),
                            "status": "complete",
                        },
                    )
                    if enable_visuals:
                        try:
                            rec["keywords"] = list(d_spec.get("keywords") or [])
                            enrich_lesson_visuals(
                                out_dir,
                                rec,
                                web_images=tail_res.get("images") or [],
                                enable_wikimedia=enable_wikimedia,
                                enable_svg_card_fallback=allow_svg_fallback,
                                log_fn=log,
                            )
                            rec.pop("keywords", None)
                        except Exception as v_exc:
                            log(f"⚠ Day {dnum}: lỗi tầng ảnh ({str(v_exc)[:120]}).")
                    prev_day_obj_tr = load_canonical_day(out_dir, dnum - 1) if dnum > 1 else None
                    prev_day_md_tr = str((prev_day_obj_tr or {}).get("markdown") or "") if prev_day_obj_tr else ""
                    rec["warnings"] = audit_lesson_content(
                        dnum, rec, day_meta=d_spec, archetype=archetype, prev_lesson_markdown=prev_day_md_tr
                    )
                    if any(w["code"] == "W_TOPIC_MISMATCH" for w in rec["warnings"]):
                        rec["provenance"]["status"] = "error"
                    elif any(w["code"] in BROKEN_LESSON_WARNING_CODES for w in rec["warnings"]):
                        rec["provenance"]["status"] = "warning"
                    save_canonical_day(out_dir, rec)
                    if not any(w["code"] == "W_TOPIC_MISMATCH" for w in rec["warnings"]):
                        recent_summaries.append(f"Day {dnum}: {rec.get('summary', '')[:100]}")
                    processed += 1
                    consecutive_worker_timeouts = 0
                    log(
                        f"✅ Đã nối hoàn chỉnh Day {dnum} [{rec['provenance']['provider']}] · "
                        f"{len(merged_md):,} ký tự · {len(rec.get('flashcards') or [])} flashcard · "
                        f"{len(rec.get('glossary') or [])} thuật ngữ · "
                        f"{len(rec.get('visual_assets') or [])} ảnh · {len(rec['warnings'])} cảnh báo."
                    )
                    continue
            log(f"↪ Nối đuôi Day {dnum} chưa đủ thẻ đóng — chuyển sang sinh mới trọn vẹn Day {dnum}...")

        # Optional local PDF source extraction (never required!)
        source_excerpt = ""
        if doc_dir and os.path.isdir(doc_dir) and d_spec.get("source_files"):
            try:
                import fitz
                for src_name in d_spec["source_files"]:
                    if str(src_name).lower().endswith(".pdf"):
                        pdf_path = find_file(doc_dir, src_name)
                        if pdf_path:
                            doc = fitz.open(pdf_path)
                            p_start, p_end = 0, min(10, len(doc))
                            pr = str(d_spec.get("page_range") or "")
                            m_pr = re.match(r"(\d+)\s*-\s*(\d+)", pr)
                            if m_pr:
                                p_start = max(0, int(m_pr.group(1)) - 1)
                                p_end = min(len(doc), int(m_pr.group(2)))
                            source_excerpt = "\n".join(doc[i].get_text() for i in range(p_start, p_end))
                            doc.close()
                            break
            except Exception as exc:
                log(f"⚠ Day {dnum}: không trích được PDF ({exc}); tiếp tục không kèm PDF.")

        recent_txt = " | ".join(recent_summaries[-4:])
        primary_plat = (preferred_platforms or ["gemini"])[0]
        risk_txt_cf = " ".join(str(x) for x in (d_spec.get("risk_flags") or [])).casefold()
        has_cultural_risk_flag = bool(d_spec.get("risk_flags")) and any(
            kw in risk_txt_cf
            for kw in (
                "học thuật", "lịch sử", "thần thoại", "cổ tích", "dân gian", "văn hóa",
                "tự sát", "tự vẫn", "độc dược", "chiến tranh", "bi kịch", "nhạy cảm",
                "truyền thuyết", "ngụ ngôn", "điển tích",
            )
        )
        proactive_reframe = bool(
            archetype_id == "research_humanities_lang"
            or profile.get("pedagogy_mode") == "storytelling_multilayer"
            or d_spec.get("pedagogy_mode") == "storytelling_multilayer"
            or is_cultural_storytelling_domain(
                str(profile.get("domain") or ""),
                f"{d_spec.get('chapter_title', '')} {d_spec.get('title', '')} {d_spec.get('in_scope', '')}",
            )
            or has_cultural_risk_flag
        )
        web_prompt = build_lesson_prompt(
            d_spec, backend="web_addon", platform=primary_plat,
            course_profile=profile, recent_summary=recent_txt, source_excerpt=source_excerpt,
            academic_reframe=proactive_reframe,
        )
        api_prompt = build_lesson_prompt(
            d_spec, backend="gemini_api",
            course_profile=profile, recent_summary=recent_txt, source_excerpt=source_excerpt,
            academic_reframe=(proactive_reframe or transport_mode == "hybrid"),
        )

        # Retry-in-place loop if Chrome Bridge Worker temporarily went offline (sleep/minimized)
        res = None
        for offline_recover_try in range(2):
            log(f"\n▶ [Day {dnum}/{len(days)}] {d_spec['title']} (Chương: {d_spec.get('chapter_title', '')})")
            res = transport.generate(
                web_prompt if transport_mode != "gemini_api" else api_prompt,
                day=dnum,
                day_title=d_spec["title"],
                want_images=enable_visuals,
                new_chat=True,
                require_end_marker=(transport_mode != "gemini_api"),
                api_prompt_override=api_prompt,
                web_prompt_override=web_prompt,
                reframe_prompt_fn=lambda target_plat="grok", ds=d_spec, rt=recent_txt, se=source_excerpt: build_lesson_prompt(
                    ds, backend="web_addon", platform=str(target_plat or "grok"),
                    course_profile=profile, recent_summary=rt, source_excerpt=se, academic_reframe=True,
                ),
            )
            if res.get("ok") or STOP_REQUESTED or res.get("error") == "stopped_by_user":
                break
            if transport_mode == "web_addon" and res.get("error") == "no_web_worker" and offline_recover_try == 0:
                try:
                    _heal_net_fn(log_fn=log)
                except Exception:
                    pass
                log(
                    f"⏸ Không thấy Chrome Bridge Worker đang kết nối ở Day {dnum} — tạm dừng chờ tối đa "
                    f"{int(worker_offline_wait_sec)}s để tránh chạy tuột ghi lỗi giả (hãy mở lại tab Gemini/DeepSeek/Grok và bật Bridge Worker)..."
                )
                active_bridge = getattr(transport, "_bridge", None) or bridge
                if active_bridge is not None and hasattr(active_bridge, "wait_for_worker"):
                    reconnected = active_bridge.wait_for_worker(
                        preferred_platforms,
                        max_wait_sec=float(worker_offline_wait_sec),
                        stop_check=lambda: STOP_REQUESTED,
                        log_fn=log,
                    )
                    if reconnected and not STOP_REQUESTED:
                        log(f"🟢 Chrome Bridge Worker đã kết nối lại ({', '.join(reconnected)}) — tự động chạy tiếp Day {dnum}!")
                        continue
                # Still offline -> stop cleanly WITHOUT writing junk error records for Day N, N+1, N+2...
                paused_due_to_offline = True
                break
            break

        if paused_due_to_offline:
            log(f"⏸ Tạm dừng an toàn trước Day {dnum} vì Chrome Bridge Worker mất kết nối (không ghi bản ghi lỗi giả — khi bật lại Chrome chỉ cần bấm Chạy tiếp).")
            break

        # ── 3-Tier MCP + Open-Knowledge Autonomous Refusal Rescue (v2.2.0) ──
        # Khi toàn bộ tab Chat AI từ chối chính sách (W_POLICY_REFUSAL), tự động gọi MCP Servers + Wikipedia/ArXiv (0-API)
        # để: (Tier 2) nạp Hồ sơ Học thuật Chuẩn hóa thử lại 1 lượt trên tab phụ/API; (Tier 3) tự tổng hợp bài chuẩn 9 phần!
        if not res.get("ok") and res.get("refusal_detected") and enable_mcp_fallback and not STOP_REQUESTED:
            try:
                from mcp_knowledge_hub import fetch_grounding_dossier, synthesize_academic_fallback_lesson

                log(f"🌐 [MCP Knowledge Rescue · Day {dnum}] Các kênh Chat từ chối câu hỏi — đang tự tra cứu tư liệu học thuật mở qua MCP & Bách khoa 0-API...")
                dossier = fetch_grounding_dossier(
                    d_spec,
                    domain=str(profile.get("domain") or ""),
                    cache_dir=os.path.join(out_dir, "data", "cache", "mcp_knowledge"),
                    log_fn=log,
                )
                # Tier 2: Nếu thu được hồ sơ tư liệu học thuật thật và không dùng mock transport_override -> thử lại 1 lượt kèm hồ sơ MCP!
                if dossier.get("combined_excerpt") and transport_override is None and not STOP_REQUESTED:
                    grounded_excerpt = ((source_excerpt + "\n\n") if source_excerpt else "") + str(dossier["combined_excerpt"])
                    alt_plats = [p for p in (preferred_platforms or ["deepseek", "grok", "gemini"]) if p != res.get("provider")] or ["deepseek", "grok", "gemini"]
                    grounded_web_prompt = build_lesson_prompt(
                        d_spec,
                        backend="web_addon",
                        platform=alt_plats[0],
                        course_profile=profile,
                        recent_summary=recent_txt,
                        source_excerpt=grounded_excerpt,
                        academic_reframe=True,
                    )
                    grounded_api_prompt = build_lesson_prompt(
                        d_spec,
                        backend="gemini_api",
                        course_profile=profile,
                        recent_summary=recent_txt,
                        source_excerpt=grounded_excerpt,
                        academic_reframe=True,
                    )
                    retry_grounded = transport.generate(
                        grounded_web_prompt if transport_mode != "gemini_api" else grounded_api_prompt,
                        day=dnum,
                        day_title=f"{d_spec['title']} (Học thuật MCP)",
                        want_images=enable_visuals,
                        new_chat=True,
                        require_end_marker=(transport_mode != "gemini_api"),
                        api_prompt_override=grounded_api_prompt,
                        web_prompt_override=grounded_web_prompt,
                    )
                    if retry_grounded.get("ok"):
                        res = retry_grounded
                        log(f"✅ [MCP Grounded Retry · Day {dnum}] Đã vượt từ chối thành công trên [{res.get('provider')}] nhờ đính kèm tư liệu `{dossier.get('sources_label')}`!")

                # Tier 3: Nếu AI Chat vẫn từ chối -> Tự tổng hợp bài học học thuật 9 phần chuẩn kiểm định từ Hồ sơ MCP & Unit Contract!
                if not res.get("ok") and not STOP_REQUESTED:
                    fallback_md = synthesize_academic_fallback_lesson(d_spec, dossier, course_profile=profile)
                    has_external = bool(dossier.get("ok") and dossier.get("items"))
                    res = {
                        "ok": True,
                        "text": fallback_md,
                        "html": "",
                        "images": [],
                        "backend": "mcp_knowledge_hub",
                        "provider": f"mcp_fallback({dossier.get('sources_label', 'academic')})",
                        "refusal_detected": False,
                        "rate_limited": False,
                        "truncated": False,
                        "offline_synthetic": not has_external,
                        "error": None,
                    }
                    log(
                        f"🛡️ [MCP Knowledge Rescue · Day {dnum}] Đã tổng hợp bài học học thuật chuẩn hóa từ "
                        f"`{dossier.get('sources_label', 'academic')}` để khóa học không bị khuyết bài!"
                    )
            except Exception as mcp_exc:
                log(f"⚠ [MCP Knowledge Rescue · Day {dnum}] Không thể tổng hợp tự động ({str(mcp_exc)[:140]}).")

        if not res.get("ok"):
            if STOP_REQUESTED or res.get("error") == "stopped_by_user":
                log(f"🛑 Đã dừng gọn ở Day {dnum} theo yêu cầu (không ghi bản ghi lỗi giả).")
                break
            status_val = "refused" if res.get("refusal_detected") else "error"
            rec = parse_structured_lesson(
                res.get("text") or f"Không sinh được bài Day {dnum}: {res.get('error')}",
                day_meta=d_spec,
                raw_html=res.get("html") or "",
                provenance={
                    "backend": res.get("backend") or transport_mode,
                    "provider": res.get("provider") or "unknown",
                    "status": status_val,
                    "error": res.get("error"),
                },
            )
            rec["warnings"] = audit_lesson_content(dnum, rec, day_meta=d_spec, archetype=archetype)
            save_canonical_day(out_dir, rec)
            failed_days.append(dnum)
            if res.get("refusal_detected"):
                log(f"✗ Day {dnum} bị AI từ chối chính sách ({res.get('error')}) — đã ghi cảnh báo để chạy bù sau.")
            else:
                log(f"✗ Day {dnum} quá thời gian chờ / nghẽn trình duyệt ({res.get('error')}) — sẽ tự chạy lại ở lần bấm tiếp theo.")

            # Consecutive Timeout Self-Healing & Guard:
            # Avoid forcing blind cold-reloads on hidden tabs when `send_not_triggered` happens; only request a clean tab
            # reload at 2 consecutive non-hidden or genuinely hung timeouts, and wait 18s for boot hydration!
            if transport_mode == "web_addon" and _is_worker_timeout_error(res.get("error")):
                try:
                    _heal_net_fn(log_fn=log)
                except Exception:
                    pass
                consecutive_worker_timeouts += 1
                active_bridge = getattr(transport, "_bridge", None) or bridge
                if consecutive_worker_timeouts == 2 and active_bridge is not None and hasattr(active_bridge, "request_worker_reload"):
                    hung_plat = str(res.get("provider") or "").strip().lower()
                    reloaded_plats = active_bridge.request_worker_reload(
                        hung_plat if hung_plat and hung_plat not in ("unknown", "any", "gemini-api") else None
                    )
                    wait_s = max(18.0, float(self_heal_wait_sec)) if float(self_heal_wait_sec) >= 10.0 else float(self_heal_wait_sec)
                    log(
                        f"🩹 Phát hiện 2 Day liên tiếp timeout ({res.get('error')}) — tự động gửi lệnh nạp sạch & bơm xung khởi tạo tab Chrome AI "
                        f"({', '.join(reloaded_plats) or 'auto'}), chờ {int(wait_s)}s để tự hồi sinh..."
                    )
                    t_end = time.time() + max(0.0, wait_s)
                    while time.time() < t_end and not STOP_REQUESTED:
                        time.sleep(0.5)
                    continue
                if consecutive_worker_timeouts >= 4 or (consecutive_worker_timeouts >= 2 and active_bridge is None):
                    log(
                        f"🛑 Phát hiện {consecutive_worker_timeouts} Day liên tiếp bị timeout/kẹt ({res.get('error')}) kể cả sau khi tự làm mới tab — "
                        f"tạm dừng an toàn để không ghi lỗi hàng loạt! Khi kiểm tra lại mạng/Chrome chỉ cần bấm '▶ Bắt đầu Sinh Khóa Học'."
                    )
                    paused_due_to_offline = True
                    break
            else:
                consecutive_worker_timeouts = 0
            continue

        consecutive_worker_timeouts = 0

        txt_body = res.get("text") or ""
        rec = parse_structured_lesson(
            txt_body,
            day_meta=d_spec,
            raw_html="" if len(txt_body) >= 200 else (res.get("html") or ""),
            provenance={
                "backend": res.get("backend") or transport_mode,
                "provider": res.get("provider") or "unknown",
                "status": "complete",
            },
        )
        if enable_visuals:
            try:
                rec["keywords"] = list(d_spec.get("keywords") or [])
                enrich_lesson_visuals(
                    out_dir,
                    rec,
                    web_images=res.get("images") or [],
                    enable_wikimedia=enable_wikimedia,
                    enable_svg_card_fallback=allow_svg_fallback,
                    log_fn=log,
                )
                rec.pop("keywords", None)
            except Exception as v_exc:
                rec.pop("keywords", None)
                log(f"⚠ Day {dnum}: lỗi tầng ảnh ({str(v_exc)[:120]}) — bài học chữ vẫn được lưu nguyên vẹn.")

        prev_day_obj = load_canonical_day(out_dir, dnum - 1) if dnum > 1 else None
        prev_day_md = str((prev_day_obj or {}).get("markdown") or "") if prev_day_obj else ""
        rec["warnings"] = audit_lesson_content(
            dnum, rec, day_meta=d_spec, archetype=archetype, prev_lesson_markdown=prev_day_md
        )
        if res.get("offline_synthetic"):
            rec["warnings"].append({
                "code": "W_NO_EXTERNAL_SOURCE",
                "severity": "warning",
                "scope": "day",
                "day": dnum,
                "message": "Bài tổng hợp offline chưa có nguồn tra cứu bên ngoài (MCP/Wikipedia/ArXiv không phản hồi).",
                "suggestion": "Chạy lại chế độ Sửa bài lỗi khi có mạng để bổ sung tư liệu kiểm chứng.",
            })
            rec["provenance"]["status"] = "warning"
        if any(w["code"] == "W_TOPIC_MISMATCH" for w in rec["warnings"]):
            rec["provenance"]["status"] = "error"
        elif any(w["code"] in BROKEN_LESSON_WARNING_CODES for w in rec["warnings"]):
            rec["provenance"]["status"] = "warning"
        save_canonical_day(out_dir, rec)
        if not any(w["code"] == "W_TOPIC_MISMATCH" for w in rec["warnings"]):
            recent_summaries.append(f"Day {dnum}: {rec.get('summary', '')[:100]}")
        processed += 1
        log(
            f"✅ Xong Day {dnum} [{rec['provenance']['provider']}] · "
            f"{len(rec.get('flashcards') or [])} flashcard · "
            f"{len(rec.get('visual_assets') or [])} ảnh · "
            f"{len(rec.get('mermaid_blocks') or [])} sơ đồ · "
            f"{len(rec['warnings'])} cảnh báo."
        )
        del rec
        t_lvl = int(cur_mem_info.get("throttle_level", 0))
        if t_lvl >= 2:
            trim_self_working_set(min_ws_mb=220.0)
        elif processed % 4 == 0:
            import gc as _gc
            _gc.collect()
        cooldown_sec = 0.0 if transport_override is not None else float(cur_mem_info.get("recommended_cooldown_sec", 1.5))
        if cooldown_sec > 0 and t_lvl >= 1 and not STOP_REQUESTED:
            pace_name = "ấm" if t_lvl == 1 else ("nặng" if t_lvl == 2 else "sát ngưỡng")
            log(f"🐢 [Điều tiết êm · Mức {t_lvl}/3 ({pace_name})] Nghỉ làm nguội {cooldown_sec:.1f}s để trình duyệt & RAM xả nhiệt...")
        if cooldown_sec > 0 and not STOP_REQUESTED:
            t_cool_end = time.time() + cooldown_sec
            while time.time() < t_cool_end and not STOP_REQUESTED:
                time.sleep(min(0.5, max(0.05, t_cool_end - time.time())))

    # Run full course audit in low-RAM streaming mode (day-by-day, without holding 679 full lessons in RAM!)
    from lesson_schema import list_canonical_day_numbers
    total_saved_count = len(list_canonical_day_numbers(out_dir))
    report = audit_curriculum(
        curriculum,
        domain_profile=profile,
        lesson_loader=lambda dn: load_canonical_day(out_dir, dn),
    )
    atomic_write_json(os.path.join(out_dir, "data", "warnings_report.json"), report)

    # Export Offline Knowledge Studio if exporter module is available
    try:
        from offline_exporter import export_offline_studio
        export_offline_studio(out_dir, curriculum=curriculum, warnings_report=report)
        log(f"📦 Đã cập nhật Offline Knowledge Studio tại: {os.path.join(out_dir, 'index.html')}")
    except ImportError:
        pass
    except Exception as exp_exc:
        log(f"⚠ Lỗi xuất Offline Studio: {exp_exc}")

    return {
        "ok": True,
        "processed": processed,
        "skipped": skipped,
        "failed_days": failed_days,
        "total_saved": total_saved_count,
        "health_score": report["summary"]["health_score"],
        "errors": report["summary"]["errors"],
        "warnings": report["summary"]["warnings"],
        "paused_due_to_offline": paused_due_to_offline,
        "stopped": bool(STOP_REQUESTED),
    }


# ─── V6 Academy Auto-Output (`dldata`) & Sequential Batch Downloader ─────────
_IGNORED_ACADEMY_SUBDIRS = frozenset({"output", "courses", "__pycache__", ".git", ".pytest_cache", ".mypy_cache"})


def resolve_course_output_dir(roadmap_path: str, askcpl_root: str | None = None) -> str:
    """Resolve the canonical output folder for a roadmap.

    - If the academy already has a downloaded folder on disk (`dldata`, `Dldata`, `DlData`, `dldt`, `data`,
      `dtaa`, `datadl`, `ok`, `dtdl`, etc. containing `data/days/day_*.json`), reuse it so Resume never duplicates!
    - Otherwise, default cleanly to `<academy_dir>/dldata` right alongside `output/`.
    """
    from pathlib import Path

    rp = Path(roadmap_path).resolve()
    root = Path(askcpl_root).resolve() if askcpl_root else Path(__file__).resolve().parent

    academy_dir: Path | None = None
    if rp.parent.name.lower() == "ready_to_load":
        manifest_file = rp.parent.parent / "library_manifest.json"
        if manifest_file.is_file():
            try:
                manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
                for entry in manifest.get("academies") or []:
                    if rp.name in (entry.get("ready_v6_json"), entry.get("ready_markdown_md")):
                        src_out = root / str(entry.get("source_output_dir") or "")
                        academy_dir = src_out.parent if src_out.name.lower() == "output" else src_out
                        break
            except Exception:
                pass

    if academy_dir is None:
        academy_dir = rp.parent.parent if rp.parent.name.lower() == "output" else rp.parent

    best_existing: Path | None = None
    best_count = 0
    existing_dldata: Path | None = None
    if academy_dir.is_dir():
        for child in sorted(academy_dir.iterdir()):
            if not child.is_dir() or child.name in _IGNORED_ACADEMY_SUBDIRS or child.name.startswith("."):
                continue
            d_dir = child / "data" / "days"
            if d_dir.is_dir():
                cnt = sum(1 for f in d_dir.iterdir() if f.name.startswith("day_") and f.name.endswith(".json"))
                if cnt > best_count:
                    best_count = cnt
                    best_existing = child
            if existing_dldata is None and (child.name.lower() == "dldata" or (child / "data" / "curriculum.json").is_file()):
                existing_dldata = child

    if best_existing is not None:
        return str(best_existing).replace("\\", "/")
    if existing_dldata is not None:
        return str(existing_dldata).replace("\\", "/")
    return str(academy_dir / "dldata").replace("\\", "/")


def inspect_course_download_progress(out_dir: str, total_days: int) -> dict:
    """Fast inspection of an output folder's completion status against `total_days`."""
    from pathlib import Path
    from lesson_schema import load_canonical_day, load_session_meta

    od = Path(out_dir)
    d_dir = od / "data" / "days"
    if not d_dir.is_dir():
        return {
            "saved_files": 0,
            "done_days": 0,
            "broken_days": 0,
            "note_days": 0,
            "remaining_days": max(0, int(total_days)),
            "is_complete": False,
        }

    disk_nums = sorted(
        int(m.group(1))
        for f in d_dir.iterdir()
        if (m := re.match(r"^day_(\d+)\.json$", f.name))
    )
    meta_days = (load_session_meta(od).get("days") or {})
    done_days = 0
    broken_days = 0
    note_days = 0

    for dnum in disk_nums:
        mrow = meta_days.get(str(dnum)) or {}
        m_status = str(mrow.get("status") or "")
        m_codes = set(mrow.get("warning_codes") or [])
        if mrow and m_status in ("complete", "warning") and not (m_codes & BROKEN_LESSON_WARNING_CODES):
            done_days += 1
            if m_codes:
                note_days += 1
        elif mrow and (m_status in ("error", "refused") or (m_codes & BROKEN_LESSON_WARNING_CODES)):
            broken_days += 1
        else:
            rec = load_canonical_day(od, dnum)
            if is_canonical_day_complete(rec, mrow):
                done_days += 1
                if (rec or {}).get("warnings"):
                    note_days += 1
            else:
                broken_days += 1

    rem = max(0, int(total_days) - done_days)
    return {
        "saved_files": len(disk_nums),
        "done_days": done_days,
        "broken_days": broken_days,
        "note_days": note_days,
        "remaining_days": rem,
        "is_complete": (int(total_days) > 0 and done_days >= int(total_days) and broken_days == 0),
    }


def discover_v6_courses_queue(askcpl_root: str | None = None) -> dict:
    """Scan all V6 academies in `library_manifest.json` (plus any extra `academies/*_v6` folders)
    and return completed vs pending courses with target `<academy_dir>/dldata` output paths.
    """
    from pathlib import Path
    from curriculum_schema import flatten_days, load_curriculum

    root = Path(askcpl_root).resolve() if askcpl_root else Path(__file__).resolve().parent
    v6_root = root / "thuvien_giaotrinh_v6"
    manifest_path = v6_root / "library_manifest.json"

    seen_academy_dirs: set[str] = set()
    courses: list[dict] = []

    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for entry in manifest.get("academies") or []:
            src_out = root / str(entry.get("source_output_dir") or "")
            acad_dir = src_out.parent if src_out.name.lower() == "output" else src_out
            cid = str(entry.get("unified_course_id") or "")
            md_cand = src_out / f"{cid}.md"
            json_cand = src_out / f"{cid}.v6.json"
            roadmap_file = md_cand if md_cand.is_file() else json_cand
            if not roadmap_file.is_file():
                continue
            seen_academy_dirs.add(str(acad_dir.resolve()).lower())
            total_days = int(entry.get("total_days") or 0)
            out_dir = resolve_course_output_dir(str(roadmap_file), askcpl_root=str(root))
            prog = inspect_course_download_progress(out_dir, total_days)
            courses.append({
                "shelf_order": str(entry.get("shelf_order") or ""),
                "course_id": cid,
                "title": str(entry.get("academy_title") or cid),
                "academy_dir": str(acad_dir).replace("\\", "/"),
                "roadmap_path": str(roadmap_file).replace("\\", "/"),
                "out_dir": out_dir,
                "total_days": total_days,
                **prog,
            })

    # Also auto-discover any newer V6 academy folders under `thuvien_giaotrinh_v6/academies/*_v6`
    acad_parent = v6_root / "academies"
    if acad_parent.is_dir():
        for sub in sorted(acad_parent.iterdir()):
            if not sub.is_dir() or sub.name.startswith("_") or str(sub.resolve()).lower() in seen_academy_dirs:
                continue
            cands = sorted((sub / "output").glob("*complete*.md")) if (sub / "output").is_dir() else []
            if not cands:
                cands = sorted((sub / "output").glob("*.v6.json")) if (sub / "output").is_dir() else []
            if not cands:
                continue
            roadmap_file = cands[0]
            try:
                cur = load_curriculum(str(roadmap_file))
                total_days = len(flatten_days(cur))
                title = str((cur.get("course") or {}).get("title") or sub.name)
            except Exception:
                continue
            out_dir = resolve_course_output_dir(str(roadmap_file), askcpl_root=str(root))
            prog = inspect_course_download_progress(out_dir, total_days)
            courses.append({
                "shelf_order": f"{len(courses) + 1:02d}",
                "course_id": sub.name,
                "title": title,
                "academy_dir": str(sub).replace("\\", "/"),
                "roadmap_path": str(roadmap_file).replace("\\", "/"),
                "out_dir": out_dir,
                "total_days": total_days,
                **prog,
            })

    completed = [c for c in courses if c["is_complete"]]
    pending = [c for c in courses if not c["is_complete"]]
    return {
        "total_academies": len(courses),
        "completed_count": len(completed),
        "pending_count": len(pending),
        "total_days": sum(c["total_days"] for c in courses),
        "done_days": sum(c["done_days"] for c in courses),
        "remaining_days": sum(c["remaining_days"] for c in courses),
        "all_courses": courses,
        "completed_courses": completed,
        "pending_courses": pending,
    }


def run_v6_batch_queue(
    log_callback,
    *,
    askcpl_root: str | None = None,
    doc_dir: str = "",
    transport_mode: str = "web_addon",
    preferred_platforms=None,
    api_keys_list=None,
    update_keys_cb=None,
    bridge=None,
    bridge_port: int = 5688,
    bridge_token: str | None = None,
    enable_visuals: bool = True,
    enable_wikimedia: bool = True,
    keep_awake: bool = True,
    enable_mcp_fallback: bool = True,
    priority_browser_exe: str = "auto",
    transport_override=None,
    on_course_switch=None,
) -> dict:
    """Sequentially auto-download all unfinished V6 courses into `<academy_dir>/dldata` (with full Auto-Resume)."""
    global STOP_REQUESTED

    def log(msg: str) -> None:
        log_callback(f"{_ts()} {msg}")

    q = discover_v6_courses_queue(askcpl_root)
    log(
        f"📚 [Tổng Kiểm Kê Học Viện V6] Đã hoàn tất {q['completed_count']}/{q['total_academies']} Học viện "
        f"({q['done_days']:,}/{q['total_days']:,} Day) · Còn {q['pending_count']} Học viện chưa xong ({q['remaining_days']:,} Day)."
    )
    if not q["pending_courses"]:
        log("🎉 Toàn bộ 100% các Học viện V6 đã tải đầy đủ — không còn bài nào thiếu!")
        return {"ok": True, "completed_courses": 0, "processed_days": 0, "queue": q}

    for idx, c in enumerate(q["pending_courses"], 1):
        log(
            f"   {idx}. [Kệ #{c['shelf_order']}] {c['course_id']} ({c['done_days']}/{c['total_days']} Day) "
            f"→ {c['out_dir']}"
        )

    total_processed_days = 0
    finished_courses = 0
    power_guard = WindowsPowerGuard(
        enabled=bool(keep_awake and transport_override is None),
        keep_display=True,
        log_fn=log,
    )
    power_guard.__enter__()
    try:
        for idx, c in enumerate(q["pending_courses"], 1):
            if STOP_REQUESTED:
                log("🛑 Đã dừng hàng đợi tải V6 theo yêu cầu.")
                break
            log(
                f"\n🚀 === [Hàng Đợi V6 · Khóa {idx}/{len(q['pending_courses'])}] {c['title']} "
                f"(Còn {c['remaining_days']}/{c['total_days']} Day → {c['out_dir']}) ==="
            )
            if callable(on_course_switch):
                try:
                    on_course_switch(c["roadmap_path"], c["out_dir"], c)
                except Exception:
                    pass

            res = _run_unified_course_builder_inner(
                c["roadmap_path"],
                c["out_dir"],
                log,
                doc_dir=doc_dir,
                transport_mode=transport_mode,
                preferred_platforms=preferred_platforms,
                api_keys_list=api_keys_list,
                update_keys_cb=update_keys_cb,
                bridge=bridge,
                bridge_port=bridge_port,
                bridge_token=bridge_token,
                force=False,
                enable_visuals=enable_visuals,
                enable_wikimedia=enable_wikimedia,
                enable_mcp_fallback=enable_mcp_fallback,
                priority_browser_exe=priority_browser_exe,
                transport_override=transport_override,
            )
            total_processed_days += int(res.get("processed") or 0)
            if res.get("stopped") or STOP_REQUESTED:
                log(f"🛑 Đã dừng gọn ở khóa {c['course_id']}. Lần tới bấm chạy sẽ tự tiếp tục đúng bài đang dở!")
                break
            if res.get("paused_due_to_offline"):
                log(
                    f"⏸ Hàng đợi V6 tạm dừng an toàn tại {c['course_id']} do mất kết nối tab AI. "
                    "Khi mở lại trình duyệt AI chỉ cần bấm '📦 Tự Tải Hết V6 Còn Thiếu' để chạy tiếp!"
                )
                break
            recheck = inspect_course_download_progress(c["out_dir"], c["total_days"])
            if recheck["is_complete"]:
                finished_courses += 1
                log(f"🏆 Hoàn thành trọn vẹn {c['course_id']} ({recheck['done_days']}/{c['total_days']} Day tại {c['out_dir']})!")
    finally:
        power_guard.__exit__(None, None, None)

    q_after = discover_v6_courses_queue(askcpl_root)
    return {
        "ok": True,
        "finished_courses_in_session": finished_courses,
        "processed_days": total_processed_days,
        "stopped": bool(STOP_REQUESTED),
        "queue_after": q_after,
    }


if __name__ == "__main__":
    import argparse as _ap

    _parser = _ap.ArgumentParser(description="AskCpl V6 Auto-Resume & Batch Queue Runner")
    _parser.add_argument("--status-v6", action="store_true", help="Kiểm kê trạng thái tải toàn bộ các khóa V6")
    _parser.add_argument("--batch-v6", action="store_true", help="Tự động tải tuần tự toàn bộ các khóa V6 còn thiếu vào thư mục dldata")
    _parser.add_argument("--mode", default="", help="web_addon | hybrid | gemini_api (mặc định đọc từ settings.json)")
    _args = _parser.parse_args()

    if _args.status_v6:
        _q = discover_v6_courses_queue()
        try:
            sys.stdout.write(json.dumps(_q, ensure_ascii=False, indent=2) + "\n")
            sys.stdout.flush()
        except BrokenPipeError:
            pass
    elif _args.batch_v6:
        from settings import load_settings
        from web_ai_bridge import WebAIBridgeServer

        _st = load_settings().get("gemini", {})
        _mode = _args.mode or _st.get("run_transport_mode", "web_addon")
        _plats = [p.strip().lower() for p in str(_st.get("run_platforms", "gemini,deepseek,grok")).split(",") if p.strip()]
        _tok = _st.get("bridge_token") or None
        _bridge = None
        if _mode in ("web_addon", "hybrid"):
            _bridge = WebAIBridgeServer(port=5688, token=_tok)
            try:
                _bridge.start()
            except OSError:
                # Port 5688 already served by open AskCpl.py window -> connect via HTTP client or prompt user
                _bridge = None
                print("ℹ Cổng Bridge 5688 đang được giữ bởi cửa sổ AskCpl.py đang mở — hãy bấm nút '📦 Tự Tải Hết V6 Còn Thiếu (→ dldata)' ngay trên giao diện AskCpl!")
                sys.exit(0)
        run_v6_batch_queue(
            print,
            doc_dir=str(_st.get("last_doc_dir") or ""),
            transport_mode=_mode,
            preferred_platforms=_plats,
            api_keys_list=_st.get("api_keys", []),
            bridge=_bridge,
            bridge_port=5688,
            bridge_token=_tok,
            enable_visuals=bool(_st.get("generate_visuals", True)),
            enable_wikimedia=bool(_st.get("enable_wikimedia", True)),
            keep_awake=bool(_st.get("keep_awake", True)),
            enable_mcp_fallback=bool(_st.get("enable_mcp_fallback", True)),
        )
