# -*- coding: utf-8 -*-
"""Automatic inspection and lossless vector realignment for already-signed VDM eSign PDFs.

VDM eSign (iText 5.5.7, EDPServlet.java) appends incremental content streams containing:
  1. Simple circle stamp (vdm_createSeal): red circle r=18 pt + red text (e.g. BẢO / 12953).
  2. Date circle stamp (vdm_createSeal_Date): red circle r=20 pt + 2 horizontal lines + red text.
  3. Skip diagonal slash (/ or \\): black 1 w line(s) spanning ±20 pt around (CooX, CooY).
  4. Footer metadata: SeqNo, AutonomyCode, and QR code image (30×30 pt) — kept untouched.

All shifts use PDF matrix transforms (`q 1 0 0 1 dx dy cm ... Q`) directly on the original
byte spans inside each content stream so fonts, Unicode CID text, SeqNo, and QR remain 100% lossless.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path
from typing import Any

import fitz  # PyMuPDF

from . import FONT_ARIAL_BOLD

# Regex helpers operating strictly on raw PDF bytes (safe with binary CID strings)
_NUM = rb"[+-]?(?:\d+(?:\.\d+)?|\.\d+)"

# Diagonal slash: 1 or 2 `l` segments drawn with black stroke (1 w ... m ... l ... S)
_RE_SLASH = re.compile(
    rb"(?P<prefix>(?:" + _NUM + rb"\s+w\s+)?)"
    rb"(?P<x0>" + _NUM + rb")\s+(?P<y0>" + _NUM + rb")\s+m\s+"
    rb"(?P<x1>" + _NUM + rb")\s+(?P<y1>" + _NUM + rb")\s+l\s+"
    rb"(?:(?P<x2>" + _NUM + rb")\s+(?P<y2>" + _NUM + rb")\s+l\s+)?"
    rb"S\b"
)

# Circle stamp: optional `N w`, `m` + 4 cubic Bezier `c` segments, optional red `RG`, `S`,
# optional 2 divider lines (`m l m l S`), and trailing `BT ... ET` (with optional `f`).
_RE_CIRCLE_STAMP = re.compile(
    rb"(?P<w>(?:" + _NUM + rb"\s+w\s+)?)"
    rb"(?P<mx>" + _NUM + rb")\s+(?P<my>" + _NUM + rb")\s+m\s+"
    rb"(?P<c1>" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+c\s+)"
    rb"(?P<c2>" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+c\s+)"
    rb"(?P<c3>" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+c\s+)"
    rb"(?P<c4>" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+" + _NUM + rb"\s+c\s+)"
    rb"(?P<rg>1\s+0\s+0\s+RG\s+S\b)"
    rb"(?P<divs>(?:\s+" + _NUM + rb"\s+" + _NUM + rb"\s+m\s+" + _NUM + rb"\s+" + _NUM + rb"\s+l(?:\s+" + _NUM + rb"\s+" + _NUM + rb"\s+m\s+" + _NUM + rb"\s+" + _NUM + rb"\s+l)*\s+S\b)?)"
    rb"(?P<text>(?:\s+1\s+0\s+0\s+rg\s+BT.*?ET(?:\s+f)?)?)",
    re.DOTALL,
)

# Already-applied transform wrapper (supports both pure translate and scale+translate)
_RE_SHIFT_WRAPPER = re.compile(
    rb"q\s+(" + _NUM + rb")\s+0\s+0\s+(" + _NUM + rb")\s+(" + _NUM + rb")\s+(" + _NUM + rb")\s+cm\s+"
)


def _is_white_or_none(color: tuple[float, ...] | None) -> bool:
    if color is None:
        return True
    return all(ch >= 0.90 for ch in color)


def _is_dark_stroke(color: tuple[float, ...] | None) -> bool:
    if color is None:
        return False
    return all(ch <= 0.35 for ch in color)


def _has_digital_signature(doc: fitz.Document) -> bool:
    """Detect whether the PDF contains cryptographic digital signatures (/Type /Sig or /ByteRange)."""
    try:
        for xref in range(1, doc.xref_length()):
            try:
                obj = doc.xref_object(xref, compressed=False)
            except Exception:
                continue
            if ("/Type /Sig" in obj or "/Type/Sig" in obj) and "/ByteRange" in obj:
                return True
    except Exception:
        pass
    return False


def _detect_signature_stamp_boxes(page: fitz.Page) -> list[dict[str, Any]]:
    """Detect the lower row (stamp target boxes) of the signature header frame at the top of a page.

    Returns boxes sorted LEFT -> RIGHT in PDF bottom-left coordinates:
      [{"slot_idx": int, "rect_bl": (x0, y0, x1, y1), "rect_tl": fitz.Rect, "cx": float, "cy": float,
        "w": float, "h": float, "label": str}]
    """
    pr = page.rect
    ph = pr.height
    max_y_tl = min(220.0, ph * 0.32)

    cand_rects: list[fitz.Rect] = []
    for d in page.get_drawings():
        r = d.get("rect")
        if r is None or r.y0 < 0 or r.y0 > max_y_tl or r.y1 > max_y_tl + 80.0:
            continue
        w = d.get("width")
        if w is None or not (0.05 <= float(w) <= 2.5):
            continue
        if not _is_dark_stroke(d.get("color")):
            continue
        if not _is_white_or_none(d.get("fill")):
            continue
        if not (22.0 <= r.width <= 125.0 and 12.0 <= r.height <= 95.0):
            continue
        items = d.get("items") or []
        if not items:
            continue
        # Strictly accept closed rectangles ONLY — never 1- or 2-segment diagonal slash lines!
        is_rect = (len(items) == 1 and items[0][0] == "re") or (
            len(items) >= 4 and all(it[0] == "l" for it in items)
        )
        if not is_rect:
            continue
        cand_rects.append(fitz.Rect(r))

    if len(cand_rects) < 2:
        return []

    # Cluster adjacent rectangles into connected components
    clusters: list[list[fitz.Rect]] = []
    used = [False] * len(cand_rects)
    for i in range(len(cand_rects)):
        if used[i]:
            continue
        used[i] = True
        comp = [cand_rects[i]]
        queue = [cand_rects[i]]
        while queue:
            cur = queue.pop()
            exp = fitz.Rect(cur.x0 - 8.0, cur.y0 - 6.0, cur.x1 + 8.0, cur.y1 + 6.0)
            for j in range(len(cand_rects)):
                if not used[j] and exp.intersects(cand_rects[j]):
                    used[j] = True
                    comp.append(cand_rects[j])
                    queue.append(cand_rects[j])
        clusters.append(comp)

    # Choose the cluster with the most columns (>=2) and tallest stamp-like structure
    best_comp: list[fitz.Rect] | None = None
    best_score = -1
    for comp in clusters:
        # Deduplicate overlapping rects
        uniq: list[fitz.Rect] = []
        for r in comp:
            if not any(abs(r.x0 - u.x0) < 1.5 and abs(r.y0 - u.y0) < 1.5 and abs(r.x1 - u.x1) < 1.5 and abs(r.y1 - u.y1) < 1.5 for u in uniq):
                uniq.append(r)
        xs = sorted(r.x0 for r in uniq)
        col_count = 1
        for k in range(1, len(xs)):
            if xs[k] - xs[k - 1] > 18.0:
                col_count += 1
        if col_count < 2:
            continue
        # Prefer clusters with 2 rows (title + stamp box)
        ys = sorted(r.y0 for r in uniq)
        row_count = 1
        for k in range(1, len(ys)):
            if ys[k] - ys[k - 1] > 10.0:
                row_count += 1
        score = col_count * 10 + (100 if row_count >= 2 else 0)
        if score > best_score:
            best_score = score
            best_comp = uniq

    if not best_comp:
        return []

    # Group rectangles into columns by horizontal center
    best_comp.sort(key=lambda r: (r.x0 + r.x1) / 2.0)
    cols: list[list[fitz.Rect]] = []
    for r in best_comp:
        cx = (r.x0 + r.x1) / 2.0
        if not cols or abs(cx - ((cols[-1][0].x0 + cols[-1][0].x1) / 2.0)) > 15.0:
            cols.append([r])
        else:
            cols[-1].append(r)

    boxes: list[dict[str, Any]] = []
    for idx, col_rects in enumerate(cols):
        # Lower box = larger y1 (top-left coords)
        col_rects.sort(key=lambda r: r.y1)
        stamp_r = col_rects[-1]
        title_r = col_rects[0] if len(col_rects) >= 2 else None
        label = ""
        if title_r is not None:
            raw_lbl = page.get_text("text", clip=fitz.Rect(title_r.x0 + 1, title_r.y0 + 1, title_r.x1 - 1, title_r.y1 - 1))
            label = " ".join(ln.strip() for ln in raw_lbl.splitlines() if ln.strip())
        # Convert top-left rect -> PDF bottom-left rect
        bx0 = float(stamp_r.x0)
        bx1 = float(stamp_r.x1)
        by0 = float(ph - stamp_r.y1)
        by1 = float(ph - stamp_r.y0)
        boxes.append(
            {
                "slot_idx": idx,
                "rect_tl": stamp_r,
                "rect_bl": (bx0, by0, bx1, by1),
                "cx": (bx0 + bx1) / 2.0,
                "cy": (by0 + by1) / 2.0,
                "w": bx1 - bx0,
                "h": by1 - by0,
                "label": label or f"Ô #{idx}",
            }
        )
    return boxes


def _parse_bezier_circle_bounds(mx: float, my: float, segs: list[bytes]) -> tuple[float, float, float, float]:
    """Compute bounding box (x0, y0, x1, y1) from start point + 4 cubic Bezier segments."""
    xs = [mx]
    ys = [my]
    for s in segs:
        nums = [float(x) for x in s.split()[:6]]
        # Endpoints are nums[4], nums[5]; control points also bound the circle cleanly
        xs.append(nums[4])
        ys.append(nums[5])
    return (min(xs), min(ys), max(xs), max(ys))


def _scan_parent_shift(stream: bytes, pos: int) -> tuple[float, float, float, float]:
    """Check if a byte offset is immediately preceded by `q sx 0 0 sy tx ty cm`."""
    tail = stream[max(0, pos - 96) : pos]
    m = list(_RE_SHIFT_WRAPPER.finditer(tail))
    if not m:
        return (1.0, 1.0, 0.0, 0.0)
    last = m[-1]
    if last.end() == len(tail):
        return (float(last.group(1)), float(last.group(2)), float(last.group(3)), float(last.group(4)))
    return (1.0, 1.0, 0.0, 0.0)


def _extract_red_stamp_text(page: fitz.Page, clip: fitz.Rect) -> str:
    """Extract only red-colored text spans inside a stamp circle to ignore overlapping black body text."""
    parts: list[str] = []
    try:
        td = page.get_text("dict", clip=clip)
        for blk in td.get("blocks", []):
            if blk.get("type") != 0:
                continue
            for ln in blk.get("lines", []):
                ln_parts: list[str] = []
                for sp in ln.get("spans", []):
                    col = int(sp.get("color", 0))
                    rr = (col >> 16) & 0xFF
                    gg = (col >> 8) & 0xFF
                    bb = col & 0xFF
                    if rr >= 160 and gg <= 90 and bb <= 90:
                        t = (sp.get("text") or "").strip()
                        if t:
                            ln_parts.append(t)
                if ln_parts:
                    parts.append(" ".join(ln_parts))
    except Exception:
        pass
    if parts:
        return " ".join(parts)
    # Fallback to plain clip text if color dict failed
    raw = page.get_text("text", clip=clip)
    return " ".join(ln.strip() for ln in raw.splitlines() if ln.strip())


def _extract_esign_elements(doc: fitz.Document, page: fitz.Page) -> list[dict[str, Any]]:
    """Scan page content streams byte-safely to find VDM eSign stamps and skip slashes."""
    elements: list[dict[str, Any]] = []
    ph = page.rect.height
    xrefs = page.get_contents()

    for xref in xrefs:
        try:
            raw = doc.xref_stream(xref)
        except Exception:
            continue
        if not raw or len(raw) > 80_000:
            # Main Excel/Word body stream is large and contains form content, not incremental iText overlays
            continue

        used_ranges: list[tuple[int, int]] = []

        # 1. Circle stamps (vdm_createSeal / vdm_createSeal_Date)
        for m in _RE_CIRCLE_STAMP.finditer(raw):
            mx = float(m.group("mx"))
            my = float(m.group("my"))
            x0, y0, x1, y1 = _parse_bezier_circle_bounds(
                mx, my, [m.group("c1"), m.group("c2"), m.group("c3"), m.group("c4")]
            )
            w = x1 - x0
            h = y1 - y0
            r = (w + h) / 4.0
            if not (12.0 <= r <= 32.0):
                continue
            sx, sy, tx, ty = _scan_parent_shift(raw, m.start())
            raw_cx = (x0 + x1) / 2.0
            raw_cy = (y0 + y1) / 2.0
            x0, x1 = x0 * sx + tx, x1 * sx + tx
            y0, y1 = y0 * sy + ty, y1 * sy + ty
            w = abs(x1 - x0)
            h = abs(y1 - y0)
            r = (w + h) / 4.0
            has_divs = bool((m.group("divs") or b"").strip())
            elem_kind = "stamp_date" if (has_divs or r >= 19.2) else "stamp"

            # Extract only red label text inside circle rect (ignore overlapping black title text)
            tl_rect = fitz.Rect(min(x0, x1) - 1, ph - max(y0, y1) - 1, max(x0, x1) + 1, ph - min(y0, y1) + 1)
            lbl = _extract_red_stamp_text(page, tl_rect)

            elements.append(
                {
                    "xref": xref,
                    "start": m.start(),
                    "end": m.end(),
                    "kind": elem_kind,
                    "kind_vn": "Dấu ngày" if elem_kind == "stamp_date" else "Dấu thường",
                    "raw_cx": raw_cx,
                    "raw_cy": raw_cy,
                    "cx": (x0 + x1) / 2.0,
                    "cy": (y0 + y1) / 2.0,
                    "w": w,
                    "h": h,
                    "rect_bl": (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)),
                    "radius": r,
                    "text": lbl,
                    "pre_shift": (tx, ty),
                    "pre_scale": (sx, sy),
                }
            )
            used_ranges.append((m.start(), m.end()))

        # 2. Diagonal skip slashes (/ or \)
        for m in _RE_SLASH.finditer(raw):
            if any(a <= m.start() < b or a < m.end() <= b for a, b in used_ranges):
                continue
            pts = [(float(m.group("x0")), float(m.group("y0"))), (float(m.group("x1")), float(m.group("y1")))]
            if m.group("x2") is not None and m.group("y2") is not None:
                pts.append((float(m.group("x2")), float(m.group("y2"))))
            xs = [p[0] for p in pts]
            ys = [p[1] for p in pts]
            x0, x1 = min(xs), max(xs)
            y0, y1 = min(ys), max(ys)
            w = x1 - x0
            h = y1 - y0
            # VDM skip slash is diagonal ~40×40 pt (tolerance 18..65 pt)
            if not (18.0 <= w <= 65.0 and 18.0 <= h <= 65.0):
                continue
            if abs(w - h) > 15.0:
                continue
            sx, sy, tx, ty = _scan_parent_shift(raw, m.start())
            raw_cx = (x0 + x1) / 2.0
            raw_cy = (y0 + y1) / 2.0
            x0, x1 = x0 * sx + tx, x1 * sx + tx
            y0, y1 = y0 * sy + ty, y1 * sy + ty
            w = abs(x1 - x0)
            h = abs(y1 - y0)
            elements.append(
                {
                    "xref": xref,
                    "start": m.start(),
                    "end": m.end(),
                    "kind": "slash",
                    "kind_vn": "Gạch chéo /",
                    "raw_cx": raw_cx,
                    "raw_cy": raw_cy,
                    "cx": (x0 + x1) / 2.0,
                    "cy": (y0 + y1) / 2.0,
                    "w": w,
                    "h": h,
                    "rect_bl": (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)),
                    "radius": max(w, h) / 2.0,
                    "text": "/",
                    "pre_shift": (tx, ty),
                    "pre_scale": (sx, sy),
                }
            )

    # Sort LEFT -> RIGHT by center X
    elements.sort(key=lambda e: e["cx"])
    for idx, el in enumerate(elements):
        el["index"] = idx
    return elements


def _compute_margins(rect_bl: tuple[float, float, float, float], box_bl: tuple[float, float, float, float]) -> dict[str, float]:
    ex0, ey0, ex1, ey1 = rect_bl
    bx0, by0, bx1, by1 = box_bl
    return {
        "left": ex0 - bx0,
        "right": bx1 - ex1,
        "bottom": ey0 - by0,
        "top": by1 - ey1,
    }


def _match_elements_to_boxes(
    elements: list[dict[str, Any]],
    boxes: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Pair each detected element with its target signature box and compute alignment delta."""
    if not boxes or not elements:
        for el in elements:
            el.update(
                {
                    "box_idx": None,
                    "box_label": "(Chưa tìm thấy ô)",
                    "target_cx": el["cx"],
                    "target_cy": el["cy"],
                    "dx": 0.0,
                    "dy": 0.0,
                    "status": "NO_BOX",
                    "status_vn": "CHƯA CÓ Ô",
                    "inside_now": False,
                    "margins_after": None,
                }
            )
        return elements

    # If counts match (common case: 4 stamps/slashes -> 4 boxes), match monotonically L->R
    assignments: dict[int, dict[str, Any]] = {}
    if len(elements) == len(boxes):
        for el, bx in zip(elements, boxes):
            assignments[el["index"]] = bx
    else:
        # Greedy nearest-unused box by horizontal center distance
        used_boxes: set[int] = set()
        for el in elements:
            best_bx = min(
                (b for b in boxes if b["slot_idx"] not in used_boxes),
                key=lambda b: abs(b["cx"] - el["cx"]),
                default=None,
            )
            if best_bx is None:
                best_bx = min(boxes, key=lambda b: abs(b["cx"] - el["cx"]))
            used_boxes.add(best_bx["slot_idx"])
            assignments[el["index"]] = best_bx

    for el in elements:
        bx = assignments[el["index"]]
        dx = round(bx["cx"] - el["cx"], 3)
        dy = round(bx["cy"] - el["cy"], 3)
        cur_m = _compute_margins(el["rect_bl"], bx["rect_bl"])
        inside_now = all(v >= -0.25 for v in cur_m.values())

        shifted_bl = (
            el["rect_bl"][0] + dx,
            el["rect_bl"][1] + dy,
            el["rect_bl"][2] + dx,
            el["rect_bl"][3] + dy,
        )
        after_m = _compute_margins(shifted_bl, bx["rect_bl"])
        fits_after = all(v >= -0.25 for v in after_m.values())

        if not fits_after:
            status, status_vn = "OVERFLOW", "TRÀN Ô"
        elif not inside_now or max(abs(dx), abs(dy)) > 1.5:
            status, status_vn = "DRIFT", "LỆCH"
        else:
            status, status_vn = "OK", "OK"

        el.update(
            {
                "box_idx": bx["slot_idx"],
                "box_label": bx["label"],
                "box_w": bx["w"],
                "box_h": bx["h"],
                "box_rect_bl": bx["rect_bl"],
                "target_cx": bx["cx"],
                "target_cy": bx["cy"],
                "dx": dx,
                "dy": dy,
                "status": status,
                "status_vn": status_vn,
                "inside_now": inside_now,
                "margins_now": cur_m,
                "margins_after": after_m,
            }
        )
    return elements


def inspect_signed_pdf(pdf_path: str | Path, page_index: int = 0) -> dict[str, Any]:
    """Inspect a signed VDM eSign PDF and calculate exact stamp/slash realignment offsets."""
    p = Path(pdf_path).resolve()
    if not p.exists():
        raise FileNotFoundError(f"Không tìm thấy file PDF: {p}")

    doc = fitz.open(str(p))
    try:
        total_pages = len(doc)
        if total_pages == 0:
            raise ValueError("File PDF không có trang nào.")
        pidx = max(0, min(page_index, total_pages - 1))
        page = doc[pidx]
        has_sig = _has_digital_signature(doc)
        boxes = _detect_signature_stamp_boxes(page)
        elements = _extract_esign_elements(doc, page)
        elements = _match_elements_to_boxes(elements, boxes)

        # Extract footer SeqNo if present for quick summary
        seqno = ""
        m_seq = re.search(r"\bE\d{3}-\d{3}-\d{4}-\d{4}\b", page.get_text("text"))
        if m_seq:
            seqno = m_seq.group(0)

        return {
            "pdf_path": str(p),
            "page_index": pidx,
            "total_pages": total_pages,
            "page_size_pt": (float(page.rect.width), float(page.rect.height)),
            "has_digital_sig": has_sig,
            "seqno": seqno,
            "boxes": boxes,
            "elements": elements,
        }
    finally:
        doc.close()


def _format_num(val: float) -> bytes:
    s = f"{val:.3f}".rstrip("0").rstrip(".")
    return (s if s and s != "-0" else "0").encode("ascii")


def realign_signed_pdf(
    src_pdf: str | Path,
    out_pdf: str | Path,
    page_index: int = 0,
    overrides: dict[int, dict[str, Any]] | None = None,
    keep_slash_length: bool = True,
) -> dict[str, Any]:
    """Create a new PDF with all selected VDM eSign stamps/slashes losslessly aligned into their boxes."""
    src = Path(src_pdf).resolve()
    dst = Path(out_pdf).resolve()
    if src == dst:
        dst = dst.with_name(f"{dst.stem}_CanDau{dst.suffix}")
    dst.parent.mkdir(parents=True, exist_ok=True)

    info = inspect_signed_pdf(src, page_index=page_index)
    elements = info["elements"]
    log: list[str] = []
    warnings: list[str] = []

    if info["has_digital_sig"]:
        warnings.append(
            "PDF có chữ ký số mã hóa (/Type /Sig). Chỉnh sửa stream sẽ làm mất hiệu lực chữ ký số mật mã."
        )
    if not elements:
        shutil.copy2(src, dst)
        warnings.append("Không tìm thấy dấu tròn hoặc gạch chéo / do VDM eSign tạo trong file này.")
        return {"pdf_path": str(dst), "shifted": 0, "warnings": warnings, "log": log}

    ov_map = overrides or {}
    # Group byte-span edits by xref stream
    edits_by_xref: dict[int, list[tuple[int, int, bytes, str]]] = {}
    shifted = 0

    for el in elements:
        idx = el["index"]
        ov = ov_map.get(idx, {})
        enabled = bool(ov.get("enabled", True))
        if not enabled:
            log.append(f"Bỏ qua #{idx} ({el['kind_vn']} {el['text']}).")
            continue

        dx = float(ov.get("dx", el["dx"]))
        dy = float(ov.get("dy", el["dy"]))

        # Optional shrink for diagonal slash when box is narrower than slash length
        scale = 1.0
        if not keep_slash_length and el["kind"] == "slash" and el.get("box_w") and el.get("box_h"):
            max_w = max(12.0, float(el["box_w"]) - 8.0)
            max_h = max(12.0, float(el["box_h"]) - 8.0)
            fit_scale = min(max_w / max(1.0, el["w"]), max_h / max(1.0, el["h"]))
            if fit_scale < 0.99:
                scale = round(fit_scale, 3)

        if abs(dx) < 0.05 and abs(dy) < 0.05 and abs(scale - 1.0) < 0.005:
            log.append(f"Giữ nguyên #{idx} ({el['kind_vn']} {el['text']}) — đã căn chuẩn.")
            continue

        if abs(scale - 1.0) >= 0.005:
            # Scale about raw center, then apply relative shift (works even if pre_shift wraps outside)
            rcx, rcy = el["raw_cx"], el["raw_cy"]
            ltx = dx + rcx * (1.0 - scale)
            lty = dy + rcy * (1.0 - scale)
            mat = b"q " + _format_num(scale) + b" 0 0 " + _format_num(scale) + b" " + _format_num(ltx) + b" " + _format_num(lty) + b" cm\n"
            desc = f"#{idx} {el['kind_vn']} ({el['text']}) → ({dx:+.2f}, {dy:+.2f}) pt, co {scale*100:.0f}%"
        else:
            mat = b"q 1 0 0 1 " + _format_num(dx) + b" " + _format_num(dy) + b" cm\n"
            desc = f"#{idx} {el['kind_vn']} ({el['text']}) → ({dx:+.2f}, {dy:+.2f}) pt"

        edits_by_xref.setdefault(el["xref"], []).append((el["start"], el["end"], mat, desc))
        shifted += 1

    doc = fitz.open(str(src))
    try:
        for xref, edits in edits_by_xref.items():
            raw = doc.xref_stream(xref)
            # Apply from end to start so byte offsets stay valid
            edits.sort(key=lambda t: t[0], reverse=True)
            new_raw = raw
            for start, end, mat, desc in edits:
                body = new_raw[start:end]
                new_raw = new_raw[:start] + mat + body + b"\nQ\n" + new_raw[end:]
                log.append(f"Đã dịch {desc} (xref {xref}).")
            doc.update_stream(xref, new_raw)
        doc.save(str(dst), deflate=True)
    finally:
        doc.close()

    # Re-verify output bounds
    verify = inspect_signed_pdf(dst, page_index=page_index)
    overflow_cnt = sum(1 for e in verify["elements"] if e["status"] == "OVERFLOW")
    if overflow_cnt:
        warnings.append(
            f"Còn {overflow_cnt} phần tử sát/tràn viền ô sau khi dịch. Hãy thử tắt 'Giữ nguyên độ dài /' hoặc chỉnh Δx/Δy."
        )

    log.append(f"Hoàn tất xuất file: {dst.name} ({shifted}/{len(elements)} phần tử đã căn chỉnh).")
    return {
        "pdf_path": str(dst),
        "shifted": shifted,
        "total": len(elements),
        "warnings": warnings,
        "log": log,
        "verify": verify,
    }


def render_realign_preview(
    pdf_path: str | Path,
    info: dict[str, Any] | None = None,
    page_index: int = 0,
    zoom: float = 2.0,
    crop_header: bool = True,
    show_guides: bool = True,
) -> dict[str, Any]:
    """Render a crisp PNG preview of the signed PDF with target boxes and drift arrows overlaid."""
    if info is None:
        info = inspect_signed_pdf(pdf_path, page_index=page_index)

    doc = fitz.open(str(pdf_path))
    try:
        pidx = max(0, min(page_index, len(doc) - 1))
        mem = fitz.open()
        mem.insert_pdf(doc, from_page=pidx, to_page=pidx)
        mp = mem[0]
        ph = mp.rect.height
        pw = mp.rect.width

        boxes = info.get("boxes") or []
        elements = info.get("elements") or []

        if show_guides:
            # Draw target stamp boxes in blue dashed outline
            for bx in boxes:
                sh = mp.new_shape()
                sh.draw_rect(bx["rect_tl"])
                sh.finish(color=(0.08, 0.38, 0.78), dashes="[2 2] 0", width=0.9)
                sh.commit()
            # Draw shift arrows from current center -> target center
            for el in elements:
                cx_tl = el["cx"]
                cy_tl = ph - el["cy"]
                tx_tl = el["target_cx"]
                ty_tl = ph - el["target_cy"]
                dist = ((tx_tl - cx_tl) ** 2 + (ty_tl - cy_tl) ** 2) ** 0.5
                col = (0.10, 0.58, 0.25) if el["status"] == "OK" else (0.85, 0.12, 0.12)
                sh = mp.new_shape()
                sh.draw_circle(fitz.Point(cx_tl, cy_tl), 2.2)
                sh.finish(color=col, fill=col, width=0.8)
                sh.commit()
                if dist > 1.0:
                    sh2 = mp.new_shape()
                    sh2.draw_line(fitz.Point(cx_tl, cy_tl), fitz.Point(tx_tl, ty_tl))
                    sh2.finish(color=(0.08, 0.55, 0.25), width=1.1)
                    sh2.commit()
                    sh3 = mp.new_shape()
                    sh3.draw_circle(fitz.Point(tx_tl, ty_tl), 2.2)
                    sh3.finish(color=(0.08, 0.55, 0.25), fill=(0.08, 0.55, 0.25), width=0.8)
                    sh3.commit()

        clip = None
        if crop_header and (boxes or elements):
            rects = [b["rect_tl"] for b in boxes]
            for el in elements:
                bx0, by0, bx1, by1 = el["rect_bl"]
                rects.append(fitz.Rect(bx0, ph - by1, bx1, ph - by0))
            u = fitz.Rect(rects[0])
            for r in rects[1:]:
                u |= r
            clip = fitz.Rect(
                max(0.0, u.x0 - 45.0),
                max(0.0, u.y0 - 40.0),
                min(pw, u.x1 + 45.0),
                min(ph, u.y1 + 42.0),
            )

        pix = mp.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip, alpha=False)
        png_bytes = pix.tobytes("png")
        mem.close()

        drift_cnt = sum(1 for e in elements if e["status"] in ("DRIFT", "OVERFLOW"))
        return {
            "png_bytes": png_bytes,
            "width": pix.width,
            "height": pix.height,
            "summary": (
                f"Ô ký: {len(boxes)} | Dấu/Gạch tìm thấy: {len(elements)} | "
                f"Cần căn chỉnh: {drift_cnt}"
                + (f" | Mã đơn: {info['seqno']}" if info.get("seqno") else "")
            ),
        }
    finally:
        doc.close()
