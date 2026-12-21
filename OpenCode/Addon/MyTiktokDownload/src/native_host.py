#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chrome Native Messaging Host ('com.mytiktok.downloader')
- Chrome/Edge/Brave tự động khởi chạy tiến trình này theo yêu cầu khi Addon gặp video khóa Web
- Cô lập hoàn toàn binary stdout ở dòng đầu tiên để log của yt-dlp/ffmpeg không bao giờ làm hỏng giao thức 4-byte length framing của Chrome
- Chiếm 0 MB RAM nền khi không tải video
"""
import os
import sys

# BẮT BUỘC CÔ LẬP STDOUT NHỊ PHÂN TRƯỚC MỌI IMPORT KHÁC!
if sys.platform == "win32":
    import msvcrt
    msvcrt.setmode(sys.stdin.fileno(), os.O_BINARY)
    msvcrt.setmode(sys.stdout.fileno(), os.O_BINARY)

_REAL_STDOUT_FD = os.dup(sys.stdout.fileno())
_REAL_STDOUT = os.fdopen(_REAL_STDOUT_FD, "wb", buffering=0)

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_LOG_DIR = os.path.join(_BASE_DIR, "logs")
os.makedirs(_LOG_DIR, exist_ok=True)
_LOG_FILE = open(os.path.join(_LOG_DIR, "native_host.log"), "a", encoding="utf-8", buffering=1)
sys.stdout = _LOG_FILE
sys.stderr = _LOG_FILE

import json
import struct
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bridge_server import process_addon_download_request


def _read_native_message():
    raw_len = sys.stdin.buffer.read(4)
    if not raw_len or len(raw_len) < 4:
        return None
    msg_len = struct.unpack("<I", raw_len)[0]
    if msg_len <= 0 or msg_len > 10 * 1024 * 1024:
        return None
    payload = sys.stdin.buffer.read(msg_len)
    return json.loads(payload.decode("utf-8"))


def _send_native_message(obj: dict):
    encoded = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    header = struct.pack("<I", len(encoded))
    _REAL_STDOUT.write(header)
    _REAL_STDOUT.write(encoded)
    _REAL_STDOUT.flush()


def main():
    try:
        req = _read_native_message()
        if req is None:
            return
        print(f"[{datetime.now().isoformat()}] Native request: id={req.get('id')} action={req.get('action')}")
        res = process_addon_download_request(req, on_event=lambda m: print(f"[{datetime.now().strftime('%H:%M:%S')}] {m}"))
        _send_native_message(res)
    except Exception as e:
        print(f"[{datetime.now().isoformat()}] Native host fatal error: {e}")
        try:
            _send_native_message({"success": False, "error": f"{type(e).__name__}: {e}"})
        except Exception:
            pass


if __name__ == "__main__":
    main()
