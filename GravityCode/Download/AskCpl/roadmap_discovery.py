"""PASS 0 (4D Scope Discovery) & PASS 1A.5 (Unit Blueprint + Contracts) for AskCpl V6.

Enables AskCpl to take a short 1-line domain input (e.g. "Python", "Kế toán",
"Sinh tồn hoang dã", "Kinh doanh F&B"), automatically discover comprehensive
sub-domains + latest 2025-2026 trends, let the user check/uncheck branches and
select depth tier, decompose each Chapter into disjoint multi-day Units before
generating Day details, and lock Unit Contracts (`already_covered_in_unit`,
`next_day_preview`) so no two days ever repeat.
"""

from __future__ import annotations

import os
import re
from typing import Any

from curriculum_auditor import audit_curriculum, render_audit_report_markdown
from curriculum_schema import (
    atomic_write_json,
    build_unit_contracts,
    estimate_topic_day_floor,
    normalize_curriculum,
    normalize_lesson_type,
    slugify_id,
)
from domain_profiles import detect_archetype, get_archetype_spec, instruction_for
from roadmap_pipeline import load_json_response

DEPTH_PRESETS: dict[str, dict[str, Any]] = {
    "compact": {
        "id": "compact",
        "label_vi": "Tinh gọn (30–90 ngày)",
        "min_days": 30,
        "max_days": 90,
        "target_hint": "30–90 ngày (nắm cốt lõi + 1 sản phẩm đầu tay)",
        "branch_count_hint": "4–7 nhánh cốt lõi",
    },
    "standard": {
        "id": "standard",
        "label_vi": "Chuẩn thực chiến (120–260 ngày)",
        "min_days": 120,
        "max_days": 260,
        "target_hint": "120–260 ngày (đủ nền tảng từ số 0, kiến trúc, thực hành lab, gỡ lỗi, testing & dự án thật)",
        "branch_count_hint": "6–10 nhánh chính",
    },
    "master": {
        "id": "master",
        "label_vi": "Chuyên sâu Master (350–750 ngày)",
        "min_days": 350,
        "max_days": 750,
        "target_hint": "350–750 ngày (toàn bộ hệ sinh thái ngành + chuẩn 2025–2026 + dàn trải Concept/Lab/Debug/Review + Capstone)",
        "branch_count_hint": "10–18 nhánh chuyên sâu",
    },
    "academy": {
        "id": "academy",
        "label_vi": "🏛️ Học viện Mô-đun (6–10 Khóa độc lập, 600–1200+ ngày)",
        "min_days": 600,
        "max_days": 1400,
        "target_hint": "6–10 Khóa học độc lập (60–180 ngày/khóa), phủ 100% tính năng thực chiến, dàn trải từ Level 1→5 không nhồi nhét, xuất bộ .v6.json/.md/.toc.md/.audit.md riêng + bản gộp toàn tập + MASTER_INDEX.md",
        "branch_count_hint": "6–10 Khóa học độc lập (Khóa 1 Lõi từ số 0 -> Các khóa Chuyên ngành sâu & Đại Đồ Án Capstone)",
    },
}


def get_depth_preset(depth: str) -> dict[str, Any]:
    key = (depth or "standard").strip().lower()
    return DEPTH_PRESETS.get(key, DEPTH_PRESETS["standard"])


def parse_daily_minutes(time_per_day: str, default: int = 60) -> int:
    s = (time_per_day or "").strip().lower()
    if not s:
        return default
    m_hr = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:tiếng|giờ|h\b|hour)", s)
    if m_hr:
        val = float(m_hr.group(1).replace(",", "."))
        return max(15, min(360, int(round(val * 60))))
    m_min = re.search(r"(\d+)\s*(?:phút|p\b|min)", s)
    if m_min:
        return max(15, min(360, int(m_min.group(1))))
    m_num = re.search(r"\b(\d+)\b", s)
    if m_num:
        n = int(m_num.group(1))
        return n * 60 if n <= 6 else max(15, min(360, n))
    return default


def build_pass0_discovery_prompt(
    domain: str,
    *,
    context: str = "",
    depth: str = "standard",
    time_per_day: str = "1 tiếng",
    references: str = "",
) -> str:
    """Build a 4D Scope Discovery prompt so even a 1-word domain yields a full branch catalogue."""
    preset = get_depth_preset(depth)
    combined = f"{domain} {context}".strip()
    archetype_id = detect_archetype(combined)
    arch = get_archetype_spec(archetype_id)
    arch_rule = instruction_for(combined)

    parts = [
        f"Bạn là kiến trúc sư chương trình đào tạo đa ngành hàng đầu. Hãy chạy KHẢO SÁT MA TRẬN 4 CHIỀU (PASS 0) cho lĩnh vực: '{domain}'.",
        f"Mức độ mục tiêu: {preset['label_vi']} ({preset['target_hint']}). Thời lượng học: {time_per_day}/ngày.",
        f"Nhóm ngành tự nhận diện: {arch['label_vi']} (`{archetype_id}`).",
        f"Quy chuẩn chuyên ngành: {arch_rule}",
    ]
    if context.strip():
        parts.append(f"Yêu cầu ban đầu của người học: {context.strip()}")
    if references.strip():
        parts.append(f"Tài liệu tham khảo đính kèm (rút gọn):\n{references[:2500]}")

    parts.extend([
        "",
        "NHIỆM VỤ BẮT BUỘC — KHÁM PHÁ ĐỦ 4 CHIỀU KHÔNG BỎ SÓT:",
        "1. Nền tảng cốt lõi (từ con số 0 cho người mới bắt đầu lên dần).",
        f"2. Toàn bộ các nhánh/lĩnh vực ứng dụng thực tế ({preset['branch_count_hint']}) — bao gồm cả công nghệ/chuẩn mực MỚI NHẤT 2025–2026.",
        "3. Sản phẩm/dự án thực tế & tình huống/case study chuyên ngành.",
        "4. Cảnh báo đặc thù (an toàn/bảo hộ, hiệu lực pháp lý/quốc gia, yêu cầu phần cứng GPU/thiết bị, rủi ro AI từ chối chính sách).",
        "",
        "QUY TẮC CHỐNG PHÌNH, CHỐNG NHỒI NHÉT & ĐỘ DÀN TRẢI (ANTI-CRAMMING & PACING):",
        "- Tuyệt đối KHÔNG kéo dài ngày giả tạo hay tạo 2 nhánh chồng lấn phạm vi.",
        "- CẤM NÉN HỆ SINH THÁI: Nếu một nhánh liệt kê N công nghệ / framework / chuẩn lớn độc lập, phải cấp tối thiểu 3–6 ngày cho MỖI công nghệ (Cơ chế → Ví dụ → Thực hành Lab → Bẫy/Gỡ lỗi) + 1 ngày Ôn tập sau mỗi 6–8 ngày (không bao giờ ép 4–5 framework vào 5–8 ngày!).",
        "- Nhánh Nền tảng nhập môn từ số 0 phải có đủ vùng đệm cơ bản êm ái (tối thiểu 20–25% tổng thời lượng ở Level 1–2) trước khi sang phần nâng cao.",
        "- Cấp số ngày `recommended_days` cho từng nhánh dựa trên độ dày thực tế (8–120 ngày/nhánh).",
        "- Đưa nhánh Capstone tổng hợp vào cuối danh sách.",
        "",
        "Trả về DUY NHẤT 1 JSON hợp lệ bằng tiếng Việt theo đúng cấu trúc:",
        '{',
        '  "normalized_title": "Tên giáo trình chuẩn hóa rõ ràng",',
        f'  "archetype": "{archetype_id}",',
        '  "recommended_total_days": 180,',
        '  "rationale": "Lý do phân bổ tổng số ngày và trình tự học",',
        '  "latest_trends": ["Công nghệ/chuẩn mới nhất 2025-2026 #1", "..."],',
        '  "hardware_or_legal_notes": ["Lưu ý phần cứng/pháp lý/an toàn nếu có"],',
        '  "branches": [',
        '    {',
        '      "id": "snake_case_id",',
        '      "name": "Tên Chương / Nhánh rõ ràng",',
        '      "category": "core|applied|frontier|capstone",',
        '      "recommended_days": 20,',
        '      "required": true,',
        '      "summary": "Phạm vi kiến thức & sản phẩm đầu ra cụ thể của nhánh này",',
        '      "key_topics": ["Chủ đề con 1", "Chủ đề con 2", "Chủ đề con 3"],',
        '      "risk_notes": []',
        '    }',
        '  ]',
        '}',
    ])
    return "\n".join(parts)


def parse_pass0_discovery(
    raw_text: str,
    *,
    fallback_domain: str = "",
    depth: str = "standard",
    minutes_per_day: int = 60,
    enforce_topic_floor: bool = False,
) -> dict[str, Any]:
    """Parse and sanitize PASS 0 JSON into a clean normalized discovery payload."""
    data = load_json_response(raw_text)
    if not isinstance(data, dict):
        raise ValueError("PASS 0 phải trả về JSON object.")

    title = str(data.get("normalized_title") or fallback_domain or "Giáo trình mới").strip()
    archetype = str(data.get("archetype") or "").strip()
    detected = detect_archetype(f"{fallback_domain} {title}")
    if archetype not in {
        "survival_tech_tree", "accounting_finance", "business_management",
        "engineering_diy", "software_it", "health_legal_advisory",
        "research_humanities_lang", "general_profession",
    }:
        archetype = detected

    raw_branches = data.get("branches")
    if not isinstance(raw_branches, list) or not raw_branches:
        raise ValueError("PASS 0 không trả về danh sách `branches` hợp lệ.")

    branches: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for idx, rb in enumerate(raw_branches, start=1):
        if not isinstance(rb, dict):
            continue
        name = str(rb.get("name") or f"Chương {idx}").strip()
        bid = slugify_id(str(rb.get("id") or name), prefix=f"ch_{idx}", max_len=36)
        base_bid = bid
        suffix = 2
        while bid in seen_ids:
            bid = f"{base_bid}_{suffix}"
            suffix += 1
        seen_ids.add(bid)

        cat = str(rb.get("category") or "applied").strip().lower()
        if cat not in ("core", "applied", "frontier", "capstone"):
            cat = "core" if idx == 1 else "applied"

        key_topics = [str(x).strip() for x in (rb.get("key_topics") or []) if str(x).strip()][:12]
        risk_notes = [str(x).strip() for x in (rb.get("risk_notes") or []) if str(x).strip()][:5]

        try:
            rdays = int(rb.get("recommended_days") or 15)
        except (TypeError, ValueError):
            rdays = 15
        if enforce_topic_floor and key_topics:
            topic_floor = estimate_topic_day_floor(
                key_topics, minutes_per_day=minutes_per_day, depth=depth, category=cat,
            )
            rdays = max(rdays, topic_floor)
        rdays = max(3, min(180, rdays))

        branches.append({
            "id": bid,
            "name": name,
            "category": cat,
            "recommended_days": rdays,
            "required": bool(rb.get("required", cat == "core")),
            "summary": str(rb.get("summary") or f"Làm chủ {name}").strip(),
            "key_topics": key_topics,
            "risk_notes": risk_notes,
        })

    if not branches:
        raise ValueError("Danh sách nhánh sau chuẩn hóa bị rỗng.")

    total_days = sum(b["recommended_days"] for b in branches)
    return {
        "normalized_title": title,
        "archetype": archetype,
        "recommended_total_days": total_days,
        "rationale": str(data.get("rationale") or "").strip(),
        "latest_trends": [str(x).strip() for x in (data.get("latest_trends") or []) if str(x).strip()][:12],
        "hardware_or_legal_notes": [str(x).strip() for x in (data.get("hardware_or_legal_notes") or []) if str(x).strip()][:8],
        "branches": branches,
    }


def compose_context_from_discovery(
    discovery: dict[str, Any],
    selected_branch_ids: list[str] | None = None,
    *,
    day_overrides: dict[str, int] | None = None,
    depth: str = "standard",
    extra_notes: str = "",
) -> tuple[str, int, dict[str, Any]]:
    """Turn user-approved PASS 0 branches into a structured context string + seed phase_map."""
    all_branches = discovery.get("branches") or []
    sel_set = set(selected_branch_ids) if selected_branch_ids is not None else {b["id"] for b in all_branches}
    overrides = day_overrides or {}
    chosen = [b for b in all_branches if b["id"] in sel_set] or list(all_branches)

    preset = get_depth_preset(depth)
    phases = []
    lines = [
        f"[KHUNG PASS 0 ĐÃ DUYỆT · Mức độ: {preset['label_vi']} · Ngành: {discovery.get('archetype', 'general_profession')}]",
    ]
    if discovery.get("latest_trends"):
        lines.append("Công nghệ / tiêu chuẩn mới nhất bắt buộc cập nhật: " + "; ".join(discovery["latest_trends"][:8]))
    if discovery.get("hardware_or_legal_notes"):
        lines.append("Lưu ý phần cứng / pháp lý / an toàn: " + "; ".join(discovery["hardware_or_legal_notes"][:5]))
    lines.append("Các Chương / Nhánh bắt buộc bao phủ đúng thứ tự:")

    total_days = 0
    for idx, b in enumerate(chosen, start=1):
        d_count = max(3, min(180, int(overrides.get(b["id"], b["recommended_days"]))))
        total_days += d_count
        topics_str = ", ".join(b.get("key_topics") or [])
        lines.append(
            f"- Chương {idx} ({d_count} ngày) — {b['name']}: {b['summary']}"
            + (f" | Trọng tâm: {topics_str}" if topics_str else "")
        )
        phases.append({
            "id": b["id"],
            "name": b["name"],
            "days": d_count,
            "goal": b["summary"] + (f" (Trọng tâm: {topics_str})" if topics_str else ""),
            "category": b.get("category", "applied"),
            "key_topics": b.get("key_topics") or [],
            "risk_notes": b.get("risk_notes") or [],
        })

    if extra_notes.strip():
        lines.append(f"Ghi chú thêm của người dùng: {extra_notes.strip()}")

    seed_phase_map = {
        "domain_profile": {
            "title": discovery.get("normalized_title") or "Giáo trình V6",
            "total_days": total_days,
            "persona": f"Chuyên gia thực chiến & Kiến trúc sư giáo trình ({get_archetype_spec(discovery.get('archetype', '')).get('label_vi', '')})",
            "archetype": discovery.get("archetype") or "general_profession",
        },
        "coverage": [
            {"area": b["name"], "required": True} for b in chosen
        ],
        "phases": phases,
    }
    return "\n".join(lines), total_days, seed_phase_map


def build_pass1a5_unit_blueprint_prompt(
    domain: str,
    phase: dict[str, Any],
    *,
    start_day: int,
    archetype_rule: str = "",
    existing_unit_titles: list[str] | None = None,
    minutes_per_day: int = 60,
) -> str:
    """PASS 1A.5: Decompose one Chapter into disjoint multi-day Units & locked per-day scopes."""
    n_days = int(phase.get("days") or 10)
    end_day = start_day + n_days - 1
    avoid = (existing_unit_titles or [])[-30:]
    key_topics = ", ".join(phase.get("key_topics") or [])

    return (
        f"Bạn là kiến trúc sư giáo trình V6. Hãy chia CHƯƠNG '{phase.get('name')}' của giáo trình '{domain}' "
        f"(từ Day {start_day} đến Day {end_day}, CHÍNH XÁC {n_days} ngày, ~{minutes_per_day} phút/ngày) "
        f"thành các UNIT (chuyên đề) và danh sách Day KHÔNG TRÙNG LẶP.\n"
        f"Mục tiêu Chương: {phase.get('goal')}\n"
        + (f"Chủ đề trọng tâm bắt buộc có trong Chương: {key_topics}\n" if key_topics else "")
        + (f"Quy chuẩn ngành: {archetype_rule}\n" if archetype_rule else "")
        + (f"Các Unit đã có ở chương trước (TUYỆT ĐỐI KHÔNG lặp): {avoid}\n" if avoid else "")
        + "\nQUY TẮC DÀN TRẢI & CHỐNG NHỒI NHÉT BẮT BUỘC:\n"
        "- MỖI Day (~60 phút) CHỈ HỌC ĐÚNG 1 khái niệm/công cụ nguyên tử — TUYỆT ĐỐI CẤM nhồi 3–5 công nghệ/framework lớn khác nhau vào cùng 1 Day.\n"
        "- Chủ đề nhỏ: 1–2 ngày; chủ đề/framework lớn: gom vào 1 Unit nhiều ngày (3–8 ngày), ghi rõ `Phần k/N` và xoay vòng nhịp học tự nhiên: `concept` (bản chất) → `worked_example` (ví dụ mẫu) → `lab_practice` (thực hành đóng sản phẩm) → `pitfalls_debug` (bẫy thực tế & gỡ lỗi).\n"
        "- Cứ mỗi 6–8 ngày học phải chèn 1 ngày `review` (Ôn tập tích lũy, không nhồi lý thuyết mới). Độ khó `difficulty_level` (1..5) tăng dần mượt mà (không nhảy cóc quá 1 bậc).\n"
        "- MỖI Day phải có `in_scope` (phạm vi hẹp riêng biệt trong buổi học đó) và `concrete_project` (sản phẩm/ví dụ đầu ra khác biệt hoàn toàn các ngày khác).\n"
        f"- Tổng số phần tử trong `day_slots` của tất cả các Unit PHẢI ĐÚNG BẰNG {n_days} (đánh số liên tục {start_day}..{end_day}).\n"
        "- Trả về DUY NHẤT 1 JSON MẢNG các Unit (tiếng Việt):\n"
        '[{"unit_id":"slug_unit","unit_title":"Tên Unit","goal":"Mục tiêu Unit","day_slots":['
        f'{{"day":{start_day},"title":"Tiêu đề Day duy nhất (<=90 ký tự)","lesson_type":"concept|worked_example|lab_practice|pitfalls_debug|review|capstone","difficulty_level":2,'
        '"in_scope":"Phạm vi cụ thể chỉ học trong ngày này","concrete_project":"Sản phẩm/code/bài toán đầu ra cụ thể"}]}]'
    )


def parse_and_normalize_unit_blueprint(
    raw_text: str,
    phase: dict[str, Any],
    *,
    start_day: int,
) -> list[dict[str, Any]]:
    """Parse PASS 1A.5 Unit Blueprint and attach exact day numbers, normalized lesson_type, difficulty ramp & Unit Contracts."""
    parsed = load_json_response(raw_text)
    if isinstance(parsed, dict) and isinstance(parsed.get("units"), list):
        units = parsed["units"]
    elif isinstance(parsed, list):
        units = parsed
    else:
        raise ValueError("PASS 1A.5 phải trả về mảng JSON các Unit.")

    n_days = int(phase.get("days") or 0)
    chapter_name = str(phase.get("name") or "Chương")
    chapter_id = str(phase.get("id") or slugify_id(chapter_name, "ch"))
    default_diff = 1 if phase.get("category") == "core" and start_day <= 15 else 2

    slots: list[dict[str, Any]] = []
    prev_diff: int | None = None
    for u_idx, u in enumerate(units, start=1):
        if not isinstance(u, dict):
            continue
        u_title = str(u.get("unit_title") or u.get("title") or f"{chapter_name} - Unit {u_idx}").strip()
        u_id = slugify_id(str(u.get("unit_id") or u.get("id") or f"{chapter_id}_u{u_idx}"), prefix=f"{chapter_id}_u{u_idx}")
        raw_slots = u.get("day_slots") or u.get("days") or []
        if not isinstance(raw_slots, list):
            continue
        unit_slots: list[dict[str, Any]] = []
        for s in raw_slots:
            if not isinstance(s, dict):
                continue
            title = str(s.get("title") or s.get("topic") or "").strip()
            if not title:
                continue
            ltype = normalize_lesson_type(s.get("lesson_type") or s.get("kind") or "concept", title=title)
            try:
                raw_diff = max(1, min(5, int(s.get("difficulty_level") or default_diff)))
            except (TypeError, ValueError):
                raw_diff = default_diff
            if prev_diff is not None and ltype != "capstone" and (raw_diff - prev_diff) >= 2:
                raw_diff = prev_diff + 1
            prev_diff = raw_diff
            unit_slots.append({
                "chapter_id": chapter_id,
                "chapter_title": chapter_name,
                "unit_id": u_id,
                "unit_title": u_title,
                "title": title,
                "lesson_type": ltype,
                "difficulty_level": raw_diff,
                "in_scope": str(s.get("in_scope") or title).strip(),
                "concrete_project": str(s.get("concrete_project") or f"Thực hành {title}").strip(),
            })
        # Compute intra-unit contracts immediately
        prior: list[str] = []
        for idx, slot in enumerate(unit_slots):
            slot["already_covered_in_unit"] = list(prior)
            if idx + 1 < len(unit_slots):
                nxt = unit_slots[idx + 1]
                slot["next_day_preview"] = f"{nxt['title']} ({nxt['in_scope'][:100]})"
            else:
                slot["next_day_preview"] = ""
            prior.append(f"{slot['title']}: {slot['in_scope'][:90]}")
        slots.extend(unit_slots)

    if len(slots) != n_days:
        raise ValueError(f"PASS 1A.5 trả về {len(slots)} day_slots nhưng Chương '{chapter_name}' cần chính xác {n_days} ngày.")

    for offset, slot in enumerate(slots):
        slot["day"] = start_day + offset
    return slots


def select_adaptive_batch_size(transport_mode: str, has_unit_blueprint: bool = False) -> int:
    """Choose optimal PASS 1B batch size: larger on 0-API Web AI, safe on Free Gemini API."""
    mode = (transport_mode or "hybrid").strip().lower()
    if mode in ("web_addon", "hybrid"):
        return 6 if has_unit_blueprint else 4
    return 3 if has_unit_blueprint else 2


def finalize_v6_curriculum(
    plan_dict: dict[str, Any],
    *,
    domain_hint: str = "",
    out_v6_path: str | None = None,
    out_audit_path: str | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Normalize a finished plan to V6, lock all Unit Contracts, audit, and optionally persist."""
    cur = normalize_curriculum(plan_dict)
    cur = build_unit_contracts(cur)
    course = cur.get("course") or {}
    dom = f"{course.get('title') or ''} {course.get('domain') or ''} {domain_hint}".strip()
    arch_id = course.get("archetype") or detect_archetype(dom)
    course["archetype"] = arch_id
    cur["course"] = course

    report = audit_curriculum(cur, domain_profile={"domain": dom, "archetype": arch_id})
    if out_v6_path:
        atomic_write_json(out_v6_path, cur)
    if out_audit_path:
        os.makedirs(os.path.dirname(os.path.abspath(out_audit_path)), exist_ok=True)
        with open(out_audit_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(render_audit_report_markdown(report))
    return cur, report


# ─── Multi-Course Modular Academy Engine (Any Domain) ────────────────────────

def build_pass0_academy_prompt(
    domain: str,
    *,
    context: str = "",
    time_per_day: str = "1 tiếng",
    references: str = "",
) -> str:
    """PASS 0 Academy Mode: decompose ANY huge field into 5-10 independent modular Courses."""
    combined = f"{domain} {context}".strip()
    archetype_id = detect_archetype(combined)
    arch = get_archetype_spec(archetype_id)
    arch_rule = instruction_for(combined)

    parts = [
        f"Bạn là Hiệu trưởng & Kiến trúc sư Học viện Đa ngành. Hãy thiết kế HỌC VIỆN MÔ-ĐUN (MODULAR ACADEMY) toàn diện nhất cho lĩnh vực: '{domain}'.",
        f"Thời lượng học: {time_per_day}/ngày. Nhóm ngành: {arch['label_vi']} (`{archetype_id}`).",
        f"Quy chuẩn chuyên ngành: {arch_rule}",
    ]
    if context.strip():
        parts.append(f"Yêu cầu của người học: {context.strip()}")
    if references.strip():
        parts.append(f"Tài liệu tham khảo rút gọn:\n{references[:2500]}")

    parts.extend([
        "",
        "KIẾN TRÚC HỌC VIỆN MÔ-ĐUN & ĐỘ DÀN TRẢI BẮT BUỘC:",
        "- Chia toàn bộ lĩnh vực thành **5 đến 10 KHÓA HỌC ĐỘC LẬP** (mỗi khóa 60–180 ngày, tổng học viện 600–1.200+ ngày tùy độ rộng của ngành).",
        "- Khóa 1 (`k1_...`) luôn là **Khóa Lõi Bắt Buộc từ con số 0** (phải có ít nhất 30–50 ngày nhập môn Level 1–2 êm ái trước khi lên cơ chế sâu).",
        "- Các Khóa 2..N là các **Khóa Chuyên ngành Sâu Độc Lập** (chỉ cần hoàn thành Khóa 1 là có thể rẽ nhánh sang học bất kỳ khóa chuyên ngành nào song song hoặc tuần tự).",
        "- CẤM NÉN HỆ SINH THÁI: Nếu một khóa/chương bao phủ N công nghệ / framework / hệ thống độc lập, BẮT BUỘC cấp tối thiểu 4–10 ngày cho mỗi hệ thống lớn (Cơ chế → Ví dụ → Thực hành Lab → Bẫy/Gỡ lỗi → Ôn tập định kỳ), tuyệt đối không gộp 4–5 framework vào vài ngày.",
        "- Rà soát đủ 100% tính năng thực chiến và công nghệ/chuẩn mực MỚI NHẤT 2025–2026 của ngành; tuyệt đối KHÔNG trùng phạm vi giữa 2 khóa.",
        "- Mỗi Khóa chứa danh sách `chapters` (4–9 Chương, tổng `chapter.days` = `recommended_days` của khóa đó).",
        "",
        "Trả về DUY NHẤT 1 JSON hợp lệ bằng tiếng Việt theo đúng mẫu:",
        '{',
        '  "academy_title": "Tên Học viện rõ ràng",',
        f'  "archetype": "{archetype_id}",',
        '  "rationale": "Lý do chia các khóa độc lập và hướng rẽ nhánh học tập",',
        '  "latest_trends": ["Chuẩn/công nghệ mới nhất 2025-2026 #1", "..."],',
        '  "hardware_or_legal_notes": ["Lưu ý phần cứng/pháp lý/an toàn"],',
        '  "courses": [',
        '    {',
        '      "course_id": "k1_core_foundation",',
        '      "title": "Khóa 1: Tên Khóa Lõi từ con số 0",',
        '      "category": "core|flagship|specialized|capstone",',
        '      "prerequisites_courses": [],',
        '      "recommended_days": 120,',
        '      "summary": "Mục tiêu & sản phẩm đầu ra của khóa",',
        '      "risk_notes": [],',
        '      "chapters": [',
        '        {"id": "ch1_intro", "name": "Chương 1: ...", "days": 30, "goal": "...", "key_topics": ["..."]}',
        '      ]',
        '    }',
        '  ]',
        '}',
    ])
    return "\n".join(parts)


def parse_pass0_academy(
    raw_text: str,
    *,
    fallback_domain: str = "",
    minutes_per_day: int = 60,
    enforce_topic_floor: bool = False,
) -> dict[str, Any]:
    """Parse and normalize PASS 0 Modular Academy JSON into validated courses + chapters."""
    data = load_json_response(raw_text)
    if not isinstance(data, dict):
        raise ValueError("PASS 0 Academy phải trả về JSON object.")

    title = str(data.get("academy_title") or data.get("normalized_title") or fallback_domain or "Học viện V6").strip()
    archetype = str(data.get("archetype") or "").strip()
    if archetype not in {
        "survival_tech_tree", "accounting_finance", "business_management",
        "engineering_diy", "software_it", "health_legal_advisory",
        "research_humanities_lang", "general_profession",
    }:
        archetype = detect_archetype(f"{fallback_domain} {title}")

    raw_courses = data.get("courses")
    if not isinstance(raw_courses, list) or not raw_courses:
        raise ValueError("PASS 0 Academy không trả về danh sách `courses` hợp lệ.")

    courses: list[dict[str, Any]] = []
    seen_cids: set[str] = set()
    for idx, rc in enumerate(raw_courses, start=1):
        if not isinstance(rc, dict):
            continue
        ctitle = str(rc.get("title") or f"Khóa {idx}").strip()
        cid = slugify_id(str(rc.get("course_id") or rc.get("id") or f"k{idx}_{ctitle}"), prefix=f"k{idx}", max_len=36)
        base_cid = cid
        sfx = 2
        while cid in seen_cids:
            cid = f"{base_cid}_{sfx}"
            sfx += 1
        seen_cids.add(cid)

        cat = str(rc.get("category") or ("core" if idx == 1 else "specialized")).strip().lower()
        if cat not in ("core", "flagship", "specialized", "capstone"):
            cat = "core" if idx == 1 else "specialized"

        raw_chs = rc.get("chapters") if isinstance(rc.get("chapters"), list) else []
        chapters: list[dict[str, Any]] = []
        seen_ch_ids: set[str] = set()
        for ci, ch in enumerate(raw_chs, start=1):
            if not isinstance(ch, dict):
                continue
            cname = str(ch.get("name") or ch.get("title") or f"Chương {ci}").strip()
            chid = slugify_id(str(ch.get("id") or cname), prefix=f"{cid}_ch{ci}", max_len=36)
            while chid in seen_ch_ids:
                chid = f"{chid}_{ci}"
            seen_ch_ids.add(chid)
            kts = [str(x).strip() for x in (ch.get("key_topics") or []) if str(x).strip()][:12]
            try:
                cdays = max(3, min(150, int(ch.get("days") or 15)))
            except (TypeError, ValueError):
                cdays = 15
            if enforce_topic_floor and kts:
                ch_floor = estimate_topic_day_floor(
                    kts, minutes_per_day=minutes_per_day, depth="academy", category=cat,
                )
                cdays = max(cdays, ch_floor)
            chapters.append({
                "id": chid,
                "name": cname,
                "days": cdays,
                "goal": str(ch.get("goal") or f"Làm chủ {cname}").strip(),
                "key_topics": kts,
            })

        if not chapters:
            try:
                rd = max(10, min(250, int(rc.get("recommended_days") or 60)))
            except (TypeError, ValueError):
                rd = 60
            chapters = [
                {"id": f"{cid}_ch1", "name": f"Nền tảng {ctitle}", "days": rd // 2, "goal": f"Cốt lõi {ctitle}", "key_topics": []},
                {"id": f"{cid}_ch2", "name": f"Thực chiến & Dự án {ctitle}", "days": rd - (rd // 2), "goal": f"Dự án {ctitle}", "key_topics": []},
            ]

        total_cdays = sum(c["days"] for c in chapters)
        courses.append({
            "course_id": cid,
            "title": ctitle,
            "category": cat,
            "prerequisites_courses": [str(x).strip() for x in (rc.get("prerequisites_courses") or []) if str(x).strip()],
            "recommended_days": total_cdays,
            "summary": str(rc.get("summary") or f"Hoàn thiện năng lực {ctitle}").strip(),
            "risk_notes": [str(x).strip() for x in (rc.get("risk_notes") or []) if str(x).strip()][:5],
            "chapters": chapters,
        })

    if not courses:
        raise ValueError("Danh sách khóa học sau chuẩn hóa bị rỗng.")

    return {
        "academy_title": title,
        "archetype": archetype,
        "recommended_total_days": sum(c["recommended_days"] for c in courses),
        "rationale": str(data.get("rationale") or "").strip(),
        "latest_trends": [str(x).strip() for x in (data.get("latest_trends") or []) if str(x).strip()][:12],
        "hardware_or_legal_notes": [str(x).strip() for x in (data.get("hardware_or_legal_notes") or []) if str(x).strip()][:8],
        "courses": courses,
    }


def _scale_chapters_to_target(chapters: list[dict[str, Any]], target_days: int) -> list[dict[str, Any]]:
    """Proportionally scale chapter days so sum(days) == target_days while keeping >= 3 days/chapter."""
    if not chapters:
        return []
    target_days = max(len(chapters) * 3, int(target_days))
    cur_total = sum(int(c["days"]) for c in chapters) or len(chapters) * 10
    scaled = []
    for c in chapters:
        nc = dict(c)
        nc["days"] = max(3, int(round(int(c["days"]) * target_days / cur_total)))
        scaled.append(nc)
    diff = target_days - sum(c["days"] for c in scaled)
    idx = 0
    while diff != 0 and scaled:
        pos = idx % len(scaled)
        if diff > 0:
            scaled[pos]["days"] += 1
            diff -= 1
        elif scaled[pos]["days"] > 3:
            scaled[pos]["days"] -= 1
            diff += 1
        idx += 1
        if idx > len(scaled) * 500:
            break
    return scaled


def build_academy_course_seed_maps(
    academy_disc: dict[str, Any],
    selected_course_ids: list[str] | None = None,
    *,
    day_overrides: dict[str, int] | None = None,
) -> list[dict[str, Any]]:
    """Build per-course seed phase_maps ready for AskCpl's multi-course generator loop."""
    all_courses = academy_disc.get("courses") or []
    sel = set(selected_course_ids) if selected_course_ids is not None else {c["course_id"] for c in all_courses}
    overrides = day_overrides or {}
    arch = academy_disc.get("archetype") or "general_profession"
    arch_label = get_archetype_spec(arch).get("label_vi", "")

    out = []
    for c in all_courses:
        cid = c["course_id"]
        if cid not in sel:
            continue
        target_d = int(overrides.get(cid, c["recommended_days"]))
        chapters = _scale_chapters_to_target(c.get("chapters") or [], target_d)
        actual_days = sum(ch["days"] for ch in chapters)
        out.append({
            "course_id": cid,
            "title": c["title"],
            "category": c.get("category", "specialized"),
            "prerequisites_courses": list(c.get("prerequisites_courses") or []),
            "summary": c.get("summary", ""),
            "risk_notes": list(c.get("risk_notes") or []),
            "total_days": actual_days,
            "phase_map": {
                "domain_profile": {
                    "title": c["title"],
                    "domain": academy_disc.get("academy_title") or c["title"],
                    "total_days": actual_days,
                    "persona": f"Chuyên gia thực chiến ({arch_label})",
                    "archetype": arch,
                    "course_id": cid,
                },
                "coverage": [{"area": ch["name"], "required": True} for ch in chapters],
                "phases": chapters,
            },
        })
    return out


def merge_academy_into_single_curriculum(
    courses: list[dict[str, Any]],
    *,
    academy_title: str = "",
    course_id: str = "academy_complete",
    domain: str = "",
    archetype: str = "",
    summary: str = "",
    minutes_per_day: int = 60,
    hardware_notes: list[str] | None = None,
) -> dict[str, Any]:
    """Merge multiple modular V6 courses (K1..KN) into ONE unified single-folder V6 curriculum.

    - Numbers Days continuously `1..total_days` (preserving Module 1's exact Day 1..N numbering!).
    - Tags every Chapter with `module_id` and `module_title` so Offline Knowledge Studio can
      render a clean Module Filter dropdown + Collapsible Chapter Accordion in ONE `index.html`.
    - Remaps all `prerequisites` and rebuilds Unit Contracts (`already_covered_in_unit` &
      `next_day_preview`) with global Day numbers.
    """
    from curriculum_schema import build_unit_contracts, normalize_curriculum, slugify_id

    if not courses:
        raise ValueError("Danh sách khóa học cần gộp không được rỗng.")

    first_meta = (courses[0].get("course") or {}) if isinstance(courses[0], dict) else {}
    first_dp = (courses[0].get("domain_profile") or {}) if isinstance(courses[0], dict) else {}
    resolved_arch = archetype or str(first_meta.get("archetype") or first_dp.get("archetype") or "general_profession")
    resolved_pedagogy = str(first_meta.get("pedagogy_mode") or first_dp.get("pedagogy_mode") or "").strip()
    resolved_title = academy_title or str(first_meta.get("title") or "Giáo Trình Tổng Hợp AskCpl V6")
    resolved_domain = domain or resolved_title

    global_day = 0
    global_ch_num = 0
    seen_topic_ids: set[str] = set()
    seen_ch_ids: set[str] = set()
    seen_unit_ids: set[str] = set()
    # Map (course_id, old_topic_id) -> new_topic_id, and course_id -> last_topic_id
    topic_remap: dict[tuple[str, str], str] = {}
    course_last_topic: dict[str, str] = {}

    merged_chapters: list[dict[str, Any]] = []
    modules_meta: list[dict[str, Any]] = []
    all_outcomes: list[str] = []
    all_hw_notes: list[str] = list(hardware_notes or [])

    for mod_idx, raw_course in enumerate(courses, start=1):
        c_meta = dict(raw_course.get("course") or {})
        mod_id = str(c_meta.get("course_id") or f"m{mod_idx:02d}")
        mod_title = str(c_meta.get("title") or f"Phần {mod_idx}")
        mod_prereq_courses = [str(p) for p in (c_meta.get("prerequisites_courses") or []) if p]
        for out_item in (c_meta.get("learning_outcomes") or []):
            if out_item and out_item not in all_outcomes:
                all_outcomes.append(str(out_item))
        for hw in (c_meta.get("hardware_notes") or []):
            if hw and hw not in all_hw_notes:
                all_hw_notes.append(str(hw))

        mod_start_day = global_day + 1
        mod_ch_count = 0
        is_first_day_of_mod = True

        for ch in raw_course.get("chapters") or []:
            global_ch_num += 1
            mod_ch_count += 1
            raw_ch_id = str(ch.get("chapter_id") or f"{mod_id}_ch{mod_ch_num:02d}")
            ch_id = raw_ch_id if raw_ch_id not in seen_ch_ids else f"{mod_id}_{raw_ch_id}"
            while ch_id in seen_ch_ids:
                ch_id = f"{ch_id}_{global_ch_num}"
            seen_ch_ids.add(ch_id)

            raw_ch_title = str(ch.get("title") or f"Chương {global_ch_num}").strip()
            # Renumber leading "Chương X:" -> "Chương <global_ch_num>:" while preserving Module 1 exact titles
            if mod_idx == 1:
                ch_title = raw_ch_title
            else:
                ch_title = re.sub(r"^Chương\s+\d+\s*[:—–\-]\s*", "", raw_ch_title, flags=re.IGNORECASE)
                ch_title = f"Chương {global_ch_num}: {ch_title}"

            units_out: list[dict[str, Any]] = []
            for u_idx, u in enumerate(ch.get("units") or [], start=1):
                raw_u_id = str(u.get("unit_id") or f"{ch_id}_u{u_idx:02d}")
                u_id = raw_u_id if raw_u_id not in seen_unit_ids else f"{ch_id}_{raw_u_id}"
                while u_id in seen_unit_ids:
                    u_id = f"{u_id}_{u_idx}"
                seen_unit_ids.add(u_id)
                u_title = str(u.get("title") or f"Học phần {global_ch_num}.{u_idx}").strip()

                days_out: list[dict[str, Any]] = []
                for d in u.get("days") or []:
                    global_day += 1
                    nd = dict(d)
                    old_tid = str(d.get("topic_id") or f"{mod_id}_d{global_day}")
                    new_tid = old_tid if old_tid not in seen_topic_ids else slugify_id(f"{mod_id}_{old_tid}", prefix=f"{mod_id}_d{global_day}", max_len=52)
                    sfx = 2
                    base_tid = new_tid
                    while new_tid in seen_topic_ids:
                        new_tid = f"{base_tid}_{sfx}"
                        sfx += 1
                    seen_topic_ids.add(new_tid)
                    topic_remap[(mod_id, old_tid)] = new_tid

                    # Remap prerequisites to globally valid topic_ids
                    remapped_prereqs: list[str] = []
                    for p in (d.get("prerequisites") or []):
                        ps = str(p)
                        mapped = topic_remap.get((mod_id, ps))
                        if mapped and mapped != new_tid:
                            remapped_prereqs.append(mapped)
                        elif ps in seen_topic_ids and ps != new_tid:
                            remapped_prereqs.append(ps)
                    if is_first_day_of_mod and not remapped_prereqs:
                        for pc in mod_prereq_courses:
                            anchor = course_last_topic.get(pc)
                            if anchor:
                                remapped_prereqs.append(anchor)
                                break
                    is_first_day_of_mod = False

                    nd["day"] = global_day
                    nd["topic_id"] = new_tid
                    nd["chapter_id"] = ch_id
                    nd["chapter_title"] = ch_title
                    nd["phase"] = ch_title
                    nd["unit_id"] = u_id
                    nd["unit_title"] = u_title
                    nd["prerequisites"] = remapped_prereqs
                    course_last_topic[mod_id] = new_tid
                    days_out.append(nd)

                units_out.append({
                    "unit_id": u_id,
                    "title": u_title,
                    "goal": str(u.get("goal") or ""),
                    "difficulty": str(u.get("difficulty") or "intermediate"),
                    "split_strategy": str(u.get("split_strategy") or ("component" if len(days_out) > 1 else "single")),
                    "disjoint_objectives": list(u.get("disjoint_objectives") or [x.get("in_scope") or x.get("title") for x in days_out]),
                    "days": days_out,
                })

            merged_chapters.append({
                "chapter_id": ch_id,
                "chapter_num": global_ch_num,
                "module_id": mod_id,
                "module_title": mod_title,
                "title": ch_title,
                "goal": str(ch.get("goal") or ""),
                "scope_in": list(ch.get("scope_in") or []),
                "scope_out": list(ch.get("scope_out") or []),
                "prerequisites": list(ch.get("prerequisites") or []),
                "difficulty": int(ch.get("difficulty") or 2),
                "safety_or_policy_notes": str(ch.get("safety_or_policy_notes") or ""),
                "units": units_out,
            })

        modules_meta.append({
            "module_id": mod_id,
            "module_num": mod_idx,
            "title": mod_title,
            "category": str(c_meta.get("category") or "specialized"),
            "day_start": mod_start_day,
            "day_end": global_day,
            "total_days": max(0, global_day - mod_start_day + 1),
            "chapter_count": mod_ch_count,
        })

    raw_merged = {
        "schema_version": 6,
        "course": {
            "course_id": course_id,
            "title": resolved_title,
            "domain": resolved_domain,
            "archetype": resolved_arch,
            "category": "unified_academy",
            "prerequisites_courses": [],
            "minutes_per_day": int(minutes_per_day or first_meta.get("minutes_per_day") or 60),
            "summary": summary or f"Giáo trình tổng hợp 1 thư mục gồm {len(modules_meta)} Phần · {len(merged_chapters)} Chương · {global_day} Ngày học liên tục.",
            "learning_outcomes": all_outcomes[:16],
            "hardware_notes": all_hw_notes,
        },
        "domain_profile": {
            "title": resolved_title,
            "domain": resolved_domain,
            "archetype": resolved_arch,
            "total_days": global_day,
            "persona": str((courses[0].get("domain_profile") or {}).get("persona") or "Kiến trúc sư & Giảng viên Thực Chiến"),
        },
        "coverage": [{"area": ch["title"], "required": True} for ch in merged_chapters],
        "chapters": merged_chapters,
    }
    if resolved_pedagogy:
        raw_merged["course"]["pedagogy_mode"] = resolved_pedagogy
        raw_merged["domain_profile"]["pedagogy_mode"] = resolved_pedagogy
    normalized = normalize_curriculum(raw_merged)
    normalized = build_unit_contracts(normalized)
    normalized["modules"] = modules_meta
    return normalized


def render_academy_master_index(manifest: dict[str, Any]) -> str:
    """Render a clear, clickable MASTER_INDEX.md for any generated Modular Academy."""
    courses = manifest.get("courses") or []
    total_days = sum(int(c.get("total_days") or 0) for c in courses)
    unified = manifest.get("unified_course") or {}
    lines = [
        f"# 🏛️ {manifest.get('academy_title') or 'Học viện Mô-đun AskCpl V6'}",
        "",
        f"> **Nhóm ngành:** `{manifest.get('archetype', 'general_profession')}` · "
        f"**Tổng số phần:** {len(courses)} phần · "
        f"**Tổng thời lượng:** {total_days} ngày (~1 giờ/ngày) · "
        f"**Trùng lặp xuyên phần:** {manifest.get('cross_course_duplicate_errors', 0)} lỗi đỏ",
        "",
    ]
    if unified:
        u_score = unified.get("health_score", "?")
        u_e = unified.get("audit_errors", 0)
        u_w = unified.get("audit_warnings", 0)
        lines.extend([
            "## ⭐ Bản Gộp 1 Thư Mục & 1 `index.html` Duy Nhất (Khuyên dùng)",
            "",
            f"- **File nạp vào AskCpl:** `{unified.get('v6_json', '')}` (hoặc `{unified.get('markdown_md', '')}`)",
            f"- **Quy mô:** **{unified.get('total_days', total_days)} ngày liên tục** · **{unified.get('chapters', 0)} Chương** · **{len(courses)} Phần** · Audit: **{'✅' if u_e == 0 else '🔴'} {u_score}/100 ({u_e}E/{u_w}W)**",
            "- **Lợi ích:** Chứa toàn bộ khóa học trong **duy nhất 1 thư mục** và mở **1 trang `index.html`** có sẵn **bộ lọc theo 8 Phần + thu gọn Chương + tìm kiếm/Flashcard/Glossary xuyên suốt**.",
            "",
        ])
    if manifest.get("rationale"):
        lines.extend([f"**Triết lý tổ chức:** {manifest['rationale']}", ""])
    if manifest.get("latest_trends"):
        lines.append("**Công nghệ / Chuẩn mực mới nhất 2025–2026 đã tích hợp:**")
        for tr in manifest["latest_trends"]:
            lines.append(f"- {tr}")
        lines.append("")
    if manifest.get("hardware_or_legal_notes"):
        lines.append("**Lưu ý phần cứng / an toàn / pháp lý:**")
        for note in manifest["hardware_or_legal_notes"]:
            lines.append(f"- ⚠️ {note}")
        lines.append("")

    lines.extend([
        "## Danh sách các Phần / Khóa học thành phần",
        "",
        "| # | Mã Phần | Tên Phần / Khóa học | Tiên quyết | Số ngày | Dải Day (Bản gộp) | Sức khỏe Audit | File lẻ |",
        "|---|---|---|---|---:|---|---|---|",
    ])
    day_cursor = 1
    for idx, c in enumerate(courses, start=1):
        prereqs = ", ".join(c.get("prerequisites_courses") or []) or "Không (từ số 0)"
        score = c.get("health_score", "?")
        errs = c.get("audit_errors", 0)
        warns = c.get("audit_warnings", 0)
        td = int(c.get("total_days", 0))
        d_range = f"Day {day_cursor}–{day_cursor + td - 1}" if td else "—"
        day_cursor += td
        badge = f"✅ {score}/100 ({errs}E/{warns}W)" if errs == 0 else f"🔴 {score}/100 ({errs}E/{warns}W)"
        v6_file = c.get("v6_json", "")
        toc_file = c.get("toc_md", "")
        md_file = c.get("markdown_md", "")
        links = " · ".join(
            f"`{fn}`" for fn in (v6_file, toc_file, md_file) if fn
        )
        lines.append(f"| {idx} | `{c.get('course_id')}` | **{c.get('title')}** | {prereqs} | {td} | {d_range} | {badge} | {links} |")

    lines.extend([
        "",
        "## Hướng dẫn học & Tải bài bằng AskCpl V6 (0-API Web Gemini / Grok)",
        "",
        "1. **Cách gọn nhất (1 thư mục duy nhất):** Mở `AskCpl.py` → tab **`▶️ Tải Roadmap (Auto AI)`** → chọn file bản gộp `*.v6.json` → chọn **1 thư mục xuất duy nhất** (vd `DlData`) → chạy từ Day 1 (hoặc gõ `Từ Day: 121` nếu muốn nhảy thẳng sang Phần 2 AI/LLM). Tất cả sẽ gom vào chung 1 `index.html` có sẵn bộ lọc 8 Phần & thu gọn Chương!",
        "2. **Cách tách lẻ từng khóa:** Nếu muốn xuất riêng từng phần, chọn file lẻ `k1_...v6.json`..`k8_...v6.json` và gán mỗi khóa 1 thư mục riêng.",
        "",
    ])
    return "\n".join(lines)

