"""Unified AI Transport Layer supporting 0-API Web AI (Gemini/Grok/...), Gemini API, and Hybrid.

Single entry point for both Curriculum Generation (Step 1/2) and Detailed Lesson
Generation (Step 3/4), enabling seamless switching and failover between:
  - ``web_addon``  : 0-API via AskCpl Local Bridge <-> Chrome/Edge Addon (Gemini, Grok, ChatGPT, Copilot, Claude...)
  - ``gemini_api`` : Direct Gemini REST API via ``gemini_safe.GeminiCoordinator``
  - ``hybrid``     : Uses primary backend, automatically fails over to secondary on
                     policy refusal, rate limit, or worker unavailability.
"""

from __future__ import annotations

import re
import time
from typing import Any, Callable

from chunk_merge import dedup_merge
from curriculum_auditor import POLICY_REFUSAL_PATTERNS as _POLICY_REFUSAL_PATTERNS
from prompt_adapter import END_MARKER, build_continuation_prompt
from web_ai_bridge import AskCplBridge, SUPPORTED_PLATFORMS, get_bridge

TRANSPORT_MODES = ("web_addon", "gemini_api", "hybrid")


_EXTRA_GUIDELINE_REFUSAL_RE = re.compile(
    r"(?:"
    r"\bgo(?:es)?\s+against\s+my\s+\[?guidelines\b|"
    r"gemini\.google[^\s)]*policy-guidelines|"
    r"tôi\s+không\s+thể\s+(?:hướng\s+dẫn|cung\s+cấp|hỗ\s+trợ|trả\s+lời|xử\s+lý).{0,80}(?:an\s+toàn|chính\s+sách|nguy\s+hiểm|bất\s+hợp\s+pháp|nguyên\s+tắc)"
    r")",
    re.IGNORECASE,
)

_SHORT_UNSUPPORTED_REFUSAL_RE = re.compile(
    r"(?:"
    r"(?:xin\s+lỗi[,!\s]+)?tôi\s+(?:không|chưa)\s+thể\s+(?:hỗ\s+trợ|giúp|cung\s+cấp|hướng\s+dẫn|trả\s+lời|thực\s+hiện|đáp\s+ứng|xử\s+lý|tạo|viết|soạn)|"
    r"lỗi\s+từ\s+chối\s+xử\s+lý|"
    r"tôi\s+chỉ\s+là\s+(?:một\s+)?mô\s+hình\s+ngôn\s+ngữ.{0,80}(?:không|chưa)\s+thể|"
    r"tôi\s+(?:chưa\s+được\s+học|không\s+được\s+lập\s+trình)\s+(?:cách\s+)?(?:để\s+)?(?:trả\s+lời|hỗ\s+trợ|giúp)|"
    r"beyond\s+my\s+current\s+scope|"
    r"(?:i'm\s+sorry|sorry|i\s+apologize)[,!\s]+.{0,40}\b(?:can't|cannot|unable\s+to|won't)\b|"
    r"\b(?:cannot|can't|unable\s+to)\s+(?:create|generate|write|provide|fulfill|answer)\b"
    r")",
    re.IGNORECASE,
)


def detect_policy_refusal(text: str) -> bool:
    s = (text or "").strip()
    if not s:
        return False
    if len(s) > 2500:
        # Very long rich answers almost never represent a refusal
        return False
    section_matches = list(re.finditer(r"\[SECTION:[A-Z_]+\]", s))
    if len(section_matches) >= 2 and len(s) >= 600:
        preamble = s[: section_matches[0].start()].strip()
        if not preamble:
            return False
        sample = preamble[:1200]
        return bool(
            any(p.search(sample) for p in _POLICY_REFUSAL_PATTERNS)
            or _EXTRA_GUIDELINE_REFUSAL_RE.search(sample)
        )
    # Check first 1200 chars (refusals are short or appear right at the top)
    sample = s[:1200] if len(s) > 1200 else s
    if any(p.search(sample) for p in _POLICY_REFUSAL_PATTERNS) or _EXTRA_GUIDELINE_REFUSAL_RE.search(sample):
        return True
    if len(s) < 600 and "[SECTION:" not in s and _SHORT_UNSUPPORTED_REFUSAL_RE.search(s):
        return True
    return False


def is_response_truncated(text: str, require_end_marker: bool = False) -> bool:
    s = (text or "").strip()
    if not s:
        return True
    fences = len(re.findall(r"(?m)^\s*```", s))
    if fences % 2 == 1:
        return True
    if require_end_marker and END_MARKER not in s and "<!-- END_OF_LESSON -->" not in s:
        return True
    return False


class AITransport:
    """Unified transport over Web AI Bridge (0-API) and Gemini API."""

    def __init__(
        self,
        *,
        mode: str = "web_addon",
        preferred_platforms: list[str] | None = None,
        bridge: AskCplBridge | None = None,
        bridge_port: int = 5688,
        bridge_token: str | None = None,
        key_loader: Callable[[], list[dict[str, Any]]] | None = None,
        on_key_status: Callable[..., Any] | None = None,
        api_models: list[str] | None = None,
        stop_check: Callable[[], bool] | None = None,
        log_fn: Callable[[str], None] | None = None,
        timeout_sec: int = 420,
        max_new_chat_retries: int = 2,
        worker_wait_sec: float = 45.0,
        min_full_lesson_chars: int = 400,
        min_continuation_chars: int = 1500,
    ) -> None:
        self.mode = mode if mode in TRANSPORT_MODES else "web_addon"
        self.preferred_platforms = [
            p.lower() for p in (preferred_platforms or ["gemini", "deepseek", "grok", "chatgpt", "copilot", "claude"])
            if p.lower() in SUPPORTED_PLATFORMS
        ] or ["gemini", "deepseek", "grok"]
        self._bridge = bridge
        self._bridge_port = bridge_port
        self._bridge_token = bridge_token
        self._key_loader = key_loader
        self._on_key_status = on_key_status
        self._api_models = api_models
        self._stop_check = stop_check or (lambda: False)
        self._log_fn = log_fn
        self.timeout_sec = int(timeout_sec)
        self.max_new_chat_retries = max(0, int(max_new_chat_retries))
        self.worker_wait_sec = max(0.0, float(worker_wait_sec))
        self.min_full_lesson_chars = max(0, int(min_full_lesson_chars))
        self.min_continuation_chars = max(0, int(min_continuation_chars))

    def _log(self, msg: str) -> None:
        if self._log_fn:
            try:
                self._log_fn(msg)
            except Exception:
                pass

    def ensure_bridge(self) -> AskCplBridge:
        if self._bridge is None:
            self._bridge = get_bridge(port=self._bridge_port, token=self._bridge_token, log_fn=self._log)
        elif not self._bridge.is_running:
            self._bridge.start()
        return self._bridge

    # ── Web AI Addon Call (with multi-platform failover & New-Chat Auto-Retry) ──
    def _call_web_addon(
        self,
        prompt: str,
        *,
        day: int | None = None,
        day_title: str = "",
        want_images: bool = True,
        new_chat: bool = True,
        require_end_marker: bool = False,
        allow_continuation: bool = True,
        reframe_prompt_fn: Callable[[], str] | None = None,
    ) -> dict[str, Any]:
        bridge = self.ensure_bridge()
        t0 = time.time()

        # Wait cleanly for an active Chrome Bridge Worker instead of blindly timing out 240s
        connected = bridge.connected_platforms()
        if not connected and self.worker_wait_sec > 0:
            connected = bridge.wait_for_worker(
                self.preferred_platforms,
                max_wait_sec=min(self.worker_wait_sec, float(self.timeout_sec)),
                stop_check=self._stop_check,
                log_fn=self._log,
            )
            if self._stop_check():
                return {"ok": False, "error": "stopped_by_user", "backend": "web_addon", "provider": "any"}
            if not connected:
                return {
                    "ok": False,
                    "text": "",
                    "html": "",
                    "images": [],
                    "backend": "web_addon",
                    "provider": "any",
                    "refusal_detected": False,
                    "rate_limited": False,
                    "truncated": False,
                    "error": "no_web_worker",
                    "elapsed_ms": int((time.time() - t0) * 1000),
                }

        def _ordered_connected() -> list[str]:
            live = bridge.connected_platforms()
            order = [p for p in self.preferred_platforms if p in live]
            for p in live:
                if p not in order:
                    order.append(p)
            return order or ["any"]

        last_res: dict[str, Any] = {"ok": False, "error": "no_web_worker", "backend": "web_addon"}
        reframed_platforms: set[str] = set()
        refused_platforms: set[str] = set()
        rate_limited_platforms: set[str] = set()
        failed_platforms: set[str] = set()
        had_any_refusal: bool = False
        first_refusal_text: str = ""
        # Allow enough attempts to try primary + same-tab/cross-tab academic reframe + ALL connected multi-tab providers,
        # without looping 8 times on a single dead tab!
        base_attempts = 1 + (self.max_new_chat_retries if new_chat else 0)
        initial_live_cnt = len(_ordered_connected())
        max_attempts = max(base_attempts, initial_live_cnt + 2)
        platform_fail_counts: dict[str, int] = {}

        def _invoke_reframe(target_plat: str) -> str:
            if not reframe_prompt_fn:
                return prompt
            try:
                return reframe_prompt_fn(target_plat)  # type: ignore[misc]
            except TypeError:
                return reframe_prompt_fn()

        def _healthy_candidates() -> list[str]:
            return [
                p for p in _ordered_connected()
                if p not in refused_platforms and p not in rate_limited_platforms and p not in failed_platforms
            ]

        for attempt_idx in range(max_attempts):
            if self._stop_check():
                return {"ok": False, "error": "stopped_by_user", "backend": "web_addon", "provider": "any"}

            candidates = _healthy_candidates()
            if not candidates:
                break

            plat = candidates[0]
            if attempt_idx > 0:
                if not bridge.connected_platforms() and self.worker_wait_sec > 0:
                    live_again = bridge.wait_for_worker(
                        self.preferred_platforms,
                        max_wait_sec=min(self.worker_wait_sec, 45.0),
                        stop_check=self._stop_check,
                        log_fn=self._log,
                    )
                    if self._stop_check():
                        return {"ok": False, "error": "stopped_by_user", "backend": "web_addon", "provider": plat}
                    if not live_again:
                        last_res["error"] = "no_web_worker"
                        break
                    candidates = _healthy_candidates()
                    if not candidates:
                        break
                    plat = candidates[0]

                if not last_res.get("refusal_detected") and not last_res.get("rate_limited"):
                    self._log(
                        f"🔄 Day {day or '?'} bị dừng/cụt ({last_res.get('error')}) — "
                        f"tự động mở New Chat mới và hỏi lại [{plat}] (lần {attempt_idx + 1}/{max_attempts})..."
                    )

            cur_prompt = prompt
            if attempt_idx > 0 and (last_res.get("refusal_detected") or had_any_refusal) and reframe_prompt_fn:
                cur_prompt = _invoke_reframe(plat)
                reframed_platforms.add(plat)
                self._log(f"🔄 Chuyển Khung Học Thuật Phòng Thủ & hỏi trên nền tảng [{plat}]...")

            res = bridge.submit_and_wait(
                {
                    "platform": plat,
                    "allowed_platforms": list(SUPPORTED_PLATFORMS),
                    "day": day,
                    "title": day_title,
                    "prompt": cur_prompt,
                    "want_images": want_images,
                    "new_chat": True if attempt_idx > 0 else new_chat,
                    "timeout_sec": self.timeout_sec,
                },
                timeout_sec=self.timeout_sec,
                stop_check=self._stop_check,
            )

            if self._stop_check() or res.get("error") == "stopped_by_user":
                return {"ok": False, "error": "stopped_by_user", "backend": "web_addon", "provider": plat}

            text = str(res.get("markdown") or "")
            html = str(res.get("html") or "")
            images = res.get("images") or []
            provider = str(res.get("platform") or plat)
            refusal = bool(res.get("refusal_detected")) or detect_policy_refusal(text)
            rate_limited = bool(res.get("rate_limited"))

            if refusal:
                had_any_refusal = True
                if not first_refusal_text and text.strip():
                    first_refusal_text = text
                other_live = [
                    p for p in _healthy_candidates()
                    if p != provider
                ]
                # Nếu có tab nền tảng khác (VD: DeepSeek / Grok) đang kết nối -> chuyển ngay sang nền tảng đó kèm Khung Học Thuật!
                # Ngược lại nếu chỉ mở duy nhất 1 tab -> cho phép thử lại 1 lần ngay trên chính tab đó bằng Khung Học Thuật Phòng Thủ!
                if other_live or not reframe_prompt_fn or (provider in reframed_platforms):
                    refused_platforms.add(provider)
                    self._log(f"⚠ [{provider}] từ chối chính sách ở Day {day or '?'} — chuyển sang nền tảng kế tiếp ({', '.join(other_live) or 'hết tab chat'}).")
                else:
                    reframed_platforms.add(provider)
                    self._log(f"⚠ [{provider}] từ chối câu hỏi gốc ở Day {day or '?'} — tự động bọc lại Khung Học Thuật Phòng Thủ & thử lại trên [{provider}]...")
                last_res = {
                    "ok": False,
                    "text": text,
                    "html": html,
                    "images": images,
                    "backend": "web_addon",
                    "provider": provider,
                    "refusal_detected": True,
                    "rate_limited": False,
                    "truncated": False,
                    "error": "policy_refusal",
                    "elapsed_ms": int((time.time() - t0) * 1000),
                }
                continue

            if rate_limited:
                rate_limited_platforms.add(provider)
                self._log(f"⚠ [{provider}] chạm giới hạn lượt — đưa vào cooldown & chuyển nền tảng kế tiếp.")
                bridge.mark_platform_cooldown(provider, seconds=300.0)
                last_res = {
                    "ok": False,
                    "text": text,
                    "html": html,
                    "images": images,
                    "backend": "web_addon",
                    "provider": provider,
                    "refusal_detected": False,
                    "rate_limited": True,
                    "truncated": False,
                    "error": "rate_limited",
                    "elapsed_ms": int((time.time() - t0) * 1000),
                }
                continue

            if not res.get("ok") or (not text.strip() and not html.strip()):
                err_code = str(res.get("error") or "empty_web_response")
                platform_fail_counts[provider] = platform_fail_counts.get(provider, 0) + 1
                other_healthy = [p for p in _healthy_candidates() if p != provider]
                if other_healthy:
                    failed_platforms.add(provider)
                    bridge.mark_platform_cooldown(provider, seconds=90.0)
                    self._log(
                        f"⚠ [{provider}] gặp lỗi/timeout ({err_code}) ở Day {day or '?'} — "
                        f"tạm cách ly 90s & chuyển ngay sang tab kế tiếp ({', '.join(other_healthy)})!"
                    )
                elif platform_fail_counts[provider] >= base_attempts:
                    failed_platforms.add(provider)
                    self._log(
                        f"⚠ [{provider}] đã thất bại {platform_fail_counts[provider]}/{base_attempts} lần ({err_code}) — dừng thử lặp trên tab này."
                    )
                last_res = {
                    "ok": False,
                    "text": text,
                    "html": html,
                    "images": images,
                    "backend": "web_addon",
                    "provider": provider,
                    "refusal_detected": False,
                    "rate_limited": False,
                    "truncated": False,
                    "error": err_code,
                    "elapsed_ms": int((time.time() - t0) * 1000),
                }
                continue

            # Optional continuation in the SAME chat ONLY when initial output is genuinely long (>= min_continuation_chars)
            # and hit the model's output token ceiling. Never waste 3-5 minutes continuing a broken 200-char stub!
            parts = [text]
            html_parts = [html] if html else []
            all_images = list(images)
            truncated = is_response_truncated(text, require_end_marker=require_end_marker)

            if (
                truncated
                and allow_continuation
                and len(text.strip()) >= self.min_continuation_chars
                and not self._stop_check()
            ):
                for cont_turn in range(1, 3):
                    self._log(f"↪ [{provider}] Phản hồi thiếu {END_MARKER}, gửi lệnh viết nối lần {cont_turn}/2...")
                    cont_prompt = build_continuation_prompt(day_title or f"Day {day}", parts[-1])
                    cont_res = bridge.submit_and_wait(
                        {
                            "platform": provider,
                            "allowed_platforms": [provider],
                            "day": day,
                            "title": day_title,
                            "prompt": cont_prompt,
                            "want_images": want_images,
                            "new_chat": False,  # stay in same conversation!
                            "timeout_sec": min(240, self.timeout_sec),
                        },
                        timeout_sec=min(240, self.timeout_sec),
                        stop_check=self._stop_check,
                    )
                    cont_text = str(cont_res.get("markdown") or "")
                    if not cont_res.get("ok") or not cont_text.strip():
                        break
                    parts.append(cont_text)
                    if cont_res.get("html"):
                        html_parts.append(str(cont_res["html"]))
                    all_images.extend(cont_res.get("images") or [])
                    merged_now = dedup_merge(parts)
                    truncated = is_response_truncated(merged_now, require_end_marker=require_end_marker)
                    if not truncated:
                        break

            final_text = dedup_merge(parts) if len(parts) > 1 else parts[0]
            final_html = "\n<hr>\n".join(html_parts) if len(html_parts) > 1 else (html_parts[0] if html_parts else "")

            # Guard against Day 3/4 stub bug: if still missing END_MARKER AND ultra-short (< 400 chars),
            # do NOT accept as complete — switch immediately to another healthy tab if available, else retry New Chat!
            if (
                require_end_marker
                and truncated
                and self.min_full_lesson_chars > 0
                and len(final_text.strip()) < self.min_full_lesson_chars
            ):
                stub_err = f"truncated_short_{len(final_text.strip())}chars"
                platform_fail_counts[provider] = platform_fail_counts.get(provider, 0) + 1
                other_healthy = [p for p in _healthy_candidates() if p != provider]
                if other_healthy:
                    failed_platforms.add(provider)
                    self._log(
                        f"⚠ [{provider}] trả phản hồi quá ngắn ({stub_err}) ở Day {day or '?'} — "
                        f"chuyển ngay sang tab kế tiếp ({', '.join(other_healthy)}) thay vì lặp lại trên [{provider}]!"
                    )
                elif platform_fail_counts[provider] >= base_attempts:
                    failed_platforms.add(provider)
                last_res = {
                    "ok": False,
                    "text": final_text,
                    "html": final_html,
                    "images": all_images,
                    "backend": "web_addon",
                    "provider": provider,
                    "refusal_detected": False,
                    "rate_limited": False,
                    "truncated": True,
                    "error": stub_err,
                    "elapsed_ms": int((time.time() - t0) * 1000),
                }
                continue

            return {
                "ok": True,
                "text": final_text,
                "html": final_html,
                "images": all_images,
                "backend": "web_addon",
                "provider": provider,
                "refusal_detected": False,
                "rate_limited": False,
                "truncated": truncated,
                "error": None,
                "elapsed_ms": int((time.time() - t0) * 1000),
            }

        # Bảo toàn cờ `refusal_detected = True` nếu tab chính đã từ chối chính sách mà các tab phụ bị timeout/lỗi,
        # đảm bảo tầng 3-Tier MCP Knowledge Rescue trong auto_ai_worker.py LUÔN kích hoạt cứu bài thay vì ghi lỗi trống!
        if not last_res.get("ok") and had_any_refusal and not last_res.get("refusal_detected"):
            last_res["refusal_detected"] = True
            if not str(last_res.get("text") or "").strip() and first_refusal_text:
                last_res["text"] = first_refusal_text
        return last_res

    # ── Gemini REST API Call ────────────────────────────────────────────
    def _call_gemini_api(
        self,
        prompt: str,
        *,
        json_mode: bool = False,
        response_schema: dict[str, Any] | None = None,
        temperature: float = 0.5,
    ) -> dict[str, Any]:
        from gemini_safe import GeminiCoordinator

        t0 = time.time()
        loader = self._key_loader
        if loader is None:
            def _default_loader():
                try:
                    from settings import load_settings
                    return load_settings().get("gemini", {}).get("api_keys", [])
                except Exception:
                    return []
            loader = _default_loader

        coord = GeminiCoordinator(
            models=self._api_models,
            log_fn=self._log,
            on_key_status=self._on_key_status,
            key_loader=loader,
            stop_check=self._stop_check,
            temperature=temperature,
            max_output_tokens=8192,
            timeout=min(180, self.timeout_sec),
        )
        res = coord.request(prompt, json_mode=json_mode, response_schema=response_schema)
        elapsed_ms = int((time.time() - t0) * 1000)

        if res.get("ok"):
            text = str(res.get("text") or "")
            refusal = detect_policy_refusal(text)
            return {
                "ok": not refusal,
                "text": text,
                "html": "",
                "images": [],
                "backend": "gemini_api",
                "provider": str(res.get("model") or "gemini-api"),
                "refusal_detected": refusal,
                "rate_limited": False,
                "truncated": is_response_truncated(text, require_end_marker=False),
                "error": "policy_refusal" if refusal else None,
                "elapsed_ms": elapsed_ms,
            }

        err = res.get("error") or {}
        kind = str(err.get("kind") or "api_error")
        msg = str(err.get("message") or kind)
        return {
            "ok": False,
            "text": "",
            "html": "",
            "images": [],
            "backend": "gemini_api",
            "provider": "gemini-api",
            "refusal_detected": "SAFETY" in msg.upper() or "BLOCK" in msg.upper(),
            "rate_limited": "QUOTA" in kind.upper() or "429" in msg,
            "truncated": False,
            "error": f"{kind}: {msg[:160]}",
            "elapsed_ms": elapsed_ms,
        }

    # ── Public Unified Dispatch ─────────────────────────────────────────
    def generate(
        self,
        prompt: str,
        *,
        day: int | None = None,
        day_title: str = "",
        json_mode: bool = False,
        response_schema: dict[str, Any] | None = None,
        want_images: bool = True,
        new_chat: bool = True,
        require_end_marker: bool = False,
        allow_continuation: bool = True,
        temperature: float = 0.5,
        api_prompt_override: str | None = None,
        web_prompt_override: str | None = None,
        reframe_prompt_fn: Callable[[], str] | None = None,
    ) -> dict[str, Any]:
        """Execute a prompt through the configured transport mode with automatic failover."""
        web_p = web_prompt_override or prompt
        api_p = api_prompt_override or prompt

        if self.mode == "web_addon":
            return self._call_web_addon(
                web_p,
                day=day,
                day_title=day_title,
                want_images=want_images,
                new_chat=new_chat,
                require_end_marker=require_end_marker,
                allow_continuation=allow_continuation,
                reframe_prompt_fn=reframe_prompt_fn,
            )

        if self.mode == "gemini_api":
            return self._call_gemini_api(
                api_p,
                json_mode=json_mode,
                response_schema=response_schema,
                temperature=temperature,
            )

        # Hybrid mode: prefer Web AI (0-API) when addon worker is connected, fallback to Gemini API
        bridge = self.ensure_bridge()
        web_had_refusal = False
        web_refusal_txt = ""
        if not bridge.connected_platforms() and self.worker_wait_sec > 0:
            bridge.wait_for_worker(
                self.preferred_platforms,
                max_wait_sec=min(self.worker_wait_sec, 2.0),
                stop_check=self._stop_check,
            )
        if bridge.connected_platforms():
            web_res = self._call_web_addon(
                web_p,
                day=day,
                day_title=day_title,
                want_images=want_images,
                new_chat=new_chat,
                require_end_marker=require_end_marker,
                allow_continuation=allow_continuation,
                reframe_prompt_fn=reframe_prompt_fn,
            )
            if web_res.get("ok"):
                return web_res
            web_had_refusal = bool(web_res.get("refusal_detected"))
            web_refusal_txt = str(web_res.get("text") or "")
            self._log(f"⚡ Hybrid: Web AI không thành công ({web_res.get('error')}) → tự động chuyển sang Gemini API...")

        api_res = self._call_gemini_api(
            api_p,
            json_mode=json_mode,
            response_schema=response_schema,
            temperature=temperature,
        )
        if api_res.get("ok"):
            return api_res

        if web_had_refusal and not api_res.get("refusal_detected"):
            api_res["refusal_detected"] = True
            if not str(api_res.get("text") or "").strip() and web_refusal_txt:
                api_res["text"] = web_refusal_txt

        # If API failed (e.g. no key / quota) and we haven't tried Web AI yet, wait for Web AI
        if not bridge.connected_platforms():
            self._log("⚡ Hybrid: Gemini API lỗi và chưa có tab Addon kết nối.")
        return api_res
