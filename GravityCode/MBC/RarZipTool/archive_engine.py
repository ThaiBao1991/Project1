"""Fast multi-format archive inspection, extraction, and compression engine.

Optimized for Windows NTFS archives with thousands of small files:
- Parallel multi-threaded ZIP extraction (pre-created directories, pooled handles,
  zero Zone.Identifier ADS replication, Windows long-path support).
- Native Windows bsdtar / libarchive execution for RAR, 7Z, TAR, ZST, ISO, CAB.
- Safe Zip-Slip protection, pause/cancel support, and optional 7z/UnRAR/py7zr/pyzipper.
"""

from __future__ import annotations

import bz2
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
import gzip
import importlib.util
import lzma
import os
import re
import shutil
import subprocess
import tarfile
import tempfile
import threading
import time
from typing import Callable, Iterable, Optional
import zipfile

try:
    import pyzipper  # type: ignore
except ImportError:
    pyzipper = None

try:
    import py7zr  # type: ignore
except ImportError:
    py7zr = None

try:
    from backports import zstd as backports_zstd  # type: ignore
except ImportError:
    backports_zstd = None


CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

COMPOUND_TAR_EXTS = (
    ".tar.gz",
    ".tar.bz2",
    ".tar.xz",
    ".tar.zst",
    ".tar.lzma",
)

ZIP_LIKE_EXTS = {".zip", ".jar", ".whl", ".apk", ".epub", ".docx", ".xlsx"}
TAR_ARCHIVE_EXTS = {".tar", ".tgz", ".tbz2", ".txz", ".tzst", ".tar.gz", ".tar.bz2", ".tar.xz", ".tar.zst", ".tar.lzma"}
SINGLE_STREAM_EXTS = {".gz", ".bz2", ".xz"}
LIBARCHIVE_EXTS = {".rar", ".7z", ".zst", ".iso", ".cab", ".cpio", ".ar"} | TAR_ARCHIVE_EXTS

SUPPORTED_EXTRACT_EXTS = sorted(
    ZIP_LIKE_EXTS | LIBARCHIVE_EXTS | SINGLE_STREAM_EXTS
)

ENGINE_AUTO = "auto"
ENGINE_FAST_ZIP = "fast_zip"
ENGINE_TAR = "tar"
ENGINE_PYZIPPER = "pyzipper"
ENGINE_PY7ZR = "py7zr"
ENGINE_7Z = "7z"
ENGINE_UNRAR = "unrar"
ENGINE_STREAM = "stream"
ENGINE_TARFILE = "tarfile"

ENGINE_LABELS = {
    ENGINE_AUTO: "Tự động tối ưu",
    ENGINE_FAST_ZIP: "Parallel ZIP đa luồng",
    ENGINE_TAR: "Native C tar.exe (libarchive)",
    ENGINE_TARFILE: "Python tarfile (UTF-8)",
    ENGINE_7Z: "7-Zip (7z.exe)",
    ENGINE_UNRAR: "WinRAR (UnRAR.exe)",
    ENGINE_PY7ZR: "Python py7zr",
    ENGINE_PYZIPPER: "Python pyzipper (AES)",
}

_TAR_LIST_RE = re.compile(
    r"^([dlcbps-][rwxstST-]{9}[.+@]?)\s+\d+\s+\S+\s+\S+\s+(\d+)\s+(\S+\s+\S+\s+\S+)\s+(.*)$"
)


@dataclass
class ArchiveEntry:
    """Single entry inside an archive."""

    name: str
    size: int = 0
    compressed_size: int = 0
    is_dir: bool = False
    encrypted: bool = False
    modified: str = ""


@dataclass
class ArchiveAnalysis:
    """Diagnostic summary of an archive before extraction."""

    path: str
    format_name: str
    archive_size: int
    total_entries: int
    file_count: int
    dir_count: int
    uncompressed_size: int
    small_under_4k: int
    small_under_64k: int
    max_path_len: int
    has_motw: bool
    is_encrypted: bool
    has_single_root: bool
    single_root_name: str
    top_extensions: list[tuple[str, int]] = field(default_factory=list)
    recommended_engine: str = ENGINE_AUTO
    diagnosis_notes: list[str] = field(default_factory=list)
    entries: list[ArchiveEntry] = field(default_factory=list)
    inspect_error: str = ""


@dataclass
class ExtractOptions:
    """User-configurable extraction parameters."""

    output_dir: str
    root_mode: str = "smart"  # "smart" | "subfolder" | "direct"
    engine: str = ENGINE_AUTO
    threads: int = 8
    conflict: str = "overwrite"  # "overwrite" | "skip" | "rename"
    password: str = ""
    selected_members: Optional[list[str]] = None
    skip_mtime: bool = True
    custom_7z: str = ""
    custom_unrar: str = ""


@dataclass
class ExtractProgress:
    """Live progress payload emitted to UI/callbacks."""

    done_files: int
    total_files: int
    done_bytes: int
    total_bytes: int
    current_file: str
    speed_mbps: float
    files_per_sec: float
    elapsed_sec: float
    engine_used: str
    status_text: str = ""


@dataclass
class ExtractResult:
    """Final extraction summary."""

    success: bool
    archive_path: str
    output_dir: str
    engine_used: str
    extracted_files: int
    skipped_files: int
    failed_files: int
    extracted_bytes: int
    elapsed_sec: float
    errors: list[str] = field(default_factory=list)
    cancelled: bool = False


@dataclass
class CompressOptions:
    """Parameters for fast archive creation."""

    sources: list[str]
    output_path: str
    fmt: str = "zip"  # "zip" | "tar.zst" | "tar.gz" | "7z"
    level: int = 6
    password: str = ""
    custom_7z: str = ""


def format_size(num_bytes: int | float) -> str:
    """Format byte count into human-readable string."""
    size = float(max(0, num_bytes))
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024.0 or unit == "TB":
            if unit == "B":
                return f"{int(size)} B"
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{size:.2f} TB"


def get_archive_ext(path: str) -> str:
    """Return normalized archive extension, recognizing compound .tar.* formats."""
    lower = path.lower()
    for ext in COMPOUND_TAR_EXTS:
        if lower.endswith(ext):
            return ext
    return os.path.splitext(lower)[1]


def strip_archive_ext(filename: str) -> str:
    """Strip archive extension cleanly (handles .tar.gz, .tar.zst, etc.)."""
    base = os.path.basename(filename)
    lower = base.lower()
    for ext in COMPOUND_TAR_EXTS:
        if lower.endswith(ext):
            return base[: len(base) - len(ext)] or "extracted"
    stem, _ = os.path.splitext(base)
    return stem or "extracted"


def is_supported_archive(path: str) -> bool:
    """Check whether file extension is supported for extraction."""
    return get_archive_ext(path) in SUPPORTED_EXTRACT_EXTS


def to_win_long_path(path: str) -> str:
    """Convert path to Windows extended-length path when needed (>240 chars)."""
    if os.name != "nt":
        return path
    abs_path = os.path.abspath(path)
    if abs_path.startswith("\\\\?\\"):
        return abs_path
    if len(abs_path) < 240:
        return abs_path
    if abs_path.startswith("\\\\"):
        return "\\\\?\\UNC\\" + abs_path[2:]
    return "\\\\?\\" + abs_path


def _clean_member_parts(member_name: str) -> list[str]:
    """Normalize archive member path and reject traversal/drive-letter escapes."""
    normalized = member_name.replace("\\", "/").strip()
    if not normalized:
        raise ValueError("Empty archive member path")
    if re.match(r"^[A-Za-z]:", normalized):
        raise ValueError(f"Unsafe drive letter in archive member: {member_name}")
    parts = [p for p in normalized.split("/") if p not in ("", ".")]
    if any(p == ".." for p in parts):
        raise ValueError(f"Zip-Slip path traversal blocked: {member_name}")
    return parts


def safe_join_extract_path(dest_root: str, member_name: str) -> str:
    """Resolve safe destination path inside dest_root; raises ValueError on traversal."""
    parts = _clean_member_parts(member_name)
    if not parts:
        return os.path.abspath(dest_root)
    root_abs = os.path.abspath(dest_root)
    target = os.path.abspath(os.path.join(root_abs, *parts))
    if os.path.commonpath([root_abs, target]) != root_abs:
        raise ValueError(f"Blocked path escape outside destination: {member_name}")
    return target


def resolve_conflict_path(target_path: str, policy: str) -> Optional[str]:
    """Resolve file collision according to policy ('overwrite' | 'skip' | 'rename')."""
    long_target = to_win_long_path(target_path)
    if not os.path.exists(long_target):
        return target_path
    if policy == "overwrite":
        if os.path.isdir(long_target):
            shutil.rmtree(long_target, ignore_errors=True)
        return target_path
    if policy == "skip":
        return None
    if policy == "rename":
        parent = os.path.dirname(target_path)
        name = os.path.basename(target_path)
        stem, ext = os.path.splitext(name)
        idx = 1
        while True:
            candidate = os.path.join(parent, f"{stem}_{idx}{ext}")
            if not os.path.exists(to_win_long_path(candidate)):
                return candidate
            idx += 1
    return target_path


def has_zone_identifier(path: str) -> bool:
    """Detect Windows Mark-of-the-Web (:Zone.Identifier) NTFS alternate stream."""
    if os.name != "nt" or not path:
        return False
    ads_path = f"{to_win_long_path(path)}:Zone.Identifier"
    try:
        with open(ads_path, "rb"):
            return True
    except OSError:
        return False


def remove_zone_identifier(path: str) -> bool:
    """Remove Windows :Zone.Identifier alternate data stream from file."""
    if os.name != "nt" or not path:
        return False
    ads_path = f"{to_win_long_path(path)}:Zone.Identifier"
    try:
        os.remove(ads_path)
        return True
    except OSError:
        return False


def _find_executable(custom_path: str, candidates: Iterable[str]) -> str:
    if custom_path and os.path.isfile(custom_path):
        return custom_path
    for cand in candidates:
        if os.path.isabs(cand):
            if os.path.isfile(cand):
                return cand
        else:
            found = shutil.which(cand)
            if found:
                return found
    return ""


def detect_tools(custom_7z: str = "", custom_unrar: str = "") -> dict[str, object]:
    """Detect available extraction binaries and optional Python libraries."""
    tar_path = _find_executable("", ["tar", r"C:\Windows\system32\tar.exe"])
    sevenz_path = _find_executable(
        custom_7z,
        [
            "7z",
            r"C:\Program Files\7-Zip\7z.exe",
            r"C:\Program Files (x86)\7-Zip\7z.exe",
        ],
    )
    unrar_path = _find_executable(
        custom_unrar,
        [
            "unrar",
            r"C:\Program Files\WinRAR\UnRAR.exe",
            r"C:\Program Files (x86)\WinRAR\UnRAR.exe",
        ],
    )
    return {
        "tar": tar_path,
        "7z": sevenz_path,
        "unrar": unrar_path,
        "pyzipper": pyzipper is not None or importlib.util.find_spec("pyzipper") is not None,
        "py7zr": py7zr is not None or importlib.util.find_spec("py7zr") is not None,
        "tkinterdnd2": importlib.util.find_spec("tkinterdnd2") is not None,
    }


def _detect_single_root(entries: list[ArchiveEntry]) -> tuple[bool, str]:
    """Return (True, root_name) when all meaningful entries share one top folder."""
    top_names: set[str] = set()
    has_root_file = False
    for entry in entries:
        cleaned = entry.name.replace("\\", "/").strip("/")
        if not cleaned:
            continue
        first = cleaned.split("/", 1)[0]
        if first in ("__MACOSX", ".DS_Store"):
            continue
        if "/" not in cleaned and not entry.is_dir:
            has_root_file = True
            break
        top_names.add(first)
        if len(top_names) > 1:
            break
    if not has_root_file and len(top_names) == 1:
        return True, next(iter(top_names))
    return False, ""


def _inspect_zip(path: str) -> list[ArchiveEntry]:
    entries: list[ArchiveEntry] = []
    with zipfile.ZipFile(to_win_long_path(path), "r") as zf:
        for info in zf.infolist():
            is_dir = info.is_dir() or info.filename.endswith("/")
            dt = info.date_time
            modified = f"{dt[0]:04d}-{dt[1]:02d}-{dt[2]:02d} {dt[3]:02d}:{dt[4]:02d}"
            entries.append(
                ArchiveEntry(
                    name=info.filename,
                    size=0 if is_dir else int(info.file_size),
                    compressed_size=0 if is_dir else int(info.compress_size),
                    is_dir=is_dir,
                    encrypted=bool(info.flag_bits & 0x1),
                    modified=modified,
                )
            )
    return entries


def _open_tar_for_read(path: str):
    """Open standard .tar* or .tar.zst cleanly as a tarfile context."""
    ext = get_archive_ext(path)
    long_p = to_win_long_path(path)
    if ext in (".tar.zst", ".tzst"):
        if backports_zstd is None:
            raise RuntimeError("backports.zstd not installed")
        z_fh = backports_zstd.open(long_p, "rb")
        tf = tarfile.open(fileobj=z_fh, mode="r:*")
        return z_fh, tf
    return None, tarfile.open(long_p, "r:*")


def _inspect_tarfile(path: str) -> list[ArchiveEntry]:
    entries: list[ArchiveEntry] = []
    z_fh, tf = _open_tar_for_read(path)
    try:
        for member in tf.getmembers():
            is_dir = member.isdir()
            entries.append(
                ArchiveEntry(
                    name=member.name,
                    size=0 if is_dir else int(member.size),
                    compressed_size=0,
                    is_dir=is_dir,
                    encrypted=False,
                    modified=time.strftime("%Y-%m-%d %H:%M", time.localtime(member.mtime)),
                )
            )
    finally:
        tf.close()
        if z_fh is not None:
            z_fh.close()
    return entries


def _inspect_py7zr(path: str) -> list[ArchiveEntry]:
    if py7zr is None:
        raise RuntimeError("py7zr not installed")
    entries: list[ArchiveEntry] = []
    with py7zr.SevenZipFile(to_win_long_path(path), mode="r") as sz:
        needs_pw = False
        try:
            needs_pw = bool(sz.needs_password())
        except Exception:
            pass
        for info in sz.list():
            entries.append(
                ArchiveEntry(
                    name=info.filename,
                    size=0 if info.is_directory else int(info.uncompressed or 0),
                    compressed_size=0 if info.is_directory else int(info.compressed or 0),
                    is_dir=bool(info.is_directory),
                    encrypted=needs_pw,
                    modified=str(info.creationtime)[:16] if info.creationtime else "",
                )
            )
    return entries


def _inspect_with_tar_exe(path: str, tar_exe: str) -> list[ArchiveEntry]:
    if not tar_exe:
        raise RuntimeError("tar.exe not found")
    proc = subprocess.run(
        [tar_exe, "-tvf", path],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=CREATE_NO_WINDOW,
        check=False,
    )
    if proc.returncode != 0:
        err_msg = (proc.stderr or proc.stdout or "").strip()
        raise RuntimeError(err_msg or f"tar.exe exit {proc.returncode}")

    entries: list[ArchiveEntry] = []
    for raw_line in proc.stdout.splitlines():
        line = raw_line.rstrip("\r\n")
        if not line:
            continue
        match = _TAR_LIST_RE.match(line)
        if match:
            perms, size_str, mod_str, name = match.groups()
            is_dir = perms.startswith("d") or name.endswith("/")
            if " -> " in name:
                name = name.split(" -> ", 1)[0]
            entries.append(
                ArchiveEntry(
                    name=name,
                    size=0 if is_dir else int(size_str),
                    is_dir=is_dir,
                    encrypted=False,
                    modified=mod_str,
                )
            )
        else:
            is_dir = line.endswith("/")
            entries.append(ArchiveEntry(name=line, is_dir=is_dir))
    return entries


def _inspect_with_7z_exe(path: str, sevenz_exe: str) -> list[ArchiveEntry]:
    proc = subprocess.run(
        [sevenz_exe, "l", "-slt", "-sccUTF-8", path],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=CREATE_NO_WINDOW,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or proc.stdout or "").strip() or "7z list failed")

    entries: list[ArchiveEntry] = []
    cur: dict[str, str] = {}
    in_items = False
    for raw_line in proc.stdout.splitlines():
        line = raw_line.strip()
        if line == "----------":
            in_items = True
            cur = {}
            continue
        if not in_items:
            continue
        if not line:
            if "Path" in cur:
                attrs = cur.get("Attributes", "")
                is_dir = cur.get("Folder", "") == "+" or "D" in attrs
                entries.append(
                    ArchiveEntry(
                        name=cur["Path"],
                        size=0 if is_dir else int(cur.get("Size") or 0),
                        compressed_size=0 if is_dir else int(cur.get("Packed Size") or 0),
                        is_dir=is_dir,
                        encrypted=cur.get("Encrypted", "-") == "+",
                        modified=cur.get("Modified", "")[:16],
                    )
                )
            cur = {}
            continue
        if " = " in line:
            k, v = line.split(" = ", 1)
            cur[k.strip()] = v.strip()
    if cur.get("Path"):
        attrs = cur.get("Attributes", "")
        is_dir = cur.get("Folder", "") == "+" or "D" in attrs
        entries.append(
            ArchiveEntry(
                name=cur["Path"],
                size=0 if is_dir else int(cur.get("Size") or 0),
                compressed_size=0 if is_dir else int(cur.get("Packed Size") or 0),
                is_dir=is_dir,
                encrypted=cur.get("Encrypted", "-") == "+",
                modified=cur.get("Modified", "")[:16],
            )
        )
    return entries


def _recommend_engine(ext: str, is_encrypted: bool, tools: dict[str, object]) -> str:
    if ext in ZIP_LIKE_EXTS:
        if is_encrypted:
            return ENGINE_PYZIPPER if tools["pyzipper"] else ENGINE_FAST_ZIP
        return ENGINE_FAST_ZIP
    if ext == ".7z":
        if tools["7z"]:
            return ENGINE_7Z
        if is_encrypted and tools["py7zr"]:
            return ENGINE_PY7ZR
        if tools["tar"]:
            return ENGINE_TAR
        if tools["py7zr"]:
            return ENGINE_PY7ZR
    if ext == ".rar":
        if is_encrypted:
            if tools["unrar"]:
                return ENGINE_UNRAR
            if tools["7z"]:
                return ENGINE_7Z
        if tools["tar"]:
            return ENGINE_TAR
        if tools["unrar"]:
            return ENGINE_UNRAR
    if ext in SINGLE_STREAM_EXTS:
        return ENGINE_STREAM
    if ext in TAR_ARCHIVE_EXTS:
        if ext not in (".tar.zst", ".tzst") or backports_zstd is not None:
            return ENGINE_TARFILE
    if tools["tar"]:
        return ENGINE_TAR
    return ENGINE_AUTO


def _build_diagnosis_notes(
    archive_size: int,
    file_count: int,
    small_under_4k: int,
    small_under_64k: int,
    max_path_len: int,
    has_motw: bool,
    is_encrypted: bool,
    has_single_root: bool,
    single_root_name: str,
    recommended: str,
) -> list[str]:
    notes: list[str] = []
    if file_count > 0:
        pct_4k = (small_under_4k / file_count) * 100.0
        pct_64k = (small_under_64k / file_count) * 100.0
        if file_count >= 500 and pct_64k >= 60.0:
            notes.append(
                f"Nghẽn IOPS file nhỏ: {small_under_4k:,}/{file_count:,} file < 4 KB ({pct_4k:.1f}%), "
                f"{pct_64k:.1f}% < 64 KB. Windows Explorer tạo/đóng từng file đơn luồng nên rất chậm."
            )
    if has_motw:
        notes.append(
            "Có Zone.Identifier (Mark of the Web): Explorer sẽ nhân bản luồng bảo mật vào từng file giải nén "
            "và kích hoạt Antivirus quét từng file. App này giải nén sạch không nhân bản MOTW."
        )
    if max_path_len > 220:
        notes.append(
            f"Đường dẫn bên trong dài tới {max_path_len} ký tự (gần ngưỡng 260 của Win32). "
            "App tự bật tiền tố Long Path (\\\\?\\)."
        )
    if has_single_root:
        notes.append(
            f"Có sẵn 1 thư mục gốc '{single_root_name}/' — chế độ Thông minh sẽ tránh lồng 2 lớp thư mục."
        )
    if is_encrypted:
        notes.append("Archive có mã hóa mật khẩu.")
    notes.append(f"Engine đề xuất: {ENGINE_LABELS.get(recommended, recommended)} (nén gốc {format_size(archive_size)}).")
    return notes


def analyze_archive(path: str, custom_7z: str = "", custom_unrar: str = "") -> ArchiveAnalysis:
    """Inspect an archive quickly without extracting files."""
    abs_path = os.path.abspath(path)
    ext = get_archive_ext(abs_path)
    archive_size = os.path.getsize(to_win_long_path(abs_path)) if os.path.isfile(to_win_long_path(abs_path)) else 0
    has_motw = has_zone_identifier(abs_path)
    tools = detect_tools(custom_7z, custom_unrar)

    entries: list[ArchiveEntry] = []
    inspect_error = ""

    try:
        if ext in ZIP_LIKE_EXTS:
            entries = _inspect_zip(abs_path)
        elif ext in {".tar", ".tar.gz", ".tgz", ".tar.bz2", ".tbz2", ".tar.xz", ".txz", ".tar.lzma"} or (
            ext in {".tar.zst", ".tzst"} and backports_zstd is not None
        ):
            entries = _inspect_tarfile(abs_path)
        elif ext in SINGLE_STREAM_EXTS:
            entries = [ArchiveEntry(name=strip_archive_ext(abs_path), size=0, compressed_size=archive_size)]
        elif ext == ".7z":
            if tools["py7zr"]:
                entries = _inspect_py7zr(abs_path)
            elif tools["7z"]:
                entries = _inspect_with_7z_exe(abs_path, str(tools["7z"]))
            elif tools["tar"]:
                entries = _inspect_with_tar_exe(abs_path, str(tools["tar"]))
        elif ext == ".rar":
            if tools["unrar"]:
                try:
                    entries = _inspect_with_tar_exe(abs_path, str(tools["tar"])) if tools["tar"] else []
                except Exception:
                    entries = []
            if not entries and tools["7z"]:
                entries = _inspect_with_7z_exe(abs_path, str(tools["7z"]))
            elif not entries and tools["tar"]:
                entries = _inspect_with_tar_exe(abs_path, str(tools["tar"]))
        elif tools["tar"]:
            entries = _inspect_with_tar_exe(abs_path, str(tools["tar"]))
    except Exception as exc:
        inspect_error = str(exc)

    files = [e for e in entries if not e.is_dir]
    dirs = [e for e in entries if e.is_dir]
    file_count = len(files)
    dir_count = len(dirs)
    uncompressed_size = sum(e.size for e in files)
    small_under_4k = sum(1 for e in files if e.size < 4096)
    small_under_64k = sum(1 for e in files if e.size < 65536)
    max_path_len = max((len(e.name) for e in entries), default=0)
    is_encrypted = any(e.encrypted for e in entries) or ("password" in inspect_error.lower())
    has_single_root, single_root_name = _detect_single_root(entries)

    ext_counts = Counter(os.path.splitext(e.name)[1].lower() or "(no ext)" for e in files)
    top_extensions = ext_counts.most_common(6)

    recommended = _recommend_engine(ext, is_encrypted, tools)
    notes = _build_diagnosis_notes(
        archive_size=archive_size,
        file_count=file_count,
        small_under_4k=small_under_4k,
        small_under_64k=small_under_64k,
        max_path_len=max_path_len,
        has_motw=has_motw,
        is_encrypted=is_encrypted,
        has_single_root=has_single_root,
        single_root_name=single_root_name,
        recommended=recommended,
    )
    if inspect_error:
        notes.insert(0, f"Lưu ý khi đọc mục lục: {inspect_error}")

    return ArchiveAnalysis(
        path=abs_path,
        format_name=ext.lstrip(".").upper() or "ARCHIVE",
        archive_size=archive_size,
        total_entries=len(entries),
        file_count=file_count,
        dir_count=dir_count,
        uncompressed_size=uncompressed_size,
        small_under_4k=small_under_4k,
        small_under_64k=small_under_64k,
        max_path_len=max_path_len,
        has_motw=has_motw,
        is_encrypted=is_encrypted,
        has_single_root=has_single_root,
        single_root_name=single_root_name,
        top_extensions=top_extensions,
        recommended_engine=recommended,
        diagnosis_notes=notes,
        entries=entries,
        inspect_error=inspect_error,
    )


def resolve_destination_dir(archive_path: str, options: ExtractOptions, analysis: Optional[ArchiveAnalysis] = None) -> str:
    """Determine final extraction folder based on Smart Root policy."""
    base_out = os.path.abspath(options.output_dir)
    if options.root_mode == "direct":
        return base_out
    if options.root_mode == "subfolder":
        return os.path.join(base_out, strip_archive_ext(archive_path))
    # Smart mode: avoid double nesting if archive already has one top-level folder
    if analysis is not None and analysis.has_single_root and not options.selected_members:
        return base_out
    return os.path.join(base_out, strip_archive_ext(archive_path))


def _wait_if_paused(
    pause_event: Optional[threading.Event],
    cancel_event: Optional[threading.Event],
) -> bool:
    """Block while pause_event is set; return True if cancelled."""
    while pause_event is not None and pause_event.is_set():
        if cancel_event is not None and cancel_event.is_set():
            return True
        time.sleep(0.05)
    return bool(cancel_event is not None and cancel_event.is_set())


def _precreate_dirs(dest_root: str, member_names: Iterable[str], dir_names: Iterable[str] = ()) -> None:
    """Pre-create all directory paths once so worker threads never race on makedirs."""
    dirs_to_create: set[str] = {dest_root}
    for d in dir_names:
        safe_d = safe_join_extract_path(dest_root, d)
        dirs_to_create.add(safe_d)
    for m in member_names:
        safe_m = safe_join_extract_path(dest_root, m)
        parent = os.path.dirname(safe_m)
        if parent:
            dirs_to_create.add(parent)

    for d in sorted(dirs_to_create, key=len):
        os.makedirs(to_win_long_path(d), exist_ok=True)


def _extract_zip_parallel(
    archive_path: str,
    dest_root: str,
    options: ExtractOptions,
    engine_label: str,
    use_pyzipper: bool,
    progress_cb: Optional[Callable[[ExtractProgress], None]],
    cancel_event: Optional[threading.Event],
    pause_event: Optional[threading.Event],
) -> ExtractResult:
    start_ts = time.perf_counter()
    zip_cls = pyzipper.AESZipFile if (use_pyzipper and pyzipper is not None) else zipfile.ZipFile
    pwd_bytes = options.password.encode("utf-8") if options.password else None
    selected_set = set(options.selected_members) if options.selected_members else None

    os.makedirs(to_win_long_path(dest_root), exist_ok=True)

    with zip_cls(to_win_long_path(archive_path), "r") as zf:
        all_infos = zf.infolist()

    dir_names: list[str] = []
    file_infos: list[zipfile.ZipInfo] = []
    errors: list[str] = []

    for info in all_infos:
        is_dir = info.is_dir() or info.filename.endswith("/")
        if selected_set is not None and info.filename not in selected_set:
            if not is_dir:
                continue
        try:
            safe_join_extract_path(dest_root, info.filename)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        if is_dir:
            if selected_set is None:
                dir_names.append(info.filename)
        else:
            file_infos.append(info)

    _precreate_dirs(dest_root, (i.filename for i in file_infos), dir_names)

    total_files = len(file_infos)
    total_bytes = sum(i.file_size for i in file_infos)
    done_files = 0
    extracted_files = 0
    skipped_files = 0
    failed_files = len(errors)
    done_bytes = 0
    last_emit = 0.0

    state_lock = threading.Lock()
    thread_local = threading.local()
    opened_zips: list[zipfile.ZipFile] = []
    zips_lock = threading.Lock()

    def get_zip_handle() -> zipfile.ZipFile:
        zf_local = getattr(thread_local, "zf", None)
        if zf_local is None:
            zf_local = zip_cls(to_win_long_path(archive_path), "r")
            if pwd_bytes:
                zf_local.setpassword(pwd_bytes)
            thread_local.zf = zf_local
            with zips_lock:
                opened_zips.append(zf_local)
        return zf_local

    def emit(current_file: str, force: bool = False) -> None:
        nonlocal last_emit
        if progress_cb is None:
            return
        now = time.perf_counter()
        if not force and (now - last_emit) < 0.08:
            return
        last_emit = now
        elapsed = max(0.001, now - start_ts)
        speed_mbps = (done_bytes / (1024.0 * 1024.0)) / elapsed
        fps = done_files / elapsed
        progress_cb(
            ExtractProgress(
                done_files=done_files,
                total_files=total_files,
                done_bytes=done_bytes,
                total_bytes=total_bytes,
                current_file=current_file,
                speed_mbps=speed_mbps,
                files_per_sec=fps,
                elapsed_sec=elapsed,
                engine_used=engine_label,
            )
        )

    def extract_one(info: zipfile.ZipInfo) -> None:
        nonlocal done_files, extracted_files, skipped_files, failed_files, done_bytes
        if _wait_if_paused(pause_event, cancel_event):
            return

        try:
            target = safe_join_extract_path(dest_root, info.filename)
            resolved = resolve_conflict_path(target, options.conflict)
            if resolved is None:
                with state_lock:
                    skipped_files += 1
                    done_files += 1
                    emit(info.filename)
                return

            long_resolved = to_win_long_path(resolved)
            os.makedirs(to_win_long_path(os.path.dirname(resolved)), exist_ok=True)
            zf_local = get_zip_handle()

            if info.file_size <= 262144:
                data = zf_local.read(info, pwd=pwd_bytes) if not use_pyzipper else zf_local.read(info)
                with open(long_resolved, "wb") as out_f:
                    out_f.write(data)
                written = len(data)
            else:
                written = 0
                src = zf_local.open(info, "r", pwd=pwd_bytes) if not use_pyzipper else zf_local.open(info, "r")
                with src, open(long_resolved, "wb", buffering=1024 * 1024) as out_f:
                    while True:
                        if _wait_if_paused(pause_event, cancel_event):
                            break
                        chunk = src.read(1024 * 1024)
                        if not chunk:
                            break
                        out_f.write(chunk)
                        written += len(chunk)

            if not options.skip_mtime:
                try:
                    ts = time.mktime(info.date_time + (0, 0, -1))
                    os.utime(long_resolved, (ts, ts))
                except Exception:
                    pass

            with state_lock:
                extracted_files += 1
                done_files += 1
                done_bytes += written
                emit(info.filename)
        except Exception as exc:
            with state_lock:
                failed_files += 1
                done_files += 1
                errors.append(f"{info.filename}: {exc}")
                emit(info.filename)

    workers = max(1, min(16, int(options.threads or 8)))
    # For encrypted ZipCrypto or very small archives, cap unnecessary thread overhead
    if total_files <= 16:
        workers = min(workers, max(1, total_files))

    try:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = [pool.submit(extract_one, info) for info in file_infos]
            for fut in as_completed(futures):
                fut.result()
                if cancel_event is not None and cancel_event.is_set():
                    for pending in futures:
                        pending.cancel()
                    break
    finally:
        for zf_open in opened_zips:
            try:
                zf_open.close()
            except Exception:
                pass

    elapsed = time.perf_counter() - start_ts
    cancelled = bool(cancel_event is not None and cancel_event.is_set())
    emit("", force=True)

    return ExtractResult(
        success=(not cancelled and failed_files == 0),
        archive_path=archive_path,
        output_dir=dest_root,
        engine_used=engine_label,
        extracted_files=extracted_files,
        skipped_files=skipped_files,
        failed_files=failed_files,
        extracted_bytes=done_bytes,
        elapsed_sec=elapsed,
        errors=errors[:50],
        cancelled=cancelled,
    )


def _extract_with_tar_exe(
    archive_path: str,
    dest_root: str,
    options: ExtractOptions,
    analysis: Optional[ArchiveAnalysis],
    tar_exe: str,
    progress_cb: Optional[Callable[[ExtractProgress], None]],
    cancel_event: Optional[threading.Event],
    pause_event: Optional[threading.Event],
) -> ExtractResult:
    start_ts = time.perf_counter()
    if not tar_exe:
        return ExtractResult(
            success=False,
            archive_path=archive_path,
            output_dir=dest_root,
            engine_used=ENGINE_LABELS[ENGINE_TAR],
            extracted_files=0,
            skipped_files=0,
            failed_files=1,
            extracted_bytes=0,
            elapsed_sec=0.0,
            errors=["Không tìm thấy tar.exe trên hệ thống."],
        )

    # Pre-check Zip-Slip on known entries before delegating to native tar.exe
    if analysis and analysis.entries:
        for entry in analysis.entries:
            try:
                safe_join_extract_path(dest_root, entry.name)
            except ValueError as exc:
                return ExtractResult(
                    success=False,
                    archive_path=archive_path,
                    output_dir=dest_root,
                    engine_used=ENGINE_LABELS[ENGINE_TAR],
                    extracted_files=0,
                    skipped_files=0,
                    failed_files=1,
                    extracted_bytes=0,
                    elapsed_sec=0.0,
                    errors=[str(exc)],
                )

    os.makedirs(to_win_long_path(dest_root), exist_ok=True)

    # If rename mode is chosen and destination already contains files, extract to temp staging first
    use_staging = (
        options.conflict == "rename"
        and os.path.isdir(dest_root)
        and any(os.scandir(dest_root))
    )
    run_dest = tempfile.mkdtemp(prefix="_rz_stage_", dir=dest_root) if use_staging else dest_root

    cmd = [tar_exe, "-xvf", archive_path, "-C", run_dest]
    if options.conflict == "skip" and not use_staging:
        cmd.append("-k")
    if options.skip_mtime:
        cmd.append("-m")

    list_file_path = ""
    if options.selected_members:
        fd, list_file_path = tempfile.mkstemp(prefix="_rz_list_", suffix=".txt")
        with os.fdopen(fd, "w", encoding="utf-8") as lf:
            for m in options.selected_members:
                lf.write(m + "\n")
        cmd.extend(["-T", list_file_path])

    total_files = len(options.selected_members) if options.selected_members else (analysis.file_count if analysis else 0)
    total_bytes = analysis.uncompressed_size if analysis else 0

    done_files = 0
    errors: list[str] = []
    last_emit = 0.0
    cancelled = False

    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=CREATE_NO_WINDOW,
        )

        assert proc.stderr is not None
        for raw_line in proc.stderr:
            if _wait_if_paused(pause_event, cancel_event):
                cancelled = True
                proc.terminate()
                try:
                    proc.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    proc.kill()
                break

            line = raw_line.strip()
            if not line:
                continue
            if line.startswith("x "):
                done_files += 1
                cur_name = line[2:].strip()
                now = time.perf_counter()
                if progress_cb and (now - last_emit) >= 0.08:
                    last_emit = now
                    elapsed = max(0.001, now - start_ts)
                    est_bytes = int((done_files / max(1, total_files)) * total_bytes) if total_files else 0
                    progress_cb(
                        ExtractProgress(
                            done_files=done_files,
                            total_files=max(total_files, done_files),
                            done_bytes=est_bytes,
                            total_bytes=total_bytes,
                            current_file=cur_name,
                            speed_mbps=(est_bytes / (1024.0 * 1024.0)) / elapsed,
                            files_per_sec=done_files / elapsed,
                            elapsed_sec=elapsed,
                            engine_used=ENGINE_LABELS[ENGINE_TAR],
                        )
                    )
            else:
                errors.append(line)

        ret = proc.wait()
        if ret != 0 and not cancelled:
            if not errors:
                errors.append(f"tar.exe thoát với mã {ret}")

        if use_staging and not cancelled:
            _merge_staging_with_rename(run_dest, dest_root)

    finally:
        if list_file_path and os.path.isfile(list_file_path):
            try:
                os.remove(list_file_path)
            except OSError:
                pass
        if use_staging and os.path.isdir(run_dest):
            shutil.rmtree(run_dest, ignore_errors=True)

    elapsed = time.perf_counter() - start_ts
    if progress_cb:
        progress_cb(
            ExtractProgress(
                done_files=done_files,
                total_files=max(total_files, done_files),
                done_bytes=total_bytes if not cancelled else 0,
                total_bytes=total_bytes,
                current_file="",
                speed_mbps=(total_bytes / (1024.0 * 1024.0)) / max(0.001, elapsed),
                files_per_sec=done_files / max(0.001, elapsed),
                elapsed_sec=elapsed,
                engine_used=ENGINE_LABELS[ENGINE_TAR],
            )
        )

    # Note: bsdtar skips files with a message on -k or counts entries including dirs
    failed_count = len(errors) if (not cancelled and any("error" in e.lower() or "failed" in e.lower() or "passphrase" in e.lower() or "truncated" in e.lower() for e in errors)) else 0
    if any("passphrase" in e.lower() or "password" in e.lower() or "encrypted" in e.lower() for e in errors):
        errors.append("Archive có mật khẩu. Hãy cài 7-Zip/WinRAR (hoặc chọn file UnRAR.exe / 7z.exe trong Cài đặt).")
        failed_count = max(1, failed_count)

    return ExtractResult(
        success=(not cancelled and failed_count == 0 and (len(errors) == 0 or options.conflict == "skip")),
        archive_path=archive_path,
        output_dir=dest_root,
        engine_used=ENGINE_LABELS[ENGINE_TAR],
        extracted_files=done_files,
        skipped_files=0,
        failed_files=failed_count,
        extracted_bytes=total_bytes,
        elapsed_sec=elapsed,
        errors=errors[:50],
        cancelled=cancelled,
    )


def _merge_staging_with_rename(stage_dir: str, dest_root: str) -> None:
    """Move files from staging directory to dest_root applying rename-on-conflict."""
    for root, _, files in os.walk(stage_dir):
        rel = os.path.relpath(root, stage_dir)
        target_dir = dest_root if rel == "." else os.path.join(dest_root, rel)
        os.makedirs(to_win_long_path(target_dir), exist_ok=True)
        for fname in files:
            src_file = os.path.join(root, fname)
            dst_file = resolve_conflict_path(os.path.join(target_dir, fname), "rename")
            if dst_file:
                shutil.move(to_win_long_path(src_file), to_win_long_path(dst_file))


def _extract_with_py7zr(
    archive_path: str,
    dest_root: str,
    options: ExtractOptions,
    progress_cb: Optional[Callable[[ExtractProgress], None]],
    cancel_event: Optional[threading.Event],
) -> ExtractResult:
    start_ts = time.perf_counter()
    if py7zr is None:
        return ExtractResult(
            success=False,
            archive_path=archive_path,
            output_dir=dest_root,
            engine_used=ENGINE_LABELS[ENGINE_PY7ZR],
            extracted_files=0,
            skipped_files=0,
            failed_files=1,
            extracted_bytes=0,
            elapsed_sec=0.0,
            errors=["Thư viện py7zr chưa được cài đặt."],
        )

    os.makedirs(to_win_long_path(dest_root), exist_ok=True)
    pwd = options.password or None
    errors: list[str] = []
    extracted_files = 0
    skipped_files = 0
    extracted_bytes = 0

    use_staging = options.conflict in ("skip", "rename") and any(os.scandir(dest_root))
    target_dir = tempfile.mkdtemp(prefix="_rz_7z_", dir=dest_root) if use_staging else dest_root

    try:
        with py7zr.SevenZipFile(to_win_long_path(archive_path), mode="r", password=pwd) as sz:
            all_infos = sz.list()
            for info in all_infos:
                safe_join_extract_path(dest_root, info.filename)
            if options.selected_members:
                sz.extract(path=target_dir, targets=options.selected_members)
                target_set = set(options.selected_members)
                relevant = [i for i in all_infos if not i.is_directory and i.filename in target_set]
            else:
                sz.extractall(path=target_dir)
                relevant = [i for i in all_infos if not i.is_directory]
            extracted_files = len(relevant)
            extracted_bytes = sum(int(i.uncompressed or 0) for i in relevant)

        if use_staging:
            for root, _, files in os.walk(target_dir):
                rel = os.path.relpath(root, target_dir)
                out_sub = dest_root if rel == "." else os.path.join(dest_root, rel)
                os.makedirs(to_win_long_path(out_sub), exist_ok=True)
                for fname in files:
                    src_f = os.path.join(root, fname)
                    dst_f = resolve_conflict_path(os.path.join(out_sub, fname), options.conflict)
                    if dst_f is None:
                        skipped_files += 1
                        extracted_files = max(0, extracted_files - 1)
                    else:
                        shutil.move(to_win_long_path(src_f), to_win_long_path(dst_f))
    except Exception as exc:
        errors.append(str(exc))
    finally:
        if use_staging and os.path.isdir(target_dir):
            shutil.rmtree(target_dir, ignore_errors=True)

    elapsed = time.perf_counter() - start_ts
    if progress_cb:
        progress_cb(
            ExtractProgress(
                done_files=extracted_files + skipped_files,
                total_files=extracted_files + skipped_files,
                done_bytes=extracted_bytes,
                total_bytes=extracted_bytes,
                current_file="",
                speed_mbps=(extracted_bytes / (1024.0 * 1024.0)) / max(0.001, elapsed),
                files_per_sec=extracted_files / max(0.001, elapsed),
                elapsed_sec=elapsed,
                engine_used=ENGINE_LABELS[ENGINE_PY7ZR],
            )
        )

    return ExtractResult(
        success=(len(errors) == 0),
        archive_path=archive_path,
        output_dir=dest_root,
        engine_used=ENGINE_LABELS[ENGINE_PY7ZR],
        extracted_files=extracted_files,
        skipped_files=skipped_files,
        failed_files=len(errors),
        extracted_bytes=extracted_bytes,
        elapsed_sec=elapsed,
        errors=errors,
        cancelled=bool(cancel_event is not None and cancel_event.is_set()),
    )


def _extract_with_external_cli(
    archive_path: str,
    dest_root: str,
    options: ExtractOptions,
    tool_kind: str,
    tool_path: str,
    progress_cb: Optional[Callable[[ExtractProgress], None]],
    cancel_event: Optional[threading.Event],
) -> ExtractResult:
    start_ts = time.perf_counter()
    os.makedirs(to_win_long_path(dest_root), exist_ok=True)
    conflict_map_7z = {"overwrite": "-aoa", "skip": "-aos", "rename": "-aou"}
    conflict_map_rar = {"overwrite": "-o+", "skip": "-o-", "rename": "-or"}

    if tool_kind == ENGINE_7Z:
        cmd = [tool_path, "x", "-y", conflict_map_7z.get(options.conflict, "-aoa"), f"-o{dest_root}"]
        if options.password:
            cmd.append(f"-p{options.password}")
        else:
            cmd.append("-p-")
        cmd.append(archive_path)
        if options.selected_members:
            cmd.extend(options.selected_members)
        label = ENGINE_LABELS[ENGINE_7Z]
    else:
        cmd = [tool_path, "x", "-y", conflict_map_rar.get(options.conflict, "-o+")]
        if options.password:
            cmd.append(f"-p{options.password}")
        else:
            cmd.append("-p-")
        cmd.extend([archive_path, dest_root + os.sep])
        if options.selected_members:
            cmd.extend(options.selected_members)
        label = ENGINE_LABELS[ENGINE_UNRAR]

    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=CREATE_NO_WINDOW,
    )
    out_lines: list[str] = []
    cancelled = False
    assert proc.stdout is not None
    for line in proc.stdout:
        if cancel_event is not None and cancel_event.is_set():
            cancelled = True
            proc.terminate()
            break
        s = line.strip()
        if s:
            out_lines.append(s)

    ret = proc.wait()
    elapsed = time.perf_counter() - start_ts
    if progress_cb:
        progress_cb(
            ExtractProgress(
                done_files=1 if ret == 0 else 0,
                total_files=1,
                done_bytes=0,
                total_bytes=0,
                current_file="",
                speed_mbps=0.0,
                files_per_sec=0.0,
                elapsed_sec=elapsed,
                engine_used=label,
            )
        )
    return ExtractResult(
        success=(not cancelled and ret == 0),
        archive_path=archive_path,
        output_dir=dest_root,
        engine_used=label,
        extracted_files=0 if ret != 0 else max(1, len(out_lines)),
        skipped_files=0,
        failed_files=0 if ret == 0 else 1,
        extracted_bytes=0,
        elapsed_sec=elapsed,
        errors=[] if ret == 0 else out_lines[-10:],
        cancelled=cancelled,
    )


def _extract_single_stream(
    archive_path: str,
    dest_root: str,
    options: ExtractOptions,
    progress_cb: Optional[Callable[[ExtractProgress], None]],
    cancel_event: Optional[threading.Event],
    pause_event: Optional[threading.Event],
) -> ExtractResult:
    start_ts = time.perf_counter()
    os.makedirs(to_win_long_path(dest_root), exist_ok=True)
    ext = get_archive_ext(archive_path)
    out_name = strip_archive_ext(archive_path)
    target = safe_join_extract_path(dest_root, out_name)
    resolved = resolve_conflict_path(target, options.conflict)
    if resolved is None:
        return ExtractResult(
            success=True,
            archive_path=archive_path,
            output_dir=dest_root,
            engine_used="Stream Decompressor",
            extracted_files=0,
            skipped_files=1,
            failed_files=0,
            extracted_bytes=0,
            elapsed_sec=time.perf_counter() - start_ts,
        )

    openers = {".gz": gzip.open, ".bz2": bz2.open, ".xz": lzma.open}
    opener = openers[ext]
    written = 0
    cancelled = False

    with opener(to_win_long_path(archive_path), "rb") as src, open(
        to_win_long_path(resolved), "wb", buffering=1024 * 1024
    ) as dst:
        while True:
            if _wait_if_paused(pause_event, cancel_event):
                cancelled = True
                break
            chunk = src.read(1024 * 1024)
            if not chunk:
                break
            dst.write(chunk)
            written += len(chunk)

    elapsed = time.perf_counter() - start_ts
    if progress_cb:
        progress_cb(
            ExtractProgress(
                done_files=1 if not cancelled else 0,
                total_files=1,
                done_bytes=written,
                total_bytes=written,
                current_file=out_name,
                speed_mbps=(written / (1024.0 * 1024.0)) / max(0.001, elapsed),
                files_per_sec=1.0 / max(0.001, elapsed),
                elapsed_sec=elapsed,
                engine_used="Stream Decompressor",
            )
        )

    return ExtractResult(
        success=not cancelled,
        archive_path=archive_path,
        output_dir=dest_root,
        engine_used="Stream Decompressor",
        extracted_files=1 if not cancelled else 0,
        skipped_files=0,
        failed_files=0,
        extracted_bytes=written,
        elapsed_sec=elapsed,
        cancelled=cancelled,
    )


def _extract_with_tarfile(
    archive_path: str,
    dest_root: str,
    options: ExtractOptions,
    progress_cb: Optional[Callable[[ExtractProgress], None]],
    cancel_event: Optional[threading.Event],
    pause_event: Optional[threading.Event],
) -> ExtractResult:
    """Safe UTF-8 tar/tar.gz/tar.bz2/tar.xz/tar.zst extraction via Python tarfile."""
    start_ts = time.perf_counter()
    os.makedirs(to_win_long_path(dest_root), exist_ok=True)
    selected_set = set(options.selected_members) if options.selected_members else None

    extracted_files = 0
    skipped_files = 0
    failed_files = 0
    done_bytes = 0
    errors: list[str] = []
    cancelled = False
    last_emit = 0.0

    z_fh, tf = _open_tar_for_read(archive_path)
    try:
        members = tf.getmembers()
        file_members = [
            m for m in members
            if m.isfile() and (selected_set is None or m.name in selected_set)
        ]
        total_files = len(file_members)
        total_bytes = sum(int(m.size) for m in file_members)

        for m in members:
            if _wait_if_paused(pause_event, cancel_event):
                cancelled = True
                break
            if selected_set is not None and m.name not in selected_set and not m.isdir():
                continue
            try:
                target = safe_join_extract_path(dest_root, m.name)
            except ValueError as exc:
                failed_files += 1
                errors.append(str(exc))
                continue

            if m.isdir():
                if selected_set is None:
                    os.makedirs(to_win_long_path(target), exist_ok=True)
                continue
            if not m.isfile():
                continue

            resolved = resolve_conflict_path(target, options.conflict)
            if resolved is None:
                skipped_files += 1
                continue

            os.makedirs(to_win_long_path(os.path.dirname(resolved)), exist_ok=True)
            src = tf.extractfile(m)
            if src is None:
                continue
            with src, open(to_win_long_path(resolved), "wb", buffering=1024 * 1024) as dst:
                while True:
                    if _wait_if_paused(pause_event, cancel_event):
                        cancelled = True
                        break
                    chunk = src.read(1024 * 1024)
                    if not chunk:
                        break
                    dst.write(chunk)
                    done_bytes += len(chunk)
            if cancelled:
                break
            if not options.skip_mtime:
                try:
                    os.utime(to_win_long_path(resolved), (m.mtime, m.mtime))
                except Exception:
                    pass
            extracted_files += 1
            now = time.perf_counter()
            if progress_cb and (now - last_emit) >= 0.08:
                last_emit = now
                elapsed = max(0.001, now - start_ts)
                progress_cb(
                    ExtractProgress(
                        done_files=extracted_files + skipped_files,
                        total_files=max(1, total_files),
                        done_bytes=done_bytes,
                        total_bytes=total_bytes,
                        current_file=m.name,
                        speed_mbps=(done_bytes / (1024.0 * 1024.0)) / elapsed,
                        files_per_sec=(extracted_files + skipped_files) / elapsed,
                        elapsed_sec=elapsed,
                        engine_used="Python tarfile",
                    )
                )
    except Exception as exc:
        failed_files += 1
        errors.append(str(exc))
    finally:
        tf.close()
        if z_fh is not None:
            z_fh.close()

    elapsed = time.perf_counter() - start_ts
    if progress_cb:
        progress_cb(
            ExtractProgress(
                done_files=extracted_files + skipped_files,
                total_files=max(1, extracted_files + skipped_files),
                done_bytes=done_bytes,
                total_bytes=done_bytes,
                current_file="",
                speed_mbps=(done_bytes / (1024.0 * 1024.0)) / max(0.001, elapsed),
                files_per_sec=extracted_files / max(0.001, elapsed),
                elapsed_sec=elapsed,
                engine_used="Python tarfile",
            )
        )

    return ExtractResult(
        success=(not cancelled and failed_files == 0),
        archive_path=archive_path,
        output_dir=dest_root,
        engine_used="Python tarfile",
        extracted_files=extracted_files,
        skipped_files=skipped_files,
        failed_files=failed_files,
        extracted_bytes=done_bytes,
        elapsed_sec=elapsed,
        errors=errors[:50],
        cancelled=cancelled,
    )


def extract_archive(
    archive_path: str,
    options: ExtractOptions,
    progress_cb: Optional[Callable[[ExtractProgress], None]] = None,
    cancel_event: Optional[threading.Event] = None,
    pause_event: Optional[threading.Event] = None,
    analysis: Optional[ArchiveAnalysis] = None,
) -> ExtractResult:
    """Extract an archive using the optimal or user-selected engine."""
    abs_path = os.path.abspath(archive_path)
    ext = get_archive_ext(abs_path)
    tools = detect_tools(options.custom_7z, options.custom_unrar)

    if analysis is None:
        analysis = analyze_archive(abs_path, options.custom_7z, options.custom_unrar)

    dest_root = resolve_destination_dir(abs_path, options, analysis)
    chosen = options.engine

    if chosen == ENGINE_AUTO:
        chosen = _recommend_engine(ext, analysis.is_encrypted or bool(options.password), tools)

    if ext in SINGLE_STREAM_EXTS:
        return _extract_single_stream(abs_path, dest_root, options, progress_cb, cancel_event, pause_event)

    if ext in ZIP_LIKE_EXTS:
        if chosen == ENGINE_TAR and tools["tar"] and not analysis.is_encrypted and not options.password:
            return _extract_with_tar_exe(
                abs_path, dest_root, options, analysis, str(tools["tar"]), progress_cb, cancel_event, pause_event
            )
        if (analysis.is_encrypted or options.password) and tools["pyzipper"]:
            return _extract_zip_parallel(
                abs_path,
                dest_root,
                options,
                ENGINE_LABELS[ENGINE_PYZIPPER],
                True,
                progress_cb,
                cancel_event,
                pause_event,
            )
        if chosen == ENGINE_7Z and tools["7z"]:
            return _extract_with_external_cli(
                abs_path, dest_root, options, ENGINE_7Z, str(tools["7z"]), progress_cb, cancel_event
            )
        return _extract_zip_parallel(
            abs_path,
            dest_root,
            options,
            ENGINE_LABELS[ENGINE_FAST_ZIP],
            False,
            progress_cb,
            cancel_event,
            pause_event,
        )

    if ext == ".7z":
        if chosen == ENGINE_7Z and tools["7z"]:
            return _extract_with_external_cli(
                abs_path, dest_root, options, ENGINE_7Z, str(tools["7z"]), progress_cb, cancel_event
            )
        if chosen == ENGINE_PY7ZR or analysis.is_encrypted or options.password:
            if tools["py7zr"]:
                return _extract_with_py7zr(abs_path, dest_root, options, progress_cb, cancel_event)
            if tools["7z"]:
                return _extract_with_external_cli(
                    abs_path, dest_root, options, ENGINE_7Z, str(tools["7z"]), progress_cb, cancel_event
                )
        if tools["tar"] and not options.selected_members:
            res = _extract_with_tar_exe(
                abs_path, dest_root, options, analysis, str(tools["tar"]), progress_cb, cancel_event, pause_event
            )
            if res.success or res.cancelled or not tools["py7zr"]:
                return res
        if tools["py7zr"]:
            return _extract_with_py7zr(abs_path, dest_root, options, progress_cb, cancel_event)

    if ext == ".rar":
        if (analysis.is_encrypted or options.password):
            if tools["unrar"]:
                return _extract_with_external_cli(
                    abs_path, dest_root, options, ENGINE_UNRAR, str(tools["unrar"]), progress_cb, cancel_event
                )
            if tools["7z"]:
                return _extract_with_external_cli(
                    abs_path, dest_root, options, ENGINE_7Z, str(tools["7z"]), progress_cb, cancel_event
                )
            return ExtractResult(
                success=False,
                archive_path=abs_path,
                output_dir=dest_root,
                engine_used="RAR Encrypted",
                extracted_files=0,
                skipped_files=0,
                failed_files=1,
                extracted_bytes=0,
                elapsed_sec=0.0,
                errors=[
                    "File .rar có mật khẩu: bsdtar của Windows không giải mã được RAR có mật khẩu. "
                    "Hãy cài WinRAR/UnRAR hoặc trỏ đường dẫn UnRAR.exe / 7z.exe trong Cài đặt."
                ],
            )
        if chosen == ENGINE_UNRAR and tools["unrar"]:
            return _extract_with_external_cli(
                abs_path, dest_root, options, ENGINE_UNRAR, str(tools["unrar"]), progress_cb, cancel_event
            )
        if chosen == ENGINE_7Z and tools["7z"]:
            return _extract_with_external_cli(
                abs_path, dest_root, options, ENGINE_7Z, str(tools["7z"]), progress_cb, cancel_event
            )
        if tools["tar"]:
            return _extract_with_tar_exe(
                abs_path, dest_root, options, analysis, str(tools["tar"]), progress_cb, cancel_event, pause_event
            )

    if ext in TAR_ARCHIVE_EXTS and chosen != ENGINE_TAR:
        if ext not in (".tar.zst", ".tzst") or backports_zstd is not None:
            return _extract_with_tarfile(abs_path, dest_root, options, progress_cb, cancel_event, pause_event)

    if tools["tar"]:
        return _extract_with_tar_exe(
            abs_path, dest_root, options, analysis, str(tools["tar"]), progress_cb, cancel_event, pause_event
        )

    return ExtractResult(
        success=False,
        archive_path=abs_path,
        output_dir=dest_root,
        engine_used="Unsupported",
        extracted_files=0,
        skipped_files=0,
        failed_files=1,
        extracted_bytes=0,
        elapsed_sec=0.0,
        errors=[f"Không có engine hỗ trợ định dạng {ext}."],
    )


def compress_files(
    options: CompressOptions,
    progress_cb: Optional[Callable[[ExtractProgress], None]] = None,
    cancel_event: Optional[threading.Event] = None,
) -> ExtractResult:
    """Create a .zip, .tar.zst, .tar.gz, or .7z archive from files and folders."""
    start_ts = time.perf_counter()
    sources = [os.path.abspath(s) for s in options.sources if os.path.exists(s)]
    out_path = os.path.abspath(options.output_path)
    os.makedirs(to_win_long_path(os.path.dirname(out_path)), exist_ok=True)
    fmt = options.fmt.lower().lstrip(".")

    if not sources:
        return ExtractResult(
            success=False,
            archive_path=out_path,
            output_dir=os.path.dirname(out_path),
            engine_used=fmt.upper(),
            extracted_files=0,
            skipped_files=0,
            failed_files=1,
            extracted_bytes=0,
            elapsed_sec=0.0,
            errors=["Không có file hoặc thư mục hợp lệ để nén."],
        )

    # Collect file pairs (abs_src, arcname)
    items: list[tuple[str, str]] = []
    for src in sources:
        base_parent = os.path.dirname(src)
        if os.path.isfile(src):
            items.append((src, os.path.basename(src)))
        elif os.path.isdir(src):
            for root, _, files in os.walk(src):
                for fname in files:
                    full = os.path.join(root, fname)
                    rel = os.path.relpath(full, base_parent).replace("\\", "/")
                    items.append((full, rel))

    total_files = len(items)
    total_bytes = sum(os.path.getsize(p) for p, _ in items if os.path.isfile(p))
    done_files = 0
    done_bytes = 0
    cancelled = False

    if fmt == "zip":
        level = max(0, min(9, int(options.level)))
        compression = zipfile.ZIP_STORED if level == 0 else zipfile.ZIP_DEFLATED
        if options.password:
            if pyzipper is None:
                return ExtractResult(
                    success=False,
                    archive_path=out_path,
                    output_dir=os.path.dirname(out_path),
                    engine_used="ZIP Compressor",
                    extracted_files=0,
                    skipped_files=0,
                    failed_files=1,
                    extracted_bytes=0,
                    elapsed_sec=0.0,
                    errors=["Cần thư viện pyzipper để nén file .zip có mật khẩu."],
                )
            zf_ctx = pyzipper.AESZipFile(
                to_win_long_path(out_path),
                "w",
                compression=compression,
                compresslevel=level if level > 0 else None,
                encryption=pyzipper.WZ_AES,
            )
            zf_ctx.setpassword(options.password.encode("utf-8"))
        else:
            zf_ctx = zipfile.ZipFile(
                to_win_long_path(out_path),
                "w",
                compression=compression,
                compresslevel=level if level > 0 else None,
            )

        with zf_ctx as zf:
            last_emit = 0.0
            for full, arcname in items:
                if cancel_event is not None and cancel_event.is_set():
                    cancelled = True
                    break
                zf.write(to_win_long_path(full), arcname=arcname)
                done_files += 1
                try:
                    done_bytes += os.path.getsize(full)
                except OSError:
                    pass
                now = time.perf_counter()
                if progress_cb and (now - last_emit) >= 0.08:
                    last_emit = now
                    elapsed = max(0.001, now - start_ts)
                    progress_cb(
                        ExtractProgress(
                            done_files=done_files,
                            total_files=total_files,
                            done_bytes=done_bytes,
                            total_bytes=total_bytes,
                            current_file=arcname,
                            speed_mbps=(done_bytes / (1024.0 * 1024.0)) / elapsed,
                            files_per_sec=done_files / elapsed,
                            elapsed_sec=elapsed,
                            engine_used="ZIP Compressor",
                        )
                    )

    elif fmt in ("tar.gz", "tar.zst", "tar.xz"):
        if fmt == "tar.zst" and backports_zstd is None:
            tools = detect_tools(options.custom_7z, "")
            tar_exe = str(tools["tar"])
            if not tar_exe:
                return ExtractResult(
                    success=False,
                    archive_path=out_path,
                    output_dir=os.path.dirname(out_path),
                    engine_used="tar.exe",
                    extracted_files=0,
                    skipped_files=0,
                    failed_files=1,
                    extracted_bytes=0,
                    elapsed_sec=0.0,
                    errors=["Cần cài backports.zstd hoặc tar.exe để nén .tar.zst."],
                )
            proc = subprocess.run(
                [tar_exe, "-c", "--zstd", "-f", out_path]
                + [arg for src in sources for arg in ("-C", os.path.dirname(src), os.path.basename(src))],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=CREATE_NO_WINDOW,
                check=False,
            )
            if proc.returncode != 0:
                return ExtractResult(
                    success=False,
                    archive_path=out_path,
                    output_dir=os.path.dirname(out_path),
                    engine_used="tar.exe (tar.zst)",
                    extracted_files=0,
                    skipped_files=0,
                    failed_files=1,
                    extracted_bytes=0,
                    elapsed_sec=time.perf_counter() - start_ts,
                    errors=[proc.stderr.strip() or f"tar.exe exit {proc.returncode}"],
                )
            done_files = total_files
            done_bytes = total_bytes
        else:
            z_fh = None
            if fmt == "tar.zst":
                z_fh = backports_zstd.open(to_win_long_path(out_path), "wb")
                tf = tarfile.open(fileobj=z_fh, mode="w")
            elif fmt == "tar.gz":
                tf = tarfile.open(to_win_long_path(out_path), "w:gz", compresslevel=max(1, min(9, int(options.level) or 6)))
            else:
                tf = tarfile.open(to_win_long_path(out_path), "w:xz")

            last_emit = 0.0
            try:
                for full, arcname in items:
                    if cancel_event is not None and cancel_event.is_set():
                        cancelled = True
                        break
                    tf.add(to_win_long_path(full), arcname=arcname)
                    done_files += 1
                    try:
                        done_bytes += os.path.getsize(full)
                    except OSError:
                        pass
                    now = time.perf_counter()
                    if progress_cb and (now - last_emit) >= 0.08:
                        last_emit = now
                        elapsed = max(0.001, now - start_ts)
                        progress_cb(
                            ExtractProgress(
                                done_files=done_files,
                                total_files=total_files,
                                done_bytes=done_bytes,
                                total_bytes=total_bytes,
                                current_file=arcname,
                                speed_mbps=(done_bytes / (1024.0 * 1024.0)) / elapsed,
                                files_per_sec=done_files / elapsed,
                                elapsed_sec=elapsed,
                                engine_used=fmt.upper(),
                            )
                        )
            finally:
                tf.close()
                if z_fh is not None:
                    z_fh.close()

    elif fmt == "7z":
        tools = detect_tools(options.custom_7z, "")
        if tools["7z"]:
            cmd = [str(tools["7z"]), "a", "-y", f"-mx={max(0, min(9, options.level))}"]
            if options.password:
                cmd.append(f"-p{options.password}")
            cmd.append(out_path)
            cmd.extend(sources)
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=CREATE_NO_WINDOW,
                check=False,
            )
            if proc.returncode != 0:
                return ExtractResult(
                    success=False,
                    archive_path=out_path,
                    output_dir=os.path.dirname(out_path),
                    engine_used="7-Zip",
                    extracted_files=0,
                    skipped_files=0,
                    failed_files=1,
                    extracted_bytes=0,
                    elapsed_sec=time.perf_counter() - start_ts,
                    errors=[proc.stderr.strip() or proc.stdout.strip()],
                )
            done_files = total_files
            done_bytes = total_bytes
        elif py7zr is not None:
            pwd = options.password or None
            with py7zr.SevenZipFile(to_win_long_path(out_path), "w", password=pwd) as sz:
                for full, arcname in items:
                    if cancel_event is not None and cancel_event.is_set():
                        cancelled = True
                        break
                    sz.write(to_win_long_path(full), arcname=arcname)
                    done_files += 1
                    try:
                        done_bytes += os.path.getsize(full)
                    except OSError:
                        pass
        else:
            return ExtractResult(
                success=False,
                archive_path=out_path,
                output_dir=os.path.dirname(out_path),
                engine_used="7z",
                extracted_files=0,
                skipped_files=0,
                failed_files=1,
                extracted_bytes=0,
                elapsed_sec=0.0,
                errors=["Cần cài py7zr hoặc 7z.exe để nén file .7z."],
            )
    else:
        return ExtractResult(
            success=False,
            archive_path=out_path,
            output_dir=os.path.dirname(out_path),
            engine_used=fmt,
            extracted_files=0,
            skipped_files=0,
            failed_files=1,
            extracted_bytes=0,
            elapsed_sec=0.0,
            errors=[f"Định dạng nén chưa hỗ trợ: {fmt}"],
        )

    elapsed = time.perf_counter() - start_ts
    if progress_cb:
        progress_cb(
            ExtractProgress(
                done_files=done_files,
                total_files=total_files,
                done_bytes=done_bytes,
                total_bytes=total_bytes,
                current_file=os.path.basename(out_path),
                speed_mbps=(done_bytes / (1024.0 * 1024.0)) / max(0.001, elapsed),
                files_per_sec=done_files / max(0.001, elapsed),
                elapsed_sec=elapsed,
                engine_used=fmt.upper(),
            )
        )

    return ExtractResult(
        success=not cancelled,
        archive_path=out_path,
        output_dir=os.path.dirname(out_path),
        engine_used=fmt.upper(),
        extracted_files=done_files,
        skipped_files=0,
        failed_files=0,
        extracted_bytes=done_bytes,
        elapsed_sec=elapsed,
        cancelled=cancelled,
    )
