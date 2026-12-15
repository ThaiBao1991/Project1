"""Dedicated Anti-Throttle AI Browser Launcher & Discovery for AskCpl (v2.1.5).

Solves background Chrome/Edge throttling at the C++ engine level by:
  1. Discovering installed Chromium browsers (Google Chrome, Microsoft Edge, Brave, or custom .exe).
  2. Launching an isolated, lightweight `AskCpl_AI_Profile` (log in once to Gemini/Grok, zero tab clutter
     from personal profiles) with Chromium's native anti-backgrounding flags:
       - `--disable-renderer-backgrounding` (prevents Chromium from demoting hidden tabs to Idle + EcoQoS)
       - `--disable-backgrounding-occluded-windows` (prevents occlusion freeze when covered by other apps)
       - `--disable-background-timer-throttling`
       - `--disable-ipc-flooding-protection`
       - `--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling`
  3. Automatically elevating launched browser processes to `ABOVE_NORMAL_PRIORITY_CLASS` and disabling
     Windows 11 Efficiency Mode (`EcoQoS`) via `memory_governor.boost_browser_priority_and_disable_ecoqos`.
"""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import time
from typing import Any

PLATFORM_URLS: dict[str, str] = {
    "gemini": "https://gemini.google.com/app?hl=vi",
    "grok": "https://grok.com/",
    "chatgpt": "https://chatgpt.com/",
    "copilot": "https://copilot.microsoft.com/",
    "claude": "https://claude.ai/new",
    "perplexity": "https://www.perplexity.ai/",
    "deepseek": "https://chat.deepseek.com/",
}


def _candidate_browser_specs() -> list[dict[str, Any]]:
    local_app = os.environ.get("LOCALAPPDATA", "")
    pf = os.environ.get("ProgramFiles", r"C:\Program Files")
    pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
    return [
        {
            "id": "msedge",
            "label": "Microsoft Edge (Khuyên dùng · Tự nạp Addon)",
            "exe_name": "msedge.exe",
            "supports_load_ext": True,
            "paths": [
                os.path.join(pf86, "Microsoft", "Edge", "Application", "msedge.exe"),
                os.path.join(pf, "Microsoft", "Edge", "Application", "msedge.exe"),
                os.path.join(local_app, "Microsoft", "Edge", "Application", "msedge.exe"),
            ],
        },
        {
            "id": "chrome",
            "label": "Google Chrome",
            "exe_name": "chrome.exe",
            "supports_load_ext": False,  # Branded Chrome 137+ ignores --load-extension; load unpacked once in profile
            "paths": [
                os.path.join(pf, "Google", "Chrome", "Application", "chrome.exe"),
                os.path.join(pf86, "Google", "Chrome", "Application", "chrome.exe"),
                os.path.join(local_app, "Google", "Chrome", "Application", "chrome.exe"),
            ],
        },
        {
            "id": "brave",
            "label": "Brave Browser (Tự nạp Addon)",
            "exe_name": "brave.exe",
            "supports_load_ext": True,
            "paths": [
                os.path.join(pf, "BraveSoftware", "Brave-Browser", "Application", "brave.exe"),
                os.path.join(pf86, "BraveSoftware", "Brave-Browser", "Application", "brave.exe"),
                os.path.join(local_app, "BraveSoftware", "Brave-Browser", "Application", "brave.exe"),
            ],
        },
    ]


def discover_installed_browsers(custom_exe: str = "") -> list[dict[str, Any]]:
    """Return available browsers on this machine, plus an optional user-selected custom `.exe`."""
    found: list[dict[str, Any]] = []
    for spec in _candidate_browser_specs():
        for p in spec["paths"]:
            if p and os.path.isfile(p):
                found.append({
                    "id": spec["id"],
                    "label": spec["label"],
                    "exe": p,
                    "exe_name": spec["exe_name"],
                    "supports_load_ext": bool(spec["supports_load_ext"]),
                })
                break

    custom_clean = str(custom_exe or "").strip().strip('"')
    if custom_clean and os.path.isfile(custom_clean):
        exe_name = os.path.basename(custom_clean).lower()
        supports_ext = exe_name != "chrome.exe"
        found.append({
            "id": "custom",
            "label": f"Tùy chọn ({os.path.basename(custom_clean)})",
            "exe": custom_clean,
            "exe_name": exe_name,
            "supports_load_ext": supports_ext,
        })
    return found


def resolve_target_browser_exe_name(choice_id_or_label: str, custom_exe: str = "") -> str:
    """Map UI selection ('auto', 'chrome', 'msedge', 'brave', 'custom', or label) to Win32 exe name."""
    raw = str(choice_id_or_label or "auto").strip().lower()
    if raw in ("auto", "") or "tự động" in raw:
        return "auto"
    if "custom" in raw or "tùy chọn" in raw:
        c_clean = str(custom_exe or "").strip().strip('"')
        return os.path.basename(c_clean).lower() if c_clean else "auto"
    if "edge" in raw or raw == "msedge":
        return "msedge.exe"
    if "brave" in raw:
        return "brave.exe"
    if "chrome" in raw:
        return "chrome.exe"
    if raw.endswith(".exe"):
        return os.path.basename(raw)
    return "auto"


def get_dedicated_profile_dir(browser_id: str) -> str:
    """Return persistent lightweight AI profile directory (prefers D:\\ to save C:\\ disk space)."""
    safe_id = "".join(ch for ch in str(browser_id or "ai").lower() if ch.isalnum() or ch in ("_", "-")) or "ai"
    local_app = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    candidates = []
    if os.path.isdir("D:\\"):
        candidates.append(Path(r"D:\AskCplBrowserProfile") / safe_id)
    candidates.append(Path(local_app) / "AskCplBrowserProfile" / safe_id)
    last_err = None
    for target in candidates:
        try:
            target.mkdir(parents=True, exist_ok=True)
            return str(target)
        except OSError as exc:
            last_err = exc
            continue
    raise last_err or OSError("Cannot create browser profile directory")


def build_anti_throttle_browser_args(
    exe_path: str,
    profile_dir: str,
    *,
    addon_dir: str = "",
    urls: list[str] | None = None,
) -> list[str]:
    """Build Chromium command-line arguments that disable background renderer throttling & occlusion."""
    exe_name = os.path.basename(str(exe_path or "")).lower()
    args = [
        str(exe_path),
        f"--user-data-dir={profile_dir}",
        "--disable-renderer-backgrounding",
        "--disable-backgrounding-occluded-windows",
        "--disable-background-timer-throttling",
        "--disable-ipc-flooding-protection",
        "--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling,BackForwardCache,Prerender2",
        "--js-flags=--max-old-space-size=1024",
        "--no-first-run",
        "--no-default-browser-check",
        "--window-size=1120,780",
    ]
    # Edge, Brave, and unbranded Chromium load unpacked extensions automatically via --load-extension.
    # Google Chrome 137+ ignores --load-extension on stable branded builds (user loads once in chrome://extensions).
    if addon_dir and os.path.isdir(addon_dir) and exe_name != "chrome.exe":
        args.append(f"--load-extension={addon_dir}")

    target_urls = [u for u in (urls or []) if str(u or "").strip()] or [PLATFORM_URLS["gemini"]]
    args.extend(target_urls)
    return args


def launch_dedicated_ai_browser(
    choice_id_or_label: str = "auto",
    *,
    custom_exe: str = "",
    preferred_platforms: list[str] | None = None,
    addon_dir: str | None = None,
) -> dict[str, Any]:
    """Launch a dedicated anti-throttle browser instance and elevate its OS priority immediately."""
    browsers = discover_installed_browsers(custom_exe=custom_exe)
    if not browsers:
        return {"ok": False, "error": "Không tìm thấy Chrome, Edge hoặc Brave trên máy. Hãy bấm 'Chọn .exe' để chỉ đường dẫn trình duyệt."}

    wanted_exe = resolve_target_browser_exe_name(choice_id_or_label, custom_exe=custom_exe)
    chosen = None
    if wanted_exe == "auto":
        # Prefer Edge first for 1-click --load-extension, else Chrome, else first available
        for b in browsers:
            if b["id"] == "msedge":
                chosen = b
                break
        if chosen is None:
            chosen = browsers[0]
    else:
        for b in browsers:
            if b["exe_name"].lower() == wanted_exe.lower() or (wanted_exe != "auto" and b["id"] == choice_id_or_label):
                chosen = b
                break
        if chosen is None and custom_exe and os.path.isfile(custom_exe):
            chosen = {
                "id": "custom",
                "label": f"Tùy chọn ({os.path.basename(custom_exe)})",
                "exe": custom_exe,
                "exe_name": os.path.basename(custom_exe).lower(),
                "supports_load_ext": os.path.basename(custom_exe).lower() != "chrome.exe",
            }
        if chosen is None:
            chosen = browsers[0]

    base_dir = Path(__file__).resolve().parent
    resolved_addon = addon_dir or str(base_dir / "CopilotWordExportAddon")
    profile_dir = get_dedicated_profile_dir(chosen["id"])

    plats = [str(p).strip().lower() for p in (preferred_platforms or ["gemini"]) if str(p).strip()]
    urls: list[str] = []
    for p in plats[:4]:
        u = PLATFORM_URLS.get(p)
        if u and u not in urls:
            urls.append(u)
    if not urls:
        urls = [PLATFORM_URLS["gemini"]]

    cmd = build_anti_throttle_browser_args(
        chosen["exe"],
        profile_dir,
        addon_dir=resolved_addon,
        urls=urls,
    )

    ABOVE_NORMAL_PRIORITY_CLASS = 0x00008000
    creationflags = ABOVE_NORMAL_PRIORITY_CLASS if sys.platform == "win32" else 0
    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creationflags,
        )
    except OSError as exc:
        return {"ok": False, "error": f"Không thể khởi chạy trình duyệt ({chosen['exe']}): {exc}"}
    time.sleep(0.6)

    boost_info: dict[str, Any] = {}
    try:
        from memory_governor import boost_browser_priority_and_disable_ecoqos
        boost_info = boost_browser_priority_and_disable_ecoqos(chosen["exe_name"])
    except Exception:
        pass

    return {
        "ok": True,
        "pid": proc.pid,
        "browser": chosen,
        "profile_dir": profile_dir,
        "addon_dir": resolved_addon,
        "auto_loaded_addon": bool(chosen.get("supports_load_ext")),
        "urls": urls,
        "boost_info": boost_info,
    }
