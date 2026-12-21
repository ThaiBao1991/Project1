#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Local HTTP Bridge (127.0.0.1:5689) & Shared Auto-Fallback Engine for Custom TikTok Downloader.
- Zero-Werkzeug ThreadingHTTPServer (bounded 64KB chunked body read, MAX_CONTENT_LENGTH=2MB)
- Supports Private Network Access (PNA) & CORS for MV3 Service Worker
- Auto-detects the exact Extension archive folder via bridge_session.json marker
- Uses fresh Netscape cookies supplied directly from Chrome's cookie store
"""
import json
import os
import socket
import string
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Callable, Optional

from downloader import HybridDownloader, is_valid_mp4_file
from ext_sync import ExtensionSync

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SETTINGS_PATH = PROJECT_ROOT / "settings.json"
DEFAULT_BRIDGE_PORT = 5689
BRIDGE_VERSION = "1.13.9"
MAX_CONTENT_LENGTH = 2 * 1024 * 1024  # 2 MB ceiling


def _load_project_settings() -> dict:
    for candidate in (SETTINGS_PATH, Path(__file__).resolve().parent / "settings.json"):
        if candidate.exists():
            try:
                return json.loads(candidate.read_text(encoding="utf-8"))
            except Exception:
                pass
    return {}


def detect_active_archive_root(session_token: str = "", folder_name: str = "", settings: Optional[dict] = None) -> Path:
    """
    Tự động nhận diện chính xác thư mục gốc (vd: D:\\dlvideott, D:\\dltiktok) mà Addon đang kết nối:
    1. Khớp chính xác sessionToken trong data/.appdata/bridge_session.json
    2. Khớp folderName có chứa data/.appdata
    3. Fallback về ext_data_path trong settings.json hoặc D:\\dlvideott
    """
    settings = settings or _load_project_settings()
    candidates = []

    cfg_ext = settings.get("ext_data_path", "")
    if cfg_ext:
        candidates.append(ExtensionSync(cfg_ext).archive_root)

    candidates.extend([Path(r"D:\dlvideott"), Path(r"D:\dltiktok")])

    if folder_name:
        for letter in string.ascii_uppercase:
            drive = Path(f"{letter}:\\")
            try:
                if drive.exists():
                    candidates.append(drive / folder_name)
            except Exception:
                pass

    seen = set()
    unique_candidates = []
    for c in candidates:
        try:
            key = str(c).lower()
            if key not in seen:
                seen.add(key)
                unique_candidates.append(c)
        except Exception:
            pass

    # Ưu tiên 1: Khớp chính xác sessionToken vừa được s.js ghi ra
    if session_token:
        for root in unique_candidates:
            marker_file = root / "data" / ".appdata" / "bridge_session.json"
            try:
                if marker_file.exists():
                    m = json.loads(marker_file.read_text(encoding="utf-8"))
                    if m.get("sessionToken") == session_token:
                        return root
            except Exception:
                pass

    # Ưu tiên 2: Khớp tên thư mục và có cấu trúc data/.appdata
    if folder_name:
        for root in unique_candidates:
            try:
                if root.name.lower() == folder_name.lower() and (root / "data" / ".appdata").exists():
                    return root
            except Exception:
                pass

    # Ưu tiên 3: Thư mục cấu hình đã tồn tại
    for root in unique_candidates:
        try:
            if (root / "data" / ".appdata").exists() or root.exists():
                return root
        except Exception:
            pass

    return Path(r"D:\dlvideott")


def process_addon_download_request(payload: dict, on_event: Optional[Callable[[str], None]] = None) -> dict:
    """
    Xử lý 1 yêu cầu tải bù tự động từ Addon (dùng chung cho cả Native Messaging Host và HTTP Bridge).
    Lưu ý quan trọng: Khi gọi từ Addon đang chạy trực tiếp, KHÔNG ghi đè db_*.js từ phía Python
    để tránh xung đột với bộ nhớ T.e của s.js (s.js sẽ tự cập nhật T.e ngay khi nhận được kết quả).
    """
    def _emit(msg: str):
        if on_event:
            try:
                on_event(msg)
            except Exception:
                pass

    if not isinstance(payload, dict):
        return {"success": False, "error": "invalid_payload"}

    action = payload.get("action", "download_single")
    if action == "ping":
        return {"success": True, "status": "ok", "version": BRIDGE_VERSION}

    vid_id = str(payload.get("id", "")).strip()
    if not vid_id:
        return {"success": False, "error": "missing_video_id"}

    author = str(payload.get("author", "")).strip()
    author_id = str(payload.get("authorId", "")).strip()
    category = str(payload.get("category", "b")).strip() or "b"
    title = str(payload.get("title", "")).strip()
    cover_url = str(payload.get("cover", "")).strip()
    url = str(payload.get("url", "")).strip() or (
        f"https://www.tiktok.com/@{author}/video/{vid_id}" if author else f"https://www.tiktok.com/@_/video/{vid_id}"
    )
    session_token = str(payload.get("sessionToken", "")).strip()
    folder_name = str(payload.get("folderName", "")).strip()
    cookies_netscape = str(payload.get("cookiesNetscape", "")).strip()
    sync_ext_db = bool(payload.get("syncExtDb", False))

    settings = _load_project_settings()
    archive_root = detect_active_archive_root(session_token, folder_name, settings)
    ext_sync = ExtensionSync(str(archive_root))

    # Cập nhật cookies.txt tươi từ phiên Chrome hiện tại (hỗ trợ tải video 18+ / nhạy cảm ngay lập tức)
    cookie_path = None
    if cookies_netscape and "# Netscape" in cookies_netscape:
        try:
            ck_target = ext_sync.ext_path / "cookies.txt"
            ck_target.parent.mkdir(parents=True, exist_ok=True)
            ck_target.write_text(cookies_netscape, encoding="utf-8")
            cookie_path = str(ck_target)
        except Exception:
            pass

    video_path, cover_path = ext_sync.get_target_media_paths(vid_id, category, author_id or author)
    _emit(f"[Auto-Bridge] Đang tải bù video {vid_id} (@{author or 'tiktok'}) -> {video_path}")

    dl = HybridDownloader(
        output_dir=str(PROJECT_ROOT / "downloads"),
        db_path=str(PROJECT_ROOT / "downloads" / "video_index.db"),
        cookies_file=cookie_path or settings.get("cookies_file", ""),
        rate_limit=settings.get("rate_limit", "2M"),
        max_retries=int(settings.get("retries", 2)),
    )

    res = dl.download_to_custom_path(
        url=url,
        video_target=video_path,
        cover_target=cover_path,
        cover_url=cover_url,
        cookies_file_override=cookie_path,
    )

    if res.success and is_valid_mp4_file(video_path):
        fsize = video_path.stat().st_size
        size_str = f"{fsize / (1024 * 1024):.1f}MB"
        v = res.video
        if sync_ext_db:
            ext_sync.register_downloaded_video(
                video_id=vid_id,
                author_id=author_id or (v.author_id if v else ""),
                author_name=author or (v.author if v else ""),
                category=category,
                title=title or (v.title if v else ""),
                create_time=(v.create_time if v else int(time.time())),
                file_size_str=size_str,
            )
        ext_sync.remove_from_failed_queue(vid_id)
        _emit(f"[Auto-Bridge] ✅ Thành công {vid_id} ({size_str})")
        return {
            "success": True,
            "writtenDirectly": True,
            "videoId": vid_id,
            "filePath": str(video_path),
            "fileSize": fsize,
            "sizeStr": size_str,
            "author": author or (v.author if v else ""),
            "authorId": author_id or (v.author_id if v else ""),
            "title": title or (v.title if v else ""),
        }

    err_msg = res.error or "yt-dlp không tải được video này"
    _emit(f"[Auto-Bridge] ❌ Thất bại {vid_id}: {err_msg[:120]}")
    return {
        "success": False,
        "videoId": vid_id,
        "error": err_msg,
    }


def _read_bounded_body(rfile, content_length: int) -> bytes:
    """Đọc rfile theo từng khối 64KB chống lỗi cấp phát mảng liền kề gây MemoryError."""
    if content_length <= 0:
        return b""
    if content_length > MAX_CONTENT_LENGTH:
        raise ValueError(f"Payload vượt giới hạn cho phép ({content_length} > {MAX_CONTENT_LENGTH})")
    chunks = []
    remaining = content_length
    while remaining > 0:
        chunk = rfile.read(min(65536, remaining))
        if not chunk:
            break
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


class TikTokBridgeHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    event_callback: Optional[Callable[[str], None]] = None

    def log_message(self, format, *args):
        # Tắt spam log console mặc định
        pass

    def _send_json(self, status_code: int, obj: dict):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send_json(200, {"ok": True})

    def do_GET(self):
        if self.path.startswith("/api/bridge/health"):
            self._send_json(200, {"ok": True, "service": "MyTiktokDownloadBridge", "version": BRIDGE_VERSION})
            return
        self._send_json(404, {"ok": False, "error": "not_found"})

    def do_POST(self):
        if not self.path.startswith("/api/bridge/download"):
            self._send_json(404, {"success": False, "error": "not_found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = _read_bounded_body(self.rfile, length)
            payload = json.loads(raw.decode("utf-8")) if raw else {}
            result = process_addon_download_request(payload, on_event=self.event_callback)
            self._send_json(200, result)
        except Exception as e:
            self._send_json(500, {"success": False, "error": f"{type(e).__name__}: {e}"})


def start_bridge_background(
    port: int = DEFAULT_BRIDGE_PORT,
    on_event: Optional[Callable[[str], None]] = None
) -> Optional[ThreadingHTTPServer]:
    """Khởi động Local HTTP Bridge trên luồng daemon nền (trả về None nếu cổng đã có tiến trình khác giữ)."""
    try:
        if port > 0:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
                probe.settimeout(0.3)
                if probe.connect_ex(("127.0.0.1", port)) == 0:
                    if on_event:
                        on_event(f"[Auto-Bridge] Cổng 127.0.0.1:{port} đã hoạt động sẵn.")
                    return None

        class _BoundHandler(TikTokBridgeHandler):
            event_callback = staticmethod(on_event) if on_event else None

        server = ThreadingHTTPServer(("127.0.0.1", port), _BoundHandler)
        server.daemon_threads = True
        t = threading.Thread(target=server.serve_forever, name="TikTokHttpBridge", daemon=True)
        t.start()
        if on_event:
            on_event(f"[Auto-Bridge] Đang lắng nghe tại http://127.0.0.1:{port}")
        return server
    except Exception as e:
        if on_event:
            on_event(f"[Auto-Bridge] Không thể mở cổng {port}: {e}")
        return None


if __name__ == "__main__":
    print(f"Starting TikTok Auto-Bridge on http://127.0.0.1:{DEFAULT_BRIDGE_PORT} ...")
    srv = start_bridge_background(DEFAULT_BRIDGE_PORT, on_event=print)
    if srv:
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            srv.shutdown()
