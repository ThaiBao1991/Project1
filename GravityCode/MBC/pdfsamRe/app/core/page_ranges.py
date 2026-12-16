"""Page selection & split-point parsers matching PDFsam Basic 2.2.1 syntax."""

from __future__ import annotations

import re


def parse_page_selection(spec: str, total_pages: int) -> list[int]:
    """Parse PDFsam page selection string into 0-based page indices.

    Supports:
      - '' or 'All' -> all pages [0..total_pages-1]
      - '2' -> [1]
      - '5-23' -> [4..22]
      - '10-5' -> [9, 8, 7, 6, 5] (reverse range)
      - '12-' -> [11..total_pages-1]
      - '-5' -> [0..4]
      - '2,5-7,12-' -> combined in order
    """
    if total_pages <= 0:
        raise ValueError("PDF document has no pages.")

    cleaned = (spec or "").strip()
    if not cleaned or cleaned.lower() == "all":
        return list(range(total_pages))

    indices: list[int] = []
    tokens = [tok.strip() for tok in re.split(r"[,;]+", cleaned) if tok.strip()]
    if not tokens:
        raise ValueError(f"Invalid page selection: '{spec}'")

    for tok in tokens:
        if "-" in tok:
            parts = tok.split("-")
            if len(parts) != 2:
                raise ValueError(f"Invalid page range token: '{tok}'")
            start_s, end_s = parts[0].strip(), parts[1].strip()
            if not start_s and not end_s:
                raise ValueError(f"Invalid page range token: '{tok}'")
            start = int(start_s) if start_s else 1
            end = int(end_s) if end_s else total_pages
            if start < 1 or end < 1 or start > total_pages or end > total_pages:
                raise ValueError(
                    f"Page range '{tok}' out of bounds (document has {total_pages} pages)."
                )
            step = 1 if start <= end else -1
            for p in range(start, end + step, step):
                indices.append(p - 1)
        else:
            p = int(tok)
            if p < 1 or p > total_pages:
                raise ValueError(
                    f"Page {p} out of bounds (document has {total_pages} pages)."
                )
            indices.append(p - 1)

    return indices


def parse_split_after_pages(spec: str, total_pages: int) -> list[int]:
    """Parse split-after page numbers (e.g. '2-5-10' or '2, 5, 10') into sorted 1-based points."""
    if total_pages <= 1:
        raise ValueError("Document must have at least 2 pages to split after page numbers.")

    cleaned = (spec or "").strip()
    if not cleaned:
        raise ValueError("Split page numbers cannot be empty.")

    raw_tokens = [tok.strip() for tok in re.split(r"[-,\s;]+", cleaned) if tok.strip()]
    if not raw_tokens:
        raise ValueError(f"Invalid split page numbers: '{spec}'")

    points: set[int] = set()
    for tok in raw_tokens:
        num = int(tok)
        if num < 1 or num >= total_pages:
            raise ValueError(
                f"Split page {num} must be between 1 and {total_pages - 1}."
            )
        points.add(num)

    return sorted(points)
