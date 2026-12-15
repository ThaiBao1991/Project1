#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tự động tạo manifest & đăng ký Chrome Native Messaging Host ('com.mytiktok.downloader')
vào HKCU (không cần quyền Admin) cho Google Chrome, Microsoft Edge và Brave Browser.
Tự nhận diện cả ID cố định (RSA key) lẫn mọi ID unpacked theo đường dẫn thực tế.
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

HOST_NAME = "com.mytiktok.downloader"
FIXED_RSA_EXT_ID = "impoldciedfjkbgbcbmcffcjfcdmchlj"
ORIG_STORE_ID = "gmajiifkcmjkehmngbopoobeplhoegad"

PROJECT_ROOT = Path(__file__).resolve().parent.parent
HOST_DIR = PROJECT_ROOT / "addon" / "native_host"
NATIVE_PY = PROJECT_ROOT / "src" / "native_host.py"


def _compute_path_ext_id(path_str: str) -> str:
    digest = hashlib.sha256(path_str.encode("utf-16-le")).digest()[:16]
    return "".join(chr(ord("a") + ((b >> 4) & 0xF)) + chr(ord("a") + (b & 0xF)) for b in digest)


def _discover_extension_ids() -> list:
    ids = [FIXED_RSA_EXT_ID]

    # Tính cả ID unpacked theo đường dẫn chuẩn addon/myfaveTTT-custom (hoa/thường ký tự ổ đĩa trên Windows)
    ext_dir = PROJECT_ROOT / "addon" / "myfaveTTT-custom"
    if ext_dir.exists():
        p = str(ext_dir.resolve())
        for variant in (p, p[0].upper() + p[1:], p[0].lower() + p[1:]):
            cid = _compute_path_ext_id(variant)
            if cid != ORIG_STORE_ID and cid not in ids:
                ids.append(cid)

    # Quét thêm Preferences của Chrome/Edge nếu người dùng đã Load unpacked từ đường dẫn khác
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        browser_roots = [
            Path(local_app) / "Google" / "Chrome" / "User Data",
            Path(local_app) / "Microsoft" / "Edge" / "User Data",
            Path(local_app) / "BraveSoftware" / "Brave-Browser" / "User Data",
        ]
        for broot in browser_roots:
            if not broot.exists():
                continue
            for pref_name in ("Preferences", "Secure Preferences"):
                for pref_file in broot.glob(f"*/{pref_name}"):
                    try:
                        raw = pref_file.read_text(encoding="utf-8", errors="ignore")
                        if "Custom TikTok Downloader" not in raw and "myfaveTTT" not in raw:
                            continue
                        data = json.loads(raw)
                        settings = data.get("extensions", {}).get("settings", {})
                        for ext_id, info in settings.items():
                            if ext_id == ORIG_STORE_ID or len(ext_id) != 32:
                                continue
                            path_val = str(info.get("path", ""))
                            name_val = str(info.get("manifest", {}).get("name", ""))
                            if "myfaveTTT" in path_val or "MyTiktokDownload" in path_val or "Custom TikTok Downloader" in name_val:
                                if ext_id not in ids:
                                    ids.append(ext_id)
                    except Exception:
                        pass
    return ids


def register_native_host(quiet: bool = False) -> dict:
    HOST_DIR.mkdir(parents=True, exist_ok=True)
    python_exe = Path(sys.executable).resolve()

    cmd_path = HOST_DIR / "run_native_host.cmd"
    cmd_content = f'@echo off\r\n"{python_exe}" -B -X utf8 "{NATIVE_PY}" %*\r\n'
    cmd_path.write_text(cmd_content, encoding="utf-8")

    ext_ids = _discover_extension_ids()
    manifest_path = HOST_DIR / f"{HOST_NAME}.json"
    manifest_data = {
        "name": HOST_NAME,
        "description": "Auto Python Fallback Host for Custom TikTok Downloader",
        "path": str(cmd_path),
        "type": "stdio",
        "allowed_origins": [f"chrome-extension://{eid}/" for eid in ext_ids],
    }
    manifest_path.write_text(json.dumps(manifest_data, indent=2, ensure_ascii=False), encoding="utf-8")

    registered_keys = []
    if sys.platform == "win32":
        import winreg
        reg_targets = [
            rf"Software\Google\Chrome\NativeMessagingHosts\{HOST_NAME}",
            rf"Software\Microsoft\Edge\NativeMessagingHosts\{HOST_NAME}",
            rf"Software\BraveSoftware\Brave-Browser\NativeMessagingHosts\{HOST_NAME}",
            rf"Software\Chromium\NativeMessagingHosts\{HOST_NAME}",
        ]
        for subkey in reg_targets:
            try:
                with winreg.CreateKey(winreg.HKEY_CURRENT_USER, subkey) as key:
                    winreg.SetValueEx(key, "", 0, winreg.REG_SZ, str(manifest_path))
                registered_keys.append(subkey)
            except Exception as e:
                if not quiet:
                    print(f"[WARN] Không ghi được registry {subkey}: {e}")

    if not quiet:
        print(f"[OK] Đã đăng ký Native Host: {HOST_NAME}")
        print(f"     Manifest : {manifest_path}")
        print(f"     Launcher : {cmd_path}")
        print(f"     Origins  : {', '.join(ext_ids)}")
    return {
        "manifest": str(manifest_path),
        "launcher": str(cmd_path),
        "extension_ids": ext_ids,
        "registry_keys": registered_keys,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()
    register_native_host(quiet=args.quiet)
