"""Zero-Werkzeug Ultra-Light Local HTTP Bridge (127.0.0.1) connecting AskCpl <-> Browser Addon.

Uses Python's built-in `http.server.ThreadingHTTPServer` with bounded 64 KB chunked reads
instead of Flask/Werkzeug — completely eliminating Werkzeug's `self.rfile.read(10_000_000)`
10 MB socket-drain `MemoryError` and saving ~40 MB of baseline RAM on 8 GB machines.

Security:
  - Always binds to 127.0.0.1 only (never 0.0.0.0 / LAN).
  - Requires header `X-AskCpl-Bridge` matching session/configured token on all
    control & data endpoints (`/api/bridge/health` returns status only, never the token).
"""

from __future__ import annotations

import json
import secrets
import sys
import threading
import time
import uuid
from collections import deque
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
DEFAULT_PORT = 5688  # Separate from AskCpl exercise_server (5678) and VocabularyApp (5690)
TOKEN_HEADER = "X-AskCpl-Bridge"
MAX_CONTENT_LENGTH = 20 * 1024 * 1024  # 20 MB ceiling, read in tiny 64 KB chunks
READ_CHUNK_BYTES = 65536
WORKER_TTL_SECONDS = 95.0

SUPPORTED_PLATFORMS = (
    "gemini",
    "aistudio",
    "qwen",
    "grok",
    "chatgpt",
    "copilot",
    "claude",
    "perplexity",
    "deepseek",
)


def _now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")


class _QuietThreadingHTTPServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def handle_error(self, request, client_address) -> None:
        exc = sys.exc_info()[1]
        if isinstance(exc, (ConnectionResetError, ConnectionAbortedError, BrokenPipeError, TimeoutError, OSError)):
            return
        super().handle_error(request, client_address)


class AskCplBridge:
    """Thread-safe, ultra-low-RAM local HTTP job queue bridge for 0-API Web AI automation."""

    def __init__(
        self,
        port: int = DEFAULT_PORT,
        token: str | None = None,
        log_fn=None,
    ) -> None:
        self.port = DEFAULT_PORT if port is None else int(port)
        self.token = (token or "").strip() or secrets.token_hex(16)
        self._log_fn = log_fn
        self._lock = threading.RLock()
        self._queue_cond = threading.Condition(self._lock)
        self._pending: deque[dict[str, Any]] = deque()
        self._inflight: dict[str, dict[str, Any]] = {}
        self._cancelled_jobs: deque[str] = deque(maxlen=256)
        self._results: dict[str, dict[str, Any]] = {}
        self._events: dict[str, threading.Event] = {}
        self._workers: dict[str, dict[str, Any]] = {}
        self._cooldowns: dict[str, float] = {}
        self._reload_platforms: set[str] = set()
        self._low_memory = False
        self._throttle_level = 0
        self._discard_idle_tabs_pending = False
        self._stats = {
            "state": "idle",
            "requested": 0,
            "ok": 0,
            "failed": 0,
            "refusals": 0,
            "images": 0,
            "last_error": None,
            "last_result_at": None,
        }
        self._server: _QuietThreadingHTTPServer | None = None
        self._thread: threading.Thread | None = None
        self._running = False

    def _log(self, msg: str) -> None:
        if self._log_fn:
            try:
                self._log_fn(msg)
            except Exception:
                pass

    # ── Memory Pressure Signaling to Browser Addon ──────────────────────
    def set_memory_pressure(
        self,
        low_memory: bool,
        discard_idle_tabs: bool = False,
        throttle_level: int | None = None,
    ) -> None:
        with self._lock:
            self._low_memory = bool(low_memory)
            if throttle_level is not None:
                self._throttle_level = max(0, min(3, int(throttle_level)))
            else:
                self._throttle_level = 2 if self._low_memory else 0
            if discard_idle_tabs:
                self._discard_idle_tabs_pending = True

    def _consume_discard_tabs_flag(self) -> bool:
        with self._lock:
            if self._discard_idle_tabs_pending:
                self._discard_idle_tabs_pending = False
                return True
            return False

    # ── Worker & Platform Health ────────────────────────────────────────
    def record_heartbeat(
        self,
        worker_id: str,
        platform: str,
        *,
        tab_url: str = "",
        job_id: str | None = None,
        tab_hidden: bool = False,
        chars_so_far: int = 0,
        generating: bool = False,
    ) -> dict[str, Any]:
        wid = str(worker_id or "").strip() or f"w_{uuid.uuid4().hex[:8]}"
        plat = str(platform or "unknown").strip().lower()
        now = time.time()
        with self._lock:
            prev = self._workers.get(wid) or {}
            self._workers[wid] = {
                "platform": plat if plat != "unknown" else prev.get("platform", "unknown"),
                "tab_url": str(tab_url or prev.get("tab_url") or "")[:200],
                "last_seen": now,
                "job_id": job_id,
                "tab_hidden": bool(tab_hidden),
                "chars_so_far": int(chars_so_far or 0),
                "generating": bool(generating),
            }
            cancel_current = False
            if job_id:
                if job_id in self._inflight:
                    self._inflight[job_id]["last_heartbeat"] = now
                    self._inflight[job_id]["chars_so_far"] = int(chars_so_far or 0)
                    self._inflight[job_id]["tab_hidden"] = bool(tab_hidden)
                    self._inflight[job_id]["generating"] = bool(generating)
                else:
                    cancel_current = True
            res_info = dict(self._workers[wid])
            res_info["cancel_current"] = cancel_current
            eff_plat = res_info.get("platform", plat)
            res_info["force_reload"] = self._consume_reload_flag(eff_plat)
            res_info["low_memory"] = self._low_memory
            res_info["throttle_level"] = self._throttle_level
            res_info["discard_idle_tabs"] = self._consume_discard_tabs_flag()
            return res_info

    def requeue_worker_inflight(self, worker_id: str, platform: str) -> int:
        """Reclaim orphaned inflight job when the same tab reloads OR when tab-swap recycling creates a new worker_id on the same platform."""
        wid = str(worker_id or "").strip()
        plat = str(platform or "").strip().lower()
        if not wid:
            return 0
        now = time.time()
        requeued = 0
        with self._queue_cond:
            for jid, info in list(self._inflight.items()):
                if jid not in self._events:
                    continue
                old_wid = str(info.get("worker_id") or "")
                same_worker = (old_wid == wid)
                replaced_same_plat = False
                if not same_worker and plat and plat not in ("unknown", "any") and str(info.get("platform") or "").lower() == plat:
                    old_hb = float(info.get("last_heartbeat") or 0.0)
                    old_gen = bool(info.get("generating", False))
                    old_seen = float((self._workers.get(old_wid) or {}).get("last_seen") or 0.0)
                    # Nếu tab cũ trên cùng nền tảng chưa từng stream chữ (vừa reload đầu bài) hoặc đã ngừng heartbeat >= 2s -> thu hồi ngay!
                    if (not old_gen and old_hb == 0.0) or (now - max(old_hb, old_seen)) >= 2.0:
                        replaced_same_plat = True
                        self._workers.pop(old_wid, None)
                if same_worker or replaced_same_plat:
                    orig_job = info.get("job")
                    requeue_cnt = int(info.get("_requeue_count") or 0)
                    if isinstance(orig_job, dict) and requeue_cnt < 2:
                        del self._inflight[jid]
                        restored = dict(orig_job)
                        restored["_requeue_count"] = requeue_cnt + 1
                        self._pending.appendleft(restored)
                        requeued += 1
            if requeued > 0:
                self._stats["state"] = "queued"
                self._queue_cond.notify_all()
        return requeued

    def request_worker_reload(self, platform: str | None = None) -> list[str]:
        """Signal connected worker tab(s) to cleanly reload their account-preserving URL and auto-reconnect."""
        with self._queue_cond:
            if platform and platform != "any":
                targets = [platform.strip().lower()]
            else:
                targets = sorted({str(w.get("platform") or "").lower() for w in self._workers.values() if w.get("platform")})
            for t in targets:
                if t:
                    self._reload_platforms.add(t)
            if targets:
                self._queue_cond.notify_all()
            return targets

    def _consume_reload_flag(self, platform: str) -> bool:
        p = (platform or "").strip().lower()
        if not p:
            return False
        with self._lock:
            if p in self._reload_platforms:
                self._reload_platforms.discard(p)
                return True
            return False

    def active_workers(self) -> list[dict[str, Any]]:
        now = time.time()
        with self._lock:
            alive = {
                wid: info
                for wid, info in self._workers.items()
                if (now - float(info.get("last_seen", 0))) <= WORKER_TTL_SECONDS
            }
            self._workers = alive
            return [
                {
                    "worker_id": wid,
                    "platform": info.get("platform", "unknown"),
                    "tab_url": info.get("tab_url", ""),
                    "tab_hidden": bool(info.get("tab_hidden", False)),
                    "chars_so_far": int(info.get("chars_so_far", 0)),
                    "cooldown_remaining": max(0, int(self._cooldowns.get(info.get("platform", ""), 0) - now)),
                }
                for wid, info in alive.items()
            ]

    def connected_platforms(self) -> list[str]:
        now = time.time()
        seen: list[str] = []
        for w in self.active_workers():
            p = str(w.get("platform") or "").lower()
            if p and p not in seen and now >= self._cooldowns.get(p, 0):
                seen.append(p)
        return seen

    def wait_for_worker(
        self,
        preferred_platforms: list[str] | None = None,
        *,
        max_wait_sec: float = 60.0,
        stop_check=None,
        log_fn=None,
    ) -> list[str]:
        pref = [str(p).lower() for p in (preferred_platforms or []) if p]
        connected = self.connected_platforms()
        if connected:
            return connected
        if max_wait_sec <= 0:
            return []

        deadline = time.time() + float(max_wait_sec)
        last_log = 0.0
        while time.time() < deadline:
            if stop_check and stop_check():
                return []
            connected = self.connected_platforms()
            if connected:
                if pref:
                    return [p for p in pref if p in connected] + [p for p in connected if p not in pref]
                return connected
            now = time.time()
            if log_fn and (now - last_log) >= 20.0:
                rem = max(1, int(deadline - now))
                try:
                    log_fn(f"⏳ Đang chờ tab Chrome Bridge Worker kết nối (còn tối đa {rem}s) — hãy mở tab Gemini/Grok và bật Bridge Worker...")
                except Exception:
                    pass
                last_log = now
            time.sleep(0.5)
        return self.connected_platforms()

    def mark_platform_cooldown(self, platform: str, seconds: float = 180.0) -> None:
        if not platform:
            return
        with self._lock:
            self._cooldowns[platform.lower()] = time.time() + max(10.0, float(seconds))

    def clear_cooldowns(self) -> None:
        with self._lock:
            self._cooldowns.clear()

    # ── Job Queue Operations ────────────────────────────────────────────
    def push_job(self, job: dict[str, Any]) -> str:
        job_id = str(job.get("job_id") or f"job_{uuid.uuid4().hex[:12]}")
        payload = dict(job)
        payload["job_id"] = job_id
        payload.setdefault("platform", "any")
        payload.setdefault("allowed_platforms", list(SUPPORTED_PLATFORMS))
        payload.setdefault("want_images", True)
        payload.setdefault("new_chat", True)
        payload.setdefault("timeout_sec", 420)
        payload["created_at"] = time.time()

        ev = threading.Event()
        with self._queue_cond:
            self._events[job_id] = ev
            self._pending.append(payload)
            self._stats["state"] = "queued"
            self._queue_cond.notify_all()
        return job_id

    def submit_and_wait(
        self,
        job: dict[str, Any],
        timeout_sec: float = 420.0,
        stop_check=None,
        pickup_timeout_sec: float = 25.0,
    ) -> dict[str, Any]:
        job_id = self.push_job(job)
        req_plat = str(job.get("platform") or "any").strip().lower()
        with self._lock:
            ev = self._events[job_id]

        t_start = time.time()
        base_timeout = max(5.0, float(timeout_sec))
        eff_pickup_timeout = min(base_timeout, max(3.0, float(pickup_timeout_sec)))
        deadline = t_start + base_timeout
        hard_deadline = t_start + (max(base_timeout * 2.0, 600.0) if base_timeout >= 45.0 else base_timeout * 2.0)
        max_chars_seen = 0

        while time.time() < deadline:
            if stop_check and stop_check():
                self.cancel_job(job_id)
                return {
                    "ok": False,
                    "job_id": job_id,
                    "status": "stopped",
                    "error": "stopped_by_user",
                }
            if ev.wait(timeout=0.5):
                with self._lock:
                    res = self._results.pop(job_id, None)
                    self._events.pop(job_id, None)
                    self._inflight.pop(job_id, None)
                if res is not None:
                    return res
                break

            now = time.time()
            unclaimed_timed_out = False
            with self._lock:
                inflight_info = self._inflight.get(job_id)
                if inflight_info:
                    hb_ts = float(inflight_info.get("last_heartbeat") or 0.0)
                    cur_chars = int(inflight_info.get("chars_so_far") or 0)
                    is_gen = bool(inflight_info.get("generating", False))
                    if hb_ts > 0 and (now - hb_ts) <= 25.0 and (is_gen or cur_chars > max_chars_seen):
                        if cur_chars > max_chars_seen:
                            max_chars_seen = cur_chars
                        lease = min(base_timeout, 95.0)
                        deadline = min(hard_deadline, max(deadline, now + lease))
                elif (now - t_start) >= eff_pickup_timeout and job_id not in self._results:
                    still_pending = any(j.get("job_id") == job_id for j in self._pending)
                    if still_pending:
                        unclaimed_timed_out = True
                        # Nếu tab mục tiêu đã bị Chrome ngủ đông/discard lúc thiếu RAM nên không kéo job sau 25s -> dọn khỏi _workers ngay!
                        if req_plat and req_plat != "any":
                            for wid_k in [
                                k for k, w in self._workers.items()
                                if str(w.get("platform") or "").lower() == req_plat and float(w.get("last_seen") or 0.0) < (now - 8.0)
                            ]:
                                self._workers.pop(wid_k, None)

            if unclaimed_timed_out:
                self.cancel_job(job_id)
                return {
                    "ok": False,
                    "job_id": job_id,
                    "status": "timeout",
                    "platform": req_plat if req_plat != "any" else "",
                    "error": f"worker_unresponsive_pickup_{int(now - t_start)}s",
                }

        self.cancel_job(job_id)
        return {
            "ok": False,
            "job_id": job_id,
            "status": "timeout",
            "error": f"addon_timeout_{int(time.time() - t_start)}s",
        }

    def _prune_stale_results_locked(self) -> None:
        now = time.time()
        expired = [
            jid for jid, res in self._results.items()
            if jid not in self._events and (now - float(res.get("_recorded_at", now))) > 300.0
        ]
        for jid in expired:
            self._results.pop(jid, None)
        while len(self._results) > 200:
            oldest_key = next(iter(self._results))
            if oldest_key in self._events:
                break
            self._results.pop(oldest_key, None)

    def cancel_job(self, job_id: str) -> None:
        with self._queue_cond:
            self._cancelled_jobs.append(str(job_id))
            self._pending = deque(j for j in self._pending if j.get("job_id") != job_id)
            self._inflight.pop(job_id, None)
            self._results.pop(job_id, None)
            ev = self._events.pop(job_id, None)
            if ev:
                ev.set()
            if not self._pending and not self._inflight:
                self._stats["state"] = "idle"
            self._prune_stale_results_locked()
            self._queue_cond.notify_all()

    def cancel_all(self) -> int:
        with self._queue_cond:
            count = len(self._pending) + len(self._inflight)
            for j in self._pending:
                if j.get("job_id"):
                    self._cancelled_jobs.append(str(j["job_id"]))
            for jid in self._inflight:
                self._cancelled_jobs.append(str(jid))
            self._pending.clear()
            self._inflight.clear()
            active_waiters = set(self._events.keys())
            for jid, ev in list(self._events.items()):
                self._results[jid] = {
                    "ok": False,
                    "job_id": jid,
                    "status": "cancelled",
                    "error": "cancelled",
                    "_recorded_at": time.time(),
                }
                ev.set()
            for jid in list(self._results.keys()):
                if jid not in active_waiters:
                    self._results.pop(jid, None)
            self._events.clear()
            self._stats["state"] = "idle"
            self._queue_cond.notify_all()
            return count

    def _pop_matching_job(self, platform: str, worker_id: str = "") -> dict[str, Any] | None:
        plat = (platform or "").strip().lower()
        now = time.time()
        with self._lock:
            if plat and now < self._cooldowns.get(plat, 0):
                return None
            for idx, job in enumerate(self._pending):
                req_plat = str(job.get("platform") or "any").lower()
                allowed = [str(p).lower() for p in (job.get("allowed_platforms") or SUPPORTED_PLATFORMS)]
                matches = (req_plat == "any" and (not plat or plat in allowed)) or (req_plat == plat)
                if matches:
                    del self._pending[idx]
                    self._inflight[job["job_id"]] = {
                        "job_id": job["job_id"],
                        "platform": plat or req_plat,
                        "worker_id": str(worker_id or ""),
                        "day": job.get("day"),
                        "started_at": now,
                        "_requeue_count": int(job.get("_requeue_count") or 0),
                        "job": dict(job),
                    }
                    self._stats["requested"] += 1
                    self._stats["state"] = "running"
                    out = dict(job)
                    out.pop("_requeue_count", None)
                    return out
        return None

    def wait_for_next_job(self, platform: str, worker_id: str = "", wait_ms: int = 0) -> tuple[dict[str, Any] | None, bool]:
        plat = (platform or "").strip().lower()
        clamped_sec = min(2.5, max(0.0, float(wait_ms or 0) / 1000.0))
        deadline = time.time() + clamped_sec
        with self._queue_cond:
            while True:
                if self._consume_reload_flag(plat):
                    return None, True
                job = self._pop_matching_job(plat, worker_id=worker_id)
                if job is not None:
                    return job, False
                rem = deadline - time.time()
                if rem <= 0.005 or not self._running:
                    return None, False
                self._queue_cond.wait(timeout=rem)

    def _record_result(self, data: dict[str, Any]) -> tuple[bool, str]:
        job_id = str(data.get("job_id") or "").strip()
        if not job_id:
            return False, "missing_job_id"

        status = str(data.get("status") or "ok").lower()
        platform = str(data.get("platform") or "").lower()
        refusal = bool(data.get("refusal_detected"))
        rate_limited = bool(data.get("rate_limited"))
        images = data.get("images") if isinstance(data.get("images"), list) else []

        normalized = {
            "ok": status == "ok" and not refusal and not rate_limited,
            "job_id": job_id,
            "status": status,
            "platform": platform,
            "html": str(data.get("html") or ""),
            "markdown": str(data.get("markdown") or data.get("text") or ""),
            "images": images,
            "refusal_detected": refusal,
            "rate_limited": rate_limited,
            "error": data.get("error"),
            "elapsed_ms": int(data.get("elapsed_ms") or 0),
        }

        if rate_limited and platform:
            self.mark_platform_cooldown(platform, seconds=300.0)

        with self._lock:
            if job_id in self._cancelled_jobs:
                return False, "job_cancelled"
            if job_id not in self._events and job_id not in self._inflight:
                return False, "unknown_or_expired_job"
            self._inflight.pop(job_id, None)
            normalized["_recorded_at"] = time.time()
            self._results[job_id] = normalized
            self._prune_stale_results_locked()
            self._stats["last_result_at"] = _now_iso()
            if normalized["ok"]:
                self._stats["ok"] += 1
                self._stats["images"] += len(images)
            else:
                self._stats["failed"] += 1
                if refusal:
                    self._stats["refusals"] += 1
                self._stats["last_error"] = str(normalized.get("error") or status)[:240]
            self._stats["state"] = "running" if (self._inflight or self._pending) else "idle"
            ev = self._events.get(job_id)
            if ev:
                ev.set()
        return True, "ok"

    # ── Zero-Werkzeug Ultra-Light Request Handler Builder ───────────────
    def _build_handler_class(self):
        bridge = self

        class BridgeRequestHandler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, format: str, *args: Any) -> None:
                # Quiet loopback server: zero console/stderr spam
                pass

            def _send_cors_headers(self) -> None:
                origin = (self.headers.get("Origin") or "").strip()
                allowed = False
                if origin:
                    low = origin.lower()
                    if (
                        low.startswith(("http://127.0.0.1", "http://localhost", "chrome-extension://", "moz-extension://"))
                        or any(
                            low == h or low.startswith(h + ":")
                            for h in (
                                "https://gemini.google.com",
                                "https://grok.com",
                                "https://chatgpt.com",
                                "https://chat.openai.com",
                                "https://copilot.microsoft.com",
                                "https://claude.ai",
                                "https://www.perplexity.ai",
                                "https://perplexity.ai",
                                "https://chat.deepseek.com",
                                "https://x.com",
                            )
                        )
                    ):
                        allowed = True
                if allowed:
                    self.send_header("Access-Control-Allow-Origin", origin)
                    self.send_header("Vary", "Origin")
                self.send_header("Access-Control-Allow-Headers", f"Content-Type, {TOKEN_HEADER}")
                self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
                self.send_header("Access-Control-Allow-Private-Network", "true")
                self.send_header("Connection", "close")

            def _send_json(self, status_code: int, payload: dict[str, Any]) -> None:
                body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
                try:
                    self.send_response(status_code)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.send_header("Content-Length", str(len(body)))
                    self._send_cors_headers()
                    self.end_headers()
                    self.wfile.write(body)
                except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError):
                    pass
                finally:
                    self.close_connection = True

            def _read_json_bounded(self) -> tuple[dict[str, Any] | None, int]:
                """Read POST JSON in bounded 64 KB chunks — NEVER allocates a 10 MB Werkzeug buffer!"""
                try:
                    cl_raw = self.headers.get("Content-Length")
                    length = int(cl_raw) if cl_raw else 0
                except (TypeError, ValueError):
                    length = 0
                if length <= 0:
                    return {}, 200
                if length > MAX_CONTENT_LENGTH:
                    return None, 413
                chunks: list[bytes] = []
                remaining = length
                try:
                    while remaining > 0:
                        step = min(READ_CHUNK_BYTES, remaining)
                        part = self.rfile.read(step)
                        if not part:
                            break
                        chunks.append(part)
                        remaining -= len(part)
                    raw = b"".join(chunks)
                    chunks.clear()
                    obj = json.loads(raw.decode("utf-8", errors="replace"))
                    if not isinstance(obj, dict):
                        return None, 400
                    return obj, 200
                except MemoryError:
                    chunks.clear()
                    return None, 507
                except json.JSONDecodeError:
                    chunks.clear()
                    return None, 400
                except Exception:
                    chunks.clear()
                    return None, 400

            def _drain_small_body_on_reject(self) -> None:
                """Drain up to 64 KB cleanly before sending 401 so client sees 401 without TCP RST."""
                try:
                    length = int(self.headers.get("Content-Length") or 0)
                    if 0 < length <= READ_CHUNK_BYTES:
                        _ = self.rfile.read(length)
                except Exception:
                    pass

            def _is_authed(self) -> bool:
                tok = self.headers.get(TOKEN_HEADER) or ""
                return bool(tok) and secrets.compare_digest(tok, bridge.token)

            def do_OPTIONS(self) -> None:
                self.send_response(204)
                self.send_header("Content-Length", "0")
                self._send_cors_headers()
                self.end_headers()
                self.close_connection = True

            def do_GET(self) -> None:
                parsed = urlparse(self.path)
                route = parsed.path.rstrip("/")
                qs = parse_qs(parsed.query)

                if route == "/api/bridge/health":
                    workers = bridge.active_workers()
                    self._send_json(200, {
                        "ok": True,
                        "port": bridge.port,
                        "state": bridge._stats["state"],
                        "queue_depth": len(bridge._pending),
                        "connected_workers": len(workers),
                        "platforms": sorted({w["platform"] for w in workers}),
                        "low_memory": bridge._low_memory,
                        "throttle_level": bridge._throttle_level,
                    })
                    return

                if route == "/api/bridge/next":
                    if not self._is_authed():
                        self._send_json(401, {"ok": False, "error": "bad_token"})
                        return
                    plat = str((qs.get("platform") or [""])[0]).lower()
                    wid = str((qs.get("worker_id") or [""])[0]).strip()
                    tab_url = str((qs.get("tab_url") or [""])[0])
                    try:
                        wait_ms = int((qs.get("wait_ms") or ["0"])[0])
                    except (TypeError, ValueError):
                        wait_ms = 0
                    if wid and plat:
                        with bridge._lock:
                            prev = bridge._workers.get(wid) or {}
                            bridge._workers[wid] = {
                                "platform": plat,
                                "tab_url": (tab_url or prev.get("tab_url") or "")[:200],
                                "last_seen": time.time(),
                                "tab_hidden": bool(prev.get("tab_hidden", False)),
                                "chars_so_far": 0,
                                "generating": False,
                            }
                    job, force_reload = bridge.wait_for_next_job(plat, worker_id=wid, wait_ms=wait_ms)
                    discard_tabs = bridge._consume_discard_tabs_flag()
                    if force_reload:
                        self._send_json(404, {
                            "ok": False,
                            "reason": "no_pending_job",
                            "force_reload": True,
                            "low_memory": bridge._low_memory,
                            "throttle_level": bridge._throttle_level,
                            "discard_idle_tabs": discard_tabs,
                            "state": bridge._stats["state"],
                        })
                        return
                    if job is None:
                        self._send_json(404, {
                            "ok": False,
                            "reason": "no_pending_job",
                            "low_memory": bridge._low_memory,
                            "throttle_level": bridge._throttle_level,
                            "discard_idle_tabs": discard_tabs,
                            "state": bridge._stats["state"],
                        })
                        return
                    self._send_json(200, {
                        "ok": True,
                        "low_memory": bridge._low_memory,
                        "throttle_level": bridge._throttle_level,
                        "discard_idle_tabs": discard_tabs,
                        **job,
                    })
                    return

                if route == "/api/bridge/status":
                    if not self._is_authed():
                        self._send_json(401, {"ok": False, "error": "bad_token"})
                        return
                    workers = bridge.active_workers()
                    with bridge._lock:
                        snap = dict(bridge._stats)
                        snap["queue_depth"] = len(bridge._pending)
                        snap["inflight_count"] = len(bridge._inflight)
                        snap["low_memory"] = bridge._low_memory
                        snap["throttle_level"] = bridge._throttle_level
                    snap["ok"] = True
                    snap["port"] = bridge.port
                    snap["workers"] = workers
                    self._send_json(200, snap)
                    return

                self._send_json(404, {"ok": False, "error": "not_found"})

            def do_POST(self) -> None:
                parsed = urlparse(self.path)
                route = parsed.path.rstrip("/")

                if not self._is_authed():
                    self._drain_small_body_on_reject()
                    self._send_json(401, {"ok": False, "error": "bad_token"})
                    return

                data, read_code = self._read_json_bounded()
                if read_code == 413:
                    self._send_json(413, {"ok": False, "error": "payload_too_large"})
                    return
                if read_code == 400:
                    self._send_json(400, {"ok": False, "error": "invalid_json"})
                    return
                if read_code == 507 or data is None:
                    self._send_json(507, {"ok": False, "error": "insufficient_memory"})
                    return

                if route == "/api/bridge/register":
                    wid = str(data.get("worker_id") or f"w_{uuid.uuid4().hex[:8]}")
                    plat = str(data.get("platform") or "unknown").lower()
                    requeued = bridge.requeue_worker_inflight(wid, plat)
                    info = bridge.record_heartbeat(wid, plat, tab_url=str(data.get("tab_url") or ""))
                    self._send_json(200, {
                        "ok": True,
                        "worker_id": wid,
                        "platform": plat,
                        "requeued": requeued,
                        "low_memory": bool(info.get("low_memory", False)),
                        "throttle_level": int(info.get("throttle_level", 0)),
                        "discard_idle_tabs": bool(info.get("discard_idle_tabs", False)),
                    })
                    return

                if route == "/api/bridge/heartbeat":
                    wid = str(data.get("worker_id") or f"w_{uuid.uuid4().hex[:8]}")
                    plat = str(data.get("platform") or "unknown").lower()
                    info = bridge.record_heartbeat(
                        wid,
                        plat,
                        tab_url=str(data.get("tab_url") or ""),
                        job_id=data.get("job_id"),
                        tab_hidden=bool(data.get("tab_hidden", False)),
                        chars_so_far=int(data.get("chars_so_far") or 0),
                        generating=bool(data.get("generating", False)),
                    )
                    self._send_json(200, {
                        "ok": True,
                        "worker_id": wid,
                        "platform": info["platform"],
                        "cancel_current": bool(info.get("cancel_current", False)),
                        "force_reload": bool(info.get("force_reload", False)),
                        "low_memory": bool(info.get("low_memory", False)),
                        "throttle_level": int(info.get("throttle_level", 0)),
                        "discard_idle_tabs": bool(info.get("discard_idle_tabs", False)),
                    })
                    return

                if route == "/api/bridge/result":
                    ok, reason = bridge._record_result(data)
                    if not ok:
                        self._send_json(400, {"ok": False, "error": reason})
                        return
                    self._send_json(200, {"ok": True, "state": bridge._stats["state"]})
                    return

                if route == "/api/bridge/cancel":
                    n = bridge.cancel_all()
                    self._send_json(200, {"ok": True, "cancelled": n})
                    return

                self._send_json(404, {"ok": False, "error": "not_found"})

        return BridgeRequestHandler

    # ── Lifecycle ───────────────────────────────────────────────────────
    def start(self) -> bool:
        with self._lock:
            if self._running:
                return True
            handler_cls = self._build_handler_class()
            self._server = _QuietThreadingHTTPServer((HOST, self.port), handler_cls)
            self.port = int(self._server.server_port)
            self._running = True
            self._thread = threading.Thread(target=self._serve, name=f"AskCplBridge-{self.port}", daemon=True)
            self._thread.start()
            self._log(f"🌐 Local Web AI Bridge siêu nhẹ sẵn sàng tại http://{HOST}:{self.port}")
            return True

    def _serve(self) -> None:
        try:
            if self._server is not None:
                self._server.serve_forever(poll_interval=0.25)
        except Exception as exc:
            self._log(f"⚠ Bridge server dừng: {exc}")
        finally:
            self._running = False

    def stop(self) -> None:
        with self._lock:
            srv = self._server
            self._server = None
            self._running = False
        self.cancel_all()
        if srv is not None:
            try:
                srv.shutdown()
                srv.server_close()
            except Exception:
                pass

    @property
    def is_running(self) -> bool:
        return self._running


# ─── Process-wide Singleton Helper ──────────────────────────────────────────
_singleton_lock = threading.Lock()
_singleton_bridge: AskCplBridge | None = None


def get_bridge(port: int = DEFAULT_PORT, token: str | None = None, log_fn=None) -> AskCplBridge:
    global _singleton_bridge
    with _singleton_lock:
        if _singleton_bridge is None or not _singleton_bridge.is_running:
            _singleton_bridge = AskCplBridge(port=port, token=token, log_fn=log_fn)
            _singleton_bridge.start()
        return _singleton_bridge


def stop_bridge() -> None:
    global _singleton_bridge
    with _singleton_lock:
        if _singleton_bridge is not None:
            _singleton_bridge.stop()
            _singleton_bridge = None
