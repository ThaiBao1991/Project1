"""PrefixParser replicating PDFsam console's dynamic output filename generation."""

from __future__ import annotations

import datetime as _dt
import re

_FORBIDDEN_WIN_CHARS = re.compile(r'[\\/:*?"<>|\x00-\x1f]')
_RE_CURRENTPAGE = re.compile(r"\[CURRENTPAGE(#*)\]")
_RE_FILENUMBER = re.compile(r"\[FILENUMBER(#*)(\d*)\]")
_RE_TIMESTAMP = re.compile(r"\[TIMESTAMP\]")
_RE_BASENAME = re.compile(r"\[BASENAME\]")
_RE_BOOKMARK = re.compile(r"\[BOOKMARK_NAME\]")


def sanitize_filename_part(text: str) -> str:
    """Replace Windows-forbidden filename characters with underscores."""
    cleaned = _FORBIDDEN_WIN_CHARS.sub("_", text or "")
    cleaned = cleaned.strip().rstrip(".")
    return cleaned or "untitled"


def make_timestamp(now: _dt.datetime | None = None) -> str:
    dt = now or _dt.datetime.now()
    centis = dt.microsecond // 10000
    return f"{dt:%Y%m%d_%H%M%S}{centis:02d}"


def _has_dynamic_vars(prefix: str) -> bool:
    return bool(
        _RE_CURRENTPAGE.search(prefix)
        or _RE_FILENUMBER.search(prefix)
        or _RE_TIMESTAMP.search(prefix)
        or _RE_BOOKMARK.search(prefix)
    )


def format_output_name(
    prefix: str,
    basename: str,
    current_page: int | None = None,
    file_number: int | None = None,
    total_pages: int = 1,
    bookmark_name: str = "",
    timestamp: str | None = None,
    mode: str = "split",
    ext: str = ".pdf",
) -> str:
    """Format an output filename using PDFsam variables or old-style prefix rules.

    Variables supported:
      - [BASENAME]
      - [TIMESTAMP] -> yyyyMMdd_HHmmssCC
      - [CURRENTPAGE] / [CURRENTPAGE###]
      - [FILENUMBER] / [FILENUMBER###] / [FILENUMBER###10] (start offset 10)
      - [BOOKMARK_NAME]
    """
    raw_prefix = prefix or ""
    safe_base = sanitize_filename_part(basename)
    ts = timestamp or make_timestamp()
    page_val = 1 if current_page is None else int(current_page)
    file_val = 1 if file_number is None else int(file_number)
    default_page_width = max(len(str(max(total_pages, 1))), 1)

    if _has_dynamic_vars(raw_prefix):
        result = raw_prefix
        result = _RE_BASENAME.sub(lambda _: safe_base, result)
        result = _RE_TIMESTAMP.sub(lambda _: ts, result)
        bm_safe = sanitize_filename_part(bookmark_name) if bookmark_name else safe_base
        result = _RE_BOOKMARK.sub(lambda _: bm_safe, result)

        def _rep_page(m: re.Match[str]) -> str:
            hashes = m.group(1)
            width = len(hashes) if hashes else default_page_width
            return str(page_val).zfill(width)

        def _rep_file(m: re.Match[str]) -> str:
            hashes = m.group(1)
            offset_str = m.group(2)
            offset = int(offset_str) if offset_str else 1
            num = offset + file_val - 1
            width = len(hashes) if hashes else 1
            return str(num).zfill(width)

        result = _RE_CURRENTPAGE.sub(_rep_page, result)
        result = _RE_FILENUMBER.sub(_rep_file, result)
        name = sanitize_filename_part(result)
    else:
        # Even if only [BASENAME] is present without other dynamic vars
        if _RE_BASENAME.search(raw_prefix):
            name = sanitize_filename_part(_RE_BASENAME.sub(lambda _: safe_base, raw_prefix))
            if mode == "split":
                padded = str(page_val).zfill(default_page_width)
                name = f"{padded}_{name}"
        elif mode == "split":
            padded = str(page_val).zfill(default_page_width)
            clean_pref = sanitize_filename_part(raw_prefix) if raw_prefix else ""
            if raw_prefix:
                name = f"{padded}_{clean_pref}{safe_base}"
            else:
                name = f"{padded}_{safe_base}"
        else:
            clean_pref = sanitize_filename_part(raw_prefix) if raw_prefix else ""
            name = f"{clean_pref}{safe_base}" if raw_prefix else safe_base

    if ext and not name.lower().endswith(ext.lower()):
        name = f"{name}{ext}"
    return name


def preview_prefix(prefix: str, sample_base: str = "Document", mode: str = "split") -> str:
    """Return a sample filename for live UI preview."""
    return format_output_name(
        prefix=prefix,
        basename=sample_base,
        current_page=5,
        file_number=1,
        total_pages=120,
        bookmark_name="Chapter_1",
        timestamp="20261216_13300000",
        mode=mode,
    )
