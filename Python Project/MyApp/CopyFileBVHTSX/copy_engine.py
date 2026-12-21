from __future__ import annotations

import fnmatch
import json
import os
import shutil
import sys
import threading
import time
from collections import deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

LOG_FILE_NAME = "copy_log.txt"
STATE_FILE_NAME = "copy_state.json"
PRESETS_FILE_NAME = "presets.json"

DEFAULT_EXCLUDE_PATTERNS = [
    "~$*",
    "*.tmp",
    "Thumbs.db",
    "desktop.ini",
    ".copytmp_*",
]

METADATA_FILES = {
    LOG_FILE_NAME.lower(),
    STATE_FILE_NAME.lower(),
    "copy_state.tmp",
}


class CopyMode:
    NEW_OR_CHANGED_BY_STAT = "Chỉ file mới/đổi (theo size/mtime)"
    ONLY_NEW_BY_LOG = "Chỉ file mới (theo log)"
    FORCE_ALL = "Bắt buộc (copy tất cả)"

    ALL = [
        NEW_OR_CHANGED_BY_STAT,
        ONLY_NEW_BY_LOG,
        FORCE_ALL,
    ]


@dataclass
class FileEntry:
    rel: str
    src_path: Path
    size: int
    mtime_ns: int


@dataclass
class ScanResult:
    dirs: list[str] = field(default_factory=list)
    files_to_copy: list[FileEntry] = field(default_factory=list)
    skipped_count: int = 0
    excluded_count: int = 0
    total_files: int = 0
    total_dirs: int = 0
    total_bytes: int = 0
    scan_errors: list[tuple[str, str]] = field(default_factory=list)
    aborted: bool = False


def win_long_path(path: Path | str) -> str:
    """Chuyển đường dẫn sang dạng Windows Long Path (\\\\?\\ hoặc \\\\?\\UNC\\)."""
    s = str(path)
    if sys.platform != "win32":
        return s
    if s.startswith("\\\\?\\"):
        return s
    abs_p = os.path.abspath(s)
    if abs_p.startswith("\\\\?\\"):
        return abs_p
    if abs_p.startswith("\\\\"):
        return "\\\\?\\UNC\\" + abs_p[2:]
    return "\\\\?\\" + abs_p


def strip_long_prefix(path_str: str) -> str:
    if path_str.startswith("\\\\?\\UNC\\"):
        return "\\\\" + path_str[8:]
    if path_str.startswith("\\\\?\\"):
        return path_str[4:]
    return path_str


def ensure_dir(p: Path) -> None:
    os.makedirs(win_long_path(p), exist_ok=True)


def parse_exclude_patterns(exclude_junk: bool, custom_text: str = "") -> list[str]:
    patterns: list[str] = []
    if exclude_junk:
        patterns.extend(DEFAULT_EXCLUDE_PATTERNS)
    else:
        patterns.append(".copytmp_*")

    if custom_text:
        for raw in custom_text.replace(";", ",").splitlines():
            for part in raw.split(","):
                pat = part.strip()
                if pat and pat not in patterns:
                    patterns.append(pat)
    return patterns


def _matches_any_pattern(name: str, patterns: list[str]) -> bool:
    low = name.lower()
    for pat in patterns:
        if fnmatch.fnmatch(low, pat.lower()):
            return True
    return False


def load_log_sets(log_path: Path, load_files: bool = False) -> tuple[set[str], set[str]]:
    """Đọc copy_log.txt: luôn lấy thư mục (D\\t...), chỉ lấy file (F\\t...) khi cần."""
    dir_set: set[str] = set()
    file_set: set[str] = set()
    lp = win_long_path(log_path)
    if not os.path.exists(lp):
        return dir_set, file_set
    with open(lp, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if not line:
                continue
            parts = line.split("\t", 2)
            if len(parts) < 2:
                continue
            kind, rel = parts[0], parts[1]
            if kind == "D":
                dir_set.add(rel)
            elif kind == "F" and load_files:
                file_set.add(rel)
    return dir_set, file_set


def load_state(state_path: Path) -> dict[str, list[int]]:
    lp = win_long_path(state_path)
    if not os.path.exists(lp):
        return {}
    try:
        with open(lp, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            return data
    except Exception:
        pass
    return {}


def save_state_atomic(state_path: Path, state: dict[str, list[int]]) -> None:
    ensure_dir(state_path.parent)
    tmp_path = state_path.with_suffix(".tmp")
    tmp_lp = win_long_path(tmp_path)
    dst_lp = win_long_path(state_path)
    with open(tmp_lp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False)
    os.replace(tmp_lp, dst_lp)


def format_bytes(num_bytes: float) -> str:
    val = float(max(0, num_bytes))
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if val < 1024.0 or unit == "TB":
            if unit == "B":
                return f"{int(val)} B"
            return f"{val:.2f} {unit}"
        val /= 1024.0
    return f"{val:.2f} TB"


def format_eta(seconds: float | None) -> str:
    if seconds is None or seconds < 0 or seconds > 86400 * 30:
        return "--"
    sec = int(round(seconds))
    if sec < 60:
        return f"{sec}s"
    mins, s = divmod(sec, 60)
    if mins < 60:
        return f"{mins}m {s:02d}s"
    hrs, m = divmod(mins, 60)
    return f"{hrs}h {m:02d}m"


class PresetManager:
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.data: dict[str, Any] = {"last_used": {}, "presets": {}}
        self.load()

    def load(self) -> dict[str, Any]:
        lp = win_long_path(self.file_path)
        if os.path.exists(lp):
            try:
                with open(lp, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                if isinstance(loaded, dict):
                    self.data["last_used"] = loaded.get("last_used") or {}
                    self.data["presets"] = loaded.get("presets") or {}
            except Exception:
                pass
        return self.data

    def save(self) -> None:
        ensure_dir(self.file_path.parent)
        tmp_path = self.file_path.with_suffix(".tmp")
        with open(win_long_path(tmp_path), "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
        os.replace(win_long_path(tmp_path), win_long_path(self.file_path))

    def get_names(self) -> list[str]:
        return sorted(self.data.get("presets", {}).keys(), key=str.lower)

    def get_preset(self, name: str) -> dict[str, Any] | None:
        return self.data.get("presets", {}).get(name)

    def upsert_preset(self, name: str, payload: dict[str, Any]) -> None:
        self.data.setdefault("presets", {})[name] = payload
        self.save()

    def delete_preset(self, name: str) -> bool:
        presets = self.data.get("presets", {})
        if name in presets:
            del presets[name]
            if self.data.get("last_used", {}).get("preset_name") == name:
                self.data["last_used"]["preset_name"] = ""
            self.save()
            return True
        return False

    def update_last_used(self, payload: dict[str, Any]) -> None:
        self.data["last_used"] = payload
        self.save()

    def record_preset_run(self, name: str, summary_text: str) -> None:
        if not name:
            return
        preset = self.data.get("presets", {}).get(name)
        if preset is not None:
            preset["last_run"] = time.strftime("%Y-%m-%d %H:%M:%S")
            preset["last_summary"] = summary_text
            self.save()


class Copier:
    CHUNK_SIZE = 1024 * 1024  # 1 MB
    CHECKPOINT_EVERY_FILES = 200
    CHECKPOINT_EVERY_SECONDS = 5.0
    LOG_FLUSH_EVERY_LINES = 100
    LOG_FLUSH_EVERY_SECONDS = 2.0
    PROGRESS_EMIT_INTERVAL = 0.09
    RETRY_DELAYS = (0.3, 0.8)

    def __init__(
        self,
        src: Path,
        dst: Path,
        mode: str,
        workers: int,
        event_cb: Callable[[str, Any], None],
        stop_event: threading.Event | None = None,
        exclude_patterns: list[str] | None = None,
        errors_only_log: bool = False,
    ):
        self.src = Path(src)
        self.dst = Path(dst)
        self.mode = mode
        self.workers = max(1, min(64, int(workers)))
        self.event_cb = event_cb
        self.stop_event = stop_event or threading.Event()
        self.exclude_patterns = exclude_patterns if exclude_patterns is not None else list(DEFAULT_EXCLUDE_PATTERNS)
        self.errors_only_log = errors_only_log

        self.log_path = self.dst / LOG_FILE_NAME
        self.state_path = self.dst / STATE_FILE_NAME

        self.dir_log_set: set[str] = set()
        self.file_log_set: set[str] = set()
        self.state: dict[str, list[int]] = {}

        self.state_lock = threading.Lock()
        self.log_lock = threading.Lock()
        self.progress_lock = threading.Lock()

        self.copied = 0
        self.skipped = 0
        self.excluded = 0
        self.errors = 0
        self.bytes_done = 0
        self.bytes_total = 0
        self.error_items: list[tuple[str, str]] = []
        self._state_dirty = False
        self._last_checkpoint_time = time.monotonic()
        self._last_checkpoint_copied = 0
        self._last_progress_emit = 0.0
        self._speed_samples: deque[tuple[float, int]] = deque()
        self._speed_window_bytes = 0
        self._log_lines_since_flush = 0
        self._last_log_flush = time.monotonic()
        self._current_file = ""

    def emit(self, kind: str, payload: Any) -> None:
        self.event_cb(kind, payload)

    def log(self, msg: str, force: bool = False) -> None:
        if force or not self.errors_only_log:
            self.emit("log", msg)

    def _load_metadata(self) -> None:
        need_file_log = self.mode == CopyMode.ONLY_NEW_BY_LOG
        self.dir_log_set, self.file_log_set = load_log_sets(self.log_path, load_files=need_file_log)
        # Luôn nạp state cũ (kể cả FORCE_ALL) để dừng giữa chừng không xóa mất tiến độ cũ.
        self.state = load_state(self.state_path)

    def _should_copy(self, rel: str, size: int, mtime_ns: int) -> bool:
        if self.mode == CopyMode.FORCE_ALL:
            return True
        if self.mode == CopyMode.ONLY_NEW_BY_LOG:
            return rel not in self.file_log_set
        if self.mode == CopyMode.NEW_OR_CHANGED_BY_STAT:
            entry = self.state.get(rel)
            if entry is None or len(entry) < 2:
                return True
            try:
                return not (int(entry[0]) == int(size) and int(entry[1]) == int(mtime_ns))
            except Exception:
                return True
        return True

    def scan_source(self, only_rel_paths: set[str] | None = None) -> ScanResult:
        """Quét 1 lượt duy nhất bằng os.scandir() đệ quy theo thứ tự top-down."""
        result = ScanResult()
        self._load_metadata()

        stack: list[tuple[Path, str]] = [(self.src, "")]
        last_ui_notify = time.monotonic()
        item_counter = 0

        while stack:
            if self.stop_event.is_set():
                result.aborted = True
                break

            cur_dir, cur_rel = stack.pop()
            cur_lp = win_long_path(cur_dir)

            try:
                with os.scandir(cur_lp) as it:
                    entries = list(it)
            except OSError as exc:
                rel_show = cur_rel or "."
                err_msg = f"Lỗi quét thư mục: {exc}"
                result.scan_errors.append((rel_show, err_msg))
                self.emit("error", {"rel": rel_show, "error": err_msg})
                self.log(f"❌ {rel_show}: {err_msg}", force=True)
                continue

            sub_dirs: list[tuple[Path, str]] = []
            # Sắp xếp để thứ tự quét và tạo thư mục ổn định, dễ đọc
            entries.sort(key=lambda e: e.name.lower())

            for entry in entries:
                if self.stop_event.is_set():
                    result.aborted = True
                    break

                name = entry.name
                rel = f"{cur_rel}/{name}" if cur_rel else name

                # Không copy file log/state của chính app nếu lỡ nằm ở gốc nguồn
                if not cur_rel and name.lower() in METADATA_FILES:
                    result.excluded_count += 1
                    continue

                if _matches_any_pattern(name, self.exclude_patterns):
                    result.excluded_count += 1
                    continue

                try:
                    is_dir = entry.is_dir(follow_symlinks=False)
                except OSError as exc:
                    result.scan_errors.append((rel, f"Lỗi kiểm tra entry: {exc}"))
                    continue

                item_counter += 1
                if is_dir:
                    result.total_dirs += 1
                    result.dirs.append(rel)
                    sub_dirs.append((Path(strip_long_prefix(entry.path)), rel))
                else:
                    try:
                        is_file = entry.is_file(follow_symlinks=False)
                        if not is_file:
                            continue
                        st = entry.stat(follow_symlinks=False)
                        size = int(st.st_size)
                        mtime_ns = int(st.st_mtime_ns)
                    except OSError as exc:
                        err_msg = f"Lỗi đọc thông tin file: {exc}"
                        result.scan_errors.append((rel, err_msg))
                        self.emit("error", {"rel": rel, "error": err_msg})
                        self.log(f"❌ {rel}: {err_msg}", force=True)
                        continue

                    result.total_files += 1
                    if only_rel_paths is not None:
                        if rel in only_rel_paths:
                            result.files_to_copy.append(
                                FileEntry(
                                    rel=rel,
                                    src_path=Path(strip_long_prefix(entry.path)),
                                    size=size,
                                    mtime_ns=mtime_ns,
                                )
                            )
                            result.total_bytes += size
                        else:
                            result.skipped_count += 1
                    elif self._should_copy(rel, size, mtime_ns):
                        result.files_to_copy.append(
                            FileEntry(
                                rel=rel,
                                src_path=Path(strip_long_prefix(entry.path)),
                                size=size,
                                mtime_ns=mtime_ns,
                            )
                        )
                        result.total_bytes += size
                    else:
                        result.skipped_count += 1

                if item_counter % 200 == 0 or (time.monotonic() - last_ui_notify) >= 0.2:
                    last_ui_notify = time.monotonic()
                    self.emit(
                        "scan_progress",
                        {
                            "dirs": result.total_dirs,
                            "files": result.total_files,
                            "to_copy": len(result.files_to_copy),
                            "skipped": result.skipped_count,
                            "excluded": result.excluded_count,
                            "bytes_total": result.total_bytes,
                        },
                    )

            if sub_dirs and not result.aborted:
                stack.extend(reversed(sub_dirs))

        self.emit(
            "scan_progress",
            {
                "dirs": result.total_dirs,
                "files": result.total_files,
                "to_copy": len(result.files_to_copy),
                "skipped": result.skipped_count,
                "excluded": result.excluded_count,
                "bytes_total": result.total_bytes,
            },
        )
        return result

    def _append_log_buffered(self, log_fp: Any, kind: str, rel: str) -> None:
        ts = time.strftime("%Y-%m-%d %H:%M:%S")
        line = f"{kind}\t{rel}\t{ts}\n"
        with self.log_lock:
            log_fp.write(line)
            self._log_lines_since_flush += 1
            now = time.monotonic()
            if (
                self._log_lines_since_flush >= self.LOG_FLUSH_EVERY_LINES
                or (now - self._last_log_flush) >= self.LOG_FLUSH_EVERY_SECONDS
            ):
                log_fp.flush()
                self._log_lines_since_flush = 0
                self._last_log_flush = now

    def _record_bytes(self, delta: int, current_file: str = "", force_emit: bool = False) -> None:
        now = time.monotonic()
        snapshot = None
        with self.progress_lock:
            if delta > 0:
                self.bytes_done += delta
                self._speed_samples.append((now, delta))
                self._speed_window_bytes += delta
            if current_file:
                self._current_file = current_file

            cutoff = now - 2.5
            while self._speed_samples and self._speed_samples[0][0] < cutoff:
                _, old_b = self._speed_samples.popleft()
                self._speed_window_bytes -= old_b

            if force_emit or (now - self._last_progress_emit) >= self.PROGRESS_EMIT_INTERVAL:
                self._last_progress_emit = now
                span = (now - self._speed_samples[0][0]) if self._speed_samples else 0.0
                span = max(span, 0.25) if self._speed_window_bytes > 0 else 0.0
                speed_bps = (self._speed_window_bytes / span) if span > 0 else 0.0
                remaining = max(0, self.bytes_total - self.bytes_done)
                eta_sec = (remaining / speed_bps) if speed_bps > 1024 else None
                snapshot = {
                    "done": self.copied + self.errors,
                    "total": self._total_to_copy,
                    "copied": self.copied,
                    "skipped": self.skipped,
                    "excluded": self.excluded,
                    "errors": self.errors,
                    "bytes_done": self.bytes_done,
                    "bytes_total": self.bytes_total,
                    "speed_bps": speed_bps,
                    "eta_sec": eta_sec,
                    "current_file": self._current_file,
                }
        if snapshot is not None:
            self.emit("progress", snapshot)

    def _maybe_checkpoint(self, force: bool = False) -> None:
        snapshot: dict[str, list[int]] | None = None
        with self.state_lock:
            if not self._state_dirty:
                return
            now = time.monotonic()
            copied_delta = self.copied - self._last_checkpoint_copied
            if (
                force
                or copied_delta >= self.CHECKPOINT_EVERY_FILES
                or (now - self._last_checkpoint_time) >= self.CHECKPOINT_EVERY_SECONDS
            ):
                snapshot = dict(self.state)
                self._state_dirty = False
                self._last_checkpoint_time = now
                self._last_checkpoint_copied = self.copied

        if snapshot is not None:
            try:
                save_state_atomic(self.state_path, snapshot)
            except Exception as exc:
                with self.state_lock:
                    self._state_dirty = True
                self.log(f"⚠️ Không thể lưu checkpoint copy_state.json: {exc}", force=True)

    def _atomic_copy_file(self, entry: FileEntry) -> tuple[int, int]:
        """Copy nguyên tử qua file .part cùng thư mục đích, giữ mtime_ns gốc."""
        dst_file = self.dst / entry.rel
        ensure_dir(dst_file.parent)

        tmp_name = f".copytmp_{os.getpid()}_{threading.get_ident()}.part"
        tmp_path = dst_file.parent / tmp_name
        src_lp = win_long_path(entry.src_path)
        tmp_lp = win_long_path(tmp_path)
        dst_lp = win_long_path(dst_file)

        copied_in_attempt = 0
        try:
            src_st = os.stat(src_lp)
            atime_ns = int(src_st.st_atime_ns)
            mtime_ns = int(src_st.st_mtime_ns)
            size = int(src_st.st_size)

            with open(src_lp, "rb") as fin, open(tmp_lp, "wb") as fout:
                while True:
                    if self.stop_event.is_set():
                        raise InterruptedError("Đã dừng theo yêu cầu người dùng")
                    buf = fin.read(self.CHUNK_SIZE)
                    if not buf:
                        break
                    fout.write(buf)
                    blen = len(buf)
                    copied_in_attempt += blen
                    self._record_bytes(blen, entry.rel)

            # Bảo toàn timestamp để khớp so sánh size/mtime ở lần chạy tiếp theo
            try:
                os.utime(tmp_lp, ns=(atime_ns, mtime_ns))
            except OSError:
                pass

            try:
                os.replace(tmp_lp, dst_lp)
            except PermissionError:
                if os.path.exists(dst_lp):
                    os.chmod(dst_lp, 0o666)
                    os.replace(tmp_lp, dst_lp)
                else:
                    raise

            return size, mtime_ns
        except Exception:
            if copied_in_attempt > 0:
                with self.progress_lock:
                    self.bytes_done = max(0, self.bytes_done - copied_in_attempt)
            try:
                if os.path.exists(tmp_lp):
                    os.unlink(tmp_lp)
            except OSError:
                pass
            raise

    def _copy_one(self, entry: FileEntry, log_fp: Any) -> bool:
        if self.stop_event.is_set():
            return False

        last_exc: Exception | None = None
        max_attempts = 1 + len(self.RETRY_DELAYS)

        for attempt in range(max_attempts):
            if self.stop_event.is_set():
                return False
            try:
                size, mtime_ns = self._atomic_copy_file(entry)
                self._append_log_buffered(log_fp, "F", entry.rel)
                with self.state_lock:
                    self.state[entry.rel] = [int(size), int(mtime_ns)]
                    self._state_dirty = True
                with self.progress_lock:
                    self.copied += 1
                    self._current_file = entry.rel
                self.log(f"✅ Copied: {entry.rel}")
                self._record_bytes(0, entry.rel)
                self._maybe_checkpoint(force=False)
                return True
            except InterruptedError:
                return False
            except FileNotFoundError as exc:
                last_exc = exc
                break
            except OSError as exc:
                last_exc = exc
                if attempt < len(self.RETRY_DELAYS) and not self.stop_event.is_set():
                    self.log(f"↻ Thử lại ({attempt + 1}/{len(self.RETRY_DELAYS)}): {entry.rel} — {exc}", force=True)
                    if self.stop_event.wait(self.RETRY_DELAYS[attempt]):
                        return False
            except Exception as exc:
                last_exc = exc
                break

        err_msg = str(last_exc or "Lỗi không xác định")
        with self.progress_lock:
            self.errors += 1
            self.error_items.append((entry.rel, err_msg))
        self.emit("error", {"rel": entry.rel, "error": err_msg})
        self.log(f"❌ Lỗi copy {entry.rel}: {err_msg}", force=True)
        self._record_bytes(0, entry.rel)
        return False

    def dry_run(self, only_rel_paths: set[str] | None = None) -> dict[str, Any]:
        t0 = time.monotonic()
        self._total_to_copy = 0
        if not os.path.isdir(win_long_path(self.src)):
            self.log("❌ Thư mục nguồn không hợp lệ.", force=True)
            summary = {
                "aborted": True,
                "dry_run": True,
                "copied": 0,
                "skipped": 0,
                "excluded": 0,
                "errors": 1,
                "bytes_done": 0,
                "bytes_total": 0,
                "elapsed_sec": 0.0,
                "error_items": [(".", "Thư mục nguồn không hợp lệ.")],
                "scan_result": None,
            }
            self.emit("done", summary)
            return summary

        self.emit("phase", {"phase": "scanning"})
        self.log("🔍 Đang quét thử (Dry-run) bằng os.scandir 1 lượt...", force=True)
        scan = self.scan_source(only_rel_paths=only_rel_paths)

        elapsed = time.monotonic() - t0
        self.skipped = scan.skipped_count
        self.excluded = scan.excluded_count
        self.errors = len(scan.scan_errors)
        self.error_items = list(scan.scan_errors)
        self.bytes_total = scan.total_bytes

        self.log("—" * 60, force=True)
        self.log(
            f"🔍 Kết quả Quét thử ({elapsed:.2f}s): "
            f"Thư mục: {scan.total_dirs:,} | Tổng file nguồn: {scan.total_files:,} | "
            f"Cần copy: {len(scan.files_to_copy):,} ({format_bytes(scan.total_bytes)}) | "
            f"Bỏ qua: {scan.skipped_count:,} | Lọc rác: {scan.excluded_count:,} | "
            f"Lỗi quét: {len(scan.scan_errors)}",
            force=True,
        )
        preview_limit = min(15, len(scan.files_to_copy))
        if preview_limit > 0:
            self.log(f"📋 Xem trước {preview_limit} file đầu tiên cần copy:", force=True)
            for item in scan.files_to_copy[:preview_limit]:
                self.log(f"   • {item.rel} ({format_bytes(item.size)})", force=True)
            if len(scan.files_to_copy) > preview_limit:
                self.log(f"   ... và còn {len(scan.files_to_copy) - preview_limit:,} file nữa.", force=True)

        summary = {
            "aborted": scan.aborted,
            "dry_run": True,
            "copied": 0,
            "skipped": scan.skipped_count,
            "excluded": scan.excluded_count,
            "errors": len(scan.scan_errors),
            "bytes_done": 0,
            "bytes_total": scan.total_bytes,
            "to_copy": len(scan.files_to_copy),
            "elapsed_sec": elapsed,
            "error_items": list(scan.scan_errors),
            "scan_result": scan,
        }
        self.emit("done", summary)
        return summary

    def run(self, only_rel_paths: set[str] | None = None) -> dict[str, Any]:
        t0 = time.monotonic()
        self._total_to_copy = 0

        if not os.path.isdir(win_long_path(self.src)):
            self.log("❌ Thư mục nguồn không hợp lệ.", force=True)
            summary = {
                "aborted": True,
                "dry_run": False,
                "copied": 0,
                "skipped": 0,
                "excluded": 0,
                "errors": 1,
                "bytes_done": 0,
                "bytes_total": 0,
                "elapsed_sec": 0.0,
                "error_items": [(".", "Thư mục nguồn không hợp lệ.")],
                "scan_result": None,
            }
            self.emit("done", summary)
            return summary

        ensure_dir(self.dst)
        self.emit("phase", {"phase": "scanning"})
        self.log("🔎 Đang quét thư mục nguồn (os.scandir 1 lượt)...", force=True)

        scan = self.scan_source(only_rel_paths=only_rel_paths)
        self.skipped = scan.skipped_count
        self.excluded = scan.excluded_count
        self.errors = len(scan.scan_errors)
        self.error_items = list(scan.scan_errors)
        self.bytes_total = scan.total_bytes

        if scan.aborted:
            self.log("⏹ Đã dừng trong lúc quét.", force=True)
            summary = {
                "aborted": True,
                "dry_run": False,
                "copied": 0,
                "skipped": self.skipped,
                "excluded": self.excluded,
                "errors": self.errors,
                "bytes_done": 0,
                "bytes_total": self.bytes_total,
                "elapsed_sec": time.monotonic() - t0,
                "error_items": list(self.error_items),
                "scan_result": scan,
            }
            self.emit("done", summary)
            return summary

        if scan.total_dirs == 0 and scan.total_files == 0:
            self.log("⚠️ Thư mục nguồn trống hoặc toàn bộ file nằm trong bộ lọc loại trừ.", force=True)
            summary = {
                "aborted": False,
                "dry_run": False,
                "copied": 0,
                "skipped": self.skipped,
                "excluded": self.excluded,
                "errors": self.errors,
                "bytes_done": 0,
                "bytes_total": 0,
                "elapsed_sec": time.monotonic() - t0,
                "error_items": list(self.error_items),
                "scan_result": scan,
            }
            self.emit("done", summary)
            return summary

        files = scan.files_to_copy
        self._total_to_copy = len(files)

        log_lp = win_long_path(self.log_path)
        ensure_dir(self.log_path.parent)

        aborted = False
        try:
            with open(log_lp, "a", encoding="utf-8", buffering=65536) as log_fp:
                # Tạo thư mục đích (nếu chưa có) + ghi log thư mục mới qua 1 handle buffered
                if only_rel_paths is None and scan.dirs:
                    self.emit("phase", {"phase": "dirs", "total_dirs": len(scan.dirs)})
                    for rel_d in scan.dirs:
                        if self.stop_event.is_set():
                            aborted = True
                            break
                        dst_dir = self.dst / rel_d
                        ensure_dir(dst_dir)
                        if rel_d not in self.dir_log_set:
                            self._append_log_buffered(log_fp, "D", rel_d)
                            self.dir_log_set.add(rel_d)

                if not aborted:
                    if not files:
                        self.log(
                            f"ℹ️ Không có file nào cần copy (Bỏ qua: {self.skipped:,} | Lọc rác: {self.excluded:,}).",
                            force=True,
                        )
                    else:
                        self.emit("phase", {"phase": "copying", "total_files": len(files), "bytes_total": self.bytes_total})
                        self.log(
                            f"🚀 Bắt đầu copy {len(files):,} file ({format_bytes(self.bytes_total)}) "
                            f"với {self.workers} luồng...",
                            force=True,
                        )
                        self._record_bytes(0, force_emit=True)

                        max_in_flight = max(self.workers * 4, 32)
                        file_iter = iter(files)
                        pending = set()
                        exhausted = False

                        with ThreadPoolExecutor(max_workers=self.workers) as ex:
                            while not exhausted or pending:
                                while not exhausted and not self.stop_event.is_set() and len(pending) < max_in_flight:
                                    try:
                                        entry = next(file_iter)
                                    except StopIteration:
                                        exhausted = True
                                        break
                                    pending.add(ex.submit(self._copy_one, entry, log_fp))

                                if self.stop_event.is_set():
                                    aborted = True
                                    exhausted = True

                                if not pending:
                                    break

                                done_set, pending = wait(pending, timeout=0.2, return_when=FIRST_COMPLETED)
                                for fut in done_set:
                                    try:
                                        fut.result()
                                    except Exception as exc:
                                        self.log(f"❌ Lỗi worker: {exc}", force=True)

                                self._maybe_checkpoint(force=False)

                try:
                    log_fp.flush()
                except OSError:
                    pass
        finally:
            self._maybe_checkpoint(force=True)

        self._record_bytes(0, force_emit=True)
        elapsed = time.monotonic() - t0
        status_label = "⏹ Đã dừng an toàn" if (aborted or self.stop_event.is_set()) else "🎯 Hoàn tất"
        self.log("—" * 60, force=True)
        self.log(
            f"{status_label} ({elapsed:.2f}s) | Copied: {self.copied:,} ({format_bytes(self.bytes_done)}) "
            f"| Bỏ qua: {self.skipped:,} | Lọc rác: {self.excluded:,} | Lỗi: {self.errors:,}",
            force=True,
        )
        self.log(f"📝 Log: {self.log_path}", force=True)
        self.log(f"🧠 State: {self.state_path}", force=True)

        summary = {
            "aborted": aborted or self.stop_event.is_set(),
            "dry_run": False,
            "copied": self.copied,
            "skipped": self.skipped,
            "excluded": self.excluded,
            "errors": self.errors,
            "bytes_done": self.bytes_done,
            "bytes_total": self.bytes_total,
            "elapsed_sec": elapsed,
            "error_items": list(self.error_items),
            "scan_result": scan,
        }
        self.emit("done", summary)
        return summary
