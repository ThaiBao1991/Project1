"""
TikTok Downloader Core Module
Sử dụng yt-dlp để bypass TikTok API (không bị lỗi Mar695)
Có SQLite database để index video, tránh trùng lặp, export CSV/JSON
"""

import yt_dlp
import json
import os
import time
import sqlite3
import threading
import csv
from pathlib import Path
from typing import Dict, List, Optional, Callable, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import subprocess
import sys


@dataclass
class VideoInfo:
    id: str
    url: str
    title: str
    author: str
    author_id: str
    duration: int
    view_count: int
    like_count: int
    comment_count: int
    create_time: int
    thumbnail: str
    download_url: str = ""
    file_path: str = ""
    status: str = "pending"  # pending, downloading, completed, failed, skipped
    error: str = ""
    file_size: int = 0
    downloaded_at: str = ""
    category: str = "manual"  # manual, likes, favorites, follows

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> 'VideoInfo':
        return cls(**{k: v for k, v in data.items() if k in cls.__annotations__})


@dataclass
class DownloadResult:
    success: bool
    video: VideoInfo
    error: str = ""


class VideoIndex:
    """SQLite database để index video đã tải, tránh trùng lặp"""
    
    def __init__(self, db_path: str):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._init_db()
        
    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS videos (
                    id TEXT PRIMARY KEY,
                    url TEXT NOT NULL,
                    title TEXT,
                    author TEXT,
                    author_id TEXT,
                    duration INTEGER,
                    view_count INTEGER,
                    like_count INTEGER,
                    comment_count INTEGER,
                    create_time INTEGER,
                    thumbnail TEXT,
                    download_url TEXT,
                    file_path TEXT,
                    status TEXT DEFAULT 'pending',
                    error TEXT DEFAULT '',
                    file_size INTEGER DEFAULT 0,
                    downloaded_at TEXT,
                    category TEXT DEFAULT 'manual',
                    UNIQUE(id, category)
                )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_author ON videos(author)
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_category ON videos(category)
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_downloaded_at ON videos(downloaded_at)
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_status ON videos(status)
            """)
            conn.commit()
            
    def is_downloaded(self, video_id: str, category: str = "manual") -> bool:
        """Kiểm tra video đã tải chưa"""
        with self._lock:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute(
                    "SELECT 1 FROM videos WHERE id = ? AND category = ? AND status = 'completed'",
                    (video_id, category)
                )
                return cursor.fetchone() is not None
                
    def get_existing(self, video_id: str, category: str = "manual") -> Optional[VideoInfo]:
        """Lấy thông tin video đã có trong DB"""
        with self._lock:
            with sqlite3.connect(self.db_path) as conn:
                conn.row_factory = sqlite3.Row
                cursor = conn.execute(
                    "SELECT * FROM videos WHERE id = ? AND category = ?",
                    (video_id, category)
                )
                row = cursor.fetchone()
                if row:
                    return VideoInfo.from_dict(dict(row))
        return None
        
    def add_or_update(self, video: VideoInfo):
        """Thêm hoặc cập nhật video"""
        with self._lock:
            with sqlite3.connect(self.db_path) as conn:
                data = video.to_dict()
                data['downloaded_at'] = video.downloaded_at or datetime.now().isoformat()
                cols = ', '.join(data.keys())
                placeholders = ', '.join(['?'] * len(data))
                updates = ', '.join([f"{k} = excluded.{k}" for k in data.keys() if k != 'id'])
                conn.execute(f"""
                    INSERT INTO videos ({cols}) VALUES ({placeholders})
                    ON CONFLICT(id, category) DO UPDATE SET {updates}
                """, tuple(data.values()))
                conn.commit()
                
    def mark_downloaded(self, video_id: str, category: str, file_path: str, file_size: int):
        """Đánh dấu video đã tải xong"""
        with self._lock:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute("""
                    UPDATE videos SET 
                        status = 'completed',
                        file_path = ?,
                        file_size = ?,
                        downloaded_at = ?,
                        error = ''
                    WHERE id = ? AND category = ?
                """, (file_path, file_size, datetime.now().isoformat(), video_id, category))
                conn.commit()
                
    def mark_failed(self, video_id: str, category: str, error: str):
        with self._lock:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute("""
                    UPDATE videos SET status = 'failed', error = ?
                    WHERE id = ? AND category = ?
                """, (error, video_id, category))
                conn.commit()
                
    def search(self, query: str = "", author: str = "", category: str = "", 
               status: str = "", limit: int = 100, offset: int = 0) -> List[VideoInfo]:
        """Tìm kiếm video trong DB"""
        with self._lock:
            with sqlite3.connect(self.db_path) as conn:
                conn.row_factory = sqlite3.Row
                where = ["1=1"]
                params = []
                
                if query:
                    where.append("(title LIKE ? OR author LIKE ?)")
                    params.extend([f"%{query}%", f"%{query}%"])
                if author:
                    where.append("author LIKE ?")
                    params.append(f"%{author}%")
                if category:
                    where.append("category = ?")
                    params.append(category)
                if status:
                    where.append("status = ?")
                    params.append(status)
                    
                sql = f"""
                    SELECT * FROM videos 
                    WHERE {' AND '.join(where)}
                    ORDER BY downloaded_at DESC
                    LIMIT ? OFFSET ?
                """
                params.extend([limit, offset])
                
                cursor = conn.execute(sql, params)
                return [VideoInfo.from_dict(dict(row)) for row in cursor.fetchall()]
                
    def get_stats(self) -> dict:
        """Thống kê"""
        with self._lock:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute("""
                    SELECT 
                        COUNT(*) as total,
                        SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed,
                        SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END) as failed,
                        SUM(CASE WHEN status = 'skipped' THEN 1 ELSE 0 END) as skipped,
                        SUM(file_size) as total_size,
                        COUNT(DISTINCT author) as unique_authors,
                        COUNT(DISTINCT category) as categories
                    FROM videos
                """)
                row = cursor.fetchone()
                return {
                    'total': row[0] or 0,
                    'completed': row[1] or 0,
                    'failed': row[2] or 0,
                    'skipped': row[3] or 0,
                    'total_size': row[4] or 0,
                    'unique_authors': row[5] or 0,
                    'categories': row[6] or 0
                }
                
    def get_by_category(self, category: str) -> List[VideoInfo]:
        return self.search(category=category, status="completed")
        
    def export_json(self, filepath: str, category: str = "", status: str = "completed"):
        """Export ra JSON (format giống myfaveTT)"""
        videos = self.search(category=category, status=status, limit=10000)
        
        # Format giống myfaveTT
        authors_map = {}
        for v in videos:
            if v.author_id not in authors_map:
                authors_map[v.author_id] = {
                    'id': v.author_id,
                    'u': v.author,  # username
                    'n': v.author,  # nickname (same for now)
                    'b': [],  # favorites/bookmarks
                    'l': [],  # likes
                }
            authors_map[v.author_id][category if category in ('b', 'l') else 'b'].append([v.id, v.create_time])
            
        output = {
            'updated': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'stats': {
                'fav': sum(len(a['b']) for a in authors_map.values()),
                'likes': sum(len(a['l']) for a in authors_map.values()),
                'authors': len(authors_map)
            },
            'authors': list(authors_map.values())
        }
        
        Path(filepath).write_text(json.dumps(output, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        return len(videos)
        
    def export_csv(self, filepath: str, category: str = "", status: str = "completed"):
        """Export ra CSV"""
        videos = self.search(category=category, status=status, limit=10000)
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                'video_id', 'url', 'title', 'author', 'author_id',
                'duration', 'view_count', 'like_count', 'comment_count',
                'create_time', 'downloaded_at', 'file_path', 'file_size', 'category'
            ])
            for v in videos:
                writer.writerow([
                    v.id, v.url, v.title, v.author, v.author_id,
                    v.duration, v.view_count, v.like_count, v.comment_count,
                    v.create_time, v.downloaded_at, v.file_path, v.file_size, v.category
                ])
        return len(videos)


def mp4_has_video_track(path: Path, min_bytes: int = 4096) -> bool:
    """
    Phân tích cây box chuẩn ISO BMFF (moov -> trak -> mdia -> hdlr) để xác nhận file MP4/MOV
    thực sự chứa luồng hình ('vide'), chặn tuyệt đối 100% file chỉ có nhạc nền (AAC/M4A).
    """
    import struct
    try:
        p = Path(path)
        if not p.exists() or not p.is_file():
            return False
        size = p.stat().st_size
        if size < min_bytes:
            return False
        with open(p, "rb") as fh:
            head = fh.read(64)
            if head.startswith(b"<!DOCTYPE") or head.startswith(b"<html") or head.startswith(b"{"):
                return False
            if b"ftyp" not in head and b"moov" not in head and b"mdat" not in head:
                return False

            def _scan_boxes(start: int, end: int, depth: int = 0) -> bool:
                pos = start
                while pos + 8 <= end:
                    fh.seek(pos)
                    hdr = fh.read(16)
                    if len(hdr) < 8:
                        break
                    box_size, box_type = struct.unpack(">I4s", hdr[:8])
                    hdr_len = 8
                    if box_size == 1:
                        if len(hdr) < 16:
                            break
                        box_size = struct.unpack(">Q", hdr[8:16])[0]
                        hdr_len = 16
                    elif box_size == 0:
                        box_size = end - pos
                    if box_size < hdr_len or pos + box_size > end:
                        break
                    if box_type == b"hdlr":
                        fh.seek(pos + hdr_len)
                        payload = fh.read(min(24, box_size - hdr_len))
                        if len(payload) >= 12 and payload[8:12] == b"vide":
                            return True
                    elif box_type in (b"moov", b"trak", b"mdia", b"minf", b"stbl") and depth < 6:
                        if _scan_boxes(pos + hdr_len, pos + box_size, depth + 1):
                            return True
                    pos += box_size
                return False

            return _scan_boxes(0, size, 0)
    except Exception:
        return False


def is_valid_mp4_file(path: Path, min_bytes: int = 4096) -> bool:
    """Kiểm định file MP4/MOV thực sự hợp lệ và bắt buộc phải có luồng hình (vide track)."""
    return mp4_has_video_track(path, min_bytes=min_bytes)


def resolve_cookies_file(cookies_file: str = None, ext_path: Path = None) -> Optional[str]:
    """
    Tự động tìm kiếm file cookies.txt ở các vị trí khả thi:
    1. cookies_file chỉ định rõ ràng nếu file tồn tại
    2. settings.json ('cookies_file')
    3. Thư mục hiện tại (cookies.txt, cookies_tiktok.txt)
    4. Thư mục src (src/cookies.txt)
    5. Thư mục lưu trữ extension (D:\\dlvideott\\cookies.txt, D:\\dltiktok\\cookies.txt)
    """
    if cookies_file and Path(cookies_file).exists() and Path(cookies_file).is_file():
        return str(Path(cookies_file).resolve())

    # Check settings.json (project root first, then src fallback)
    src_dir = Path(__file__).resolve().parent
    proj_root = src_dir.parent
    for s_file in (proj_root / "settings.json", src_dir / "settings.json"):
        try:
            if s_file.exists():
                s = json.loads(s_file.read_text(encoding="utf-8"))
                cf = s.get("cookies_file")
                if cf and Path(cf).exists() and Path(cf).is_file():
                    return str(Path(cf).resolve())
        except Exception:
            pass

    candidates = [
        proj_root / "cookies.txt",
        proj_root / "cookies_tiktok.txt",
        Path("cookies.txt"),
        Path("cookies_tiktok.txt"),
        src_dir / "cookies.txt",
        src_dir / "cookies_tiktok.txt",
        Path(r"D:\dlvideott\cookies.txt"),
        Path(r"D:\dlvideott\data\.appdata\cookies.txt"),
        Path(r"D:\dltiktok\cookies.txt"),
        Path(r"D:\dltiktok\data\.appdata\cookies.txt"),
    ]
    if ext_path:
        p = Path(ext_path)
        candidates.extend([p / "cookies.txt", p.parent / "cookies.txt", p.parent.parent / "cookies.txt"])

    valid_candidates = []
    for c in candidates:
        try:
            if c.exists() and c.is_file() and c.stat().st_size > 10:
                valid_candidates.append(c)
        except Exception:
            pass

    if valid_candidates:
        newest = max(valid_candidates, key=lambda p: p.stat().st_mtime)
        return str(newest.resolve())

    return None


class TikTokDownloader:
    def __init__(self, 
                 output_dir: str = "downloads",
                 db_path: str = "downloads/video_index.db",
                 cookies_file: str = None,
                 proxy: str = None,
                 rate_limit: str = "1M",
                 max_retries: int = 3,
                 skip_existing: bool = True):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.cookies_file = resolve_cookies_file(cookies_file)
        self.proxy = proxy
        self.rate_limit = rate_limit
        self.max_retries = max_retries
        self.skip_existing = skip_existing
        
        # Video Index (SQLite)
        self.index = VideoIndex(db_path)
        
        # Default yt-dlp options (strictly require a real video stream: vcodec!=none)
        self._last_hd_resolver_ts = 0.0
        self._tiktokv_cooldown_until = 0.0
        self._private_shop_authors = set()
        self._raw_cookie_str = ""
        self.ydl_opts = {
            'format': (
                'bestvideo[vcodec!*=bytevc2][vcodec!=none][ext=mp4]+bestaudio[ext=m4a]/'
                'best[vcodec!*=bytevc2][vcodec!=none][ext=mp4]/'
                'best[vcodec!*=bytevc2][vcodec!=none]'
            ),
            'outtmpl': str(self.output_dir / '%(uploader)s_%(id)s.%(ext)s'),
            'writethumbnail': True,
            'writeinfojson': True,
            'ignoreerrors': False,
            'no_warnings': False,
            'quiet': True,
            'extract_flat': False,
            'retries': max_retries,
            'fragment_retries': max_retries,
            'skip_unavailable_fragments': True,
            'keepvideo': False,
            'postprocessors': [
                {'key': 'FFmpegVideoConvertor', 'preferedformat': 'mp4'},
            ],
        }
        
        if self.cookies_file and os.path.exists(self.cookies_file):
            self.ydl_opts['cookiefile'] = self.cookies_file
            
        if proxy:
            self.ydl_opts['proxy'] = proxy
            
        if rate_limit:
            try:
                import yt_dlp.utils
                parsed_rate = yt_dlp.utils.parse_bytes(str(rate_limit)) if isinstance(rate_limit, str) else float(rate_limit)
                if parsed_rate:
                    self.ydl_opts['ratelimit'] = parsed_rate
            except Exception:
                pass

    def extract_info(self, url: str) -> Optional[VideoInfo]:
        """Trích xuất thông tin video không tải xuống"""
        opts = self.ydl_opts.copy()
        opts['quiet'] = True
        opts['skip_download'] = True
        
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=False)
                if not info:
                    return None
                return self._parse_video_info(info, url)
        except Exception as e:
            return None

    def _parse_video_info(self, info: dict, url: str) -> VideoInfo:
        return VideoInfo(
            id=info.get('id', ''),
            url=url,
            title=info.get('title', ''),
            author=info.get('uploader', ''),
            author_id=info.get('uploader_id', ''),
            duration=info.get('duration', 0),
            view_count=info.get('view_count', 0),
            like_count=info.get('like_count', 0),
            comment_count=info.get('comment_count', 0),
            create_time=int(info.get('timestamp', 0)),
            thumbnail=info.get('thumbnail', ''),
            download_url=info.get('url', ''),
        )

    def download_video(self, video_info: VideoInfo, 
                       progress_callback: Callable = None) -> DownloadResult:
        """Tải một video"""
        # Check duplicate
        if self.skip_existing and self.index.is_downloaded(video_info.id, video_info.category):
            existing = self.index.get_existing(video_info.id, video_info.category)
            video_info.status = "skipped"
            video_info.file_path = existing.file_path if existing else ""
            video_info.file_size = existing.file_size if existing else 0
            video_info.downloaded_at = existing.downloaded_at if existing else ""
            return DownloadResult(True, video_info, "Already downloaded (skipped)")
            
        video_info.status = "downloading"
        if progress_callback:
            progress_callback(video_info, 0, "Starting...")
            
        opts = self.ydl_opts.copy()
        opts['progress_hooks'] = [lambda d: self._progress_hook(d, video_info, progress_callback)]
        
        last_error = ""
        for attempt in range(self.max_retries):
            try:
                with yt_dlp.YoutubeDL(opts) as ydl:
                    ydl.download([video_info.url])
                    
                file_path = self._find_downloaded_file(video_info.id)
                if file_path and is_valid_mp4_file(file_path):
                    video_info.file_path = str(file_path)
                    video_info.file_size = file_path.stat().st_size
                    video_info.status = "completed"
                    video_info.downloaded_at = datetime.now().isoformat()
                    self.index.add_or_update(video_info)
                    self.index.mark_downloaded(video_info.id, video_info.category, str(file_path), video_info.file_size)
                    return DownloadResult(True, video_info)
                elif file_path and file_path.exists():
                    try:
                        file_path.unlink()
                    except Exception:
                        pass
                    last_error = "File tải về không chứa luồng hình (chỉ có nhạc)"
                else:
                    last_error = "File không tìm thấy sau khi tải"

            except yt_dlp.utils.DownloadError as e:
                last_error = str(e)
                if "Video unavailable" in str(e) or "Private video" in str(e) or "No video formats found" in str(e):
                    break
                time.sleep(2 ** attempt)
            except Exception as e:
                last_error = f"{type(e).__name__}: {e}"
                time.sleep(2 ** attempt)

        # Fallback cứu video Giỏ hàng (isECVideo) / Kênh riêng tư khi yt-dlp bị khóa stream hình
        if video_info.id and not self._is_permanently_deleted_error(last_error):
            fallback_target = self.output_dir / f"{video_info.author or 'tiktok'}_{video_info.id}.mp4"
            fb_path, fb_meta, fb_err = self._download_via_mobile_feed_or_hd_resolver(
                video_info.id,
                video_info.url,
                fallback_target,
                cookies_file=self.cookies_file,
                raw_cookie_str=self._raw_cookie_str,
            )
            if fb_path and is_valid_mp4_file(fb_path):
                video_info.file_path = str(fb_path)
                video_info.file_size = fb_path.stat().st_size
                video_info.status = "completed"
                video_info.downloaded_at = datetime.now().isoformat()
                if fb_meta:
                    video_info.title = video_info.title or fb_meta.get("title", "")
                    video_info.duration = video_info.duration or int(fb_meta.get("duration") or 0)
                self.index.add_or_update(video_info)
                self.index.mark_downloaded(video_info.id, video_info.category, str(fb_path), video_info.file_size)
                return DownloadResult(True, video_info)
            if fb_err:
                last_error = f"{last_error} | {fb_err}" if last_error else fb_err
                
        video_info.status = "failed"
        video_info.error = last_error
        self.index.mark_failed(video_info.id, video_info.category, last_error)
        return DownloadResult(False, video_info, last_error)

    def _progress_hook(self, d: dict, video_info: VideoInfo, callback: Callable):
        if d['status'] == 'downloading':
            downloaded = d.get('downloaded_bytes', 0)
            total = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
            if total > 0:
                percent = (downloaded / total) * 100
                speed = d.get('speed', 0)
                eta = d.get('eta', 0)
                if callback:
                    callback(video_info, percent, 
                           f"{self._format_bytes(downloaded)}/{self._format_bytes(total)} "
                           f"@{self._format_bytes(speed)}/s ETA: {eta}s")
        elif d['status'] == 'finished':
            if callback:
                callback(video_info, 100, "Processing...")

    def _find_downloaded_file(self, video_id: str) -> Optional[Path]:
        patterns = [
            f"*_{video_id}.mp4",
            f"*_{video_id}.mkv",
            f"*_{video_id}.webm",
            f"*_{video_id}.*",
        ]
        for pattern in patterns:
            files = list(self.output_dir.glob(pattern))
            if files:
                return max(files, key=lambda f: f.stat().st_mtime)
        return None

    @staticmethod
    def _format_bytes(b: int) -> str:
        for unit in ['B', 'KB', 'MB', 'GB']:
            if b < 1024:
                return f"{b:.1f}{unit}"
            b /= 1024
        return f"{b:.1f}TB"

    def batch_download(self, urls: List[str], 
                       progress_callback: Callable = None,
                       complete_callback: Callable = None,
                       category: str = "manual") -> List[DownloadResult]:
        """Tải nhiều video"""
        results = []
        for i, url in enumerate(urls):
            if progress_callback:
                progress_callback(i, len(urls), url, "Extracting info...")
                
            video_info = self.extract_info(url)
            if not video_info:
                results.append(DownloadResult(False, 
                    VideoInfo(id="", url=url, title="", author="", author_id="", 
                             duration=0, view_count=0, like_count=0, comment_count=0,
                             create_time=0, thumbnail=""),
                    "Không thể trích xuất thông tin"))
                continue
                
            video_info.category = category
            
            if progress_callback:
                progress_callback(i, len(urls), url, f"Downloading: {video_info.title[:50]}...")
                
            result = self.download_video(video_info, 
                lambda v, p, m: progress_callback(i, len(urls), url, f"{p:.1f}% - {m}") if progress_callback else None)
            results.append(result)
            
            if complete_callback:
                complete_callback(result)
                
        return results

    @staticmethod
    def _is_permanently_deleted_error(err_msg: str) -> bool:
        """Nhận diện link video thực sự đã bị xóa / gỡ vĩnh viễn trên TikTok để dừng nhanh, không thử vô ích."""
        if not err_msg:
            return False
        low = err_msg.lower()
        dead_markers = (
            "status code 10204",
            "status code 10215",
            "status code 10217",
            "status code 10221",
            "video doesn't exist",
            "couldn't find this video",
            "this video has been removed",
        )
        return any(m in low for m in dead_markers)

    def _download_via_mobile_feed_or_hd_resolver(
        self,
        vid_id: str,
        url: str,
        target_mp4: Path,
        cookies_file: Optional[str] = None,
        raw_cookie_str: str = "",
    ) -> Tuple[Optional[Path], Optional[dict], str]:
        """
        Giải mã video bị khóa stream trên TikTok Web (isECVideo: 1 Giỏ hàng, Kênh riêng tư + Giỏ hàng, 18+):
        1. Với kênh công khai: thử nhanh Mobile-Signed HD Resolver (hd=1, nhịp 1.25s). Nếu kênh riêng tư
           ('Url parsing is failed'), tự động ghi nhớ author để bỏ qua bước ẩn danh cho các video cùng kênh.
        2. Giải mã chính thức qua Authenticated Signed Mobile Feed (`mobile_signer.py`: Gorgon 8404 + Argus +
           Ladon + bộ 4 tham số thiết bị đã đăng ký + Cookie người theo dõi), nhịp an toàn 4.8s chống 429.
        Luôn kiểm định bắt buộc có luồng hình ('vide' handler) trước khi chấp nhận.
        """
        import re
        import requests
        from mobile_signer import resolve_and_download_via_signed_mobile_feed

        vid_id = str(vid_id).strip()
        if not vid_id.isdigit():
            return None, None, "invalid_video_id"

        author_match = re.search(r"/@([^/?#]+)/video/", url or "")
        author_handle = author_match.group(1).lower() if author_match and author_match.group(1) != "_" else ""

        last_err = ""
        # 1. Fast path cho video TikTok Shop trên kênh CÔNG KHAI (bỏ qua ngay nếu đã biết kênh này là Private)
        if not author_handle or author_handle not in self._private_shop_authors:
            canonical_url = url if (url and "/video/" in url) else f"https://www.tiktok.com/@_/video/{vid_id}"
            for attempt in range(2):
                elapsed = time.time() - getattr(self, "_last_hd_resolver_ts", 0.0)
                if elapsed < 1.25:
                    time.sleep(1.25 - elapsed)
                self._last_hd_resolver_ts = time.time()
                try:
                    api_resp = requests.get(
                        "https://www.tikwm.com/api/",
                        params={"url": canonical_url, "hd": "1"},
                        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"},
                        timeout=15,
                    )
                    if api_resp.status_code == 429:
                        time.sleep(2.0 + attempt * 1.5)
                        continue
                    j = api_resp.json()
                    if j.get("code") == -1 and attempt < 1:
                        time.sleep(1.6 + attempt)
                        continue
                    data = j.get("data") or {}
                    if j.get("code") != 0 or not data:
                        msg_txt = str(j.get("msg") or "no_data")
                        last_err = f"hd_resolver: {msg_txt}"
                        if "parsing is failed" in msg_txt.lower() and author_handle:
                            self._private_shop_authors.add(author_handle)
                        break
                    if data.get("images"):
                        return None, None, "photo_slideshow_post"

                    stream_candidates = []
                    for key in ("hdplay", "play", "wmplay"):
                        val = data.get(key)
                        if val and isinstance(val, str):
                            if val.startswith("/"):
                                val = "https://www.tikwm.com" + val
                            if val not in stream_candidates:
                                stream_candidates.append(val)

                    for su in stream_candidates:
                        dl = requests.get(
                            su,
                            headers={"User-Agent": "Mozilla/5.0", "Referer": "https://www.tikwm.com/"},
                            timeout=45,
                        )
                        if dl.status_code in (200, 206) and len(dl.content) >= 8192:
                            target_mp4.write_bytes(dl.content)
                            if is_valid_mp4_file(target_mp4):
                                auth = data.get("author") or {}
                                cover_u = data.get("origin_cover") or data.get("cover") or ""
                                if isinstance(cover_u, str) and cover_u.startswith("/"):
                                    cover_u = "https://www.tikwm.com" + cover_u
                                meta = {
                                    "id": vid_id,
                                    "title": data.get("title") or "",
                                    "uploader": auth.get("unique_id") or "",
                                    "uploader_id": str(auth.get("id") or ""),
                                    "duration": int(data.get("duration") or 0),
                                    "thumbnail": cover_u,
                                }
                                return target_mp4, meta, ""
                            target_mp4.unlink(missing_ok=True)
                    last_err = "hd_resolver_stream_had_no_video_track"
                    break
                except Exception as e:
                    target_mp4.unlink(missing_ok=True)
                    last_err = f"hd_resolver_err: {type(e).__name__}: {e}"
                    time.sleep(1.2)

        # 2. Authenticated Signed Mobile Feed (Gorgon 8404 + Argus + Ladon + Cookies) — mở khóa Private + TikTok Shop!
        eff_cookie_file = cookies_file or self.cookies_file or resolve_cookies_file()
        eff_raw_cookie = raw_cookie_str or getattr(self, "_raw_cookie_str", "")
        mob_path, mob_meta, mob_err = resolve_and_download_via_signed_mobile_feed(
            vid_id=vid_id,
            target_mp4=target_mp4,
            validate_mp4_fn=is_valid_mp4_file,
            cookies_file=eff_cookie_file,
            raw_cookie_str=eff_raw_cookie,
        )
        if mob_path and is_valid_mp4_file(mob_path):
            return mob_path, mob_meta, ""

        combined_err = f"{last_err} | {mob_err}" if (last_err and mob_err) else (mob_err or last_err)
        return None, None, combined_err or "unable_to_resolve_video_track"

    def download_to_custom_path(self,
                                url: str,
                                video_target: Path,
                                cover_target: Path,
                                cover_url: str = "",
                                progress_callback: Callable = None,
                                cookies_file_override: str = None,
                                prefer_shop_hd: bool = False) -> DownloadResult:
        """
        Tải video trực tiếp vào đúng video_target (.mp4) và cover_target (.jpg) của Extension.
        Bắt buộc kiểm định ISO BMFF phải có luồng hình ('vide') + giải mã cả video Giỏ hàng (isECVideo: 1).
        """
        import re
        video_target = Path(video_target)
        cover_target = Path(cover_target)
        video_target.parent.mkdir(parents=True, exist_ok=True)
        cover_target.parent.mkdir(parents=True, exist_ok=True)

        # Nếu đích đã có sẵn file MP4 hợp lệ (có cả luồng hình 'vide') thì trả về ngay
        if is_valid_mp4_file(video_target):
            v_existing = VideoInfo(
                id=video_target.stem, url=url, title="", author="", author_id="",
                duration=0, view_count=0, like_count=0, comment_count=0,
                create_time=int(time.time()), thumbnail=cover_url,
                file_path=str(video_target), file_size=video_target.stat().st_size,
                status="completed"
            )
            return DownloadResult(True, v_existing)
        elif video_target.exists():
            # Xóa file lỗi cũ không có luồng hình (chỉ có nhạc) để tải lại bản chuẩn
            try:
                video_target.unlink()
            except Exception:
                pass

        vid_match = re.search(r'/video/(\d+)', url)
        vid_id = vid_match.group(1) if vid_match else video_target.stem
        tmp_stem = f"_tmp_{vid_id}_{os.getpid()}"

        base_opts = self.ydl_opts.copy()
        base_opts['format'] = (
            'bestvideo[vcodec!*=bytevc2][vcodec!=none][ext=mp4]+bestaudio[ext=m4a]/'
            'best[vcodec!*=bytevc2][vcodec!=none][ext=mp4]/'
            'best[vcodec!*=bytevc2][vcodec!=none]'
        )
        base_opts['outtmpl'] = str(video_target.parent / f"{tmp_stem}.%(ext)s")
        base_opts['writethumbnail'] = False
        base_opts['writeinfojson'] = False
        base_opts['quiet'] = True
        base_opts['no_warnings'] = True
        base_opts['noprogress'] = True

        active_cookie = cookies_file_override or self.cookies_file
        tmp_cookie_copy = None
        if active_cookie and os.path.exists(active_cookie):
            # Tạo bản sao tạm cho yt-dlp vì yt-dlp tự ghi đè lại file cookiefile khi thoát (tránh hỏng cookies.txt gốc)
            try:
                import shutil
                tmp_cookie_copy = video_target.parent / f"{tmp_stem}_ck.txt"
                shutil.copy2(active_cookie, tmp_cookie_copy)
                base_opts['cookiefile'] = str(tmp_cookie_copy)
            except Exception:
                base_opts['cookiefile'] = active_cookie

        strategies = [
            ("web_default", url, {}),
        ]

        extracted_info = None
        found_video = None
        last_error = ""

        def _cleanup_tmp(final: bool = True):
            for f in video_target.parent.glob(f"{tmp_stem}*"):
                if not final and tmp_cookie_copy is not None and f == tmp_cookie_copy:
                    continue
                try:
                    f.unlink()
                except Exception:
                    pass

        if prefer_shop_hd and vid_id.isdigit():
            # Bước tiền kiểm tra nhanh trên Web (0 tốn hạn ngạch Mobile Feed) để lọc sớm link đã xóa hoặc video Giỏ hàng bị tắt tiếng bản quyền (itemMute)
            pre_cover = ""
            pre_title = ""
            pre_author = ""
            pre_author_id = ""
            try:
                with yt_dlp.YoutubeDL({'quiet': True, 'no_warnings': True, 'cookiefile': base_opts.get('cookiefile')}) as ydl_pre:
                    ie_pre = ydl_pre.get_info_extractor('TikTok')
                    ud_pre, st_pre = ie_pre._extract_web_data_and_status(url, vid_id)
                    if st_pre in (10204, 10215, 10217, 10221):
                        _cleanup_tmp()
                        return DownloadResult(
                            False,
                            VideoInfo(id=vid_id, url=url, title="", author="", author_id="", duration=0,
                                      view_count=0, like_count=0, comment_count=0, create_time=0, thumbnail=""),
                            f"[Link đã xóa trên TikTok (mã {st_pre})]"
                        )
                    if isinstance(ud_pre, dict) and ud_pre:
                        if ud_pre.get("imagePost"):
                            _cleanup_tmp()
                            return DownloadResult(
                                False,
                                VideoInfo(id=vid_id, url=url, title="", author="", author_id="", duration=0,
                                          view_count=0, like_count=0, comment_count=0, create_time=0, thumbnail=""),
                                "photo_slideshow_post"
                            )
                        if ud_pre.get("isECVideo") and ud_pre.get("itemMute"):
                            _cleanup_tmp()
                            return DownloadResult(
                                False,
                                VideoInfo(id=vid_id, url=url, title=ud_pre.get("desc", ""), author="", author_id="", duration=0,
                                          view_count=0, like_count=0, comment_count=0, create_time=0, thumbnail=""),
                                "[itemMute+Shop] Video Giỏ hàng bị TikTok tắt tiếng bản quyền nên máy chủ TikTok ẩn luồng phát trên cả Web lẫn Mobile Feed"
                            )
                        v_pre = ud_pre.get("video") or {}
                        a_pre = ud_pre.get("author") or {}
                        pre_cover = v_pre.get("originCover") or v_pre.get("cover") or ""
                        pre_title = ud_pre.get("desc") or ""
                        pre_author = a_pre.get("uniqueId") or ""
                        pre_author_id = str(a_pre.get("id") or "")
                        if a_pre.get("privateAccount") and pre_author:
                            self._private_shop_authors.add(pre_author.lower())
            except Exception:
                pass

            fb_tmp = video_target.parent / f"{tmp_stem}_hd.mp4"
            fb_path, fb_meta, fb_err = self._download_via_mobile_feed_or_hd_resolver(
                vid_id,
                url,
                fb_tmp,
                cookies_file=active_cookie,
                raw_cookie_str=self._raw_cookie_str,
            )
            if fb_path and is_valid_mp4_file(fb_path):
                found_video = fb_path
                extracted_info = fb_meta or {
                    "id": vid_id,
                    "title": pre_title,
                    "uploader": pre_author,
                    "uploader_id": pre_author_id,
                    "thumbnail": pre_cover,
                }
            elif fb_err == "photo_slideshow_post":
                _cleanup_tmp()
                return DownloadResult(
                    False,
                    VideoInfo(id=vid_id, url=url, title="", author="", author_id="", duration=0,
                              view_count=0, like_count=0, comment_count=0, create_time=0, thumbnail=""),
                    fb_err
                )
            elif fb_err:
                _cleanup_tmp()
                return DownloadResult(
                    False,
                    VideoInfo(id=vid_id, url=url, title=pre_title, author=pre_author, author_id=pre_author_id, duration=0,
                              view_count=0, like_count=0, comment_count=0, create_time=0, thumbnail=pre_cover),
                    fb_err
                )

        if not found_video:
            for strat_name, target_url, extra_opts in strategies:
                _cleanup_tmp(final=False)
                opts = base_opts.copy()
                opts.update(extra_opts)
                try:
                    with yt_dlp.YoutubeDL(opts) as ydl:
                        extracted_info = ydl.extract_info(target_url, download=True)
                except yt_dlp.utils.DownloadError as e:
                    last_error = str(e)
                except Exception as e:
                    last_error = f"{type(e).__name__}: {e}"

                # Kiểm tra file tạm đã tải và xác thực bắt buộc có luồng hình 'vide'
                for ext in ['.mp4', '.mov', '.mkv', '.webm', '']:
                    cand = video_target.parent / f"{tmp_stem}{ext}"
                    if cand.exists() and cand.is_file():
                        if is_valid_mp4_file(cand):
                            found_video = cand
                            break
                        else:
                            try:
                                cand.unlink()
                            except Exception:
                                pass
                if found_video:
                    break

        # Nếu TikTok Web ẩn luồng hình (isECVideo: 1 Giỏ hàng / Kênh riêng tư / 403) và video chưa bị xóa hẳn -> Giải mã qua Signed Mobile Feed / HD Shop Resolver
        if not found_video and not prefer_shop_hd and vid_id.isdigit() and not self._is_permanently_deleted_error(last_error):
            _cleanup_tmp(final=False)
            fb_tmp = video_target.parent / f"{tmp_stem}_hd.mp4"
            fb_path, fb_meta, fb_err = self._download_via_mobile_feed_or_hd_resolver(
                vid_id,
                url,
                fb_tmp,
                cookies_file=active_cookie,
                raw_cookie_str=self._raw_cookie_str,
            )
            if fb_path and is_valid_mp4_file(fb_path):
                found_video = fb_path
                extracted_info = fb_meta
            elif fb_err:
                last_error = f"{last_error} | {fb_err}" if last_error else fb_err

        if not found_video:
            _cleanup_tmp()
            if "comfortable for some audiences" in last_error or "Log in for access" in last_error:
                last_error = f"[18+/Cần đăng nhập] {last_error}"
            return DownloadResult(
                False,
                VideoInfo(id=vid_id, url=url, title="", author="", author_id="", duration=0,
                          view_count=0, like_count=0, comment_count=0, create_time=0, thumbnail=""),
                last_error or "Không tìm thấy file MP4 hợp lệ sau khi thử mọi chiến lược"
            )

        # Di chuyển nguyên tử sang đường dẫn đích video_target (.mp4)
        if found_video != video_target:
            if video_target.exists():
                video_target.unlink()
            found_video.replace(video_target)
        _cleanup_tmp()

        # Tải cover ảnh bìa nếu có URL và file chưa tồn tại
        target_cover_url = cover_url or (extracted_info.get('thumbnail') if extracted_info else "")
        if target_cover_url and not cover_target.exists():
            try:
                import requests
                resp = requests.get(
                    target_cover_url,
                    headers={'Referer': 'https://www.tiktok.com/', 'User-Agent': 'Mozilla/5.0'},
                    timeout=15
                )
                if resp.status_code == 200 and len(resp.content) > 256:
                    cover_target.write_bytes(resp.content)
            except Exception:
                pass

        v_info = self._parse_video_info(extracted_info, url) if extracted_info else VideoInfo(
            id=video_target.stem, url=url, title="", author="", author_id="", duration=0,
            view_count=0, like_count=0, comment_count=0, create_time=int(time.time()), thumbnail=""
        )
        v_info.file_path = str(video_target)
        v_info.file_size = video_target.stat().st_size
        v_info.status = "completed"
        return DownloadResult(True, v_info)

    # ===== New: Fetch from TikTok API (like myfaveTT) =====
    def fetch_likes_favorites(self, cookies: str, max_items: int = 0) -> Tuple[List[VideoInfo], List[VideoInfo]]:
        """
        Lấy danh sách Likes và Favorites từ TikTok API
        Giống myfaveTT intercept api/post/item_list/
        """
        import requests
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'https://www.tiktok.com/',
            'Cookie': cookies,
        }
        
        likes = []
        favorites = []
        
        # Fetch Likes
        likes = self._fetch_item_list(cookies, headers, "like", max_items)
        # Fetch Favorites (bookmarks)
        favorites = self._fetch_item_list(cookies, headers, "bookmark", max_items)
        
        return likes, favorites
        
    def _fetch_item_list(self, cookies: str, headers: dict, item_type: str, max_items: int) -> List[VideoInfo]:
        """Fetch từ TikTok API item_list"""
        import requests
        
        base_url = "https://www.tiktok.com/api/post/item_list/"
        params = {
            'aid': '1988',
            'app_language': 'vi',
            'app_name': 'tiktok_web',
            'browser_language': 'vi-VN',
            'browser_name': 'Mozilla',
            'browser_online': 'true',
            'browser_platform': 'Win32',
            'browser_version': '120.0.0.0',
            'channel': 'tiktok_web',
            'cookie_enabled': 'true',
            'count': '30',
            'device_id': '0',
            'device_platform': 'web_pc',
            'from_page': 'user',
            'history_len': '4',
            'is_fullscreen': 'false',
            'odinId': '0',
            'os': 'windows',
            'priority_region': 'VN',
            'referer': 'https://www.tiktok.com/',
            'region': 'VN',
            'screen_height': '1080',
            'screen_width': '1920',
            'tz_name': 'Asia/Ho_Chi_Minh',
            'webcast_language': 'vi',
        }
        
        if item_type == "like":
            params['type'] = '1'
        elif item_type == "bookmark":
            params['type'] = '2'
            
        results = []
        cursor = 0
        
        while True:
            params['cursor'] = str(cursor)
            
            try:
                resp = requests.get(base_url, params=params, headers=headers, timeout=30)
                if resp.status_code != 200:
                    break
                    
                data = resp.json()
                if data.get('status_code') != 0:
                    break
                    
                item_list = data.get('itemList', [])
                if not item_list:
                    break
                    
                for item in item_list:
                    video_info = self._parse_api_item(item)
                    if video_info:
                        video_info.category = 'l' if item_type == 'like' else 'b'
                        results.append(video_info)
                        
                has_more = data.get('hasMore', False)
                cursor = data.get('cursor', 0)
                
                if not has_more or (max_items > 0 and len(results) >= max_items):
                    break
                    
                time.sleep(1)  # Rate limit
                
            except Exception as e:
                print(f"Fetch error: {e}")
                break
                
        return results[:max_items] if max_items > 0 else results
        
    def _parse_api_item(self, item: dict) -> Optional[VideoInfo]:
        """Parse item từ TikTok API"""
        try:
            video = item.get('video', {})
            author = item.get('author', {})
            stats = item.get('stats', {})
            
            return VideoInfo(
                id=item.get('id', ''),
                url=f"https://www.tiktok.com/@{author.get('uniqueId', '')}/video/{item.get('id', '')}",
                title=item.get('desc', ''),
                author=author.get('nickname', ''),
                author_id=author.get('uniqueId', ''),
                duration=video.get('duration', 0),
                view_count=stats.get('playCount', 0),
                like_count=stats.get('diggCount', 0),
                comment_count=stats.get('commentCount', 0),
                create_time=item.get('createTime', 0),
                thumbnail=video.get('cover', ''),
                download_url=video.get('playAddr', ''),
            )
        except Exception:
            return None


def get_chrome_cookies(domain: str = "tiktok.com") -> Optional[str]:
    import sqlite3
    import tempfile
    import shutil
    
    cookie_paths = [
        Path(os.environ['LOCALAPPDATA']) / 'Google' / 'Chrome' / 'User Data' / 'Default' / 'Network' / 'Cookies',
        Path(os.environ['LOCALAPPDATA']) / 'Google' / 'Chrome' / 'User Data' / 'Profile 3' / 'Network' / 'Cookies',
    ]
    
    for cookie_db in cookie_paths:
        if not cookie_db.exists():
            continue
            
        temp_db = Path(tempfile.gettempdir()) / f"chrome_cookies_{int(time.time())}.db"
        
        # Try to copy with retries (Chrome locks the file)
        copied = False
        for attempt in range(3):
            try:
                shutil.copy2(cookie_db, temp_db)
                copied = True
                break
            except PermissionError:
                time.sleep(0.5)  # Wait a bit and retry
            except Exception:
                break
        
        if not copied:
            continue
            
        try:
            conn = sqlite3.connect(temp_db)
            cursor = conn.cursor()
            cursor.execute("""
                SELECT host_key, name, value, path, expires_utc, is_secure, is_httponly
                FROM cookies 
                WHERE host_key LIKE ?
            """, (f"%{domain}%",))
            
            cookies = []
            for row in cursor.fetchall():
                host, name, value, path, expires, secure, httponly = row
                cookies.append(f"{name}={value}")
                
            conn.close()
            temp_db.unlink()
            
            if cookies:
                return "; ".join(cookies)
        except Exception:
            if temp_db.exists():
                temp_db.unlink()
            continue
            
    return None


# ======================================================================
# HYBRID DOWNLOADER - API First, yt-dlp Fallback
# ======================================================================
class HybridDownloader:
    """
    Unified downloader: TikTok API (like extension) → yt-dlp fallback
    Cùng output format: VideoInfo, SQLite index, JSON myfaveTT format
    """
    
    def __init__(self, 
                 output_dir: str = "downloads",
                 db_path: str = "downloads/video_index.db",
                 cookies: str = "",
                 cookies_file: str = None,
                 proxy: str = None,
                 rate_limit: str = "1M",
                 max_retries: int = 3,
                 skip_existing: bool = True):
        
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.cookies = cookies
        self.cookies_file = resolve_cookies_file(cookies_file)
        self.proxy = proxy
        self.rate_limit = rate_limit
        self.max_retries = max_retries
        self.skip_existing = skip_existing
        
        # Shared SQLite index
        self.index = VideoIndex(db_path)
        
        # yt-dlp fallback downloader
        self._yt_downloader = TikTokDownloader(
            output_dir=output_dir,
            db_path=db_path,
            cookies_file=self.cookies_file,
            proxy=proxy,
            rate_limit=rate_limit,
            max_retries=max_retries,
            skip_existing=skip_existing
        )
        
        # API config
        self.api_headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'https://www.tiktok.com/',
            'Cookie': cookies,
        }
        self.api_base_url = "https://www.tiktok.com/api/post/item_list/"
        self.api_default_params = {
            'aid': '1988',
            'app_language': 'vi',
            'app_name': 'tiktok_web',
            'browser_language': 'vi-VN',
            'browser_name': 'Mozilla',
            'browser_online': 'true',
            'browser_platform': 'Win32',
            'browser_version': '120.0.0.0',
            'channel': 'tiktok_web',
            'cookie_enabled': 'true',
            'count': '30',
            'device_id': '0',
            'device_platform': 'web_pc',
            'from_page': 'user',
            'history_len': '4',
            'is_fullscreen': 'false',
            'odinId': '0',
            'os': 'windows',
            'priority_region': 'VN',
            'referer': 'https://www.tiktok.com/',
            'region': 'VN',
            'screen_height': '1080',
            'screen_width': '1920',
            'tz_name': 'Asia/Ho_Chi_Minh',
            'webcast_language': 'vi',
        }
        
        # Update yt-dlp with cookies (ưu tiên cookies_file tươi từ Addon nếu có, chỉ fallback sang chuỗi cookies thô khi chưa có file)
        self._yt_downloader._raw_cookie_str = cookies or ""
        if cookies and not (self.cookies_file and os.path.exists(self.cookies_file)):
            self._yt_downloader.ydl_opts['cookiefile'] = None
            self._yt_downloader.ydl_opts['http_headers'] = {'Cookie': cookies}
    
    # ------------------------------------------------------------------
    # PUBLIC API
    # ------------------------------------------------------------------
    def extract_info(self, url: str, method: str = "auto") -> Optional[VideoInfo]:
        """
        Extract video info.
        method: "auto" (API→yt-dlp), "api", "yt-dlp"
        """
        if method in ("auto", "api") and self.cookies:
            info = self._extract_via_api(url)
            if info:
                return info
        
        if method in ("auto", "yt-dlp"):
            return self._yt_downloader.extract_info(url)
        
        return None
    
    def download_video(self, video_info: VideoInfo, 
                       progress_callback: Callable = None,
                       method: str = "auto") -> DownloadResult:
        """
        Download video with fallback.
        method: "auto" (API→yt-dlp), "api", "yt-dlp"
        """
        # Check duplicate first
        if self.skip_existing and self.index.is_downloaded(video_info.id, video_info.category):
            existing = self.index.get_existing(video_info.id, video_info.category)
            video_info.status = "skipped"
            video_info.file_path = existing.file_path if existing else ""
            video_info.file_size = existing.file_size if existing else 0
            video_info.downloaded_at = existing.downloaded_at if existing else ""
            return DownloadResult(True, video_info, "Already downloaded (skipped)")
        
        # Try API first if cookies available
        if method in ("auto", "api") and self.cookies:
            result = self._download_via_api(video_info, progress_callback)
            if result.success:
                return result
            # Log API failure, fallback to yt-dlp
            print(f"  ⚠️ API failed: {result.error}. Fallback to yt-dlp...")
        
        # Fallback to yt-dlp
        return self._yt_downloader.download_video(video_info, progress_callback)
    
    def batch_download(self, urls: List[str], 
                       progress_callback: Callable = None,
                       complete_callback: Callable = None,
                       category: str = "manual",
                       method: str = "auto") -> List[DownloadResult]:
        """Batch download with fallback"""
        results = []
        for i, url in enumerate(urls):
            if progress_callback:
                progress_callback(i, len(urls), url, "Extracting info...")
            
            video_info = self.extract_info(url, method)
            if not video_info:
                results.append(DownloadResult(False, 
                    VideoInfo(id="", url=url, title="", author="", author_id="", 
                             duration=0, view_count=0, like_count=0, comment_count=0,
                             create_time=0, thumbnail=""),
                    "Không thể trích xuất thông tin (cả API và yt-dlp)"))
                continue
            
            video_info.category = category
            
            if progress_callback:
                progress_callback(i, len(urls), url, f"Downloading: {video_info.title[:50]}...")
            
            result = self.download_video(video_info, 
                lambda v, p, m: progress_callback(i, len(urls), url, f"{p:.1f}% - {m}") if progress_callback else None,
                method)
            results.append(result)
            
            if complete_callback:
                complete_callback(result)
                
        return results
    
    def download_to_custom_path(self,
                                url: str,
                                video_target: Path,
                                cover_target: Path,
                                cover_url: str = "",
                                progress_callback: Callable = None,
                                cookies_file_override: str = None,
                                prefer_shop_hd: bool = False) -> DownloadResult:
        """Download directly to specific paths using multi-strategy yt-dlp"""
        return self._yt_downloader.download_to_custom_path(
            url=url,
            video_target=video_target,
            cover_target=cover_target,
            cover_url=cover_url,
            progress_callback=progress_callback,
            cookies_file_override=cookies_file_override,
            prefer_shop_hd=prefer_shop_hd,
        )
    
    # ------------------------------------------------------------------
    # API METHODS (like myfaveTT extension)
    # ------------------------------------------------------------------
    def fetch_likes_favorites(self, max_items: int = 0) -> Tuple[List[VideoInfo], List[VideoInfo]]:
        """Fetch Likes & Favorites via TikTok API (requires cookies)"""
        if not self.cookies:
            raise ValueError("Cần cookie TikTok để dùng API. Chạy mode cookies trước.")
        
        likes = self._fetch_item_list("like", max_items)
        favorites = self._fetch_item_list("bookmark", max_items)
        return likes, favorites
    
    def _fetch_item_list(self, item_type: str, max_items: int) -> List[VideoInfo]:
        """Fetch từ TikTok API item_list"""
        import requests
        
        params = self.api_default_params.copy()
        params['type'] = '1' if item_type == "like" else '2'
        
        results = []
        cursor = 0
        
        while True:
            params['cursor'] = str(cursor)
            
            try:
                resp = requests.get(self.api_base_url, params=params, 
                                  headers=self.api_headers, timeout=30)
                if resp.status_code != 200:
                    break
                    
                data = resp.json()
                if data.get('status_code') != 0:
                    error_msg = data.get('status_msg', 'Unknown API error')
                    raise Exception(f"API Error: {error_msg}")
                    
                item_list = data.get('itemList', [])
                if not item_list:
                    break
                    
                for item in item_list:
                    video_info = self._parse_api_item(item)
                    if video_info:
                        video_info.category = 'l' if item_type == 'like' else 'b'
                        results.append(video_info)
                        
                has_more = data.get('hasMore', False)
                cursor = data.get('cursor', 0)
                
                if not has_more or (max_items > 0 and len(results) >= max_items):
                    break
                    
                time.sleep(1)  # Rate limit
                
            except Exception as e:
                raise Exception(f"API fetch failed: {e}")
                
        return results[:max_items] if max_items > 0 else results
    
    def _parse_api_item(self, item: dict) -> Optional[VideoInfo]:
        """Parse item từ TikTok API -> VideoInfo (cùng format yt-dlp)"""
        try:
            video = item.get('video', {})
            author = item.get('author', {})
            stats = item.get('stats', {})
            
            return VideoInfo(
                id=item.get('id', ''),
                url=f"https://www.tiktok.com/@{author.get('uniqueId', '')}/video/{item.get('id', '')}",
                title=item.get('desc', ''),
                author=author.get('nickname', ''),
                author_id=author.get('uniqueId', ''),
                duration=video.get('duration', 0),
                view_count=stats.get('playCount', 0),
                like_count=stats.get('diggCount', 0),
                comment_count=stats.get('commentCount', 0),
                create_time=item.get('createTime', 0),
                thumbnail=video.get('cover', ''),
                download_url=video.get('playAddr', ''),
                category='api'
            )
        except Exception:
            return None
    
    # ------------------------------------------------------------------
    # INTERNAL: API download for single video (fallback to yt-dlp)
    # ------------------------------------------------------------------
    def _extract_via_api(self, url: str) -> Optional[VideoInfo]:
        """Extract single video info via API (need video_id from URL)"""
        import re
        match = re.search(r'/video/(\d+)', url)
        if not match:
            return None
        # API doesn't have single video endpoint easily, use yt-dlp instead
        return None
    
    def _download_via_api(self, video_info: VideoInfo, progress_callback: Callable) -> DownloadResult:
        """
        Download via API: Get playAddr from API, then download direct
        This is complex because API doesn't give single video easily.
        For now, delegate to yt-dlp which handles playAddr extraction better.
        """
        return DownloadResult(False, video_info, "API single download not implemented, use yt-dlp")
    
    # ------------------------------------------------------------------
    # DELEGATE TO SHARED INDEX
    # ------------------------------------------------------------------
    def search(self, *args, **kwargs):
        return self.index.search(*args, **kwargs)
    
    def get_stats(self):
        return self.index.get_stats()
    
    def export_json(self, *args, **kwargs):
        return self.index.export_json(*args, **kwargs)
    
    def export_csv(self, *args, **kwargs):
        return self.index.export_csv(*args, **kwargs)


# ======================================================================
# UTILITY FUNCTIONS
# ======================================================================
def get_chrome_cookies(domain: str = "tiktok.com") -> Optional[str]:
    import sqlite3
    import tempfile
    import shutil
    
    cookie_paths = [
        Path(os.environ['LOCALAPPDATA']) / 'Google' / 'Chrome' / 'User Data' / 'Default' / 'Network' / 'Cookies',
        Path(os.environ['LOCALAPPDATA']) / 'Google' / 'Chrome' / 'User Data' / 'Profile 3' / 'Network' / 'Cookies',
    ]
    
    for cookie_db in cookie_paths:
        if not cookie_db.exists():
            continue
            
        temp_db = Path(tempfile.gettempdir()) / f"chrome_cookies_{int(time.time())}.db"
        
        # Try to copy with retries (Chrome locks the file)
        copied = False
        for attempt in range(3):
            try:
                shutil.copy2(cookie_db, temp_db)
                copied = True
                break
            except PermissionError:
                time.sleep(0.5)  # Wait a bit and retry
            except Exception:
                break
        
        if not copied:
            continue
            
        try:
            conn = sqlite3.connect(temp_db)
            cursor = conn.cursor()
            cursor.execute("""
                SELECT host_key, name, value, path, expires_utc, is_secure, is_httponly
                FROM cookies 
                WHERE host_key LIKE ?
            """, (f"%{domain}%",))
            
            cookies = []
            for row in cursor.fetchall():
                host, name, value, path, expires, secure, httponly = row
                cookies.append(f"{name}={value}")
                
            conn.close()
            temp_db.unlink()
            
            if cookies:
                return "; ".join(cookies)
        except Exception:
            if temp_db.exists():
                temp_db.unlink()
            continue
            
    return None


def save_cookies_to_file(cookies_str: str, filepath: str = "cookies.txt"):
    lines = [
        "# Netscape HTTP Cookie File",
        "# This file was generated by TikTok Downloader",
        ""
    ]
    for cookie in cookies_str.split("; "):
        if "=" in cookie:
            name, value = cookie.split("=", 1)
            lines.append(f".tiktok.com\tTRUE\t/\tFALSE\t0\t{name}\t{value}")
    Path(filepath).write_text("\n".join(lines), encoding='utf-8')
    return filepath