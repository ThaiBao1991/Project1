"""Multi-slot anti-throttle browser launcher & profile registry for Google Flow."""

from __future__ import annotations

import ctypes
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from making_movie.models import (
    DEFAULT_DATA_ROOT,
    _coerce_float,
    _coerce_int,
    _coerce_str,
    atomic_write_json,
    read_json,
    utc_now_iso,
)

PROFILES_DIR_NAME = "FlowBrowserProfiles"
REGISTRY_FILENAME = "slots_registry.json"
ACTIVE_EDGE_STATUS_FILENAME = "active_edge_status.json"
GOOGLE_FLOW_URL = "https://labs.google/fx/tools/flow"
DEFAULT_FLOW_PORT = 5695
BASE_SLOT_DEBUG_PORT = 9330
ABOVE_NORMAL_PRIORITY_CLASS = 0x00008000

_REGISTRY_LOCK = threading.RLock()
_SAFE_SLOT_RE = re.compile(r"[^a-zA-Z0-9_-]+")
_QUOTA_ERROR_MARKERS = (
    "quota",
    "429",
    "too many requests",
    "out of credits",
    "no credits left",
    "insufficient credits",
    "0 credits",
    "credit limit",
    "credits exhausted",
    "reached your limit",
    "generation limit",
    "daily limit reached",
    "hết tín dụng",
    "hết lượt",
)


def _is_quota_error_text(err: str | None) -> bool:
    text = str(err or "").strip().lower()
    if not text:
        return False
    return any(marker in text for marker in _QUOTA_ERROR_MARKERS)


class _PROCESS_POWER_THROTTLING_STATE(ctypes.Structure):
    _fields_ = [
        ("Version", ctypes.c_ulong),
        ("ControlMask", ctypes.c_ulong),
        ("StateMask", ctypes.c_ulong),
    ]


def profiles_root(data_root: Path | str = DEFAULT_DATA_ROOT) -> Path:
    """Return <data_root>/FlowBrowserProfiles directory path."""
    return Path(data_root) / PROFILES_DIR_NAME


def registry_path(data_root: Path | str = DEFAULT_DATA_ROOT) -> Path:
    """Return <data_root>/FlowBrowserProfiles/slots_registry.json path."""
    return profiles_root(data_root) / REGISTRY_FILENAME


def active_edge_status_path(data_root: Path | str = DEFAULT_DATA_ROOT) -> Path:
    """Return <data_root>/FlowBrowserProfiles/active_edge_status.json path."""
    return profiles_root(data_root) / ACTIVE_EDGE_STATUS_FILENAME


def slot_debug_port(slot_id: str | None) -> int:
    """Deterministic 127.0.0.1 CDP debug port per slot (slot_1 -> 9331, slot_2 -> 9332)."""
    sid = _normalize_slot_id(slot_id)
    m = re.match(r"^slot_(\d+)$", sid, flags=re.IGNORECASE)
    if m:
        idx = max(1, min(500, int(m.group(1))))
        return BASE_SLOT_DEBUG_PORT + idx
    return 9400 + (sum(ord(ch) for ch in sid) % 200)


def _normalize_slot_id(slot_id: str | None) -> str:
    cleaned = _SAFE_SLOT_RE.sub("_", str(slot_id or "").strip()).strip("_")
    return cleaned or "slot_1"


def _slot_sort_key(slot: dict[str, Any]) -> tuple[int, int, str]:
    sid = str(slot.get("slot_id") or "")
    m = re.match(r"^slot_(\d+)$", sid, flags=re.IGNORECASE)
    if m:
        return (0, int(m.group(1)), sid)
    return (1, 0, sid)


def _normalize_slot_entry(
    slot_id: str,
    raw: dict[str, Any] | None,
    *,
    data_root: Path | str,
) -> dict[str, Any]:
    d = raw if isinstance(raw, dict) else {}
    sid = _normalize_slot_id(d.get("slot_id") or slot_id)
    default_profile = str(profiles_root(data_root) / sid)
    profile_dir = _coerce_str(d.get("profile_dir"), default_profile).strip() or default_profile
    auth_raw = d.get("active_authuser_index")
    auth_idx: int | None = None
    if auth_raw is not None and auth_raw != "":
        val = _coerce_int(auth_raw, -1)
        if 0 <= val <= 9:
            auth_idx = val
    return {
        "slot_id": sid,
        "label": _coerce_str(d.get("label"), f"Flow {sid}") or f"Flow {sid}",
        "browser_id": _coerce_str(d.get("browser_id"), "auto") or "auto",
        "profile_dir": profile_dir,
        "created_at": _coerce_str(d.get("created_at"), utc_now_iso()) or utc_now_iso(),
        "cooldown_until": max(0.0, _coerce_float(d.get("cooldown_until"), 0.0)),
        "jobs_ok": max(0, _coerce_int(d.get("jobs_ok"), 0)),
        "last_error": _coerce_str(d.get("last_error"), ""),
        "debug_port": max(0, _coerce_int(d.get("debug_port"), slot_debug_port(sid))),
        "last_pid": max(0, _coerce_int(d.get("last_pid"), 0)),
        "active_authuser_index": auth_idx,
    }


def load_slots_registry(data_root: Path | str = DEFAULT_DATA_ROOT) -> dict[str, Any]:
    """Load slots_registry.json safely without raising on missing/corrupt files."""
    target = registry_path(data_root)
    with _REGISTRY_LOCK:
        if not target.is_file():
            return {"version": 1, "slots": {}}
        try:
            raw = read_json(target)
        except Exception:
            return {"version": 1, "slots": {}}
        if not isinstance(raw, dict):
            return {"version": 1, "slots": {}}
        raw_slots = raw.get("slots")
        slots: dict[str, dict[str, Any]] = {}
        if isinstance(raw_slots, dict):
            for sid, entry in raw_slots.items():
                norm = _normalize_slot_entry(str(sid), entry, data_root=data_root)
                slots[norm["slot_id"]] = norm
        elif isinstance(raw_slots, list):
            for item in raw_slots:
                if isinstance(item, dict):
                    sid = _normalize_slot_id(item.get("slot_id"))
                    norm = _normalize_slot_entry(sid, item, data_root=data_root)
                    slots[norm["slot_id"]] = norm
        return {"version": 1, "slots": slots}


def save_slots_registry(
    registry: dict[str, Any],
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> Path:
    """Persist slots_registry.json atomically with UTF-8 encoding."""
    with _REGISTRY_LOCK:
        raw_slots = registry.get("slots") if isinstance(registry, dict) else {}
        norm_slots: dict[str, dict[str, Any]] = {}
        if isinstance(raw_slots, dict):
            for sid, entry in raw_slots.items():
                norm = _normalize_slot_entry(str(sid), entry, data_root=data_root)
                norm_slots[norm["slot_id"]] = norm
        payload = {"version": 1, "slots": norm_slots}
        return atomic_write_json(registry_path(data_root), payload)


def list_slots(data_root: Path | str = DEFAULT_DATA_ROOT) -> list[dict[str, Any]]:
    """Return sorted list of registered Flow browser slots."""
    reg = load_slots_registry(data_root)
    return sorted(reg["slots"].values(), key=_slot_sort_key)


def create_slot(
    slot_id: str | None = None,
    *,
    label: str = "",
    browser_id: str = "auto",
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> dict[str, Any]:
    """Create or ensure a Flow browser slot and its isolated profile directory."""
    with _REGISTRY_LOCK:
        reg = load_slots_registry(data_root)
        slots = reg["slots"]
        if slot_id and str(slot_id).strip():
            sid = _normalize_slot_id(slot_id)
        else:
            idx = 1
            while f"slot_{idx}" in slots:
                idx += 1
            sid = f"slot_{idx}"

        if sid in slots:
            entry = dict(slots[sid])
            if label.strip():
                entry["label"] = label.strip()
            if browser_id and browser_id != "auto":
                entry["browser_id"] = browser_id
        else:
            profile_dir = profiles_root(data_root) / sid
            entry = _normalize_slot_entry(
                sid,
                {
                    "slot_id": sid,
                    "label": label.strip() or f"Flow {sid}",
                    "browser_id": browser_id or "auto",
                    "profile_dir": str(profile_dir),
                    "created_at": utc_now_iso(),
                    "cooldown_until": 0.0,
                    "jobs_ok": 0,
                    "last_error": "",
                },
                data_root=data_root,
            )

        Path(entry["profile_dir"]).mkdir(parents=True, exist_ok=True)
        slots[sid] = entry
        save_slots_registry(reg, data_root)
        return dict(entry)


def update_slot_metadata(
    slot_id: str,
    *,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    **updates: Any,
) -> dict[str, Any]:
    """Atomically update metadata fields for a slot in slots_registry.json."""
    sid = _normalize_slot_id(slot_id)
    with _REGISTRY_LOCK:
        reg = load_slots_registry(data_root)
        slots = reg["slots"]
        if sid not in slots:
            entry = create_slot(sid, data_root=data_root)
            reg = load_slots_registry(data_root)
            slots = reg["slots"]
        else:
            entry = dict(slots[sid])

        if "label" in updates and updates["label"] is not None:
            entry["label"] = _coerce_str(updates["label"], entry["label"])
        if "browser_id" in updates and updates["browser_id"] is not None:
            entry["browser_id"] = _coerce_str(updates["browser_id"], entry["browser_id"])
        if "profile_dir" in updates and updates["profile_dir"] is not None:
            entry["profile_dir"] = _coerce_str(updates["profile_dir"], entry["profile_dir"])
        if "cooldown_until" in updates and updates["cooldown_until"] is not None:
            entry["cooldown_until"] = max(0.0, _coerce_float(updates["cooldown_until"], 0.0))
        if "jobs_ok" in updates and updates["jobs_ok"] is not None:
            entry["jobs_ok"] = max(0, _coerce_int(updates["jobs_ok"], 0))
        if "increment_jobs_ok" in updates and updates["increment_jobs_ok"]:
            entry["jobs_ok"] = max(0, _coerce_int(entry.get("jobs_ok"), 0)) + int(updates["increment_jobs_ok"])
        if "last_error" in updates and updates["last_error"] is not None:
            entry["last_error"] = _coerce_str(updates["last_error"], "")[:240]
        if "debug_port" in updates and updates["debug_port"] is not None:
            entry["debug_port"] = max(0, _coerce_int(updates["debug_port"], slot_debug_port(sid)))
        if "last_pid" in updates and updates["last_pid"] is not None:
            entry["last_pid"] = max(0, _coerce_int(updates["last_pid"], 0))
        if "active_authuser_index" in updates:
            raw_idx = updates["active_authuser_index"]
            if raw_idx is None or raw_idx == "":
                entry["active_authuser_index"] = None
            else:
                entry["active_authuser_index"] = max(0, min(9, _coerce_int(raw_idx, 0)))

        norm = _normalize_slot_entry(sid, entry, data_root=data_root)
        slots[sid] = norm
        save_slots_registry(reg, data_root)
        return dict(norm)


def _candidate_browser_specs() -> list[dict[str, Any]]:
    pf = os.environ.get("ProgramFiles", r"C:\Program Files")
    pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
    local_app = os.environ.get("LOCALAPPDATA", "")

    edge_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        os.path.join(pf86, "Microsoft", "Edge", "Application", "msedge.exe"),
        os.path.join(pf, "Microsoft", "Edge", "Application", "msedge.exe"),
    ]
    if local_app:
        edge_paths.append(os.path.join(local_app, "Microsoft", "Edge", "Application", "msedge.exe"))
    which_edge = shutil.which("msedge") or shutil.which("msedge.exe")
    if which_edge:
        edge_paths.append(which_edge)

    brave_paths = [
        os.path.join(pf, "BraveSoftware", "Brave-Browser", "Application", "brave.exe"),
        os.path.join(pf86, "BraveSoftware", "Brave-Browser", "Application", "brave.exe"),
    ]
    if local_app:
        brave_paths.append(
            os.path.join(local_app, "BraveSoftware", "Brave-Browser", "Application", "brave.exe")
        )
    which_brave = shutil.which("brave") or shutil.which("brave.exe")
    if which_brave:
        brave_paths.append(which_brave)

    chrome_paths = [
        os.path.join(pf, "Google", "Chrome", "Application", "chrome.exe"),
        os.path.join(pf86, "Google", "Chrome", "Application", "chrome.exe"),
    ]
    if local_app:
        chrome_paths.append(os.path.join(local_app, "Google", "Chrome", "Application", "chrome.exe"))
    which_chrome = shutil.which("chrome") or shutil.which("chrome.exe") or shutil.which("google-chrome")
    if which_chrome:
        chrome_paths.append(which_chrome)

    return [
        {
            "id": "msedge",
            "label": "Microsoft Edge (Auto-load Addon)",
            "exe_name": "msedge.exe",
            "supports_load_ext": True,
            "paths": edge_paths,
        },
        {
            "id": "brave",
            "label": "Brave Browser (Auto-load Addon)",
            "exe_name": "brave.exe",
            "supports_load_ext": True,
            "paths": brave_paths,
        },
        {
            "id": "chrome",
            "label": "Google Chrome (Load unpacked manually)",
            "exe_name": "chrome.exe",
            "supports_load_ext": False,
            "paths": chrome_paths,
        },
    ]


def discover_installed_browsers(custom_exe: str = "") -> list[dict[str, Any]]:
    """Discover installed Chromium browsers: Edge -> Brave -> Chrome -> custom .exe."""
    found: list[dict[str, Any]] = []
    for spec in _candidate_browser_specs():
        seen_paths: set[str] = set()
        for raw_path in spec["paths"]:
            if not raw_path:
                continue
            key = os.path.normcase(os.path.abspath(raw_path))
            if key in seen_paths:
                continue
            seen_paths.add(key)
            if os.path.isfile(raw_path):
                found.append(
                    {
                        "id": spec["id"],
                        "label": spec["label"],
                        "exe": raw_path,
                        "exe_name": spec["exe_name"],
                        "supports_load_ext": bool(spec["supports_load_ext"]),
                    }
                )
                break

    custom_clean = str(custom_exe or "").strip().strip('"')
    if custom_clean and os.path.isfile(custom_clean):
        exe_name = os.path.basename(custom_clean).lower()
        found.append(
            {
                "id": "custom",
                "label": f"Custom ({os.path.basename(custom_clean)})",
                "exe": custom_clean,
                "exe_name": exe_name,
                "supports_load_ext": exe_name != "chrome.exe",
            }
        )
    return found


def build_anti_throttle_args(
    exe_path: str | Path,
    profile_dir: str | Path,
    *,
    addon_dir: str | Path = "",
    target_url: str = "",
    debug_port: int = 0,
) -> list[str]:
    """Build Chromium launch arguments disabling background throttling & occlusion."""
    exe_str = str(exe_path)
    exe_name = os.path.basename(exe_str).lower()
    args = [
        exe_str,
        f"--user-data-dir={str(profile_dir)}",
        "--disable-renderer-backgrounding",
        "--disable-backgrounding-occluded-windows",
        "--disable-background-timer-throttling",
        "--disable-ipc-flooding-protection",
        "--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling,BackForwardCache,Prerender2",
        "--js-flags=--max-old-space-size=1024",
        "--no-first-run",
        "--no-default-browser-check",
        "--window-size=1200,820",
    ]
    if int(debug_port or 0) > 0:
        args.append(f"--remote-debugging-port={int(debug_port)}")
        args.append("--remote-allow-origins=http://127.0.0.1:*")
    addon_str = str(addon_dir or "").strip()
    if addon_str and os.path.isdir(addon_str) and exe_name != "chrome.exe":
        args.append(f"--load-extension={addon_str}")

    url_str = str(target_url or "").strip()
    if url_str:
        args.append(url_str)
    return args


def disable_ecoqos_and_elevate(
    pid: int,
    target_priority: int = ABOVE_NORMAL_PRIORITY_CLASS,
) -> dict[str, Any]:
    """Best-effort Win32 process priority elevation and EcoQoS disable."""
    if sys.platform != "win32" or int(pid or 0) <= 0:
        return {"ok": False, "pid": int(pid or 0), "ecoqos_disabled": False}

    PROCESS_SET_INFORMATION = 0x0200
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    ProcessPowerThrottling = 4
    PROCESS_POWER_THROTTLING_EXECUTION_SPEED = 0x1

    try:
        k32 = ctypes.windll.kernel32
        k32.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
        k32.OpenProcess.restype = ctypes.c_void_p
        k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
        k32.SetPriorityClass.restype = ctypes.c_int
        k32.CloseHandle.argtypes = [ctypes.c_void_p]

        h_proc = k32.OpenProcess(
            PROCESS_SET_INFORMATION | PROCESS_QUERY_LIMITED_INFORMATION,
            0,
            int(pid),
        )
        if not h_proc:
            return {"ok": False, "pid": int(pid), "ecoqos_disabled": False}
        try:
            priority_set = bool(k32.SetPriorityClass(h_proc, int(target_priority)))
            eco_cleared = False
            set_proc_info = getattr(k32, "SetProcessInformation", None)
            if set_proc_info is not None:
                try:
                    set_proc_info.argtypes = [
                        ctypes.c_void_p,
                        ctypes.c_int,
                        ctypes.c_void_p,
                        ctypes.c_ulong,
                    ]
                    set_proc_info.restype = ctypes.c_int
                    pstate = _PROCESS_POWER_THROTTLING_STATE(
                        Version=1,
                        ControlMask=PROCESS_POWER_THROTTLING_EXECUTION_SPEED,
                        StateMask=0,
                    )
                    eco_cleared = bool(
                        set_proc_info(
                            h_proc,
                            ProcessPowerThrottling,
                            ctypes.byref(pstate),
                            ctypes.sizeof(pstate),
                        )
                    )
                except Exception:
                    eco_cleared = False
            return {
                "ok": True,
                "pid": int(pid),
                "priority_set": priority_set,
                "ecoqos_disabled": eco_cleared,
            }
        finally:
            k32.CloseHandle(h_proc)
    except Exception:
        return {"ok": False, "pid": int(pid), "ecoqos_disabled": False}


def _select_browser(
    browsers: list[dict[str, Any]],
    browser_choice: str,
    custom_exe: str,
) -> dict[str, Any]:
    choice = str(browser_choice or "auto").strip().lower()
    if choice in ("", "auto"):
        for preferred in ("msedge", "brave", "chrome"):
            for b in browsers:
                if b["id"] == preferred:
                    return b
        return browsers[0]

    for b in browsers:
        if b["id"].lower() == choice or b["exe_name"].lower() == choice:
            return b
    if "edge" in choice:
        for b in browsers:
            if b["id"] == "msedge":
                return b
    if "brave" in choice:
        for b in browsers:
            if b["id"] == "brave":
                return b
    if "chrome" in choice:
        for b in browsers:
            if b["id"] == "chrome":
                return b
    if custom_exe and os.path.isfile(custom_exe):
        exe_name = os.path.basename(custom_exe).lower()
        return {
            "id": "custom",
            "label": f"Custom ({os.path.basename(custom_exe)})",
            "exe": custom_exe,
            "exe_name": exe_name,
            "supports_load_ext": exe_name != "chrome.exe",
        }
    return browsers[0]


def sync_addon_local_bridge_config(
    bridge_token: str,
    bridge_port: int = DEFAULT_FLOW_PORT,
    *,
    addon_dir: str | Path | None = None,
    data_root: Path | str | None = None,
) -> Path | None:
    """Write unpacked extension _local_bridge_config.json so slots auto-load token without pasting."""
    tok = str(bridge_token or "").strip()
    if not tok:
        return None
    repo_root = Path(__file__).resolve().parent.parent
    if addon_dir is not None:
        target_dir = Path(addon_dir)
    elif data_root is not None and os.path.normcase(os.path.abspath(str(data_root))) != os.path.normcase(
        os.path.abspath(DEFAULT_DATA_ROOT)
    ):
        target_dir = Path(data_root) / "MakingMovieFlowAddon"
    else:
        target_dir = repo_root / "MakingMovieFlowAddon"
    if not target_dir.is_dir():
        return None
    cfg_path = target_dir / "_local_bridge_config.json"
    atomic_write_json(
        cfg_path,
        {
            "mm_token": tok,
            "mm_port": _coerce_int(bridge_port, DEFAULT_FLOW_PORT),
        },
    )
    return cfg_path


def build_flow_account_url(
    slot_id: str = "slot_1",
    bridge_port: int = DEFAULT_FLOW_PORT,
    authuser_index: int | None = None,
    project_path: str = "",
) -> str:
    """Build a token-free Flow URL scoped to slot_id, bridge_port, and optional /u/<index>."""
    sid = _normalize_slot_id(slot_id)
    port_num = _coerce_int(bridge_port, DEFAULT_FLOW_PORT)
    if port_num < 1 or port_num > 65535:
        port_num = DEFAULT_FLOW_PORT
    query = f"mm_slot={urllib.parse.quote(sid)}&mm_port={port_num}"
    clean_proj = str(project_path or "").strip().lstrip("/")

    if authuser_index is None:
        if clean_proj:
            return f"https://flow.google.com/{clean_proj}?{query}"
        return f"{GOOGLE_FLOW_URL}?{query}"

    idx = int(authuser_index)
    if idx < 0 or idx > 9:
        raise ValueError(f"authuser_index must be in 0..9, got {idx}")
    base = f"https://flow.google.com/u/{idx}"
    if clean_proj:
        base = f"{base}/{clean_proj}"
    return f"{base}?{query}"


def _ensure_slot_download_preference(profile_dir: str | Path) -> Path:
    """Ensure <profile_dir>/downloads exists and Chromium Default/Preferences points there."""
    prof = Path(profile_dir)
    dl_dir = prof / "downloads"
    dl_dir.mkdir(parents=True, exist_ok=True)
    default_dir = prof / "Default"
    default_dir.mkdir(parents=True, exist_ok=True)
    prefs_path = default_dir / "Preferences"
    prefs: dict[str, Any] = {}
    if prefs_path.is_file():
        try:
            loaded = read_json(prefs_path)
            if isinstance(loaded, dict):
                prefs = loaded
        except Exception:
            prefs = {}
    dl_section = prefs.get("download")
    if not isinstance(dl_section, dict):
        dl_section = {}
    if dl_section.get("default_directory") != str(dl_dir) or dl_section.get("prompt_for_download") is not False:
        dl_section["default_directory"] = str(dl_dir)
        dl_section["prompt_for_download"] = False
        prefs["download"] = dl_section
        try:
            atomic_write_json(prefs_path, prefs)
        except Exception:
            pass
    return dl_dir


def launch_flow_slot(
    slot_id: str = "slot_1",
    *,
    browser_choice: str = "auto",
    custom_exe: str = "",
    bridge_port: int = DEFAULT_FLOW_PORT,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    addon_dir: str | Path | None = None,
    target_url: str | None = None,
    debug_port: int | None = None,
    authuser_index: int = 0,
) -> dict[str, Any]:
    """Launch an isolated anti-throttle browser instance for a Google Flow slot (or reuse live window)."""
    idx = int(authuser_index)
    if idx < 0 or idx > 9:
        raise ValueError(f"authuser_index must be in 0..9, got {idx}")

    browsers = discover_installed_browsers(custom_exe=custom_exe)
    if not browsers:
        return {
            "ok": False,
            "error": "No Edge, Brave, Chrome, or custom browser executable found.",
        }

    chosen = _select_browser(browsers, browser_choice, custom_exe)
    sid = _normalize_slot_id(slot_id)
    resolved_debug_port = slot_debug_port(sid) if debug_port is None else max(0, int(debug_port))
    slot = create_slot(sid, browser_id=chosen["id"], data_root=data_root)
    if slot.get("browser_id") != chosen["id"] or int(slot.get("debug_port") or 0) != resolved_debug_port:
        slot = update_slot_metadata(
            sid,
            data_root=data_root,
            browser_id=chosen["id"],
            debug_port=resolved_debug_port,
        )

    download_dir = _ensure_slot_download_preference(slot["profile_dir"])
    repo_root = Path(__file__).resolve().parent.parent
    resolved_addon = str(addon_dir) if addon_dir is not None else str(repo_root / "MakingMovieFlowAddon")
    port_num = _coerce_int(bridge_port, DEFAULT_FLOW_PORT)
    if port_num < 1 or port_num > 65535:
        port_num = DEFAULT_FLOW_PORT

    explicit_url = str(target_url or "").strip()
    if explicit_url:
        url = explicit_url
    elif idx > 0:
        url = build_flow_account_url(sid, port_num, authuser_index=idx)
    else:
        url = build_flow_account_url(sid, port_num, authuser_index=None)

    # Live PID preservation: reuse running slot window instead of overwriting last_pid with transient handoff PID.
    has_live_markers = (
        _coerce_int(slot.get("last_pid"), 0) > 0
        or (Path(slot["profile_dir"]) / "DevToolsActivePort").is_file()
        or (Path(slot["profile_dir"]) / "lockfile").is_file()
    )
    live_info = detect_running_slot_edge(
        sid,
        data_root=data_root,
        scan_processes=has_live_markers,
        persist_status=False,
    )
    live_pid = _coerce_int(live_info.get("primary_pid"), 0)
    if live_info.get("window_open") and live_pid > 0 and (live_info.get("cdp_open") or live_info.get("root_pids")):
        eco_info = disable_ecoqos_and_elevate(live_pid)
        switched_info: dict[str, Any] | None = None
        active_tab_url = str(live_info.get("active_tab_url") or "")
        if live_info.get("cdp_open") and not explicit_url:
            cur_u_match = re.search(r"/u/(\d+)(?:/|\?|$)", active_tab_url)
            cur_u = int(cur_u_match.group(1)) if cur_u_match else 0
            if cur_u != idx:
                switched_info = switch_slot_account(sid, idx, data_root=data_root)
                if switched_info.get("url"):
                    active_tab_url = str(switched_info["url"])
                    url = active_tab_url
        return {
            "ok": True,
            "reused_existing": True,
            "slot_id": sid,
            "pid": live_pid,
            "debug_port": resolved_debug_port,
            "authuser_index": idx,
            "browser": chosen,
            "profile_dir": slot["profile_dir"],
            "download_dir": str(download_dir),
            "addon_dir": resolved_addon,
            "auto_loaded_addon": bool(chosen.get("supports_load_ext")),
            "url": active_tab_url or url,
            "args": [],
            "ecoqos_info": eco_info,
            "switch_result": switched_info,
        }

    cmd = build_anti_throttle_args(
        chosen["exe"],
        slot["profile_dir"],
        addon_dir=resolved_addon,
        target_url=url,
        debug_port=resolved_debug_port,
    )

    creationflags = ABOVE_NORMAL_PRIORITY_CLASS if sys.platform == "win32" else 0
    startupinfo = None
    if sys.platform == "win32" and hasattr(subprocess, "STARTUPINFO"):
        startupinfo = subprocess.STARTUPINFO()
        startupinfo.dwFlags |= getattr(subprocess, "STARTF_USESHOWWINDOW", 1)
        startupinfo.wShowWindow = 1  # SW_SHOWNORMAL so hidden consoles still show browser UI
    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creationflags,
            startupinfo=startupinfo,
        )
    except OSError as exc:
        update_slot_metadata(sid, data_root=data_root, last_error=f"launch_failed: {exc}")
        return {"ok": False, "slot_id": sid, "error": f"Failed to launch browser: {exc}"}

    launched_pid = int(getattr(proc, "pid", 0) or 0)
    update_slot_metadata(
        sid,
        data_root=data_root,
        debug_port=resolved_debug_port,
        last_pid=launched_pid,
        active_authuser_index=idx,
        last_error="",
    )
    eco_info = disable_ecoqos_and_elevate(launched_pid)
    return {
        "ok": True,
        "reused_existing": False,
        "slot_id": sid,
        "pid": launched_pid,
        "debug_port": resolved_debug_port,
        "authuser_index": idx,
        "browser": chosen,
        "profile_dir": slot["profile_dir"],
        "download_dir": str(download_dir),
        "addon_dir": resolved_addon,
        "auto_loaded_addon": bool(chosen.get("supports_load_ext")),
        "url": url,
        "args": cmd,
        "ecoqos_info": eco_info,
    }


def probe_slot_cdp_tabs(debug_port: int, *, timeout_sec: float = 0.25) -> dict[str, Any]:
    """Inspect exact Edge/Chromium window & open Flow tabs via 127.0.0.1:<debug_port>."""
    port_num = _coerce_int(debug_port, 0)
    if port_num <= 0 or port_num > 65535:
        return {"cdp_open": False, "debug_port": port_num, "browser_version": "", "tabs": [], "flow_tabs": []}

    try:
        with socket.create_connection(("127.0.0.1", port_num), timeout=min(0.12, timeout_sec)):
            pass
    except OSError:
        return {"cdp_open": False, "debug_port": port_num, "browser_version": "", "tabs": [], "flow_tabs": []}

    version_str = ""
    cdp_open = False
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port_num}/json/version", timeout=timeout_sec) as resp:
            vdata = json.loads(resp.read().decode("utf-8", errors="replace") or "{}")
            if isinstance(vdata, dict):
                cdp_open = True
                version_str = str(vdata.get("Browser") or vdata.get("User-Agent") or "")[:120]
    except (urllib.error.URLError, OSError, ValueError, TimeoutError):
        return {"cdp_open": False, "debug_port": port_num, "browser_version": "", "tabs": [], "flow_tabs": []}

    tabs_clean: list[dict[str, str]] = []
    flow_tabs: list[dict[str, str]] = []
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port_num}/json/list", timeout=timeout_sec) as resp:
            raw_list = json.loads(resp.read().decode("utf-8", errors="replace") or "[]")
            if isinstance(raw_list, list):
                for item in raw_list:
                    if not isinstance(item, dict):
                        continue
                    t_type = str(item.get("type") or "")
                    if t_type not in ("page", ""):
                        continue
                    t_url = str(item.get("url") or "")[:240]
                    t_title = str(item.get("title") or "")[:140]
                    rec = {"id": str(item.get("id") or ""), "title": t_title, "url": t_url}
                    tabs_clean.append(rec)
                    if "flow.google.com" in t_url.lower() or "labs.google" in t_url.lower():
                        flow_tabs.append(rec)
    except (urllib.error.URLError, OSError, ValueError, TimeoutError):
        pass

    return {
        "cdp_open": cdp_open,
        "debug_port": port_num,
        "browser_version": version_str,
        "tabs": tabs_clean[:12],
        "flow_tabs": flow_tabs[:6],
    }


def find_slot_browser_pids(profile_dir: str | Path) -> dict[str, list[int]]:
    """Find running Edge/Brave/Chrome PIDs bound to the exact slot --user-data-dir."""
    prof_str = str(profile_dir or "").strip()
    if sys.platform != "win32" or not prof_str:
        return {"root_pids": [], "all_pids": []}
    norm_needle = os.path.normcase(os.path.abspath(prof_str))
    ps_cmd = (
        "Get-CimInstance Win32_Process -Filter "
        "\"Name='msedge.exe' OR Name='brave.exe' OR Name='chrome.exe'\" "
        "| Select-Object ProcessId,CommandLine | ConvertTo-Json -Compress"
    )
    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        proc = subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", ps_cmd],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=3.5,
            creationflags=creationflags,
        )
        raw = (proc.stdout or "").strip()
        if not raw:
            return {"root_pids": [], "all_pids": []}
        parsed = json.loads(raw)
        rows = parsed if isinstance(parsed, list) else ([parsed] if isinstance(parsed, dict) else [])
    except Exception:
        return {"root_pids": [], "all_pids": []}

    needle_re = re.compile(re.escape(norm_needle) + r'(?:[\\/"\'\s]|$)')
    root_pids: list[int] = []
    all_pids: list[int] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        cmd_line = os.path.normcase(str(row.get("CommandLine") or ""))
        if not needle_re.search(cmd_line):
            continue
        pid_val = _coerce_int(row.get("ProcessId"), 0)
        if pid_val <= 0:
            continue
        all_pids.append(pid_val)
        if "--type=" not in cmd_line:
            root_pids.append(pid_val)

    return {"root_pids": sorted(set(root_pids)), "all_pids": sorted(set(all_pids))}


def boost_slot_browser_priority(
    slot_id: str = "slot_1",
    *,
    data_root: Path | str = DEFAULT_DATA_ROOT,
) -> dict[str, Any]:
    """Elevate process priority and disable Windows 11 EcoQoS for all processes of a Flow slot."""
    sid = _normalize_slot_id(slot_id)
    reg = load_slots_registry(data_root)
    slot = reg["slots"].get(sid) or create_slot(sid, data_root=data_root)
    pids_info = find_slot_browser_pids(slot["profile_dir"])
    targets = pids_info["all_pids"] or ([int(slot.get("last_pid"))] if int(slot.get("last_pid") or 0) > 0 else [])
    boosted = 0
    eco_disabled = 0
    for pid in targets:
        res = disable_ecoqos_and_elevate(pid)
        if res.get("ok"):
            boosted += 1
        if res.get("ecoqos_disabled"):
            eco_disabled += 1
    return {
        "ok": boosted > 0,
        "slot_id": sid,
        "root_pids": pids_info["root_pids"],
        "total_processes": len(targets),
        "boosted": boosted,
        "ecoqos_disabled": eco_disabled,
    }


def detect_running_slot_edge(
    slot_id: str = "slot_1",
    *,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    bridge_health: dict[str, Any] | None = None,
    scan_processes: bool = True,
    persist_status: bool = True,
) -> dict[str, Any]:
    """Identify the exact Microsoft Edge window (PID, CDP port, tab URL/title, Addon state) for a slot."""
    sid = _normalize_slot_id(slot_id)
    reg = load_slots_registry(data_root)
    slot = reg["slots"].get(sid) or _normalize_slot_entry(sid, None, data_root=data_root)
    dbg_port = _coerce_int(slot.get("debug_port"), slot_debug_port(sid))

    cdp_info = probe_slot_cdp_tabs(dbg_port)
    pids_info = (
        find_slot_browser_pids(slot["profile_dir"])
        if scan_processes
        else {"root_pids": [], "all_pids": []}
    )

    hb_slot = ((bridge_health or {}).get("slots") or {}).get(sid) if isinstance(bridge_health, dict) else None
    addon_online = bool(hb_slot and sid in ((bridge_health or {}).get("active_slots") or []))
    addon_healthy = bool(hb_slot and hb_slot.get("healthy"))

    primary_pid = (
        pids_info["root_pids"][0]
        if pids_info["root_pids"]
        else (_coerce_int(slot.get("last_pid"), 0) if cdp_info["cdp_open"] else 0)
    )
    if primary_pid > 0 and primary_pid != _coerce_int(slot.get("last_pid"), 0):
        try:
            update_slot_metadata(sid, data_root=data_root, last_pid=primary_pid, debug_port=dbg_port)
        except Exception:
            pass

    active_tab_url = ""
    active_tab_title = ""
    if isinstance(hb_slot, dict) and hb_slot.get("tab_url"):
        active_tab_url = str(hb_slot.get("tab_url") or "")
        active_tab_title = str(hb_slot.get("tab_title") or "")
    if cdp_info["flow_tabs"]:
        if not active_tab_url:
            active_tab_url = cdp_info["flow_tabs"][0].get("url", "")
        if not active_tab_title:
            active_tab_title = cdp_info["flow_tabs"][0].get("title", "")

    window_alive = bool(pids_info["root_pids"] or cdp_info["cdp_open"] or addon_online)
    status = {
        "slot_id": sid,
        "browser_id": str((hb_slot or {}).get("browser_id") or slot.get("browser_id") or "msedge"),
        "profile_dir": str(slot.get("profile_dir") or ""),
        "window_open": window_alive,
        "primary_pid": primary_pid,
        "root_pids": pids_info["root_pids"],
        "process_count": len(pids_info["all_pids"]),
        "debug_port": dbg_port,
        "cdp_open": bool(cdp_info["cdp_open"]),
        "browser_version": cdp_info["browser_version"],
        "addon_online": addon_online,
        "addon_healthy": addon_healthy,
        "active_tab_url": active_tab_url,
        "active_tab_title": active_tab_title,
        "flow_tabs": cdp_info["flow_tabs"],
        "bridge_port": _coerce_int((bridge_health or {}).get("port"), DEFAULT_FLOW_PORT),
        "bridge_online": bool(bridge_health and bridge_health.get("ok")),
        "updated_at": utc_now_iso(),
    }
    if persist_status:
        try:
            atomic_write_json(active_edge_status_path(data_root), status)
        except Exception:
            pass
    return status


def _terminate_pid_strict(pid: int) -> bool:
    pid_val = int(pid or 0)
    if pid_val <= 0:
        return False
    if sys.platform == "win32":
        creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        try:
            proc = subprocess.run(
                ["taskkill", "/PID", str(pid_val), "/T", "/F"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=4.0,
                creationflags=creationflags,
            )
            return proc.returncode == 0
        except Exception:
            return False
    try:
        os.kill(pid_val, signal.SIGTERM)
        return True
    except OSError:
        return False


def close_flow_slot(
    slot_id: str = "slot_1",
    *,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    timeout_sec: float = 5.0,
) -> dict[str, Any]:
    """Gracefully close only the Edge/Chromium processes bound to slot_id's profile_dir."""
    sid = _normalize_slot_id(slot_id)
    reg = load_slots_registry(data_root)
    slot = reg["slots"].get(sid) or _normalize_slot_entry(sid, None, data_root=data_root)
    profile_dir = str(slot.get("profile_dir") or "")
    dbg_port = _coerce_int(slot.get("debug_port"), slot_debug_port(sid))

    cdp_closed = False
    cdp_info = probe_slot_cdp_tabs(dbg_port, timeout_sec=0.3)
    if cdp_info.get("cdp_open"):
        try:
            from making_movie import flow_cdp_driver

            cdp_closed = bool(
                flow_cdp_driver.close_browser_via_cdp(dbg_port, timeout_sec=min(3.0, float(timeout_sec)))
            )
        except Exception:
            cdp_closed = False

    wait_end = time.monotonic() + min(2.0, max(0.1, float(timeout_sec)))
    pids_info = find_slot_browser_pids(profile_dir)
    if cdp_closed and pids_info["all_pids"]:
        while time.monotonic() < wait_end:
            time.sleep(0.2)
            pids_info = find_slot_browser_pids(profile_dir)
            if not pids_info["all_pids"]:
                break

    terminated_pids: list[int] = []
    if pids_info["all_pids"]:
        targets = pids_info["root_pids"] or pids_info["all_pids"]
        for pid in targets:
            if _terminate_pid_strict(pid):
                terminated_pids.append(int(pid))
        if terminated_pids:
            time.sleep(0.25)
            pids_info = find_slot_browser_pids(profile_dir)
            for pid in pids_info["all_pids"]:
                if _terminate_pid_strict(pid):
                    terminated_pids.append(int(pid))
            pids_info = find_slot_browser_pids(profile_dir)

    remaining_pids = list(pids_info["all_pids"])
    if not remaining_pids and sid in reg["slots"]:
        try:
            update_slot_metadata(sid, data_root=data_root, last_pid=0)
        except Exception:
            pass

    return {
        "ok": len(remaining_pids) == 0,
        "slot_id": sid,
        "profile_dir": profile_dir,
        "debug_port": dbg_port,
        "cdp_closed": cdp_closed,
        "terminated_pids": sorted(set(terminated_pids)),
        "remaining_pids": remaining_pids,
    }


def switch_slot_account(
    slot_id: str,
    target_authuser_index: int,
    *,
    data_root: Path | str = DEFAULT_DATA_ROOT,
    bridge: Any | None = None,
    timeout_sec: float = 20.0,
) -> dict[str, Any]:
    """Switch active Google /u/<index> account in an idle running Flow slot via CDP."""
    sid = _normalize_slot_id(slot_id)
    idx = int(target_authuser_index)
    if idx < 0 or idx > 9:
        raise ValueError(f"target_authuser_index must be in 0..9, got {idx}")

    bridge_port = DEFAULT_FLOW_PORT
    if bridge is not None:
        bridge_port = _coerce_int(getattr(bridge, "port", DEFAULT_FLOW_PORT), DEFAULT_FLOW_PORT)
        try:
            snap = bridge.get_health_snapshot()
        except Exception:
            snap = {}
        slot_snap = ((snap or {}).get("slots") or {}).get(sid) if isinstance(snap, dict) else None
        if isinstance(slot_snap, dict) and (slot_snap.get("generating") or slot_snap.get("job_id")):
            return {
                "ok": False,
                "slot_id": sid,
                "target_authuser_index": idx,
                "error": "slot_busy_cannot_switch",
            }

    reg = load_slots_registry(data_root)
    slot = reg["slots"].get(sid) or _normalize_slot_entry(sid, None, data_root=data_root)
    dbg_port = _coerce_int(slot.get("debug_port"), slot_debug_port(sid))

    from making_movie import flow_cdp_driver

    res = flow_cdp_driver.switch_account_via_cdp(
        dbg_port,
        idx,
        slot_id=sid,
        bridge_port=bridge_port,
        timeout_sec=float(timeout_sec),
    )
    if res.get("ok"):
        prev_u = slot.get("active_authuser_index")
        prev_err = str(slot.get("last_error") or "")
        clear_quota_err = (prev_u is None or prev_u != idx) and _is_quota_error_text(prev_err)
        if sid in reg["slots"]:
            try:
                upd_kwargs: dict[str, Any] = {
                    "cooldown_until": 0.0,
                    "active_authuser_index": idx,
                }
                if clear_quota_err:
                    upd_kwargs["last_error"] = ""
                update_slot_metadata(sid, data_root=data_root, **upd_kwargs)
            except Exception:
                pass
        target_bridge = bridge
        if target_bridge is None:
            try:
                from making_movie import flow_studio_bridge

                target_bridge = flow_studio_bridge.get_active_flow_bridge()
            except Exception:
                target_bridge = None
        if target_bridge is not None:
            clear_fn = getattr(target_bridge, "clear_slot_cooldown", None)
            if callable(clear_fn):
                try:
                    clear_fn(
                        sid,
                        active_authuser_index=idx,
                        clear_quota_error=(prev_u is None or prev_u != idx),
                    )
                except Exception:
                    pass
    return {"slot_id": sid, "target_authuser_index": idx, **res}


__all__ = [
    "ABOVE_NORMAL_PRIORITY_CLASS",
    "ACTIVE_EDGE_STATUS_FILENAME",
    "BASE_SLOT_DEBUG_PORT",
    "DEFAULT_FLOW_PORT",
    "GOOGLE_FLOW_URL",
    "PROFILES_DIR_NAME",
    "REGISTRY_FILENAME",
    "active_edge_status_path",
    "boost_slot_browser_priority",
    "build_anti_throttle_args",
    "build_flow_account_url",
    "close_flow_slot",
    "create_slot",
    "detect_running_slot_edge",
    "disable_ecoqos_and_elevate",
    "discover_installed_browsers",
    "find_slot_browser_pids",
    "launch_flow_slot",
    "list_slots",
    "load_slots_registry",
    "probe_slot_cdp_tabs",
    "profiles_root",
    "registry_path",
    "save_slots_registry",
    "slot_debug_port",
    "switch_slot_account",
    "sync_addon_local_bridge_config",
    "update_slot_metadata",
]
