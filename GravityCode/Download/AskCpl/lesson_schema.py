"""Canonical Lesson Schema, Multi-Channel Parser (Web AI & API), and Canonical Course Store.

All AI backends (Web Gemini, Web Grok, ChatGPT, Copilot, Gemini API, Legacy Import)
parse into the EXACT SAME `data/days/day_XXXX.json` format and lightweight
`data/state/session_meta.json` (zero raw HTML in session state), allowing seamless
switching between Addon and API at any day without conflicts.
"""

from __future__ import annotations

import json
import os
import re
import tempfile
import threading
import unicodedata
from datetime import datetime
from html import escape as html_escape
from pathlib import Path
from typing import Any

from prompt_adapter import (
    END_MARKER,
    ESOTERIC_SECTION_MARKERS,
    LITERARY_SECTION_MARKERS,
    SECTION_MARKERS,
)

LESSON_SCHEMA_VERSION = 2
_SESSION_META_LOCK = threading.RLock()


def _parse_day_int(value: Any, default: int = 1) -> int:
    if isinstance(value, int):
        return value
    if value is None:
        return default
    m = re.search(r"(\d+)", str(value))
    return int(m.group(1)) if m else default

_MERMAID_BLOCK_RE = re.compile(r"```mermaid\s*\n(.*?)\n```", re.DOTALL | re.IGNORECASE)
_MERMAID_HEADER_RE = re.compile(
    r"^\s*(?:flowchart\s+(?:TD|TB|LR|RL|BT)|graph\s+(?:TD|TB|LR|RL|BT)|sequenceDiagram|stateDiagram(?:-v2)?|classDiagram|erDiagram)\b",
    re.IGNORECASE,
)
_MERMAID_NOISE_HDR_RE = re.compile(r"^\s*(?:đoạn mã|code snippet|code|mermaid)\s*$", re.IGNORECASE)
_MERMAID_LINE_RE = re.compile(
    r"^\s*(?:subgraph\b|end\b|%%|style\b|classDef\b|class\b|linkStyle\b|direction\b|participant\b|actor\b|Note\b|loop\b|alt\b|else\b|opt\b|[A-Za-z0-9_]+\s*(?:\[|\(|\{|-->|==>|-.->|---|->>|-->>))",
    re.IGNORECASE,
)
_SECTION_MARKER_RE = re.compile(
    r"<!--\s*SECTION:([A-Z_]+)\s*-->|^\s*(?:#{1,4}\s*)?(?:\*\*)?\[\s*SECTION\s*:\s*([A-Z_]+)\s*\](?:\*\*)?[ \t:—–\-]*([^\n]*)",
    re.IGNORECASE | re.MULTILINE,
)
_FLASHCARD_RE = re.compile(r"^\s*(?:[-*•]\s*)?(?:\*\*)?Q(?:\*\*)?\s*:\s*(.+?)\s*\|\s*(?:\*\*)?A(?:\*\*)?\s*:\s*(.+?)\s*$", re.MULTILINE)
_GLOSSARY_BOLD_RE = re.compile(r"^\s*(?:[-*•]|\d+\.)?\s*\*\*([^*]{2,90})\*\*\s*[:—–\-]\s*(.+?)\s*$", re.MULTILINE)
_GLOSSARY_PLAIN_RE = re.compile(
    r"^\s*(?:[-*•]|\d+\.)?\s*([A-ZÀ-Ỹ][A-Za-zÀ-ỹ0-9_/\-()., ]{1,75}?)\s*:\s*(.{18,})$"
)
_NON_GLOSSARY_PREFIX_RE = re.compile(
    r"^(?:Q|A|Input|Output|Đầu vào|Đầu ra|Bối cảnh|Kết quả|Giải thích|Lưu ý|Chú ý|Cảnh báo|Ví dụ|Bài tập|Đáp án|Bước\s*\d+|Câu\s*\d+|Mục tiêu|Tóm tắt|Nguồn|https?)\b",
    re.IGNORECASE,
)
_CODE_LANG_HDR_MAP = {
    "python": "python",
    "py": "python",
    "bash": "bash",
    "shell": "bash",
    "sh": "bash",
    "powershell": "powershell",
    "ps1": "powershell",
    "json": "json",
    "sql": "sql",
    "javascript": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "html": "html",
    "css": "css",
    "yaml": "yaml",
    "c": "c",
    "c++": "cpp",
    "cpp": "cpp",
}


def wrap_unfenced_mermaid_blocks(md_text: str) -> str:
    """Wrap raw Mermaid diagrams (e.g. from Gemini innerText 'Đoạn mã\\nflowchart TD...') into ```mermaid fences."""
    if not md_text:
        return ""
    lines = md_text.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    in_fence = False
    i = 0
    n = len(lines)

    while i < n:
        ln = lines[i]
        stripped = ln.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            out.append(ln)
            i += 1
            continue

        if not in_fence and _MERMAID_HEADER_RE.match(ln):
            # Drop Gemini UI noise label right above the diagram ("Đoạn mã" / "mermaid")
            while out and not out[-1].strip():
                out.pop()
            if out and _MERMAID_NOISE_HDR_RE.match(out[-1]):
                out.pop()

            block = [ln.strip()]
            subgraph_depth = 0
            j = i + 1
            while j < n:
                cur = lines[j]
                cs = cur.strip()
                if cs.startswith("```"):
                    break
                if not cs:
                    # Keep blank line inside diagram ONLY if next non-empty line continues Mermaid
                    k = j + 1
                    while k < n and not lines[k].strip():
                        k += 1
                    if k < n and (
                        subgraph_depth > 0
                        or _MERMAID_LINE_RE.match(lines[k])
                        or any(arr in lines[k] for arr in ("-->", "==>", "-.->", "->>", "-->>"))
                    ):
                        block.append("")
                        j += 1
                        continue
                    break
                is_m_line = (
                    bool(_MERMAID_LINE_RE.match(cur))
                    or any(arr in cur for arr in ("-->", "==>", "-.->", "->>", "-->>"))
                    or (subgraph_depth > 0 and cur.startswith((" ", "\t")))
                )
                if not is_m_line:
                    break
                if re.match(r"^\s*subgraph\b", cur, re.IGNORECASE):
                    subgraph_depth += 1
                elif re.match(r"^\s*end\s*$", cur, re.IGNORECASE):
                    subgraph_depth = max(0, subgraph_depth - 1)
                block.append(cur)
                j += 1

            non_empty = [b for b in block if b.strip()]
            if len(non_empty) >= 2:
                out.extend(["", "```mermaid", *block, "```", ""])
                i = j
                continue

        out.append(ln)
        i += 1

    return "\n".join(out)


def wrap_unfenced_code_blocks(md_text: str) -> str:
    """Wrap standalone language-labeled code blocks (e.g. Gemini innerText 'Python\\n    if x:') into fenced code."""
    if not md_text:
        return ""
    lines = md_text.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    in_fence = False
    i = 0
    n = len(lines)

    while i < n:
        ln = lines[i]
        st = ln.strip()
        if st.startswith("```"):
            in_fence = not in_fence
            out.append(ln)
            i += 1
            continue

        lang = _CODE_LANG_HDR_MAP.get(st.lower()) if not in_fence else None
        if lang and i + 1 < n:
            j = i + 1
            block: list[str] = []
            code_line_hits = 0
            while j < n:
                cur = lines[j]
                cs = cur.strip()
                if cs.startswith("```"):
                    break
                if not cs:
                    # Keep blank line ONLY if next non-empty line is still indented or code-like
                    k = j + 1
                    while k < n and not lines[k].strip():
                        k += 1
                    if k < n and lines[k].startswith(("    ", "\t")):
                        block.append("")
                        j += 1
                        continue
                    break
                is_indented = cur.startswith(("    ", "\t"))
                is_code_start = bool(re.match(
                    r"^(?:import\s+\w|from\s+\w|def\s+\w|class\s+\w|if\s+.+:|for\s+.+:|while\s+.+:|try:|except\b|return\b|print\(|#\s|\$\s|SELECT\b|CREATE\b|\{)",
                    cs,
                ))
                if is_indented or (not block and is_code_start) or (block and is_code_start):
                    block.append(cur)
                    code_line_hits += 1
                    j += 1
                else:
                    break
            if code_line_hits >= 2:
                if out and out[-1].strip().lower() in ("đoạn mã", "code snippet"):
                    out.pop()
                out.extend(["", f"```{lang}", *block, "```", ""])
                i = j
                continue

        out.append(ln)
        i += 1

    return "\n".join(out)


def _normalize_math_unicode(s: str) -> str:
    out_chars = []
    for ch in s:
        cp = ord(ch)
        if 0x1D400 <= cp <= 0x1D7FF:
            out_chars.append(unicodedata.normalize("NFKC", ch))
        else:
            out_chars.append(ch)
    return "".join(out_chars)


_MATH_ATOM_LINE_RE = re.compile(
    r"^[0-9A-Za-z+\-−×÷=<>≤≥^_()/.,\s\u00a0]{1,24}$"
)


def _format_compact_math_lines(lines_slice: list[str]) -> str:
    """Join a compact KaTeX second-copy slice (where a trailing numeric/expr line after base is an exponent)."""
    parts = [s.replace("\u00a0", " ").strip() for s in lines_slice if s.strip()]
    if not parts:
        return ""
    acc = parts[0]
    for nxt in parts[1:]:
        # e.g. '16=2' + '4' -> '16=2^4', '1 TB=10' + '12' -> '1 TB=10^12', '−2' + 'N−1' -> '−2^(N−1)'
        if re.search(r"(?:2|10|\b[A-Za-z])$", acc) and re.match(r"^(?:[0-9]+|[A-Za-z][+\-−][0-9]+)$", nxt):
            exp = f"({nxt})" if any(op in nxt for op in ("+", "-", "−")) else nxt
            acc = f"{acc}^{exp}"
        elif nxt.startswith(("bytes", "bit", "TB", "GB", "MB", "KB", "TiB", "GiB", "MiB", "KiB")):
            acc = f"{acc} {nxt}"
        else:
            acc = f"{acc}{nxt}"
    return acc


def clean_broken_katex_artifacts(md_text: str) -> str:
    """Repair legacy innerText KaTeX double-prints (e.g. '16\\n=\\n2\\n4\\n16=2\\n4' -> '16=2^4') outside code fences."""
    if not md_text:
        return ""
    norm = _normalize_math_unicode(md_text.replace("\r\n", "\n"))
    lines = norm.split("\n")
    out: list[str] = []
    in_fence = False
    i = 0
    n = len(lines)

    def _compact_key(seq: list[str]) -> str:
        return re.sub(r"[\s\u00a0]+", "", "".join(seq))

    while i < n:
        ln = lines[i]
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            out.append(ln)
            i += 1
            continue

        if not in_fence:
            # Handle inline 'N\\nN <rest of sentence>' (e.g. '𝑁\\nN bit là gì?')
            st_cur = ln.strip()
            if (
                1 <= len(st_cur) <= 4
                and re.match(r"^[A-Za-z0-9+\-−]+$", st_cur)
                and i + 1 < n
                and lines[i + 1].lstrip().startswith(st_cur + " ")
            ):
                # Merge prefix with previous line if previous line ended mid-sentence
                merged_line = lines[i + 1].lstrip()
                if out and out[-1].strip() and not out[-1].rstrip().endswith((".", ":", "!", "?", "|", "```")):
                    out[-1] = out[-1].rstrip() + " " + merged_line
                else:
                    out.append(merged_line)
                i += 2
                continue

            # Detect vertical KaTeX token stack followed immediately by its compact duplicate
            if st_cur and len(st_cur) <= 18 and _MATH_ATOM_LINE_RE.match(st_cur):
                matched_end = -1
                replacement_formula = ""
                max_win = min(n, i + 12)
                # Also check if final line of second copy has trailing prose (e.g. '127).' or 'bytes), còn...')
                for end_j in range(i + 2, max_win + 1):
                    window = [lines[k] for k in range(i, end_j)]
                    # Allow last line in window to carry trailing punctuation/prose after the math expression
                    last_raw = window[-1]
                    m_tail = re.match(r"^([0-9A-Za-z+\-−×÷=^ \u00a0]{1,24})(.*)$", last_raw)
                    if not m_tail:
                        break
                    math_head, prose_tail = m_tail.group(1), m_tail.group(2)
                    if prose_tail and not all(_MATH_ATOM_LINE_RE.match(x.strip()) for x in window[:-1] if x.strip()):
                        break
                    test_win = window[:-1] + [math_head]
                    if not all(x.strip() and _MATH_ATOM_LINE_RE.match(x.strip()) for x in test_win):
                        if prose_tail:
                            break
                        continue
                    for split_k in range(1, len(test_win)):
                        left = test_win[:split_k]
                        right = test_win[split_k:]
                        ck_l = _compact_key(left)
                        ck_r = _compact_key(right)
                        if ck_l and ck_l == ck_r and (any(ch.isdigit() or ch in "=−+-^" for ch in ck_l) or len(ck_l) <= 4):
                            matched_end = end_j
                            replacement_formula = _format_compact_math_lines(right) + prose_tail
                            break
                    if matched_end > 0:
                        break
                    if prose_tail:
                        break

                if matched_end > 0:
                    if out and out[-1].strip() and not out[-1].rstrip().endswith((".", "!", "?", "```")):
                        sep = "" if out[-1].endswith(("(", "[")) else " "
                        out[-1] = out[-1].rstrip() + sep + replacement_formula.lstrip()
                    else:
                        out.append(replacement_formula)
                    i = matched_end
                    continue

            # Rejoin dangling punctuation/lowercase clause split onto next line by inline KaTeX (e.g. '\n, nên 4 bit...')
            st_l = ln.lstrip()
            if (
                st_l
                and out
                and out[-1].strip()
                and not out[-1].rstrip().endswith((".", "!", "?", ":", "```"))
                and (
                    st_l[0] in (",", ";", ")", "]")
                    or (re.match(r"^\s*(?:[-*•]\s*)?(?:\*\*)?Q(?:\*\*)?\s*:", out[-1]) and st_l[0].islower())
                )
            ):
                sep = "" if st_l[0] in (",", ";", ")", "]") else " "
                out[-1] = out[-1].rstrip() + sep + st_l
                i += 1
                continue

        out.append(ln)
        i += 1

    return "\n".join(out)


def extract_trailing_visual_queries(md_text: str) -> tuple[list[str], str]:
    """Recover English Wikimedia search lines right before [HOÀN_TẤT_BÀI] when HTML comments were stripped."""
    if not md_text:
        return [], md_text
    cleaned = md_text.replace("\r\n", "\n")
    marker_pos = cleaned.rfind(END_MARKER)
    if marker_pos < 0:
        marker_pos = cleaned.rfind("<!-- END_OF_LESSON -->")
    head = cleaned[:marker_pos] if marker_pos >= 0 else cleaned
    tail_marker = cleaned[marker_pos:] if marker_pos >= 0 else ""

    lines = head.rstrip().split("\n")
    found_rev: list[str] = []
    cut_idx = len(lines)

    for idx in range(len(lines) - 1, max(-1, len(lines) - 9), -1):
        s = re.sub(r"^\s*(?:[-*•]|\d+\.)\s*", "", lines[idx]).strip(" `\"'")
        if not s:
            if found_rev:
                cut_idx = idx
                break
            cut_idx = idx
            continue
        # Must look like a concise ASCII/English visual query phrase (2..12 words, no Vietnamese diacritics, no period end)
        words = s.split()
        is_ascii = all(ord(ch) < 128 for ch in s)
        looks_query = (
            is_ascii
            and 2 <= len(words) <= 12
            and len(s) <= 90
            and not s.endswith((".", "!", "?", ";", ":"))
            and not s.startswith(("#", "`", "|", "<", ">", "```"))
            and not re.match(r"^(?:Q|A)\s*:", s)
            and bool(re.search(r"[A-Za-z]{3,}", s))
        )
        if looks_query:
            found_rev.append(s)
            cut_idx = idx
        else:
            break

    if len(found_rev) >= 2:
        queries = list(reversed(found_rev))[:5]
        stripped_md = ("\n".join(lines[:cut_idx]).rstrip() + ("\n\n" + tail_marker.lstrip() if tail_marker else "")).strip()
        return queries, stripped_md
    return [], md_text


def _now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")


def atomic_write_json(path: str | Path, payload: Any) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{target.name}.", suffix=".tmp", dir=target.parent, text=True)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(payload, handle, ensure_ascii=False, indent=2)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, target)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def sanitize_mermaid_code(code: str) -> str:
    """Conservatively clean common LLM Mermaid syntax pitfalls (unquoted parens/HTML tags)."""
    cleaned = (code or "").strip()
    if not cleaned:
        return ""
    # Remove HTML tags that break Mermaid strict mode
    cleaned = re.sub(r"<br\s*/?>", " - ", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"</?(?:b|i|strong|em|span|div)[^>]*>", "", cleaned, flags=re.IGNORECASE)
    # Quote bracket labels containing parentheses if not already quoted: A[Foo (bar)] -> A["Foo (bar)"]
    def _quote_label(m: re.Match) -> str:
        node_id, inner = m.group(1), m.group(2).strip()
        if inner.startswith('"') and inner.endswith('"'):
            return m.group(0)
        if any(ch in inner for ch in ("(", ")", ":", "/", "[", "]")):
            safe = inner.replace('"', "'")
            return f'{node_id}["{safe}"]'
        return m.group(0)

    cleaned = re.sub(r"\b([A-Za-z0-9_]+)\[([^\[\]\n]+)\]", _quote_label, cleaned)
    return cleaned


def extract_sections(markdown_text: str) -> dict[str, str]:
    """Extract `[SECTION:KEY]` or `<!-- SECTION:KEY -->` blocks into a dict; falls back cleanly for freeform Markdown."""
    text = (markdown_text or "").replace(END_MARKER, "").replace("<!-- END_OF_LESSON -->", "").strip()
    matches = list(_SECTION_MARKER_RE.finditer(text))
    if not matches:
        return {"core": text} if text else {}

    sections: dict[str, str] = {}
    preamble = text[:matches[0].start()].strip()
    for idx, m in enumerate(matches):
        key = (m.group(1) or m.group(2) or "").strip().lower()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        if body:
            sections[key] = (sections[key] + "\n\n" + body) if key in sections else body
    if preamble and "summary" not in sections:
        sections["summary"] = preamble
    return sections


def extract_flashcards(text: str) -> list[dict[str, str]]:
    cards: list[dict[str, str]] = []
    cleaned = clean_broken_katex_artifacts(text or "")
    for m in _FLASHCARD_RE.finditer(cleaned):
        q = re.sub(r"\s+", " ", m.group(1)).strip()
        a = re.sub(r"\s+", " ", m.group(2)).strip()
        if q and a:
            cards.append({"q": q, "a": a})
    return cards


def _collapse_broken_glossary_paragraphs(raw_block: str) -> list[str]:
    """Join continuation lines when Gemini inserts a blank line mid-sentence inside a glossary definition."""
    lines = [ln.strip() for ln in (raw_block or "").replace("\r\n", "\n").split("\n")]
    merged: list[str] = []
    for ln in lines:
        if not ln:
            continue
        if merged and ln[0].islower() and not merged[-1].endswith((".", "!", "?")):
            merged[-1] = merged[-1].rstrip() + " " + ln
        else:
            merged.append(ln)
    return merged


def extract_glossary(text: str, fallback_full_text: str = "") -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    seen: set[str] = set()

    def _add(term: str, definition: str) -> None:
        t = re.sub(r"^\*\*|\*\*$", "", term.strip()).strip(" -*•\t")
        d = re.sub(r"\s+", " ", definition).strip()
        if not t or not d or len(t) > 85 or len(d) < 12:
            return
        if _NON_GLOSSARY_PREFIX_RE.match(t):
            return
        key = t.casefold()
        if key not in seen:
            seen.add(key)
            items.append({"term": t, "definition": d})

    if text and text.strip():
        for m in _GLOSSARY_BOLD_RE.finditer(text):
            _add(m.group(1), m.group(2))
        for ln in _collapse_broken_glossary_paragraphs(text):
            m_plain = _GLOSSARY_PLAIN_RE.match(ln)
            if m_plain:
                _add(m_plain.group(1), m_plain.group(2))

    if not items and fallback_full_text:
        # Recover glossary from tail after last Flashcard (Q: ... | A: ...) when DOM stripped section comments!
        fc_matches = list(_FLASHCARD_RE.finditer(fallback_full_text))
        tail_zone = fallback_full_text[fc_matches[-1].end():] if fc_matches else ""
        if tail_zone:
            tail_zone = tail_zone.replace(END_MARKER, "").replace("<!-- END_OF_LESSON -->", "")
            _, tail_zone = extract_trailing_visual_queries(tail_zone + f"\n{END_MARKER}")
            tail_zone = tail_zone.replace(END_MARKER, "").strip()
            for m in _GLOSSARY_BOLD_RE.finditer(tail_zone):
                _add(m.group(1), m.group(2))
            for ln in _collapse_broken_glossary_paragraphs(tail_zone):
                m_plain = _GLOSSARY_PLAIN_RE.match(ln)
                if m_plain:
                    _add(m_plain.group(1), m_plain.group(2))

    return items


def extract_visual_queries(section_text: str, fallback_keywords: list[str] | None = None) -> list[str]:
    queries: list[str] = []
    for line in (section_text or "").splitlines():
        q = re.sub(r"^\s*(?:[-*•]|\d+\.)\s*", "", line).strip(" `\"'")
        if q and len(q) >= 2 and not q.startswith(("<!--", "[SECTION:", "#")):
            queries.append(q.replace("_", " "))
    if not queries and fallback_keywords:
        queries = [str(k).replace("_", " ").strip() for k in fallback_keywords if str(k).strip()][:4]
    seen: set[str] = set()
    out: list[str] = []
    for q in queries:
        k = q.casefold()
        if k not in seen:
            seen.add(k)
            out.append(q)
    return out[:6]


def _strip_visual_queries_section(md_text: str) -> str:
    """Remove VISUAL_QUERIES metadata block (both `[SECTION:VISUAL_QUERIES]` and `<!-- SECTION:VISUAL_QUERIES -->`)."""
    s = re.sub(
        r"(?:<!--\s*SECTION:VISUAL_QUERIES\s*-->|^\s*(?:#{1,4}\s*)?(?:\*\*)?\[\s*SECTION\s*:\s*VISUAL_QUERIES\s*\](?:\*\*)?[^\n]*).*?(?=<!--\s*SECTION:|^\s*(?:#{1,4}\s*)?(?:\*\*)?\[\s*SECTION\s*:|\[HOÀN_TẤT_BÀI\]|<!--\s*END_OF_LESSON\s*-->|\Z)",
        "\n\n",
        md_text or "",
        flags=re.IGNORECASE | re.DOTALL | re.MULTILINE,
    )
    return s


def lesson_markdown_to_html(md_text: str) -> str:
    """Convert rich lesson Markdown to offline-ready HTML with `<div class="mermaid">` blocks."""
    cleaned = _strip_visual_queries_section(md_text or "")
    cleaned = cleaned.replace(END_MARKER, "").replace("<!-- END_OF_LESSON -->", "")
    mermaid_holders: dict[str, str] = {}

    def _stash_mermaid(m: re.Match) -> str:
        idx = len(mermaid_holders)
        token = f"ASKCPLMERMAIDPLACEHOLDER{idx}TOKEN"
        code = sanitize_mermaid_code(m.group(1))
        mermaid_holders[token] = f'<div class="mermaid-wrap"><div class="mermaid">{html_escape(code)}</div></div>'
        return f"\n\n{token}\n\n"

    stashed = _MERMAID_BLOCK_RE.sub(_stash_mermaid, cleaned)
    label_map: dict[str, str] = {}
    for key, _marker, label in (*SECTION_MARKERS, *LITERARY_SECTION_MARKERS, *ESOTERIC_SECTION_MARKERS):
        if key not in label_map:
            label_map[key] = label

    section_order: list[str] = []

    def _replace_section(m: re.Match) -> str:
        key = (m.group(1) or m.group(2) or "").strip().lower()
        if key == "visual_queries":
            return ""
        label = label_map.get(key) or (m.group(3) or "").strip()
        if not label:
            return "\n\n"
        token = f"ASKCPLSECH2_{len(section_order)}_{key.upper()}"
        section_order.append((token, key, label))
        return f"\n\n{token}\n\n"

    stashed = _SECTION_MARKER_RE.sub(_replace_section, stashed)

    try:
        import markdown as _md
        rendered = _md.markdown(stashed, extensions=["tables", "fenced_code"])
    except Exception:
        rendered = "<pre>" + html_escape(stashed) + "</pre>"

    for token, key, label in section_order:
        h2_html = f'<h2 class="sec-h2 sec-{html_escape(key)}" data-section="{html_escape(key)}">{html_escape(label)}</h2>'
        rendered = rendered.replace(f"<p>{token}</p>", h2_html).replace(token, h2_html)

    # Wrap literary wisdom body cleanly for Book Mode quote styling when present
    if '<h2 class="sec-h2 sec-wisdom"' in rendered:
        rendered = re.sub(
            r'(<h2 class="sec-h2 sec-wisdom"[^>]*>.*?</h2>)([\s\S]*?)(?=<h2 class="sec-h2|\Z)',
            r'\1<div class="literary-wisdom">\2</div>',
            rendered,
            count=1,
        )

    for token, html_block in mermaid_holders.items():
        rendered = rendered.replace(f"<p>{token}</p>", html_block).replace(token, html_block)
    return rendered


def parse_structured_lesson(
    raw_text: str,
    *,
    day_meta: dict[str, Any] | None = None,
    raw_html: str = "",
    provenance: dict[str, Any] | None = None,
    visual_assets: list[dict[str, Any]] | None = None,
    sources: list[dict[str, Any] | str] | None = None,
) -> dict[str, Any]:
    """Parse API or Web AI output into the Canonical Day JSON structure."""
    meta = day_meta or {}
    day_num = _parse_day_int(meta.get("day"), 1)
    title = str(meta.get("title") or meta.get("topic") or f"Day {day_num}")

    text = (raw_text or "").strip()
    if text.startswith("{") and '"lesson_markdown"' in text:
        try:
            obj = json.loads(text)
            if isinstance(obj, dict) and obj.get("lesson_markdown"):
                text = str(obj["lesson_markdown"])
        except json.JSONDecodeError:
            pass

    text = clean_broken_katex_artifacts(text)
    text = wrap_unfenced_mermaid_blocks(text)
    text = wrap_unfenced_code_blocks(text)
    sections = extract_sections(text)
    mermaid_blocks = [
        sanitize_mermaid_code(m.group(1))
        for m in _MERMAID_BLOCK_RE.finditer(text)
        if sanitize_mermaid_code(m.group(1))
    ]
    flashcards = extract_flashcards(sections.get("flashcards", "") or text)
    glossary = extract_glossary(sections.get("glossary", ""), fallback_full_text=text)
    trailing_vq: list[str] = []
    display_source_md = text
    if not sections.get("visual_queries"):
        trailing_vq, display_source_md = extract_trailing_visual_queries(text)
    fallback_kw = list((meta.get("visual_spec") or {}).get("queries") or []) + list(meta.get("keywords") or [])
    visual_queries = extract_visual_queries(
        sections.get("visual_queries", "") or "\n".join(trailing_vq),
        fallback_keywords=fallback_kw,
    )

    display_md = _strip_visual_queries_section(display_source_md).strip()
    html_body = lesson_markdown_to_html(display_md) if display_md else (raw_html or "")

    summary_text = sections.get("summary", "").strip()
    if not summary_text and sections.get("story"):
        story_plain = re.sub(r"[#*_`>]+", " ", sections["story"])
        story_plain = re.sub(r"\s+", " ", story_plain).strip()
        summary_text = story_plain[:240]
    if not summary_text:
        plain = re.sub(r"<[^>]+>", " ", html_body)
        summary_text = re.sub(r"\s+", " ", plain).strip()[:260]

    prov = {
        "backend": "unknown",
        "provider": "unknown",
        "generated_at": _now_iso(),
        "schema_version": LESSON_SCHEMA_VERSION,
        "status": "complete" if (text or raw_html) else "error",
    }
    if provenance:
        prov.update(provenance)

    rec_out = {
        "schema_version": LESSON_SCHEMA_VERSION,
        "day": day_num,
        "chapter_id": str(meta.get("chapter_id") or "ch_01"),
        "chapter_title": str(meta.get("chapter_title") or meta.get("phase") or "Chương 1"),
        "unit_id": str(meta.get("unit_id") or f"u_{day_num:04d}"),
        "unit_title": str(meta.get("unit_title") or title),
        "topic_id": str(meta.get("topic_id") or f"day_{day_num}"),
        "title": title,
        "lesson_type": str(meta.get("lesson_type") or meta.get("kind") or "concept"),
        "estimated_minutes": int(meta.get("estimated_minutes") or 45),
        "difficulty_level": int(meta.get("difficulty_level") or 2),
        "keywords": [str(k).strip() for k in (meta.get("keywords") or []) if str(k).strip()],
        "summary": summary_text[:500],
        "sections": {k: v for k, v in sections.items() if k != "visual_queries"},
        "mermaid_blocks": mermaid_blocks,
        "flashcards": flashcards,
        "glossary": glossary,
        "visual_queries": visual_queries,
        "visual_assets": list(visual_assets or []),
        "markdown": text,
        "html": html_body,
        "sources": list(sources or meta.get("source_files") or []),
        "warnings": [],
        "provenance": prov,
    }
    if meta.get("pedagogy_mode"):
        rec_out["pedagogy_mode"] = str(meta.get("pedagogy_mode")).strip()
    return rec_out


def recover_lesson_visual_metadata(day_record: dict[str, Any], day_meta: dict[str, Any] | None = None) -> bool:
    """Recover unfenced Mermaid/code blocks, broken KaTeX, sections, glossary & visual queries on saved records."""
    if not isinstance(day_record, dict):
        return False
    raw_md = str(day_record.get("markdown") or "")
    if not raw_md.strip():
        return False

    changed = False
    cleaned_md = clean_broken_katex_artifacts(raw_md)
    wrapped_md = wrap_unfenced_code_blocks(wrap_unfenced_mermaid_blocks(cleaned_md))
    if wrapped_md != raw_md:
        day_record["markdown"] = wrapped_md
        changed = True

    cur_md = day_record.get("markdown") or wrapped_md
    recovered_mermaid = [
        sanitize_mermaid_code(m.group(1))
        for m in _MERMAID_BLOCK_RE.finditer(cur_md)
        if sanitize_mermaid_code(m.group(1))
    ]
    if recovered_mermaid and recovered_mermaid != (day_record.get("mermaid_blocks") or []):
        day_record["mermaid_blocks"] = recovered_mermaid
        changed = True

    sections = extract_sections(cur_md)
    clean_secs = {k: v for k, v in sections.items() if k != "visual_queries"}
    if clean_secs and clean_secs != (day_record.get("sections") or {}):
        day_record["sections"] = clean_secs
        changed = True

    new_fc = extract_flashcards(sections.get("flashcards", "") or cur_md)
    if new_fc and new_fc != (day_record.get("flashcards") or []):
        day_record["flashcards"] = new_fc
        changed = True

    new_gloss = extract_glossary(sections.get("glossary", ""), fallback_full_text=cur_md)
    if new_gloss and new_gloss != (day_record.get("glossary") or []):
        day_record["glossary"] = new_gloss
        changed = True

    trailing_vq, stripped_for_display = extract_trailing_visual_queries(cur_md)
    meta = day_meta or {}
    fallback_kw = list((meta.get("visual_spec") or {}).get("queries") or []) + list(meta.get("keywords") or [])
    new_vq = extract_visual_queries(
        sections.get("visual_queries", "") or "\n".join(trailing_vq + list(day_record.get("visual_queries") or [])),
        fallback_keywords=fallback_kw,
    )
    if new_vq and new_vq != (day_record.get("visual_queries") or []):
        day_record["visual_queries"] = new_vq
        changed = True

    if changed and (day_record.get("provenance") or {}).get("backend") != "legacy_import":
        display_md = _strip_visual_queries_section(stripped_for_display if trailing_vq else cur_md).strip()
        day_record["html"] = lesson_markdown_to_html(display_md)

    return changed


# ─── Canonical Course Store (data/days/day_XXXX.json + session_meta.json) ───
def days_dir(out_dir: str | Path) -> Path:
    return Path(out_dir) / "data" / "days"


def state_dir(out_dir: str | Path) -> Path:
    return Path(out_dir) / "data" / "state"


def session_meta_path(out_dir: str | Path) -> Path:
    return state_dir(out_dir) / "session_meta.json"


def canonical_day_path(out_dir: str | Path, day_num: int) -> Path:
    return days_dir(out_dir) / f"day_{_parse_day_int(day_num, 1):04d}.json"


def save_canonical_day(out_dir: str | Path, day_record: dict[str, Any]) -> Path:
    """Persist 1 canonical day record and update lightweight `session_meta.json` (NO HTML in session)."""
    dnum = _parse_day_int(day_record.get("day"), 1)
    day_record["day"] = dnum
    target = canonical_day_path(out_dir, dnum)
    atomic_write_json(target, day_record)

    with _SESSION_META_LOCK:
        meta = load_session_meta(out_dir)
        prov = day_record.get("provenance") or {}
        warns = day_record.get("warnings") or []
        meta["days"][str(dnum)] = {
            "day": dnum,
            "title": day_record.get("title", f"Day {dnum}"),
            "chapter_id": day_record.get("chapter_id", ""),
            "chapter_title": day_record.get("chapter_title", ""),
            "status": prov.get("status", "complete"),
            "backend": prov.get("backend", ""),
            "provider": prov.get("provider", ""),
            "visual_count": len(day_record.get("visual_assets") or []) + len(day_record.get("mermaid_blocks") or []),
            "error_count": sum(1 for w in warns if w.get("severity") == "error"),
            "warning_count": sum(1 for w in warns if w.get("severity") == "warn"),
            "warning_codes": sorted({str(w.get("code")) for w in warns if w.get("code")}),
            "updated_at": _now_iso(),
        }
        meta["updated_at"] = _now_iso()
        atomic_write_json(session_meta_path(out_dir), meta)
    return target


def load_canonical_day(out_dir: str | Path, day_num: int) -> dict[str, Any] | None:
    p = canonical_day_path(out_dir, day_num)
    if not p.is_file():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def load_session_meta(out_dir: str | Path) -> dict[str, Any]:
    p = session_meta_path(out_dir)
    if p.is_file():
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("days"), dict):
                return data
        except (OSError, json.JSONDecodeError):
            pass
    return {"schema_version": LESSON_SCHEMA_VERSION, "updated_at": _now_iso(), "days": {}}


def list_canonical_day_numbers(out_dir: str | Path) -> list[int]:
    d = days_dir(out_dir)
    if not d.is_dir():
        return []
    nums: list[int] = []
    for fn in d.iterdir():
        m = re.match(r"^day_(\d+)\.json$", fn.name)
        if m:
            nums.append(int(m.group(1)))
    return sorted(nums)
