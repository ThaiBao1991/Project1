"""AskCpl-style 127.0.0.1 HTTP bridge for multi-slot Google Flow extension workers."""

from __future__ import annotations

import base64
import binascii
import io
import json
import mimetypes
import os
import re
import secrets
import sys
import tempfile
import threading
import time
import uuid
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable
from urllib.parse import urlparse

from making_movie import flow_browser_launcher
from making_movie.models import DEFAULT_DATA_ROOT, utc_now_iso

if TYPE_CHECKING:
    from making_movie.flow_account_ledger import FlowAccountLedger

HOST = "127.0.0.1"
DEFAULT_FLOW_PORT = 5695
TOKEN_HEADER = "X-MakingMovie-Bridge"
READ_CHUNK_BYTES = 65536
MAX_CONTENT_LENGTH = 64 * 1024 * 1024
SLOT_HEARTBEAT_TTL_SEC = 90.0
SLOT_QUOTA_COOLDOWN_SEC = 3600.0
DEFAULT_PICKUP_TIMEOUT_SEC = 25.0
SWITCH_ACCOUNT_GRACE_MAX_SEC = 25.0
_MAX_INGREDIENT_BYTES = 32 * 1024 * 1024
MAX_TOTAL_INGREDIENTS_RAW_BYTES = 24 * 1024 * 1024
_RR_TURN_HOLD_SEC = 2.0
_RR_RECENT_ACTIVE_SEC = 5.0

_QUOTA_MARKERS = (
    "quota_exhausted",
    "429",
    "too many requests",
    "out of credits",
    "no credits left",
    "insufficient credits",
    "0 credits",
    "credit limit",
    "credits exhausted",
    "quota exceeded",
    "reached your limit",
    "generation limit",
    "daily limit reached",
    "hết tín dụng",
    "hết lượt",
)

_IMAGE_MIME_FALLBACKS = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
}


def _load_or_create_bridge_token(data_root: Path | str | None) -> str:
    """Load/persist flow_bridge_token via secrets_store when available, else generate ephemeral."""
    if data_root is not None and str(data_root).strip():
        try:
            from making_movie import secrets_store

            ensure_fn = getattr(secrets_store, "ensure_flow_bridge_token", None)
            if callable(ensure_fn):
                tok = str(ensure_fn(data_root) or "").strip()
                if tok:
                    return tok
            cfg = secrets_store.load_secrets(data_root)
            tok = str(getattr(cfg, "flow_bridge_token", "") or "").strip()
            if tok:
                return tok
        except Exception:
            pass
    return secrets.token_hex(16)


def _is_whitelisted_origin(origin: str) -> bool:
    raw = str(origin or "").strip().lower()
    if not raw:
        return False
    if raw.startswith(
        (
            "chrome-extension://",
            "moz-extension://",
            "http://127.0.0.1",
            "http://localhost",
        )
    ):
        return True
    for allowed in (
        "https://labs.google",
        "https://flow.google",
        "https://flow.google.com",
        "https://grok.com",
    ):
        if raw == allowed or raw.startswith(allowed + ":"):
            return True
    try:
        parsed = urlparse(raw)
        host = (parsed.hostname or "").lower()
        if parsed.scheme == "https" and (
            host == "labs.google"
            or host.endswith(".labs.google")
            or host == "flow.google"
            or host.endswith(".flow.google")
            or host == "flow.google.com"
            or host.endswith(".flow.google.com")
            or host == "grok.com"
            or host.endswith(".grok.com")
        ):
            return True
    except Exception:
        return False
    return False


def _parse_authuser_from_url(url: str) -> int | None:
    raw = str(url or "").strip()
    if not raw:
        return None
    m = re.search(r"/u/(\d+)(?:/|\?|$)", raw)
    if m:
        try:
            idx = int(m.group(1))
            if 0 <= idx <= 9:
                return idx
        except ValueError:
            pass
    m2 = re.search(r"[?&]authuser=(\d+)(?:&|$)", raw)
    if m2:
        try:
            idx = int(m2.group(1))
            if 0 <= idx <= 9:
                return idx
        except ValueError:
            pass
    return None


def _coerce_optional_int(val: Any) -> int | None:
    if val is None or val == "":
        return None
    try:
        return int(val)
    except (TypeError, ValueError):
        return None


def _clear_stale_tab_url_if_mismatched(rec: dict[str, Any], active_u: int | None) -> None:
    if active_u is None:
        return
    prev_url = str(rec.get("tab_url") or "")
    if not prev_url:
        return
    prev_url_u = _parse_authuser_from_url(prev_url)
    if prev_url_u is not None and prev_url_u != active_u:
        rec["tab_url"] = ""


def _is_quota_error(data: dict[str, Any]) -> bool:
    if bool(data.get("quota_exhausted")):
        return True
    try:
        if int(data.get("status_code") or 0) == 429:
            return True
    except (TypeError, ValueError):
        pass
    text = " ".join(
        str(data.get(k) or "") for k in ("status", "error", "reason", "message")
    ).lower()
    return any(marker in text for marker in _QUOTA_MARKERS)


def _is_quota_error_text(err: str | None) -> bool:
    text = str(err or "").strip().lower()
    if not text:
        return False
    return "quota" in text or any(marker in text for marker in _QUOTA_MARKERS)


def _extract_authuser_from_account_id(account_id: str | None) -> int | None:
    raw = str(account_id or "").strip()
    if not raw:
        return None
    m = re.search(r":u(\d+)$", raw)
    if not m:
        return None
    try:
        idx = int(m.group(1))
        return idx if 0 <= idx <= 9 else None
    except ValueError:
        return None


def _atomic_write_bytes(target: Path, payload: bytes) -> Path:
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=str(target.parent),
            prefix=f".{target.name}.",
            suffix=".tmp",
            delete=False,
        ) as fh:
            tmp_path = Path(fh.name)
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, target)
    except Exception:
        if tmp_path is not None and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        raise
    return target


def _encode_ingredient_image(path: Path | str | None) -> dict[str, str]:
    if path is None or not str(path).strip():
        return {}
    p = Path(path)
    try:
        if not p.is_file():
            return {}
        size = p.stat().st_size
        if size <= 0 or size > _MAX_INGREDIENT_BYTES:
            return {}
        raw = p.read_bytes()
    except OSError:
        return {}
    if not raw:
        return {}
    ext = p.suffix.lower()
    mime, _ = mimetypes.guess_type(p.name)
    if not mime:
        mime = _IMAGE_MIME_FALLBACKS.get(ext, "application/octet-stream")
    return {
        "ingredient_b64": base64.b64encode(raw).decode("ascii"),
        "ingredient_mime": mime,
        "ingredient_name": p.name,
    }


def _downscale_image_bytes(raw: bytes, ext: str, target_max_bytes: int) -> tuple[bytes, str] | None:
    try:
        from PIL import Image
    except Exception:
        return None
    try:
        with Image.open(io.BytesIO(raw)) as im:
            rgb = im.convert("RGB")
            w, h = rgb.size
            for max_dim in (1280, 960, 768, 512):
                work = rgb.copy()
                if max(w, h) > max_dim:
                    work.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
                buf = io.BytesIO()
                if ext in {".jpg", ".jpeg"}:
                    work.save(buf, format="JPEG", quality=85, optimize=True)
                    out_mime = "image/jpeg"
                elif ext == ".webp":
                    work.save(buf, format="WEBP", quality=80, method=4)
                    out_mime = "image/webp"
                else:
                    work.save(buf, format="PNG", optimize=True, compress_level=9)
                    out_mime = "image/png"
                data = buf.getvalue()
                if len(data) <= target_max_bytes:
                    return data, out_mime
            # Final JPEG fallback for very dense images
            buf = io.BytesIO()
            rgb.thumbnail((768, 768), Image.Resampling.LANCZOS)
            rgb.save(buf, format="JPEG", quality=75, optimize=True)
            data = buf.getvalue()
            if data and len(data) < len(raw):
                return data, "image/jpeg"
    except Exception:
        return None
    return None


def _encode_ingredient_images(
    paths: list[Path | str] | None,
    *,
    max_slots: int = 3,
    max_total_raw_bytes: int = MAX_TOTAL_INGREDIENTS_RAW_BYTES,
) -> list[dict[str, str]]:
    """Encode up to `max_slots` ingredient images, keeping total raw bytes <= `max_total_raw_bytes`."""
    if not paths:
        return []
    cap = max(1, min(3, int(max_slots or 3)))
    limit_total = max(1024, int(max_total_raw_bytes or MAX_TOTAL_INGREDIENTS_RAW_BYTES))

    entries: list[tuple[Path, bytes, str]] = []
    seen: set[Path] = set()
    for item in paths:
        if item is None or not str(item).strip():
            continue
        p = Path(item)
        try:
            if not p.is_file():
                continue
            rp = p.resolve()
            if rp in seen:
                continue
            size = p.stat().st_size
            if size <= 0 or size > _MAX_INGREDIENT_BYTES:
                continue
            raw = p.read_bytes()
        except OSError:
            continue
        if not raw:
            continue
        seen.add(rp)
        ext = p.suffix.lower()
        mime, _ = mimetypes.guess_type(p.name)
        if not mime:
            mime = _IMAGE_MIME_FALLBACKS.get(ext, "application/octet-stream")
        entries.append((p, raw, mime))
        if len(entries) >= cap:
            break

    if not entries:
        return []

    total_raw = sum(len(raw) for _, raw, _ in entries)
    if total_raw > limit_total:
        per_slot_budget = max(1024, limit_total // len(entries))
        adjusted: list[tuple[Path, bytes, str]] = []
        for p, raw, mime in entries:
            if len(raw) > per_slot_budget:
                down = _downscale_image_bytes(raw, p.suffix.lower(), per_slot_budget)
                if down is not None:
                    raw, mime = down
            adjusted.append((p, raw, mime))
        entries = adjusted

    return [
        {
            "ingredient_b64": base64.b64encode(raw).decode("ascii"),
            "ingredient_mime": mime,
            "ingredient_name": p.name,
        }
        for p, raw, mime in entries
    ]


def _decode_video_b64(video_b64: str) -> bytes:
    text = str(video_b64 or "").strip()
    if not text:
        return b""
    if text.startswith("data:") and "," in text:
        _, text = text.split(",", 1)
    text = re.sub(r"\s+", "", text)
    if not text:
        return b""
    try:
        return base64.b64decode(text, validate=True)
    except (binascii.Error, ValueError):
        return b""


class _QuietThreadingHTTPServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True
    request_queue_size = 64

    def handle_error(self, request, client_address) -> None:
        exc = sys.exc_info()[1]
        if isinstance(
            exc,
            (ConnectionResetError, ConnectionAbortedError, BrokenPipeError, TimeoutError, OSError),
        ):
            return
        super().handle_error(request, client_address)


class FlowStudioBridge:
    """Thread-safe loopback HTTP bridge coordinating multi-slot Google Flow workers."""

    def __init__(
        self,
        port: int = DEFAULT_FLOW_PORT,
        *,
        bridge_token: str | None = None,
        data_root: Path | str | None = DEFAULT_DATA_ROOT,
        heartbeat_ttl_sec: float = SLOT_HEARTBEAT_TTL_SEC,
        quota_cooldown_sec: float = SLOT_QUOTA_COOLDOWN_SEC,
        log_fn: Callable[[str], None] | None = None,
        on_state_change: Callable[[dict[str, Any]], None] | None = None,
        account_ledger: FlowAccountLedger | Any | None = None,
    ) -> None:
        self.port = DEFAULT_FLOW_PORT if port is None else int(port)
        self.data_root = Path(data_root) if data_root is not None and str(data_root).strip() else None
        explicit_tok = str(bridge_token or "").strip()
        self.token = explicit_tok or _load_or_create_bridge_token(self.data_root)
        self.heartbeat_ttl_sec = max(0.05, float(heartbeat_ttl_sec))
        self.quota_cooldown_sec = max(1.0, float(quota_cooldown_sec))
        self._log_fn = log_fn
        self.on_state_change = on_state_change
        self.account_ledger = account_ledger

        self._lock = threading.RLock()
        self._queue_cond = threading.Condition(self._lock)
        self._pending: deque[dict[str, Any]] = deque()
        self._inflight: dict[str, dict[str, Any]] = {}
        self._cancelled_jobs: deque[str] = deque(maxlen=256)
        self._results: dict[str, dict[str, Any]] = {}
        self._events: dict[str, threading.Event] = {}
        self._slots: dict[str, dict[str, Any]] = {}
        self._stats: dict[str, Any] = {
            "state": "idle",
            "requested": 0,
            "ok": 0,
            "failed": 0,
            "quota_events": 0,
            "last_error": "",
            "last_result_at": "",
        }
        self._server: _QuietThreadingHTTPServer | None = None
        self._thread: threading.Thread | None = None
        self._running = False

    def __repr__(self) -> str:
        return (
            f"FlowStudioBridge(host={HOST!r}, port={self.port}, "
            f"running={self._running}, active_slots={len(self.active_slots())})"
        )

    def __str__(self) -> str:
        return self.__repr__()

    def _log(self, msg: str) -> None:
        if self._log_fn:
            try:
                self._log_fn(msg)
            except Exception:
                pass

    def _emit_state_change(self) -> None:
        cb = self.on_state_change
        if cb is not None:
            try:
                cb(self.get_health_snapshot())
            except Exception:
                pass

    def _update_state_locked(self) -> None:
        if self._inflight:
            self._stats["state"] = "running"
        elif self._pending:
            self._stats["state"] = "queued"
        else:
            self._stats["state"] = "idle"

    def _persist_slot_registry(self, slot_id: str, **updates: Any) -> None:
        sid = str(slot_id or "").strip()
        if not sid or self.data_root is None:
            return
        try:
            flow_browser_launcher.update_slot_metadata(
                sid,
                data_root=self.data_root,
                **updates,
            )
        except Exception:
            pass

    def _is_ledger_account_exhausted_locked(
        self,
        slot_id: str,
        authuser_index: int,
        now: float,
    ) -> bool:
        ledger = self.account_ledger
        if ledger is None:
            return False
        acct_id = f"{slot_id}:u{int(authuser_index)}"
        try:
            acc = ledger.get_account(acct_id)
        except Exception:
            return False
        if acc is None:
            return False
        if not bool(getattr(acc, "enabled", True)):
            return True
        if float(getattr(acc, "cooldown_until", 0.0) or 0.0) > now:
            return True
        if int(getattr(acc, "remaining_credits", 0) or 0) <= int(
            getattr(acc, "min_credit_threshold", 0) or 0
        ):
            return True
        return False

    def _has_other_eligible_slot_account_locked(
        self,
        slot_id: str,
        excluded_authuser_index: int | None,
        now: float,
    ) -> bool:
        ledger = self.account_ledger
        if ledger is None:
            return False
        try:
            accounts = ledger.list_accounts(slot_id)
        except Exception:
            return False
        for acc in accounts:
            acc_u = _coerce_optional_int(getattr(acc, "authuser_index", None))
            if (
                excluded_authuser_index is not None
                and acc_u is not None
                and acc_u == int(excluded_authuser_index)
            ):
                continue
            if not bool(getattr(acc, "enabled", True)):
                continue
            if float(getattr(acc, "cooldown_until", 0.0) or 0.0) > now:
                continue
            if int(getattr(acc, "remaining_credits", 0) or 0) <= int(
                getattr(acc, "min_credit_threshold", 0) or 0
            ):
                continue
            return True
        return False

    def clear_slot_cooldown(
        self,
        slot_id: str,
        *,
        active_authuser_index: int | None = None,
        clear_quota_error: bool = True,
    ) -> bool:
        sid = str(slot_id or "").strip()
        if not sid:
            return False
        eff_u = _coerce_optional_int(active_authuser_index)
        cleared = False
        with self._queue_cond:
            rec = self._slots.get(sid)
            persist_updates: dict[str, Any] = {"cooldown_until": 0.0}
            if eff_u is not None:
                persist_updates["active_authuser_index"] = eff_u
            if rec is not None:
                prev_cd = float(rec.get("cooldown_until") or 0.0)
                rec_prev_u = _coerce_optional_int(rec.get("active_authuser_index"))
                rec["cooldown_until"] = 0.0
                if eff_u is not None:
                    rec["active_authuser_index"] = eff_u
                    _clear_stale_tab_url_if_mismatched(rec, eff_u)
                prev_err = str(rec.get("last_error") or "")
                should_clear_err = (
                    clear_quota_error
                    or (eff_u is not None and (rec_prev_u is None or rec_prev_u != eff_u))
                )
                if should_clear_err and _is_quota_error_text(prev_err):
                    rec["last_error"] = ""
                    persist_updates["last_error"] = ""
                self._persist_slot_registry(sid, **persist_updates)
                cleared = prev_cd > 0.0 or eff_u is not None
            elif self.data_root is not None:
                try:
                    reg = flow_browser_launcher.load_slots_registry(self.data_root)
                    reg_entry = reg["slots"].get(sid)
                    if reg_entry is not None:
                        prev_cd = float(reg_entry.get("cooldown_until") or 0.0)
                        reg_prev_u = _coerce_optional_int(reg_entry.get("active_authuser_index"))
                        prev_err = str(reg_entry.get("last_error") or "")
                        should_clear_err = (
                            clear_quota_error
                            or (eff_u is not None and (reg_prev_u is None or reg_prev_u != eff_u))
                        )
                        if should_clear_err and _is_quota_error_text(prev_err):
                            persist_updates["last_error"] = ""
                        self._persist_slot_registry(sid, **persist_updates)
                        cleared = prev_cd > 0.0 or eff_u is not None
                except Exception:
                    pass
            self._queue_cond.notify_all()
        self._emit_state_change()
        return cleared

    def _active_slot_ids_locked(self, now: float | None = None) -> list[str]:
        cur = time.time() if now is None else now
        ids = [
            sid
            for sid, info in self._slots.items()
            if (cur - float(info.get("last_seen") or 0.0)) <= self.heartbeat_ttl_sec
        ]
        ids.sort()
        return ids

    def _healthy_slot_ids_locked(self, now: float | None = None) -> list[str]:
        cur = time.time() if now is None else now
        ids = [
            sid
            for sid in self._active_slot_ids_locked(cur)
            if not bool(self._slots[sid].get("paused"))
            and cur >= float(self._slots[sid].get("cooldown_until") or 0.0)
        ]
        ids.sort()
        return ids

    def active_slots(self) -> list[str]:
        with self._lock:
            self._sweep_stale_slots_and_inflight_locked()
            return self._active_slot_ids_locked()

    def healthy_slots(self) -> list[str]:
        with self._lock:
            self._sweep_stale_slots_and_inflight_locked()
            return self._healthy_slot_ids_locked()

    def get_health_snapshot(self) -> dict[str, Any]:
        now = time.time()
        with self._lock:
            self._sweep_stale_slots_and_inflight_locked(now)
            active = self._active_slot_ids_locked(now)
            healthy = self._healthy_slot_ids_locked(now)
            slot_summaries: dict[str, dict[str, Any]] = {}
            for sid in active:
                info = self._slots[sid]
                cd_until = float(info.get("cooldown_until") or 0.0)
                slot_summaries[sid] = {
                    "slot_id": sid,
                    "browser_id": str(info.get("browser_id") or "msedge"),
                    "debug_port": flow_browser_launcher.slot_debug_port(sid),
                    "tab_url": str(info.get("tab_url") or ""),
                    "tab_title": str(info.get("tab_title") or ""),
                    "paused": bool(info.get("paused", False)),
                    "healthy": sid in healthy,
                    "cooldown_remaining_sec": max(0, int(cd_until - now)),
                    "jobs_ok": int(info.get("jobs_ok") or 0),
                    "job_id": info.get("job_id"),
                    "generating": bool(info.get("generating", False)),
                    "last_seen_age_sec": round(max(0.0, now - float(info.get("last_seen") or now)), 2),
                    "last_error": str(info.get("last_error") or ""),
                    "active_authuser_index": info.get("active_authuser_index"),
                    "switching_until": float(info.get("switching_until") or 0.0),
                    "credits_remaining": info.get("credits_remaining"),
                    "account_tier": str(info.get("account_tier") or ""),
                    "watermark_forced": info.get("watermark_forced"),
                }
            return {
                "ok": True,
                "port": self.port,
                "state": self._stats["state"],
                "queue_depth": len(self._pending),
                "inflight_count": len(self._inflight),
                "active_slots": active,
                "healthy_slots": healthy,
                "slots": slot_summaries,
            }

    def _sweep_stale_slots_and_inflight_locked(self, now: float | None = None) -> None:
        cur = time.time() if now is None else now
        reclaimed_any = False

        for jid, info in list(self._inflight.items()):
            assigned_slot = str(info.get("slot_id") or "")
            slot_rec = self._slots.get(assigned_slot)
            inf_job = info.get("job") or {}
            if (
                str(inf_job.get("job_type") or "generate").lower() == "switch_account"
                and cur < float((slot_rec or {}).get("switching_until") or 0.0)
            ):
                continue
            last_hb = max(
                float(info.get("last_heartbeat") or 0.0),
                float((slot_rec or {}).get("last_seen") or 0.0),
            )
            if (cur - last_hb) <= self.heartbeat_ttl_sec:
                continue

            if slot_rec is not None:
                slot_rec["last_seen"] = 0.0
                slot_rec["job_id"] = None
                slot_rec["generating"] = False
                slot_rec["last_error"] = "heartbeat_timeout"

            self._inflight.pop(jid, None)
            job = dict(inf_job)
            failed_slots = set(job.get("failed_slots") or [])
            if assigned_slot:
                failed_slots.add(assigned_slot)
            job["failed_slots"] = sorted(failed_slots)
            jtype_inf = str(inf_job.get("job_type") or "generate").lower()
            if jtype_inf == "switch_account":
                remaining_healthy = []
            else:
                if job.get("target_slot_id") == assigned_slot:
                    job["target_slot_id"] = ""
                    job["target_authuser_index"] = None

                remaining_healthy = [
                    sid
                    for sid in self._healthy_slot_ids_locked(cur)
                    if sid not in failed_slots
                ]
            if remaining_healthy and jid in self._events and job.get("job_id"):
                job["queued_at"] = cur
                self._pending.appendleft(job)
                reclaimed_any = True
            else:
                self._resolve_job_failure_locked(
                    jid,
                    status="disconnected",
                    error="all_flow_slots_disconnected",
                    slot_id=assigned_slot,
                )

        healthy_now = self._healthy_slot_ids_locked(cur)
        if not healthy_now and self._pending:
            for job in list(self._pending):
                if not job.get("fail_on_zero_healthy"):
                    continue
                jid = str(job.get("job_id") or "")
                self._pending.remove(job)
                active_now = self._active_slot_ids_locked(cur)
                err = (
                    "all_flow_slots_quota_exhausted"
                    if active_now
                    else "all_flow_slots_disconnected"
                )
                status = "quota_exhausted" if active_now else "disconnected"
                self._resolve_job_failure_locked(jid, status=status, error=err)

        self._update_state_locked()
        if reclaimed_any:
            self._queue_cond.notify_all()

    def _resolve_job_failure_locked(
        self,
        job_id: str,
        *,
        status: str,
        error: str,
        slot_id: str = "",
    ) -> None:
        now = time.time()
        self._results[job_id] = {
            "ok": False,
            "job_id": job_id,
            "status": status,
            "error": error,
            "slot_id": slot_id,
            "_recorded_at": now,
        }
        self._stats["failed"] += 1
        self._stats["last_error"] = str(error)[:240]
        self._stats["last_result_at"] = utc_now_iso()
        self._prune_stale_results_locked()
        ev = self._events.get(job_id)
        if ev is not None:
            ev.set()
        self._queue_cond.notify_all()

    def _prune_stale_results_locked(self) -> None:
        now = time.time()
        expired = [
            jid
            for jid, res in self._results.items()
            if jid not in self._events and (now - float(res.get("_recorded_at", now))) > 300.0
        ]
        for jid in expired:
            self._results.pop(jid, None)
        while len(self._results) > 200:
            oldest = next(iter(self._results))
            if oldest in self._events:
                break
            self._results.pop(oldest, None)

    def _pop_job_for_slot_locked(self, slot_id: str, now: float) -> dict[str, Any] | None:
        slot = self._slots.get(slot_id)
        if not slot:
            return None
        if bool(slot.get("paused")) or now < float(slot.get("cooldown_until") or 0.0):
            return None

        busy_slots = {str(info.get("slot_id") or "") for info in self._inflight.values()}
        if slot_id in busy_slots:
            return None

        healthy_ids = self._healthy_slot_ids_locked(now)
        healthy_idle = [sid for sid in healthy_ids if sid not in busy_slots]
        my_last_disp = float(slot.get("last_dispatched_at") or 0.0)

        for idx, job in enumerate(self._pending):
            failed_slots = set(job.get("failed_slots") or [])
            if slot_id in failed_slots:
                continue

            jtype = str(job.get("job_type") or "generate").lower()
            target_slot = str(job.get("target_slot_id") or "").strip()
            if target_slot and target_slot != slot_id:
                continue

            target_u = _coerce_optional_int(job.get("target_authuser_index"))
            if target_u is not None and jtype != "switch_account":
                slot_u = _coerce_optional_int(slot.get("active_authuser_index"))
                if slot_u is None or slot_u != target_u:
                    continue

            created_at = float(job.get("created_at") or job.get("queued_at") or now)
            has_older_waiting_slot = any(
                sid != slot_id
                and sid not in failed_slots
                and (not target_slot or target_slot == sid)
                and (
                    target_u is None
                    or jtype == "switch_account"
                    or _coerce_optional_int(self._slots[sid].get("active_authuser_index")) == target_u
                )
                and (now - float(self._slots[sid].get("last_seen") or 0.0)) <= _RR_RECENT_ACTIVE_SEC
                and float(self._slots[sid].get("last_dispatched_at") or 0.0) < my_last_disp
                for sid in healthy_idle
            )
            if has_older_waiting_slot and (now - created_at) < _RR_TURN_HOLD_SEC:
                continue

            del self._pending[idx]
            if "ingredients_b64" not in job:
                cand_paths: list[Path | str] = []
                if job.get("ingredient_image_path"):
                    cand_paths.append(job["ingredient_image_path"])
                for p_it in job.get("ingredient_paths") or []:
                    if p_it:
                        cand_paths.append(p_it)
                if cand_paths:
                    enc_list = _encode_ingredient_images(cand_paths, max_slots=3)
                    if enc_list:
                        job["ingredients_b64"] = enc_list
                        job.update(enc_list[0])
            elif "ingredient_b64" not in job and isinstance(job.get("ingredients_b64"), list) and job["ingredients_b64"]:
                first_ing = job["ingredients_b64"][0]
                if isinstance(first_ing, dict):
                    job.update(first_ing)

            self._inflight[job["job_id"]] = {
                "job_id": job["job_id"],
                "slot_id": slot_id,
                "started_at": now,
                "last_heartbeat": now,
                "_requeue_count": int(job.get("_requeue_count") or job.get("requeue_count") or 0),
                "job": dict(job),
            }
            slot["job_id"] = job["job_id"]
            slot["last_dispatched_at"] = now
            if jtype == "switch_account":
                grace = min(SWITCH_ACCOUNT_GRACE_MAX_SEC, max(5.0, float(job.get("timeout_sec") or 20.0)))
                slot["switching_until"] = now + grace
            self._stats["requested"] += 1
            self._update_state_locked()

            dispatch_payload = {
                "job_id": job["job_id"],
                "job_type": str(job.get("job_type") or "generate"),
                "prompt": job.get("prompt", ""),
                "model_mode": job.get("model_mode", "veo_fast"),
                "aspect_ratio": job.get("aspect_ratio", "16:9"),
                "timeout_sec": float(job.get("timeout_sec", 240.0)),
            }
            for k in (
                "flow_job_mode",
                "duration_sec",
                "start_frame_b64",
                "start_frame_mime",
                "end_frame_b64",
                "end_frame_mime",
                "ingredient_b64",
                "ingredient_mime",
                "ingredient_name",
                "ingredients_b64",
                "target_authuser_index",
                "target_slot_id",
                "account_id",
            ):
                if k in job and job[k] is not None and job[k] != "" and job[k] != []:
                    dispatch_payload[k] = job[k]
            return dispatch_payload
        return None

    def _reclaim_slot_orphan_inflight_locked(self, slot_id: str, now: float) -> int:
        reclaimed = 0
        slot_rec = self._slots.get(slot_id) or {}
        switching_until = float(slot_rec.get("switching_until") or 0.0)
        for jid, info in list(self._inflight.items()):
            if str(info.get("slot_id") or "") != slot_id:
                continue
            orig_job = dict(info.get("job") or {})
            if str(orig_job.get("job_type") or "generate").lower() == "switch_account" and now < switching_until:
                continue
            self._inflight.pop(jid, None)
            requeue_cnt = int(
                info.get("_requeue_count")
                or orig_job.get("_requeue_count")
                or orig_job.get("requeue_count")
                or 0
            )
            if requeue_cnt < 2 and jid in self._events and orig_job.get("job_id"):
                orig_job["_requeue_count"] = requeue_cnt + 1
                orig_job["requeue_count"] = requeue_cnt + 1
                orig_job["queued_at"] = now
                self._pending.appendleft(orig_job)
                reclaimed += 1
            elif jid in self._events:
                self._resolve_job_failure_locked(
                    jid,
                    status="error",
                    error="orphan_requeue_limit_exceeded",
                    slot_id=slot_id,
                )
        if reclaimed > 0:
            self._update_state_locked()
            self._queue_cond.notify_all()
        return reclaimed

    def record_heartbeat(
        self,
        slot_id: str,
        *,
        paused: bool | None = None,
        job_id: str | None = None,
        tab_url: str = "",
        tab_title: str = "",
        generating: bool = False,
        browser_id: str = "",
        dispatch_next: bool = True,
        credits_remaining: int | None = None,
        account_tier: str = "",
        watermark_forced: bool | None = None,
        active_authuser_index: int | None = None,
        driver_source: str = "",
    ) -> dict[str, Any]:
        sid = str(slot_id or "").strip() or "slot_1"
        now = time.time()
        with self._queue_cond:
            self._sweep_stale_slots_and_inflight_locked(now)
            prev = self._slots.get(sid) or {}
            reg_cooldown = float(prev.get("cooldown_until") or 0.0)
            reg_jobs_ok = int(prev.get("jobs_ok") or 0)
            last_dispatched_at = float(prev.get("last_dispatched_at") or 0.0)
            prev_switching_until = float(prev.get("switching_until") or 0.0)
            reg_auth_idx = _coerce_optional_int(prev.get("active_authuser_index"))
            reg_last_error = str(prev.get("last_error") or "")
            if not prev and self.data_root is not None:
                try:
                    reg = flow_browser_launcher.load_slots_registry(self.data_root)
                    reg_entry = reg["slots"].get(sid)
                    if reg_entry:
                        reg_cooldown = float(reg_entry.get("cooldown_until") or 0.0)
                        reg_jobs_ok = int(reg_entry.get("jobs_ok") or 0)
                        if reg_auth_idx is None:
                            reg_auth_idx = _coerce_optional_int(reg_entry.get("active_authuser_index"))
                        if not reg_last_error:
                            reg_last_error = str(reg_entry.get("last_error") or "")
                except Exception:
                    pass

            incoming_tab_url = str(tab_url or "")[:200]
            eff_auth_idx = _coerce_optional_int(active_authuser_index)
            if eff_auth_idx is None:
                eff_auth_idx = _parse_authuser_from_url(incoming_tab_url)
            if eff_auth_idx is None:
                eff_auth_idx = reg_auth_idx
            prev_tab_url = str(prev.get("tab_url") or "")[:200]
            if not incoming_tab_url and prev_tab_url:
                prev_url_u = _parse_authuser_from_url(prev_tab_url)
                if prev_url_u is not None and eff_auth_idx is not None and prev_url_u != eff_auth_idx:
                    prev_tab_url = ""
            resolved_tab_url = incoming_tab_url or prev_tab_url

            fresh_credits = _coerce_optional_int(credits_remaining)
            fresh_tier = str(account_tier or "").strip().lower()
            fresh_wm = None if watermark_forced is None else bool(watermark_forced)

            same_auth = eff_auth_idx == _coerce_optional_int(prev.get("active_authuser_index"))
            eff_credits = (
                fresh_credits
                if fresh_credits is not None
                else (_coerce_optional_int(prev.get("credits_remaining")) if same_auth else None)
            )
            eff_tier = fresh_tier or (str(prev.get("account_tier") or "").strip().lower() if same_auth else "")
            eff_wm = fresh_wm if fresh_wm is not None else (prev.get("watermark_forced") if same_auth else None)

            if self.account_ledger is not None and eff_auth_idx is not None:
                acct_id = f"{sid}:u{eff_auth_idx}"
                try:
                    acct = self.account_ledger.get_account(acct_id)
                    if acct is not None:
                        upd: dict[str, Any] = {}
                        if fresh_credits is not None:
                            cand_credits = max(0, int(fresh_credits))
                            in_cooldown = float(acct.cooldown_until or 0.0) > now
                            is_exhausted = int(acct.remaining_credits) <= 0
                            if not in_cooldown:
                                if is_exhausted:
                                    if cand_credits >= int(acct.credit_ceiling) and cand_credits > int(acct.remaining_credits):
                                        upd["remaining_credits"] = cand_credits
                                elif cand_credits != int(acct.remaining_credits):
                                    upd["remaining_credits"] = cand_credits
                        if fresh_tier and not acct.tier:
                            upd["tier"] = fresh_tier
                        if fresh_wm is True and not acct.watermark_forced:
                            upd["watermark_forced"] = True
                        if upd:
                            self.account_ledger.update_account(acct_id, **upd)
                except Exception:
                    pass

            index_changed = (
                eff_auth_idx is not None
                and reg_auth_idx is not None
                and eff_auth_idx != reg_auth_idx
            )
            if (
                not index_changed
                and eff_auth_idx is not None
                and reg_auth_idx is None
                and reg_cooldown > now
                and self.account_ledger is not None
            ):
                try:
                    other_exhausted = any(
                        _coerce_optional_int(getattr(acc, "authuser_index", None)) != eff_auth_idx
                        and (
                            float(getattr(acc, "cooldown_until", 0.0) or 0.0) > now
                            or int(getattr(acc, "remaining_credits", 0) or 0)
                            <= int(getattr(acc, "min_credit_threshold", 0) or 0)
                        )
                        for acc in self.account_ledger.list_accounts(sid)
                    )
                    if other_exhausted:
                        index_changed = True
                except Exception:
                    pass

            if index_changed and eff_auth_idx is not None:
                target_exhausted = (
                    self._is_ledger_account_exhausted_locked(sid, eff_auth_idx, now)
                    if self.account_ledger is not None
                    else False
                )
                if not target_exhausted:
                    had_cd = reg_cooldown > 0.0
                    had_quota_err = _is_quota_error_text(reg_last_error)
                    reg_cooldown = 0.0
                    persist_updates: dict[str, Any] = {
                        "cooldown_until": 0.0,
                        "active_authuser_index": eff_auth_idx,
                    }
                    if had_quota_err:
                        reg_last_error = ""
                        persist_updates["last_error"] = ""
                    if had_cd or had_quota_err:
                        self._persist_slot_registry(sid, **persist_updates)

            is_paused = bool(prev.get("paused", False)) if paused is None else bool(paused)
            src_norm = str(driver_source or "").strip().lower()
            prev_cdp_ts = float(prev.get("last_cdp_driver_ts") or 0.0)
            last_cdp_driver_ts = now if src_norm == "cdp_driver" else prev_cdp_ts
            cdp_owns_slot = (src_norm == "http_addon") and ((now - last_cdp_driver_ts) < 35.0)

            slot_rec = {
                "slot_id": sid,
                "last_seen": now,
                "paused": is_paused,
                "cooldown_until": reg_cooldown,
                "jobs_ok": reg_jobs_ok,
                "last_dispatched_at": last_dispatched_at,
                "last_cdp_driver_ts": last_cdp_driver_ts,
                "switching_until": prev_switching_until if now < prev_switching_until else 0.0,
                "job_id": (prev.get("job_id") if cdp_owns_slot and not job_id else job_id),
                "tab_url": resolved_tab_url,
                "tab_title": str(tab_title or prev.get("tab_title") or "")[:140],
                "generating": bool(prev.get("generating") if cdp_owns_slot and not generating else generating),
                "browser_id": str(browser_id or prev.get("browser_id") or ""),
                "last_error": reg_last_error,
                "active_authuser_index": eff_auth_idx,
                "credits_remaining": eff_credits,
                "account_tier": eff_tier,
                "watermark_forced": eff_wm,
            }
            self._slots[sid] = slot_rec

            cancel_current = False
            if job_id:
                inf = self._inflight.get(job_id)
                if inf and inf.get("slot_id") == sid:
                    inf["last_heartbeat"] = now
                    inf["generating"] = bool(generating)
                else:
                    cancel_current = True
            elif not cdp_owns_slot:
                self._reclaim_slot_orphan_inflight_locked(sid, now)

            next_job: dict[str, Any] | None = None
            if dispatch_next and not job_id and not cdp_owns_slot:
                next_job = self._pop_job_for_slot_locked(sid, now)

            hb_resp = {
                "ok": True,
                "slot_id": sid,
                "paused": is_paused,
                "cooldown_remaining_sec": max(0, int(reg_cooldown - now)),
                "active_authuser_index": eff_auth_idx,
                "cancel_current": cancel_current,
                "job": next_job,
            }
        self._emit_state_change()
        return hb_resp

    def push_job(
        self,
        job: dict[str, Any],
        *,
        out_path: Path | str | None = None,
        fail_on_zero_healthy: bool = False,
    ) -> str:
        job_id = str(job.get("job_id") or f"flow_{uuid.uuid4().hex[:12]}")
        now = time.time()
        target_u = _coerce_optional_int(job.get("target_authuser_index"))
        if target_u is None:
            target_u = _coerce_optional_int(job.get("authuser_index"))
        raw_ing_paths: list[str] = []
        single_ing = str(job.get("ingredient_image_path") or "").strip()
        if single_ing:
            raw_ing_paths.append(single_ing)
        for p_item in job.get("ingredient_paths") or []:
            ps = str(p_item or "").strip()
            if ps and ps not in raw_ing_paths:
                raw_ing_paths.append(ps)
        raw_ing_paths = raw_ing_paths[:3]

        payload: dict[str, Any] = {
            "job_id": job_id,
            "job_type": str(job.get("job_type") or "generate"),
            "flow_job_mode": str(job.get("flow_job_mode") or ""),
            "duration_sec": float(job.get("duration_sec") or 4.5),
            "prompt": str(job.get("prompt") or ""),
            "model_mode": str(job.get("model_mode") or "veo_fast"),
            "aspect_ratio": str(job.get("aspect_ratio") or "16:9"),
            "timeout_sec": float(job.get("timeout_sec") or 240.0),
            "ingredient_image_path": raw_ing_paths[0] if raw_ing_paths else "",
            "ingredient_paths": raw_ing_paths,
            "start_frame_path": str(job.get("start_frame_path") or ""),
            "end_frame_path": str(job.get("end_frame_path") or ""),
            "out_path": str(out_path) if out_path is not None else str(job.get("out_path") or ""),
            "failed_slots": list(job.get("failed_slots") or []),
            "requeue_count": int(job.get("_requeue_count") or job.get("requeue_count") or 0),
            "_requeue_count": int(job.get("_requeue_count") or job.get("requeue_count") or 0),
            "created_at": now,
            "queued_at": now,
            "fail_on_zero_healthy": bool(fail_on_zero_healthy),
            "account_id": str(job.get("account_id") or "").strip(),
            "target_slot_id": str(job.get("target_slot_id") or "").strip(),
            "target_authuser_index": target_u,
        }
        start_fp = str(job.get("start_frame_path") or "").strip()
        if job.get("start_frame_b64"):
            payload["start_frame_b64"] = str(job.get("start_frame_b64"))
            payload["start_frame_mime"] = str(job.get("start_frame_mime") or "image/png")
        elif start_fp:
            enc_sf = _encode_ingredient_image(start_fp)
            if enc_sf.get("ingredient_b64"):
                payload["start_frame_b64"] = enc_sf["ingredient_b64"]
                payload["start_frame_mime"] = enc_sf.get("ingredient_mime", "image/png")

        end_fp = str(job.get("end_frame_path") or "").strip()
        if job.get("end_frame_b64"):
            payload["end_frame_b64"] = str(job.get("end_frame_b64"))
            payload["end_frame_mime"] = str(job.get("end_frame_mime") or "image/png")
        elif end_fp:
            enc_ef = _encode_ingredient_image(end_fp)
            if enc_ef.get("ingredient_b64"):
                payload["end_frame_b64"] = enc_ef["ingredient_b64"]
                payload["end_frame_mime"] = enc_ef.get("ingredient_mime", "image/png")
        pre_encoded = job.get("ingredients_b64")
        if isinstance(pre_encoded, list) and pre_encoded:
            clean_pre = [dict(it) for it in pre_encoded[:3] if isinstance(it, dict) and it.get("ingredient_b64")]
            if clean_pre:
                payload["ingredients_b64"] = clean_pre
                payload.update(clean_pre[0])
        elif raw_ing_paths:
            enc_list = _encode_ingredient_images(raw_ing_paths, max_slots=3)
            if enc_list:
                payload["ingredients_b64"] = enc_list
                payload.update(enc_list[0])
        elif job.get("ingredient_b64"):
            first_item = {
                "ingredient_b64": str(job.get("ingredient_b64")),
                "ingredient_mime": str(job.get("ingredient_mime") or "image/png"),
                "ingredient_name": str(job.get("ingredient_name") or "character_ref.png"),
            }
            payload["ingredients_b64"] = [first_item]
            payload.update(first_item)

        ev = threading.Event()
        with self._queue_cond:
            self._events[job_id] = ev
            self._pending.append(payload)
            self._update_state_locked()
            self._queue_cond.notify_all()
        return job_id

    def submit_and_wait(
        self,
        job: dict[str, Any],
        *,
        out_path: Path | str | None = None,
        timeout_sec: float = 240.0,
        pickup_timeout_sec: float = DEFAULT_PICKUP_TIMEOUT_SEC,
        stop_check: Callable[[], bool] | None = None,
    ) -> dict[str, Any]:
        t_start = time.time()
        job_id = self.push_job(job, out_path=out_path, fail_on_zero_healthy=True)
        with self._lock:
            ev = self._events[job_id]

        base_timeout = max(0.2, float(timeout_sec))
        eff_pickup_timeout = min(base_timeout, max(0.05, float(pickup_timeout_sec)))
        deadline = t_start + base_timeout
        while True:
            if stop_check and stop_check():
                self.cancel_job(job_id)
                return {
                    "ok": False,
                    "job_id": job_id,
                    "status": "stopped",
                    "error": "stopped_by_user",
                }
            now = time.time()
            rem = deadline - now
            if rem <= 0:
                break
            wait_step = min(0.25, rem, max(0.02, eff_pickup_timeout - (now - t_start)))
            if ev.wait(timeout=wait_step):
                with self._lock:
                    res = self._results.pop(job_id, None)
                    self._events.pop(job_id, None)
                    self._inflight.pop(job_id, None)
                    self._update_state_locked()
                if res is not None:
                    return res
                break

            now = time.time()
            unclaimed_timed_out = False
            with self._lock:
                self._sweep_stale_slots_and_inflight_locked(now)
                if job_id in self._results and ev.is_set():
                    res = self._results.pop(job_id, None)
                    self._events.pop(job_id, None)
                    self._inflight.pop(job_id, None)
                    self._update_state_locked()
                    if res is not None:
                        return res
                    break
                if (now - t_start) >= eff_pickup_timeout and job_id not in self._inflight and job_id not in self._results:
                    still_pending = any(j.get("job_id") == job_id for j in self._pending)
                    if still_pending:
                        unclaimed_timed_out = True
                        for sid_k in [
                            k
                            for k, s in self._slots.items()
                            if float(s.get("last_seen") or 0.0) < t_start
                            or (now - float(s.get("last_seen") or 0.0)) >= eff_pickup_timeout
                        ]:
                            self._slots.pop(sid_k, None)

            if unclaimed_timed_out:
                self.cancel_job(job_id)
                return {
                    "ok": False,
                    "job_id": job_id,
                    "status": "timeout",
                    "error": f"flow_pickup_timeout_{eff_pickup_timeout:.2f}s",
                }

        self.cancel_job(job_id)
        return {
            "ok": False,
            "job_id": job_id,
            "status": "timeout",
            "error": "flow_job_timeout",
        }

    def record_result(self, data: dict[str, Any]) -> tuple[bool, dict[str, Any]]:
        job_id = str(data.get("job_id") or "").strip()
        if not job_id:
            return False, {"ok": False, "error": "missing_job_id"}

        slot_id = str(data.get("slot_id") or "").strip()
        now = time.time()
        quota_hit = _is_quota_error(data)

        with self._queue_cond:
            if job_id in self._cancelled_jobs:
                return False, {"ok": False, "error": "job_cancelled"}
            if job_id not in self._events and job_id not in self._inflight:
                return False, {"ok": False, "error": "unknown_or_expired_job"}

            inf = self._inflight.pop(job_id, None)
            if inf is None:
                return False, {"ok": False, "error": "job_not_inflight"}
            if not slot_id:
                slot_id = str(inf.get("slot_id") or "").strip()
            if slot_id and slot_id in self._slots:
                self._slots[slot_id]["last_seen"] = now
                self._slots[slot_id]["job_id"] = None
                self._slots[slot_id]["generating"] = False

            orig_job = dict(inf.get("job") or {})
            res_auth_idx = _coerce_optional_int(data.get("active_authuser_index"))
            res_credits = _coerce_optional_int(data.get("credits_remaining"))
            res_tier = str(data.get("account_tier") or "").strip().lower()
            res_wm = data.get("watermark_forced")
            if slot_id and slot_id in self._slots:
                srec = self._slots[slot_id]
                if res_auth_idx is not None:
                    srec["active_authuser_index"] = res_auth_idx
                    _clear_stale_tab_url_if_mismatched(srec, res_auth_idx)
                if res_credits is not None:
                    srec["credits_remaining"] = max(0, res_credits)
                if res_tier:
                    srec["account_tier"] = res_tier
                if res_wm is not None:
                    srec["watermark_forced"] = bool(res_wm)

            if quota_hit:
                err_msg = str(data.get("error") or "quota_exhausted")[:240]
                acct_id = str(data.get("account_id") or orig_job.get("account_id") or "").strip()
                exhausted_u = res_auth_idx
                if exhausted_u is None:
                    exhausted_u = _extract_authuser_from_account_id(acct_id)
                if exhausted_u is None:
                    exhausted_u = _coerce_optional_int(orig_job.get("target_authuser_index"))
                if exhausted_u is None and slot_id:
                    exhausted_u = _coerce_optional_int(
                        (self._slots.get(slot_id) or {}).get("active_authuser_index")
                    )
                if not acct_id and slot_id and exhausted_u is not None:
                    acct_id = f"{slot_id}:u{exhausted_u}"
                if self.account_ledger is not None and acct_id:
                    try:
                        self.account_ledger.mark_account_exhausted(
                            acct_id,
                            err_msg,
                            cooldown_sec=self.quota_cooldown_sec,
                        )
                    except Exception:
                        pass

                has_other_healthy_u = bool(
                    slot_id
                    and self.account_ledger is not None
                    and self._has_other_eligible_slot_account_locked(slot_id, exhausted_u, now)
                )
                cooldown_until = 0.0 if has_other_healthy_u else (now + self.quota_cooldown_sec)
                if slot_id:
                    rec = self._slots.setdefault(
                        slot_id,
                        {
                            "slot_id": slot_id,
                            "last_seen": now,
                            "paused": False,
                            "jobs_ok": 0,
                            "last_dispatched_at": 0.0,
                        },
                    )
                    rec["cooldown_until"] = cooldown_until
                    rec["last_error"] = err_msg
                    if exhausted_u is not None and rec.get("active_authuser_index") is None:
                        rec["active_authuser_index"] = exhausted_u
                    self._persist_slot_registry(
                        slot_id,
                        cooldown_until=cooldown_until,
                        last_error=err_msg,
                    )
                self._stats["quota_events"] += 1

                failed_slots = set(orig_job.get("failed_slots") or [])
                if slot_id:
                    failed_slots.add(slot_id)
                orig_job["failed_slots"] = sorted(failed_slots)
                if orig_job.get("target_slot_id") == slot_id or not orig_job.get("target_slot_id"):
                    orig_job["target_slot_id"] = ""
                    orig_job["target_authuser_index"] = None
                    orig_job["account_id"] = ""

                remaining_healthy = [
                    sid
                    for sid in self._healthy_slot_ids_locked(now)
                    if sid not in failed_slots
                ]
                if remaining_healthy and job_id in self._events and orig_job.get("job_id"):
                    orig_job["queued_at"] = now
                    next_rq = int(orig_job.get("_requeue_count") or orig_job.get("requeue_count") or 0) + 1
                    orig_job["requeue_count"] = next_rq
                    orig_job["_requeue_count"] = next_rq
                    self._pending.appendleft(orig_job)
                    self._update_state_locked()
                    self._queue_cond.notify_all()
                    return True, {
                        "ok": True,
                        "requeued": True,
                        "slot_id": slot_id,
                        "cooldown_until": cooldown_until,
                    }

                self._resolve_job_failure_locked(
                    job_id,
                    status="quota_exhausted",
                    error="all_flow_slots_quota_exhausted",
                    slot_id=slot_id,
                )
                self._update_state_locked()
                return True, {
                    "ok": True,
                    "requeued": False,
                    "error": "all_flow_slots_quota_exhausted",
                    "cooldown_until": cooldown_until,
                }

            raw_ok = data.get("ok")
            status_str = str(data.get("status") or ("ok" if raw_ok else "error")).lower()
            is_ok = (raw_ok is True or (raw_ok is None and status_str == "ok"))
            job_type = str(orig_job.get("job_type") or "generate").lower()
            meta_payload = data.get("meta")

            if job_type == "switch_account":
                if slot_id and slot_id in self._slots:
                    self._slots[slot_id]["switching_until"] = 0.0
                if is_ok:
                    new_u = res_auth_idx
                    if new_u is None:
                        new_u = _coerce_optional_int(orig_job.get("target_authuser_index"))
                    if slot_id:
                        rec = self._slots.setdefault(
                            slot_id,
                            {
                                "slot_id": slot_id,
                                "last_seen": now,
                                "paused": False,
                                "jobs_ok": 0,
                                "last_dispatched_at": 0.0,
                            },
                        )
                        rec["jobs_ok"] = int(rec.get("jobs_ok") or 0) + 1
                        rec["cooldown_until"] = 0.0
                        rec["last_error"] = ""
                        if new_u is not None:
                            rec["active_authuser_index"] = new_u
                            _clear_stale_tab_url_if_mismatched(rec, new_u)
                        self._persist_slot_registry(
                            slot_id,
                            cooldown_until=0.0,
                            jobs_ok=rec["jobs_ok"],
                            last_error="",
                            active_authuser_index=new_u,
                        )
                    self._stats["ok"] += 1
                    self._stats["last_result_at"] = utc_now_iso()
                    self._results[job_id] = {
                        "ok": True,
                        "job_id": job_id,
                        "job_type": "switch_account",
                        "status": "ok",
                        "slot_id": slot_id,
                        "active_authuser_index": new_u,
                        "_recorded_at": now,
                    }
                    self._prune_stale_results_locked()
                    self._update_state_locked()
                    ev = self._events.get(job_id)
                    if ev is not None:
                        ev.set()
                    self._queue_cond.notify_all()
                    return True, {
                        "ok": True,
                        "job_id": job_id,
                        "active_authuser_index": new_u,
                        "state": self._stats["state"],
                    }
                err_msg = str(data.get("error") or status_str or "switch_account_failed")[:240]
                if slot_id:
                    if slot_id in self._slots:
                        self._slots[slot_id]["last_error"] = err_msg
                    self._persist_slot_registry(slot_id, last_error=err_msg)
                self._resolve_job_failure_locked(
                    job_id,
                    status="error",
                    error=err_msg,
                    slot_id=slot_id,
                )
                self._update_state_locked()
                return True, {"ok": True, "requeued": False, "error": err_msg}

            if job_type in ("inspect_dom", "inspect_composer_modes") and is_ok and isinstance(meta_payload, dict):
                if slot_id:
                    rec = self._slots.setdefault(
                        slot_id,
                        {
                            "slot_id": slot_id,
                            "last_seen": now,
                            "paused": False,
                            "jobs_ok": 0,
                            "last_dispatched_at": 0.0,
                        },
                    )
                    rec["jobs_ok"] = int(rec.get("jobs_ok") or 0) + 1
                    rec["last_error"] = ""
                    self._persist_slot_registry(
                        slot_id,
                        jobs_ok=rec["jobs_ok"],
                        last_error="",
                    )

                self._stats["ok"] += 1
                self._stats["last_result_at"] = utc_now_iso()
                self._results[job_id] = {
                    "ok": True,
                    "job_id": job_id,
                    "job_type": job_type,
                    "status": "ok",
                    "slot_id": slot_id,
                    "meta": dict(meta_payload),
                    "_recorded_at": now,
                }
                self._prune_stale_results_locked()
                self._update_state_locked()
                ev = self._events.get(job_id)
                if ev is not None:
                    ev.set()
                self._queue_cond.notify_all()
                return True, {
                    "ok": True,
                    "job_id": job_id,
                    "state": self._stats["state"],
                }

            image_bytes = _decode_video_b64(str(data.get("image_b64") or ""))
            if is_ok and image_bytes:
                target_str = str(orig_job.get("out_path") or "").strip()
                if not target_str:
                    base_tmp = (self.data_root or Path(DEFAULT_DATA_ROOT)) / "tmp"
                    target_path = base_tmp / f"{job_id}.png"
                else:
                    target_path = Path(target_str)

                out_img_bytes = image_bytes
                ext_low = target_path.suffix.lower()
                if ext_low in {".png", ".webp", ".jpg", ".jpeg"}:
                    try:
                        from PIL import Image

                        with Image.open(io.BytesIO(image_bytes)) as im_dec:
                            rgb_im = im_dec.convert("RGB")
                            buf_im = io.BytesIO()
                            if ext_low == ".webp":
                                rgb_im.save(buf_im, format="WEBP", quality=92, method=4)
                            elif ext_low in {".jpg", ".jpeg"}:
                                rgb_im.save(buf_im, format="JPEG", quality=93, optimize=True)
                            else:
                                rgb_im.save(buf_im, format="PNG", optimize=True)
                            out_img_bytes = buf_im.getvalue()
                    except Exception:
                        out_img_bytes = image_bytes

                _atomic_write_bytes(target_path, out_img_bytes)

                if slot_id:
                    rec = self._slots.setdefault(
                        slot_id,
                        {
                            "slot_id": slot_id,
                            "last_seen": now,
                            "paused": False,
                            "jobs_ok": 0,
                            "last_dispatched_at": 0.0,
                        },
                    )
                    rec["jobs_ok"] = int(rec.get("jobs_ok") or 0) + 1
                    rec["last_error"] = ""
                    self._persist_slot_registry(
                        slot_id,
                        jobs_ok=rec["jobs_ok"],
                        last_error="",
                    )

                self._stats["ok"] += 1
                self._stats["last_result_at"] = utc_now_iso()
                self._results[job_id] = {
                    "ok": True,
                    "job_id": job_id,
                    "job_type": job_type,
                    "status": "ok",
                    "slot_id": slot_id,
                    "out_path": str(target_path),
                    "size_bytes": len(out_img_bytes),
                    "_recorded_at": now,
                }
                self._prune_stale_results_locked()
                self._update_state_locked()
                ev = self._events.get(job_id)
                if ev is not None:
                    ev.set()
                self._queue_cond.notify_all()
                return True, {
                    "ok": True,
                    "job_id": job_id,
                    "state": self._stats["state"],
                    "size_bytes": len(out_img_bytes),
                }

            video_bytes = _decode_video_b64(str(data.get("video_b64") or ""))

            if is_ok and video_bytes:
                target_str = str(orig_job.get("out_path") or "").strip()
                if not target_str:
                    base_tmp = (self.data_root or Path(DEFAULT_DATA_ROOT)) / "tmp"
                    target_path = base_tmp / f"{job_id}.mp4"
                else:
                    target_path = Path(target_str)

                _atomic_write_bytes(target_path, video_bytes)

                if slot_id:
                    rec = self._slots.setdefault(
                        slot_id,
                        {
                            "slot_id": slot_id,
                            "last_seen": now,
                            "paused": False,
                            "jobs_ok": 0,
                            "last_dispatched_at": 0.0,
                        },
                    )
                    rec["jobs_ok"] = int(rec.get("jobs_ok") or 0) + 1
                    rec["last_error"] = ""
                    self._persist_slot_registry(
                        slot_id,
                        jobs_ok=rec["jobs_ok"],
                        last_error="",
                    )

                self._stats["ok"] += 1
                self._stats["last_result_at"] = utc_now_iso()
                self._results[job_id] = {
                    "ok": True,
                    "job_id": job_id,
                    "status": "ok",
                    "slot_id": slot_id,
                    "out_path": str(target_path),
                    "size_bytes": len(video_bytes),
                    "_recorded_at": now,
                }
                self._prune_stale_results_locked()
                self._update_state_locked()
                ev = self._events.get(job_id)
                if ev is not None:
                    ev.set()
                self._queue_cond.notify_all()
                return True, {
                    "ok": True,
                    "job_id": job_id,
                    "state": self._stats["state"],
                    "size_bytes": len(video_bytes),
                }

            err_msg = str(data.get("error") or ("empty_video_payload" if is_ok else status_str))[:240]
            if slot_id:
                if slot_id in self._slots:
                    self._slots[slot_id]["last_error"] = err_msg
                self._persist_slot_registry(slot_id, last_error=err_msg)

            failed_slots = set(orig_job.get("failed_slots") or [])
            if slot_id:
                failed_slots.add(slot_id)
            orig_job["failed_slots"] = sorted(failed_slots)
            if orig_job.get("target_slot_id") == slot_id or not orig_job.get("target_slot_id"):
                orig_job["target_slot_id"] = ""
                orig_job["target_authuser_index"] = None
                orig_job["account_id"] = ""
            requeue_cnt = int(orig_job.get("_requeue_count") or orig_job.get("requeue_count") or 0)
            remaining_healthy = [
                sid
                for sid in self._healthy_slot_ids_locked(now)
                if sid not in failed_slots
            ]
            if remaining_healthy and requeue_cnt < 2 and job_id in self._events and orig_job.get("job_id"):
                orig_job["queued_at"] = now
                orig_job["requeue_count"] = requeue_cnt + 1
                orig_job["_requeue_count"] = requeue_cnt + 1
                self._pending.appendleft(orig_job)
                self._update_state_locked()
                self._queue_cond.notify_all()
                return True, {"ok": True, "requeued": True, "error": err_msg}

            self._resolve_job_failure_locked(
                job_id,
                status="error",
                error=err_msg,
                slot_id=slot_id,
            )
            self._update_state_locked()
            return True, {"ok": True, "requeued": False, "error": err_msg}

    def cancel_job(self, job_id: str) -> bool:
        jid = str(job_id or "").strip()
        if not jid:
            return False
        with self._queue_cond:
            self._cancelled_jobs.append(jid)
            before = len(self._pending)
            self._pending = deque(j for j in self._pending if j.get("job_id") != jid)
            removed = len(self._pending) < before or (jid in self._inflight)
            self._inflight.pop(jid, None)
            self._results.pop(jid, None)
            ev = self._events.pop(jid, None)
            if ev is not None:
                ev.set()
            self._update_state_locked()
            self._prune_stale_results_locked()
            self._queue_cond.notify_all()
            return removed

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
            now = time.time()
            for jid, ev in list(self._events.items()):
                self._results[jid] = {
                    "ok": False,
                    "job_id": jid,
                    "status": "cancelled",
                    "error": "cancelled",
                    "_recorded_at": now,
                }
                ev.set()
            for jid in list(self._results.keys()):
                if jid not in active_waiters:
                    self._results.pop(jid, None)
            self._events.clear()
            self._update_state_locked()
            self._queue_cond.notify_all()
            return count

    def _build_handler_class(self):
        bridge = self

        class FlowBridgeRequestHandler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, format: str, *args: Any) -> None:
                pass

            def _send_cors_headers(self) -> None:
                origin = (self.headers.get("Origin") or "").strip()
                if _is_whitelisted_origin(origin):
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
                try:
                    length = int(self.headers.get("Content-Length") or 0)
                    if 0 < length <= READ_CHUNK_BYTES:
                        _ = self.rfile.read(length)
                except Exception:
                    pass

            def _is_authed(self) -> bool:
                tok = (self.headers.get(TOKEN_HEADER) or "").strip()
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

                if route == "/api/flow/health":
                    self._send_json(200, bridge.get_health_snapshot())
                    return

                if route == "/api/flow/next":
                    if not self._is_authed():
                        self._send_json(401, {"ok": False, "error": "bad_token"})
                        return
                    from urllib.parse import parse_qs

                    qs = parse_qs(parsed.query)
                    slot_id = str((qs.get("slot_id") or ["slot_1"])[0]).strip() or "slot_1"
                    hb = bridge.record_heartbeat(slot_id, dispatch_next=True)
                    job = hb.get("job")
                    if job is None:
                        self._send_json(404, {"ok": False, "reason": "no_pending_job", "slot_id": slot_id})
                        return
                    self._send_json(200, {"ok": True, "slot_id": slot_id, "job": job})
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

                if route == "/api/flow/heartbeat":
                    slot_id = str(data.get("slot_id") or "slot_1").strip() or "slot_1"
                    paused_raw = data.get("paused")
                    paused_val = None if paused_raw is None else bool(paused_raw)
                    wm_raw = data.get("watermark_forced")
                    wm_val = None if wm_raw is None else bool(wm_raw)
                    res = bridge.record_heartbeat(
                        slot_id,
                        paused=paused_val,
                        job_id=data.get("job_id"),
                        tab_url=str(data.get("tab_url") or ""),
                        tab_title=str(data.get("tab_title") or ""),
                        generating=bool(data.get("generating", False)),
                        browser_id=str(data.get("browser_id") or ""),
                        dispatch_next=True,
                        credits_remaining=_coerce_optional_int(data.get("credits_remaining")),
                        account_tier=str(data.get("account_tier") or ""),
                        watermark_forced=wm_val,
                        active_authuser_index=_coerce_optional_int(data.get("active_authuser_index")),
                        driver_source=str(data.get("driver_source") or "http_addon"),
                    )
                    self._send_json(200, res)
                    return

                if route == "/api/flow/result":
                    ok, payload = bridge.record_result(data)
                    if not ok:
                        self._send_json(400, payload)
                        return
                    self._send_json(200, payload)
                    return

                if route == "/api/flow/cancel":
                    jid = str(data.get("job_id") or "").strip()
                    if jid:
                        cancelled = 1 if bridge.cancel_job(jid) else 0
                    else:
                        cancelled = bridge.cancel_all()
                    self._send_json(200, {"ok": True, "cancelled": cancelled})
                    return

                if route == "/api/flow/submit":
                    if (self.headers.get("Origin") or "").strip():
                        self._send_json(403, {"ok": False, "error": "browser_origin_forbidden"})
                        return
                    if not bridge.healthy_slots():
                        self._send_json(503, {"ok": False, "error": "no_healthy_slots"})
                        return
                    timeout_s = float(data.get("timeout_sec") or 240.0)
                    pickup_s = float(data.get("pickup_timeout_sec") or DEFAULT_PICKUP_TIMEOUT_SEC)
                    out_str = str(data.get("out_path") or "").strip()
                    target_out: Path | None = Path(out_str) if out_str else None
                    res_sub = bridge.submit_and_wait(
                        data,
                        out_path=target_out,
                        timeout_sec=timeout_s,
                        pickup_timeout_sec=pickup_s,
                    )
                    self._send_json(200 if res_sub.get("ok") else 502, res_sub)
                    return

                self._send_json(404, {"ok": False, "error": "not_found"})

        return FlowBridgeRequestHandler

    def start(self) -> bool:
        with self._lock:
            if self._running:
                return True
            handler_cls = self._build_handler_class()
            srv = _QuietThreadingHTTPServer((HOST, self.port), handler_cls)
            self._server = srv
            self.port = int(srv.server_port)
            self._running = True
            started_evt = threading.Event()
            self._thread = threading.Thread(
                target=self._serve,
                args=(srv, started_evt),
                name=f"FlowStudioBridge-{self.port}",
                daemon=True,
            )
            self._thread.start()
        started_evt.wait(timeout=2.0)
        self._log(f"FlowStudioBridge listening at http://{HOST}:{self.port}")
        return True

    def _serve(self, srv: _QuietThreadingHTTPServer, started_evt: threading.Event) -> None:
        try:
            started_evt.set()
            srv.serve_forever(poll_interval=0.1)
        except Exception as exc:
            self._log(f"FlowStudioBridge stopped: {exc}")
        finally:
            self._running = False

    def stop(self) -> None:
        with self._lock:
            srv = self._server
            thr = self._thread
            self._server = None
            self._thread = None
            self._running = False
        self.cancel_all()
        if srv is not None:
            if thr is not None and thr.is_alive():
                sh_thread = threading.Thread(target=srv.shutdown, daemon=True)
                sh_thread.start()
                sh_thread.join(timeout=2.0)
            try:
                srv.server_close()
            except Exception:
                pass
            if thr is not None:
                thr.join(timeout=1.0)

    @property
    def is_running(self) -> bool:
        return self._running


_singleton_lock = threading.Lock()
_singleton_bridge: FlowStudioBridge | None = None


def get_flow_bridge(
    port: int = DEFAULT_FLOW_PORT,
    *,
    bridge_token: str | None = None,
    data_root: Path | str | None = DEFAULT_DATA_ROOT,
    log_fn: Callable[[str], None] | None = None,
    on_state_change: Callable[[dict[str, Any]], None] | None = None,
    account_ledger: Any | None = None,
) -> FlowStudioBridge:
    """Get or start the process-wide FlowStudioBridge singleton."""
    global _singleton_bridge
    with _singleton_lock:
        if _singleton_bridge is None or not _singleton_bridge.is_running:
            _singleton_bridge = FlowStudioBridge(
                port=port,
                bridge_token=bridge_token,
                data_root=data_root,
                log_fn=log_fn,
                on_state_change=on_state_change,
                account_ledger=account_ledger,
            )
            _singleton_bridge.start()
        else:
            if on_state_change is not None:
                _singleton_bridge.on_state_change = on_state_change
            if account_ledger is not None:
                _singleton_bridge.account_ledger = account_ledger
        return _singleton_bridge


def get_active_flow_bridge() -> FlowStudioBridge | None:
    """Return the currently running FlowStudioBridge singleton, or None without starting one."""
    with _singleton_lock:
        if _singleton_bridge is not None and _singleton_bridge.is_running:
            return _singleton_bridge
        return None


def stop_flow_bridge() -> None:
    """Stop the active FlowStudioBridge singleton if running."""
    global _singleton_bridge
    with _singleton_lock:
        if _singleton_bridge is not None:
            _singleton_bridge.stop()
            _singleton_bridge = None


def submit_flow_video_job(
    prompt: str,
    ingredient_image_path: Path | str | None = None,
    model_mode: str = "veo_fast",
    aspect_ratio: str = "16:9",
    timeout_sec: float = 240.0,
    *,
    ingredient_paths: list[Path | str] | None = None,
    flow_job_mode: str = "",
    start_frame_path: Path | str | None = None,
    end_frame_path: Path | str | None = None,
    duration_sec: float = 4.5,
    pickup_timeout_sec: float = DEFAULT_PICKUP_TIMEOUT_SEC,
    out_path: Path | str | None = None,
    bridge: FlowStudioBridge | None = None,
    port: int = DEFAULT_FLOW_PORT,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    stop_check: Callable[[], bool] | None = None,
    account_id: str = "",
    authuser_index: int | None = None,
    target_slot_id: str = "",
    ledger: Any | None = None,
) -> Path | None:
    """Synchronously submit a Flow video job and wait for the output .mp4.

    Returns None immediately (< 0.2s) if no bridge is running or zero healthy slots exist.
    """
    active = bridge if bridge is not None else get_active_flow_bridge()
    if active is None or not active.is_running:
        return None
    if not active.healthy_slots():
        return None

    if out_path is not None and str(out_path).strip():
        target_out = Path(out_path)
    else:
        base_root = active.data_root if active.data_root is not None else Path(data_root)
        target_out = base_root / "tmp" / f"flow_{uuid.uuid4().hex[:12]}.mp4"

    eff_ledger = ledger if ledger is not None else getattr(active, "account_ledger", None)
    if ledger is not None and getattr(active, "account_ledger", None) is None:
        active.account_ledger = ledger

    combined_paths: list[str] = []
    if ingredient_image_path is not None and str(ingredient_image_path).strip():
        combined_paths.append(str(ingredient_image_path))
    for p_item in ingredient_paths or []:
        if p_item is not None and str(p_item).strip():
            ps = str(p_item)
            if ps not in combined_paths:
                combined_paths.append(ps)
    combined_paths = combined_paths[:3]

    res = active.submit_and_wait(
        {
            "job_type": "generate",
            "flow_job_mode": str(flow_job_mode or "").strip(),
            "duration_sec": float(duration_sec or 4.5),
            "prompt": str(prompt or ""),
            "ingredient_image_path": combined_paths[0] if combined_paths else "",
            "ingredient_paths": combined_paths,
            "start_frame_path": str(start_frame_path or "").strip() if start_frame_path else "",
            "end_frame_path": str(end_frame_path or "").strip() if end_frame_path else "",
            "model_mode": str(model_mode or "veo_fast"),
            "aspect_ratio": str(aspect_ratio or "16:9"),
            "timeout_sec": float(timeout_sec),
            "account_id": str(account_id or "").strip(),
            "target_authuser_index": authuser_index,
            "target_slot_id": str(target_slot_id or "").strip(),
        },
        out_path=target_out,
        timeout_sec=timeout_sec,
        pickup_timeout_sec=pickup_timeout_sec,
        stop_check=stop_check,
    )
    if res.get("ok") and target_out.is_file() and target_out.stat().st_size > 0:
        return target_out
    if (
        eff_ledger is not None
        and account_id
        and str(res.get("status") or "").lower() == "quota_exhausted"
    ):
        try:
            eff_ledger.mark_account_exhausted(
                str(account_id),
                str(res.get("error") or "quota_exhausted"),
            )
        except Exception:
            pass
    return None


def submit_flow_image_job(
    prompt: str,
    *,
    ingredient_paths: list[Path | str] | None = None,
    aspect_ratio: str = "16:9",
    timeout_sec: float = 120.0,
    pickup_timeout_sec: float = DEFAULT_PICKUP_TIMEOUT_SEC,
    out_path: Path | str | None = None,
    bridge: FlowStudioBridge | None = None,
    port: int = DEFAULT_FLOW_PORT,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    stop_check: Callable[[], bool] | None = None,
    account_id: str = "",
    authuser_index: int | None = None,
    target_slot_id: str = "",
) -> Path | None:
    """Submit a Stage-1 Google Flow `Create Image` (Nano Banana 2.1, 0 credits) job and wait for output image."""
    _ = port
    active = bridge if bridge is not None else get_active_flow_bridge()
    if active is None or not active.is_running or not active.healthy_slots():
        return None

    if out_path is not None and str(out_path).strip():
        target_out = Path(out_path)
    else:
        base_root = active.data_root if active.data_root is not None else Path(data_root)
        target_out = base_root / "tmp" / f"flow_img_{uuid.uuid4().hex[:12]}.png"

    combined_paths: list[str] = []
    for p_item in ingredient_paths or []:
        if p_item is not None and str(p_item).strip():
            ps = str(p_item)
            if ps not in combined_paths:
                combined_paths.append(ps)
    combined_paths = combined_paths[:3]

    res = active.submit_and_wait(
        {
            "job_type": "generate_image",
            "flow_job_mode": "create_image",
            "prompt": str(prompt or ""),
            "ingredient_image_path": combined_paths[0] if combined_paths else "",
            "ingredient_paths": combined_paths,
            "aspect_ratio": str(aspect_ratio or "16:9"),
            "timeout_sec": float(timeout_sec),
            "account_id": str(account_id or "").strip(),
            "target_authuser_index": authuser_index,
            "target_slot_id": str(target_slot_id or "").strip(),
        },
        out_path=target_out,
        timeout_sec=timeout_sec,
        pickup_timeout_sec=pickup_timeout_sec,
        stop_check=stop_check,
    )
    if res.get("ok") and target_out.is_file() and target_out.stat().st_size > 0:
        return target_out
    return None


def inspect_flow_slot_dom(
    *,
    timeout_sec: float = 20.0,
    pickup_timeout_sec: float = DEFAULT_PICKUP_TIMEOUT_SEC,
    bridge: FlowStudioBridge | None = None,
    port: int = DEFAULT_FLOW_PORT,
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> dict[str, Any] | None:
    """Zero-credit DOM inspection on an active Flow browser slot."""
    _ = (port, data_root)
    active = bridge if bridge is not None else get_active_flow_bridge()
    if active is None or not active.is_running or not active.healthy_slots():
        return None
    res = active.submit_and_wait(
        {
            "job_type": "inspect_dom",
            "prompt": "",
            "timeout_sec": float(timeout_sec),
        },
        timeout_sec=timeout_sec,
        pickup_timeout_sec=pickup_timeout_sec,
    )
    meta = res.get("meta") if isinstance(res, dict) else None
    if res.get("ok") and isinstance(meta, dict):
        return meta
    return None


def inspect_composer_modes(
    *,
    flow_job_mode: str = "frames_to_video",
    aspect_ratio: str = "16:9",
    timeout_sec: float = 20.0,
    pickup_timeout_sec: float = DEFAULT_PICKUP_TIMEOUT_SEC,
    bridge: FlowStudioBridge | None = None,
    port: int = DEFAULT_FLOW_PORT,
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> dict[str, Any] | None:
    """Zero-credit Direct Studio composer mode & bilingual DOM label check on an active Flow browser slot."""
    _ = (port, data_root)
    active = bridge if bridge is not None else get_active_flow_bridge()
    if active is None or not active.is_running or not active.healthy_slots():
        return None
    res = active.submit_and_wait(
        {
            "job_type": "inspect_composer_modes",
            "flow_job_mode": str(flow_job_mode or "frames_to_video"),
            "aspect_ratio": str(aspect_ratio or "16:9"),
            "prompt": "",
            "timeout_sec": float(timeout_sec),
        },
        timeout_sec=timeout_sec,
        pickup_timeout_sec=pickup_timeout_sec,
    )
    meta = res.get("meta") if isinstance(res, dict) else None
    if res.get("ok") and isinstance(meta, dict):
        return meta
    return None


def harvest_latest_flow_video(
    out_path: Path | str | None = None,
    *,
    timeout_sec: float = 30.0,
    pickup_timeout_sec: float = DEFAULT_PICKUP_TIMEOUT_SEC,
    bridge: FlowStudioBridge | None = None,
    port: int = DEFAULT_FLOW_PORT,
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> Path | None:
    """Zero-credit harvest of an already-rendered video card from the open Flow tab."""
    _ = port
    active = bridge if bridge is not None else get_active_flow_bridge()
    if active is None or not active.is_running or not active.healthy_slots():
        return None
    if out_path is not None and str(out_path).strip():
        target_out = Path(out_path)
    else:
        base_root = active.data_root if active.data_root is not None else Path(data_root)
        target_out = base_root / "tmp" / f"flow_harvest_{uuid.uuid4().hex[:12]}.mp4"

    res = active.submit_and_wait(
        {
            "job_type": "harvest_latest",
            "prompt": "",
            "timeout_sec": float(timeout_sec),
        },
        out_path=target_out,
        timeout_sec=timeout_sec,
        pickup_timeout_sec=pickup_timeout_sec,
    )
    if res.get("ok") and target_out.is_file() and target_out.stat().st_size > 0:
        return target_out
    return None


def submit_remote_bridge_job(
    job: dict[str, Any],
    *,
    port: int = DEFAULT_FLOW_PORT,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    bridge_token: str | None = None,
    timeout_sec: float = 60.0,
) -> dict[str, Any] | None:
    """Submit a job over 127.0.0.1 HTTP to an already-running local FlowStudioBridge."""
    import urllib.error
    import urllib.request

    tok = (bridge_token or _load_or_create_bridge_token(Path(data_root)) or "").strip()
    if not tok:
        return None
    payload = dict(job)
    payload.setdefault("timeout_sec", float(timeout_sec))
    raw_body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        f"http://{HOST}:{int(port)}/api/flow/submit",
        data=raw_body,
        headers={
            "Content-Type": "application/json",
            TOKEN_HEADER: tok,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=max(5.0, float(timeout_sec) + 5.0)) as resp:
            txt = resp.read().decode("utf-8", errors="replace")
            parsed = json.loads(txt) if txt else {}
            return parsed if isinstance(parsed, dict) else None
    except urllib.error.HTTPError as exc:
        try:
            txt = exc.read().decode("utf-8", errors="replace")
            parsed = json.loads(txt) if txt else {}
            return parsed if isinstance(parsed, dict) else None
        finally:
            exc.close()
    except (urllib.error.URLError, OSError, ValueError, TimeoutError):
        return None


class RemoteFlowBridgeClient:
    """Thin client adapter forwarding submit_and_wait() to an already-running local FlowStudioBridge (e.g. app.py)."""

    def __init__(self, port: int = DEFAULT_FLOW_PORT, data_root: Path | str = DEFAULT_DATA_ROOT) -> None:
        self.port = int(port)
        self.data_root = Path(data_root)

    @property
    def is_running(self) -> bool:
        return bool(self.healthy_slots())

    def healthy_slots(self) -> list[str]:
        import urllib.error
        import urllib.request

        try:
            with urllib.request.urlopen(f"http://{HOST}:{self.port}/api/flow/health", timeout=1.0) as resp:
                data = json.loads(resp.read().decode("utf-8", errors="replace") or "{}")
                if isinstance(data, dict):
                    return list(data.get("healthy_slots") or [])
        except (urllib.error.URLError, OSError, ValueError, TimeoutError):
            pass
        return []

    def submit_and_wait(
        self,
        job: dict[str, Any],
        *,
        out_path: Path | str | None = None,
        timeout_sec: float = 240.0,
        pickup_timeout_sec: float = DEFAULT_PICKUP_TIMEOUT_SEC,
        stop_check: Callable[[], bool] | None = None,
    ) -> dict[str, Any]:
        _ = stop_check
        payload = dict(job)
        if out_path is not None and str(out_path).strip():
            payload["out_path"] = str(out_path)
        payload["timeout_sec"] = float(timeout_sec)
        payload["pickup_timeout_sec"] = float(pickup_timeout_sec)
        res = submit_remote_bridge_job(
            payload,
            port=self.port,
            data_root=self.data_root,
            timeout_sec=timeout_sec,
        )
        return res if isinstance(res, dict) else {"ok": False, "error": "remote_bridge_unreachable"}


__all__ = [
    "DEFAULT_FLOW_PORT",
    "DEFAULT_PICKUP_TIMEOUT_SEC",
    "FlowStudioBridge",
    "HOST",
    "MAX_CONTENT_LENGTH",
    "MAX_TOTAL_INGREDIENTS_RAW_BYTES",
    "READ_CHUNK_BYTES",
    "RemoteFlowBridgeClient",
    "SLOT_HEARTBEAT_TTL_SEC",
    "SLOT_QUOTA_COOLDOWN_SEC",
    "TOKEN_HEADER",
    "get_active_flow_bridge",
    "get_flow_bridge",
    "harvest_latest_flow_video",
    "inspect_composer_modes",
    "inspect_flow_slot_dom",
    "stop_flow_bridge",
    "submit_flow_image_job",
    "submit_flow_video_job",
    "submit_remote_bridge_job",
]
