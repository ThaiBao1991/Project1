"""One-click Legacy Importer for seamless migration from old AskCpl Addon / API outputs.

Converts either:
  1. Legacy CopilotWordExportAddon folder (`day_1.html`, `day_2.html`, ... + Base64 `session.json`), OR
  2. Legacy `auto_ai_worker.py` folder (`001_Day 1 — ....html` + list `session.json`)
into the unified Canonical Course Store (`data/days/day_XXXX.json` + `data/state/session_meta.json`),
allowing the user to resume seamlessly using Web Gemini, Web Grok, OR Gemini API.
"""

from __future__ import annotations

import base64
import json
import re
from pathlib import Path
from typing import Any

from lesson_schema import (
    load_canonical_day,
    parse_structured_lesson,
    save_canonical_day,
)

_DAY_NUM_RE = re.compile(r"(?:^|[^\d])(?:day[_\s-]*(\d+[a-z]?)|(\d{3})_)", re.IGNORECASE)
_CONTENT_DIV_RE = re.compile(
    r'<div\s+class="content">(.*?)</div>\s*(?:<a\s+class="back"|<!--\s*(?:NAV-BAR|EXERCISE\s+START)|</body>)',
    re.DOTALL | re.IGNORECASE,
)
_TITLE_H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.DOTALL | re.IGNORECASE)


def _parse_legacy_filename(filename: str) -> tuple[int | None, int | None, str]:
    """Return (seq_prefix, day_num, sub_suffix) for legacy HTML day filenames."""
    m = re.match(r"^day_(\d+)([a-z])?\.html$", filename, re.IGNORECASE)
    if m:
        return None, int(m.group(1)), (m.group(2) or "").lower()
    m2 = re.match(r"^(\d+)_Day\s*(\d+)([a-z])?", filename, re.IGNORECASE)
    if m2:
        return int(m2.group(1)), int(m2.group(2)), (m2.group(3) or "").lower()
    m3 = re.match(r"^(\d+)_.*\.html$", filename, re.IGNORECASE)
    if m3:
        return int(m3.group(1)), int(m3.group(1)), ""
    return None, None, ""


def _extract_day_number(filename: str) -> int | None:
    seq_prefix, dnum, _suffix = _parse_legacy_filename(filename)
    return dnum if dnum is not None else seq_prefix


def _extract_html_body_and_title(full_html: str, fallback_title: str) -> tuple[str, str]:
    m_h1 = _TITLE_H1_RE.search(full_html)
    title = re.sub(r"<[^>]+>", "", m_h1.group(1)).strip() if m_h1 else fallback_title
    m_body = _CONTENT_DIV_RE.search(full_html)
    body = m_body.group(1).strip() if m_body else full_html
    # Strip nav bar scripts if present
    body = re.sub(r"<!--\s*NAV-BAR-V2\s*-->.*?<!--\s*END-NAV-BAR-V2\s*-->", "", body, flags=re.DOTALL)
    body = re.sub(r"(?is)<script[^>]*>.*?</script>", "", body)
    return body.strip(), title


def _read_legacy_session(src_dir: Path) -> dict[int, dict[str, Any]]:
    sf = src_dir / "session.json"
    if not sf.is_file():
        return {}
    raw = sf.read_text(encoding="utf-8", errors="replace").strip()
    if not raw:
        return {}
    try:
        if raw.startswith('"') and raw.endswith('"'):
            decoded = base64.b64decode(raw[1:-1]).decode("utf-8", errors="replace")
            obj = json.loads(decoded)
        else:
            obj = json.loads(raw)
    except Exception:
        return {}

    by_day: dict[int, dict[str, Any]] = {}
    if isinstance(obj, list):
        for idx, item in enumerate(obj, start=1):
            if not isinstance(item, dict):
                continue
            m = re.search(r"Day\s*(\d+)", str(item.get("day") or ""), re.IGNORECASE)
            dnum = int(m.group(1)) if m else idx
            by_day[dnum] = item
    elif isinstance(obj, dict) and isinstance(obj.get("days"), list):
        for idx, item in enumerate(obj["days"], start=1):
            if not isinstance(item, dict):
                continue
            m = re.search(r"(\d+)", str(item.get("day") or ""))
            dnum = int(m.group(1)) if m else idx
            by_day[dnum] = item
    return by_day


def import_legacy_course(
    source_dir: str | Path,
    target_dir: str | Path | None = None,
    *,
    overwrite: bool = False,
) -> dict[str, Any]:
    """Import legacy Addon/API HTML files into Canonical Course Store (`data/days/day_XXXX.json`)."""
    src = Path(source_dir)
    dst = Path(target_dir) if target_dir else src
    if not src.is_dir():
        return {"ok": False, "error": f"Không tìm thấy thư mục: {src}", "imported": 0, "skipped": 0}

    legacy_meta = _read_legacy_session(src)
    imported = 0
    skipped = 0
    days_imported: list[int] = []

    # Pre-scan filenames to detect split-day collisions (e.g. 001_Day 1..., 002_Day 1b..., day_1b.html)
    candidates: list[tuple[Path, int | None, int, str]] = []
    for html_file in sorted(src.glob("*.html")):
        low_name = html_file.name.lower()
        if low_name in ("index.html", "dashboard.html") or " exercise.html" in low_name:
            continue
        seq_prefix, parsed_day, sub_suffix = _parse_legacy_filename(html_file.name)
        if parsed_day is None and seq_prefix is None:
            continue
        candidates.append((html_file, seq_prefix, parsed_day if parsed_day is not None else seq_prefix, sub_suffix))

    day_counts: dict[int, int] = {}
    has_sub_suffix = False
    for _, _, p_day, sub_s in candidates:
        day_counts[p_day] = day_counts.get(p_day, 0) + 1
        if sub_s:
            has_sub_suffix = True
    has_collisions = has_sub_suffix or any(cnt > 1 for cnt in day_counts.values())

    # Sort deterministically by (seq_prefix if present, parsed_day, sub_suffix, filename)
    candidates.sort(key=lambda item: (
        item[1] if (has_collisions and item[1] is not None) else item[2],
        item[2],
        item[3],
        item[0].name.lower(),
    ))

    used_dnums: set[int] = set()
    next_seq = 1
    for html_file, seq_prefix, parsed_day, sub_suffix in candidates:
        if has_collisions:
            if seq_prefix is not None and seq_prefix not in used_dnums:
                dnum = seq_prefix
            else:
                while next_seq in used_dnums:
                    next_seq += 1
                dnum = next_seq
        else:
            dnum = parsed_day
            if dnum in used_dnums:
                while next_seq in used_dnums:
                    next_seq += 1
                dnum = next_seq
        used_dnums.add(dnum)
        next_seq = max(next_seq, dnum + 1)

        if not overwrite and load_canonical_day(dst, dnum) is not None:
            skipped += 1
            continue

        raw_html = html_file.read_text(encoding="utf-8", errors="replace")
        orig_label = f"Day {parsed_day}{sub_suffix}" if sub_suffix else f"Day {parsed_day}"
        body_html, extracted_title = _extract_html_body_and_title(raw_html, orig_label)
        meta_row = legacy_meta.get(dnum) or legacy_meta.get(parsed_day) or {}
        title = str(extracted_title or meta_row.get("day") or orig_label)
        title = re.sub(r"^Day\s*\d+[a-z]?\s*[—–\-:]\s*", "", title, flags=re.IGNORECASE).strip() or orig_label

        # Also check paired .md if saved by exercise_server /api/save_day_content
        md_candidates = [
            src / f"{html_file.stem}.md",
            src / f"day_{parsed_day:03d}{sub_suffix}.md",
            src / f"day_{dnum:03d}.md",
        ]
        raw_md = ""
        for md_sibling in md_candidates:
            if md_sibling.is_file():
                raw_md = md_sibling.read_text(encoding="utf-8", errors="replace")
                break
        if not raw_md:
            # Strip HTML cleanly as fallback plain text for search/audit
            raw_md = re.sub(r"<[^>]+>", "\n", body_html)
            raw_md = re.sub(r"\n{3,}", "\n\n", raw_md).strip()

        rec = parse_structured_lesson(
            raw_md,
            day_meta={"day": dnum, "title": title, "chapter_title": "Đã nhập từ bản cũ"},
            raw_html=body_html,
            provenance={
                "backend": "legacy_import",
                "provider": f"legacy:{html_file.name}",
                "original_day_label": orig_label,
                "status": "complete",
            },
        )
        # Preserve original rich HTML from legacy export
        if body_html:
            rec["html"] = body_html
        save_canonical_day(dst, rec)
        imported += 1
        days_imported.append(dnum)

    return {
        "ok": True,
        "source_dir": str(src),
        "target_dir": str(dst),
        "imported": imported,
        "skipped": skipped,
        "days": sorted(days_imported),
    }
