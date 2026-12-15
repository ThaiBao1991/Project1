"""AskCpl System Health Doctor — Read-only diagnostics + safe non-destructive config fixer.

Never deletes or mutates user API keys. Reports port conflicts, settings.json security
(git tracking, loopback host, DPAPI token protection, stale paths), Gemini key/account
balance, Chrome Addon manifest hygiene, zero-CDN offline studio integrity, and the
14-academy V6 shelf status.
"""

from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from gemini_safe import MAX_KEYS_PER_ACCOUNT, MODEL_FALLBACKS, get_today_call_stats
from settings import (
    _BROWSER_LABEL_NORMALIZATION,
    DEFAULT_SETTINGS,
    SETTINGS_PATH,
    load_settings,
    save_settings,
)


def _normalize_browser_pref(raw_val: Any) -> str:
    s = str(raw_val or "auto").strip()
    return _BROWSER_LABEL_NORMALIZATION.get(s.lower(), s or "auto")

BASE_DIR = Path(__file__).resolve().parent
_EXTERNAL_CDN_RE = re.compile(
    r"https?://(?:cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net|cdn\.quilljs\.com|unpkg\.com|fonts\.googleapis\.com|ajax\.googleapis\.com)",
    re.IGNORECASE,
)
_DEAD_MODELS = {"gemini-3.8-flash", "gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.5-pro"}
_STALE_PATH_MARKERS = ("12953 bao", "12953_bao")


def _probe_port(host: str, port: int) -> str:
    """Return 'in_use' if something is already listening on host:port, else 'free'."""
    try:
        with socket.create_connection((host, port), timeout=0.35):
            return "in_use"
    except OSError:
        return "free"


def _is_git_tracked(base_dir: Path, rel_path: str) -> bool | None:
    try:
        proc = subprocess.run(
            ["git", "ls-files", "--error-unmatch", rel_path],
            cwd=str(base_dir),
            capture_output=True,
            text=True,
            timeout=3,
        )
        return proc.returncode == 0
    except Exception:
        return None


def _token_protection_state(raw_val: Any) -> str:
    s = str(raw_val or "").strip()
    if not s:
        return "empty"
    if s.startswith("DPAPI:"):
        return "dpapi"
    if s.startswith("ENC:"):
        return "legacy_enc"
    return "plaintext"


def run_health_check(base_dir: str | Path | None = None) -> dict[str, Any]:
    """Run all system health checks and return a structured JSON-serializable report."""
    root = Path(base_dir).resolve() if base_dir else BASE_DIR
    checks: list[dict[str, Any]] = []

    def add_check(name: str, status: str, detail: str, suggestion: str = "", meta: dict[str, Any] | None = None) -> None:
        checks.append({
            "name": name,
            "status": status,  # ok | warn | error
            "detail": detail,
            "suggestion": suggestion,
            "meta": meta or {},
        })

    # 1. Local ports (5678 Exercise/Studio, 5688 Web AI Bridge)
    p5678 = _probe_port("127.0.0.1", 5678)
    p5688 = _probe_port("127.0.0.1", 5688)
    add_check(
        "ports",
        "ok",
        f"127.0.0.1:5678 (Studio/Editor): {p5678} | 127.0.0.1:5688 (Web AI Bridge): {p5688}",
        meta={"port_5678": p5678, "port_5688": p5688},
    )

    # 2. settings.json existence, git-tracking, loopback host, browser pref, token encryption
    settings_path = root / "settings.json"
    raw_settings: dict[str, Any] = {}
    if settings_path.is_file():
        try:
            raw_settings = json.loads(settings_path.read_text(encoding="utf-8"))
        except Exception as exc:
            add_check(
                "settings_json",
                "error",
                f"settings.json không đọc được JSON hợp lệ: {exc}",
                "Kiểm tra hoặc khôi phục settings.json từ bản sao lưu.",
            )
    else:
        add_check(
            "settings_json",
            "warn",
            "Chưa có settings.json (ứng dụng sẽ tạo từ cấu hình mặc định khi chạy).",
            "Sao chép từ settings.example.json hoặc mở AskCpl để khởi tạo.",
        )

    tracked = _is_git_tracked(root, "settings.json")
    if tracked is True:
        add_check(
            "settings_git_tracking",
            "error",
            "settings.json đang bị Git theo dõi (nguy cơ lộ API key/token)!",
            "Chạy `git rm --cached settings.json` và giữ `settings.json` trong `.gitignore`.",
        )
    elif tracked is False:
        add_check("settings_git_tracking", "ok", "settings.json không bị Git theo dõi (.gitignore an toàn).")
    else:
        add_check("settings_git_tracking", "ok", "Không phát hiện Git repo hoặc bỏ qua kiểm tra git ls-files.")

    if raw_settings:
        srv_host = str((raw_settings.get("server") or {}).get("host") or DEFAULT_SETTINGS["server"]["host"])
        if srv_host in ("127.0.0.1", "localhost"):
            add_check("server_host", "ok", f"server.host = {srv_host} (loopback an toàn).")
        else:
            add_check(
                "server_host",
                "warn",
                f"server.host = {srv_host} (mở ra ngoài loopback).",
                "Dùng 'Tự động sửa cấu hình an toàn' để đặt lại 127.0.0.1.",
            )

        raw_browser = (raw_settings.get("gemini") or {}).get("priority_browser", "auto")
        norm_browser = _normalize_browser_pref(raw_browser)
        if raw_browser != norm_browser:
            add_check(
                "priority_browser",
                "warn",
                f"priority_browser đang lưu nhãn cũ '{raw_browser}' thay vì '{norm_browser}'.",
                "Dùng 'Tự động sửa cấu hình an toàn' để chuẩn hóa.",
            )
        else:
            add_check("priority_browser", "ok", f"priority_browser = '{norm_browser}'.")

        gh_tok_state = _token_protection_state((raw_settings.get("github") or {}).get("token"))
        br_tok_state = _token_protection_state((raw_settings.get("gemini") or {}).get("bridge_token"))
        if "plaintext" in (gh_tok_state, br_tok_state) or "legacy_enc" in (gh_tok_state, br_tok_state):
            add_check(
                "token_encryption",
                "warn",
                f"Mã hóa token: github={gh_tok_state}, bridge={br_tok_state}.",
                "Dùng 'Tự động sửa cấu hình an toàn' để nâng cấp token lên Windows DPAPI (không mất dữ liệu).",
                meta={"github_token": gh_tok_state, "bridge_token": br_tok_state},
            )
        else:
            add_check(
                "token_encryption",
                "ok",
                f"Mã hóa token an toàn: github={gh_tok_state}, bridge={br_tok_state}.",
                meta={"github_token": gh_tok_state, "bridge_token": br_tok_state},
            )

        # Stale paths check (settings.json + config.json)
        stale_hits: list[str] = []
        raw_settings_str = json.dumps(raw_settings, ensure_ascii=False).lower()
        if any(m in raw_settings_str for m in _STALE_PATH_MARKERS):
            stale_hits.append("settings.json")
        cfg_path = root / "config.json"
        if cfg_path.is_file():
            cfg_txt = cfg_path.read_text(encoding="utf-8", errors="replace").lower()
            if any(m in cfg_txt for m in _STALE_PATH_MARKERS):
                stale_hits.append("config.json")
        if stale_hits:
            add_check(
                "stale_paths",
                "warn",
                f"Phát hiện đường dẫn máy cũ ('12953 bao') trong: {', '.join(stale_hits)}.",
                "Dùng 'Tự động sửa cấu hình an toàn' để cập nhật đường dẫn sạch.",
            )
        else:
            add_check("stale_paths", "ok", "Không có đường dẫn hardcoded máy cũ trong settings.json / config.json.")

    # 3. Gemini API Key & Model Health (strictly read-only — NEVER deletes keys)
    keys = list((raw_settings.get("gemini") or {}).get("api_keys") or [])
    status_counts = Counter(str(k.get("status") or "unchecked") for k in keys if isinstance(k, dict))
    acct_counts = Counter(
        str(k.get("account") or k.get("email") or "default").strip().lower()
        for k in keys
        if isinstance(k, dict)
    )
    over_limit_accts = {acc: cnt for acc, cnt in acct_counts.items() if cnt > MAX_KEYS_PER_ACCOUNT}
    dead_models = [m for m in MODEL_FALLBACKS if m in _DEAD_MODELS]
    today_stats = get_today_call_stats()

    key_summary = (
        f"Tổng {len(keys)} keys (active={status_counts.get('active', 0)}, "
        f"invalid={status_counts.get('invalid', 0)}, exhausted={status_counts.get('exhausted', 0)}, "
        f"khác={sum(v for k, v in status_counts.items() if k not in ('active', 'invalid', 'exhausted'))}) | "
        f"Hôm nay: {today_stats.get('total_calls', 0)} calls."
    )
    if dead_models:
        add_check(
            "gemini_models",
            "error",
            f"MODEL_FALLBACKS chứa model đã ngừng hỗ trợ: {', '.join(dead_models)}",
            "Xóa các model lỗi thời khỏi gemini_safe.MODEL_FALLBACKS.",
        )
    else:
        add_check("gemini_models", "ok", f"MODEL_FALLBACKS sạch ({len(MODEL_FALLBACKS)} model hợp lệ).")

    if over_limit_accts:
        top_over = ", ".join(f"{acc}({cnt})" for acc, cnt in sorted(over_limit_accts.items(), key=lambda x: -x[1])[:5])
        add_check(
            "gemini_keys",
            "warn",
            f"{key_summary} | {len(over_limit_accts)} tài khoản vượt ngưỡng {MAX_KEYS_PER_ACCOUNT} key/account: {top_over}.",
            "Cảnh báo Anti-Ban (CHỈ BÁO CÁO, không tự xóa key): cân nhắc giữ <= 2 key active mỗi Google account.",
            meta={
                "total_keys": len(keys),
                "by_status": dict(status_counts),
                "over_limit_accounts": len(over_limit_accts),
                "today_calls": today_stats.get("total_calls", 0),
            },
        )
    else:
        add_check(
            "gemini_keys",
            "ok",
            key_summary,
            meta={
                "total_keys": len(keys),
                "by_status": dict(status_counts),
                "over_limit_accounts": 0,
                "today_calls": today_stats.get("total_calls", 0),
            },
        )

    # 4. Chrome Extension manifest hygiene
    manifest_path = root / "CopilotWordExportAddon" / "manifest.json"
    if manifest_path.is_file():
        try:
            mdata = json.loads(manifest_path.read_text(encoding="utf-8"))
            ver = str(mdata.get("version") or "")
            hp = list(mdata.get("host_permissions") or [])
            cs_matches = [m for cs in (mdata.get("content_scripts") or []) for m in (cs.get("matches") or [])]
            has_all_urls = "<all_urls>" in hp or "<all_urls>" in cs_matches
            if has_all_urls:
                add_check(
                    "chrome_addon",
                    "error",
                    f"CopilotWordExportAddon v{ver} vẫn còn quyền quá rộng '<all_urls>'.",
                    "Giới hạn host_permissions & content_scripts chỉ cho các trang AI cần thiết.",
                )
            else:
                add_check(
                    "chrome_addon",
                    "ok",
                    f"CopilotWordExportAddon v{ver} sạch (0 '<all_urls>', {len(hp)} host_permissions).",
                    meta={"version": ver},
                )
        except Exception as exc:
            add_check("chrome_addon", "error", f"manifest.json lỗi cú pháp: {exc}")
    else:
        add_check("chrome_addon", "warn", "Không tìm thấy CopilotWordExportAddon/manifest.json.")

    # 5. Zero-CDN Offline Studio & Editor check
    cdn_files_to_check = [
        root / "templates" / "editor.html",
        root / "static" / "editor_offline.css",
        root / "static" / "editor_offline.js",
        root / "exercise_builder.py",
        root / "offline_viewer" / "index.html",
        root / "offline_viewer" / "app.js",
        root / "offline_viewer" / "mermaid_lite.js",
        root / "offline_viewer" / "sw.js",
        root / "offline_viewer" / "manifest.json",
        root / "offline_viewer" / "icon.svg",
    ]
    missing_assets = [str(p.relative_to(root)) for p in cdn_files_to_check if not p.is_file()]
    cdn_leaks = []
    for p in cdn_files_to_check:
        if p.is_file():
            txt = p.read_text(encoding="utf-8", errors="replace")
            if _EXTERNAL_CDN_RE.search(txt):
                cdn_leaks.append(str(p.relative_to(root)))
    if missing_assets or cdn_leaks:
        add_check(
            "offline_zero_cdn",
            "error",
            f"Thiếu file: {missing_assets or 'không'} | Rò rỉ CDN ngoài: {cdn_leaks or 'không'}.",
            "Đảm bảo mọi tài nguyên editor & studio đều chạy 100% cục bộ.",
        )
    else:
        add_check("offline_zero_cdn", "ok", f"Editor & Offline Studio đạt chuẩn 0-CDN ({len(cdn_files_to_check)} tệp hợp lệ).")

    # 6. 14-Academy V6 Shelf integrity
    shelf_dir = root / "thuvien_giaotrinh_v6"
    lib_manifest = shelf_dir / "library_manifest.json"
    ready_dir = shelf_dir / "ready_to_load"
    if lib_manifest.is_file() and ready_dir.is_dir():
        try:
            lm = json.loads(lib_manifest.read_text(encoding="utf-8"))
            academies = lm.get("academies") or []
            missing_shelf = 0
            nul_files = []
            for item in academies:
                for key in ("ready_v6_json", "ready_markdown_md", "ready_toc_md"):
                    fp = ready_dir / str(item.get(key) or "")
                    if not fp.is_file():
                        missing_shelf += 1
                    elif key != "ready_v6_json" and b"\x00" in fp.read_bytes():
                        nul_files.append(fp.name)
            if missing_shelf or nul_files:
                add_check(
                    "v6_shelf",
                    "error",
                    f"Kệ V6 có {missing_shelf} tệp thiếu và {len(nul_files)} tệp chứa NUL byte: {nul_files[:5]}.",
                )
            else:
                add_check(
                    "v6_shelf",
                    "ok",
                    f"Kệ V6 đủ {len(academies)} học viện ({lm.get('total_days', 0)} ngày), 0 thiếu tệp, 0 NUL byte.",
                    meta={"academies": len(academies), "total_days": lm.get("total_days", 0)},
                )
        except Exception as exc:
            add_check("v6_shelf", "error", f"Lỗi đọc library_manifest.json: {exc}")
    else:
        add_check("v6_shelf", "warn", "Chưa tìm thấy thư mục kệ giáo trình thuvien_giaotrinh_v6/ready_to_load.")

    errors = sum(1 for c in checks if c["status"] == "error")
    warnings = sum(1 for c in checks if c["status"] == "warn")
    return {
        "ok": errors == 0,
        "errors": errors,
        "warnings": warnings,
        "passed": sum(1 for c in checks if c["status"] == "ok"),
        "checks": checks,
    }


def auto_fix_safe_config(base_dir: str | Path | None = None) -> dict[str, Any]:
    """Safely normalize config & upgrade token encryption without touching any API keys."""
    root = Path(base_dir).resolve() if base_dir else BASE_DIR
    actions: list[str] = []

    # 1. Fix stale hardcoded path in config.json if present
    cfg_path = root / "config.json"
    if cfg_path.is_file():
        try:
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
            qpath = str(cfg.get("quota_file_path") or "")
            if any(m in qpath.lower() for m in _STALE_PATH_MARKERS):
                cfg["quota_file_path"] = "CTApp/QuotaAntigravity/quota_data.dat"
                cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=4), encoding="utf-8")
                actions.append("Đã chuẩn hóa đường dẫn quota_file_path trong config.json sang đường dẫn tương đối.")
        except Exception:
            pass

    # 2. Safely normalize settings.json (preserves 100% of api_keys)
    if (root / "settings.json").is_file() and root == Path(SETTINGS_PATH).resolve().parent:
        data = load_settings()
        keys_before = len((data.get("gemini") or {}).get("api_keys") or [])
        srv = data.setdefault("server", {})
        if srv.get("host") not in ("127.0.0.1", "localhost"):
            srv["host"] = "127.0.0.1"
            actions.append("Đã đặt lại server.host = 127.0.0.1 (loopback an toàn).")

        gem = data.setdefault("gemini", {})
        raw_br = gem.get("priority_browser", "auto")
        norm_br = _normalize_browser_pref(raw_br)
        if raw_br != norm_br:
            gem["priority_browser"] = norm_br
            actions.append(f"Đã chuẩn hóa priority_browser: '{raw_br}' -> '{norm_br}'.")

        ed = data.setdefault("editor", {})
        for k in ("ex_dir", "note_dir"):
            val = str(ed.get(k) or "")
            if val and any(m in val.lower() for m in _STALE_PATH_MARKERS) and not os.path.isdir(val):
                ed[k] = ""
                actions.append(f"Đã xóa đường dẫn không tồn tại '{k}' của máy cũ.")

        save_settings(data)
        actions.append(f"Đã lưu settings.json chuẩn DPAPI (giữ nguyên toàn bộ {keys_before} API keys).")

    return {"ok": True, "actions": actions}


def format_health_report(report: dict[str, Any]) -> str:
    icon_map = {"ok": "✅", "warn": "⚠️", "error": "❌"}
    header = (
        f"=== AskCpl Health Doctor ===\n"
        f"Trạng thái: {'KHỎE MẠNH (0 lỗi)' if report.get('ok') else 'CẦN XỬ LÝ'} | "
        f"OK: {report.get('passed', 0)} · Cảnh báo: {report.get('warnings', 0)} · Lỗi: {report.get('errors', 0)}\n"
        + "-" * 60
    )
    lines = [header]
    for chk in report.get("checks", []):
        ico = icon_map.get(chk.get("status"), "•")
        lines.append(f"{ico} [{chk.get('name')}] {chk.get('detail')}")
        if chk.get("suggestion"):
            lines.append(f"   💡 {chk['suggestion']}")
    return "\n".join(lines)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    fix_mode = "--fix" in sys.argv
    if fix_mode:
        res = auto_fix_safe_config()
        for act in res.get("actions", []):
            print("[FIX]", act)
    rep = run_health_check()
    if "--json" in sys.argv:
        print(json.dumps(rep, ensure_ascii=False, indent=2))
    else:
        print(format_health_report(rep))
    sys.exit(0 if rep["ok"] else 1)
