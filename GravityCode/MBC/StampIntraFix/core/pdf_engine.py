# -*- coding: utf-8 -*-
"""Method B (Direct PDF standardization), Office-to-PDF export, and VDM red stamp preview."""

from __future__ import annotations

import os
import re
import statistics
import tempfile
import unicodedata
from pathlib import Path
from typing import Any

import fitz  # PyMuPDF

from . import (
    DEFAULT_MARGINS,
    FONT_ARIAL_BOLD,
    FONT_ARIAL_REG,
    STAMP_RADIUS_PT,
    get_page_size_pt,
)
from .excel_inspector import SIGN_KEYWORDS

_SIGN_KEYWORDS_COMPACT = tuple(
    re.sub(r"\s+", "", unicodedata.normalize("NFC", kw).lower())
    for kw in SIGN_KEYWORDS
)


def _is_signature_text(text: str) -> bool:
    """Return True if extracted PDF text matches any known eSign box label keyword."""
    norm = re.sub(r"\s+", "", unicodedata.normalize("NFC", text or "").lower())
    if not norm:
        return False
    return any(kw in norm for kw in _SIGN_KEYWORDS_COMPACT)


def _is_white_or_none(color: tuple[float, ...] | None) -> bool:
    if color is None:
        return True
    return all(ch >= 0.90 for ch in color)


def _is_dark_stroke(color: tuple[float, ...] | None) -> bool:
    if color is None:
        return False
    return all(ch <= 0.35 for ch in color)


def _detect_old_signature_frame(page: fitz.Page) -> dict[str, Any] | None:
    """Detect an existing top-of-page signature frame on a source PDF page.

    Returns either:
      - {"mode": "crop", "crop_top_pt": float, "sig_rect": fitz.Rect}
        when no non-signature content sits beside the old frame.
      - {"mode": "redact", "redact_rects": list[fitz.Rect], "sig_rect": fitz.Rect}
        when logos/titles share the top horizontal band with the old frame.
    Returns None if no clear signature frame is detected.
    """
    pr = page.rect
    max_y = min(200.0, pr.height * 0.30)

    # 1. Collect candidate rectangular signature cells (white/no fill, dark thin border)
    cand_rects: list[fitz.Rect] = []
    for d in page.get_drawings():
        r = d.get("rect")
        if r is None or r.y0 < 0 or r.y0 > max_y or r.y1 > max_y + 60.0:
            continue
        w = d.get("width")
        if w is None or not (0.05 <= float(w) <= 2.5):
            continue
        if not _is_dark_stroke(d.get("color")):
            continue
        if not _is_white_or_none(d.get("fill")):
            continue
        if not (20.0 <= r.width <= 125.0 and 10.0 <= r.height <= 95.0):
            continue
        items = d.get("items") or []
        if len(items) not in (1, 4):
            continue
        if items[0][0] not in ("re", "l"):
            continue
        cand_rects.append(fitz.Rect(r))

    if len(cand_rects) < 2:
        return None

    # 2. Cluster adjacent/touching candidate rectangles into connected components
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

    # 3. Pick the cluster that spans >= 2 columns horizontally and contains signature keywords
    best_cluster_rect: fitz.Rect | None = None
    best_score = 0
    for comp in clusters:
        xs = sorted(r.x0 for r in comp)
        col_count = 1
        for k in range(1, len(xs)):
            if xs[k] - xs[k - 1] > 15.0:
                col_count += 1
        if col_count < 2:
            continue
        u = fitz.Rect(comp[0])
        for r in comp[1:]:
            u |= r
        txt = page.get_text("text", clip=fitz.Rect(u.x0 - 4, u.y0 - 4, u.x1 + 4, u.y1 + 4))
        hits = sum(1 for kw in _SIGN_KEYWORDS_COMPACT if kw in re.sub(r"\s+", "", unicodedata.normalize("NFC", txt).lower()))
        if hits >= 1:
            score = hits * 100 + len(comp)
            if score > best_score:
                best_score = score
                best_cluster_rect = u

    if best_cluster_rect is None:
        return None

    # 4. Inspect ALL text blocks and images in the top band up to sig_rect.y1 + 1.0
    sig_r = best_cluster_rect
    band_y_end = sig_r.y1 + 1.0
    non_sig_exists = False
    sig_text_rects: list[fitz.Rect] = []
    next_content_y0 = pr.height

    for b in page.get_text("blocks"):
        if b[6] != 0:
            continue
        br = fitz.Rect(b[0], b[1], b[2], b[3])
        btxt = (b[4] or "").strip()
        if not btxt:
            continue
        if br.y0 < band_y_end:
            # Check line-by-line or block-level if it sits above/beside the signature box
            if br.y1 <= band_y_end + 4.0 and _is_signature_text(btxt):
                sig_text_rects.append(br)
            elif br.y0 < sig_r.y1 - 2.0:
                # Real non-signature content shares the same vertical band as old signature frame
                non_sig_exists = True
            else:
                next_content_y0 = min(next_content_y0, br.y0)
        else:
            next_content_y0 = min(next_content_y0, br.y0)

    for img in page.get_images(full=True):
        try:
            for ir in page.get_image_rects(img[0]):
                if ir.y0 < band_y_end:
                    if not sig_r.contains(ir):
                        non_sig_exists = True
                else:
                    next_content_y0 = min(next_content_y0, ir.y0)
        except Exception:
            continue

    # Also check for large non-signature drawings (e.g. table header banner) in the top band
    for d in page.get_drawings():
        r = d.get("rect")
        if r is None or r.y0 >= band_y_end:
            if r is not None:
                next_content_y0 = min(next_content_y0, r.y0)
            continue
        if r.y0 < sig_r.y1 - 2.0 and not fitz.Rect(sig_r.x0 - 3, sig_r.y0 - 3, sig_r.x1 + 3, sig_r.y1 + 3).contains(r):
            if r.width > 130.0 or not _is_white_or_none(d.get("fill")):
                non_sig_exists = True

    safe_bottom = sig_r.y1 + 1.5
    if next_content_y0 > sig_r.y1:
        safe_bottom = min(safe_bottom, next_content_y0 - 0.5)
    safe_bottom = max(sig_r.y1 + 0.3, safe_bottom)

    if not non_sig_exists and safe_bottom < pr.height - 20.0:
        return {"mode": "crop", "crop_top_pt": safe_bottom, "sig_rect": sig_r}

    # Fallback: redact only the old signature box + associated unbordered signature labels
    redact_rects = [fitz.Rect(sig_r.x0 - 1.5, sig_r.y0 - 1.5, sig_r.x1 + 1.5, safe_bottom)]
    for tr in sig_text_rects:
        redact_rects.append(fitz.Rect(tr.x0 - 1.0, tr.y0 - 1.0, tr.x1 + 1.0, min(tr.y1 + 1.0, safe_bottom)))
    return {"mode": "redact", "redact_rects": redact_rects, "sig_rect": sig_r}


def _get_font_path(bold: bool = True) -> str | None:
    cand = FONT_ARIAL_BOLD if bold else FONT_ARIAL_REG
    if os.path.exists(cand):
        return cand
    return None


def _draw_centered_multiline(
    page: fitz.Page,
    rect: fitz.Rect,
    text: str,
    fontsize: float = 7.5,
    color: tuple[float, float, float] = (0.0, 0.0, 0.0),
    bold: bool = True,
) -> None:
    """Draw Unicode Vietnamese text centered horizontally & vertically inside rect."""
    lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    if not lines:
        return
    fp = _get_font_path(bold)
    font = fitz.Font(fontfile=fp) if fp else fitz.Font("helv")
    fontname = "vdm_arialb" if (fp and bold) else ("vdm_arial" if fp else "helv")
    if fp:
        try:
            page.insert_font(fontname=fontname, fontfile=fp)
        except Exception:
            pass

    # Shrink fontsize if any line overflows width
    max_w = max(8.0, rect.width - 3.0)
    fs = fontsize
    while fs > 4.2:
        if all(font.text_length(ln, fontsize=fs) <= max_w for ln in lines):
            break
        fs -= 0.4

    line_h = fs * 1.18
    total_h = line_h * len(lines)
    y_start = rect.y0 + (rect.height - total_h) / 2.0 + fs * 0.85
    for idx, ln in enumerate(lines):
        tw = font.text_length(ln, fontsize=fs)
        x = rect.x0 + (rect.width - tw) / 2.0
        y = y_start + idx * line_h
        page.insert_text(fitz.Point(x, y), ln, fontsize=fs, fontname=fontname, color=color)


def export_office_to_pdf(
    src_path: str | Path,
    out_pdf: str | Path,
    sheet_name: str | None = None,
) -> Path:
    """Export Excel (.xlsx/.xlsm/.xls) or Word (.docx/.doc) to PDF using COM DispatchEx."""
    import pythoncom
    import win32com.client

    src = Path(src_path).resolve()
    dst = Path(out_pdf).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    ext = src.suffix.lower()

    if ext == ".pdf":
        dst.write_bytes(src.read_bytes())
        return dst

    pythoncom.CoInitialize()
    try:
        if ext in (".xlsx", ".xlsm", ".xls"):
            app = win32com.client.DispatchEx("Excel.Application")
            app.Visible = False
            app.DisplayAlerts = False
            app.AskToUpdateLinks = False
            app.EnableEvents = False
            wb = None
            try:
                wb = app.Workbooks.Open(str(src), UpdateLinks=0, ReadOnly=True)
                ws = wb.Worksheets(sheet_name) if (sheet_name and sheet_name != "(ActiveSheet)") else wb.ActiveSheet
                ws.ExportAsFixedFormat(0, str(dst), Quality=0, IncludeDocProperties=True, IgnorePrintAreas=False)
            finally:
                if wb is not None:
                    try:
                        wb.Close(SaveChanges=False)
                    except Exception:
                        pass
                try:
                    app.Quit()
                except Exception:
                    pass
        elif ext in (".docx", ".doc"):
            app = win32com.client.DispatchEx("Word.Application")
            app.Visible = False
            app.DisplayAlerts = 0
            doc = None
            try:
                doc = app.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
                # 17 = wdExportFormatPDF
                doc.ExportAsFixedFormat(str(dst), 17)
            finally:
                if doc is not None:
                    try:
                        doc.Close(SaveChanges=False)
                    except Exception:
                        pass
                try:
                    app.Quit()
                except Exception:
                    pass
        else:
            raise ValueError(f"Định dạng chưa hỗ trợ xuất PDF: {ext}")
    finally:
        pythoncom.CoUninitialize()

    if not dst.exists():
        raise RuntimeError(f"Không xuất được PDF từ {src.name}")
    return dst


def compute_box_width_pt(coords: list[dict[str, Any]]) -> float:
    """Estimate signature box width from median horizontal spacing between stamp coordinates."""
    if not coords or len(coords) < 2:
        return 57.5
    xs = sorted(set(float(c["x"]) for c in coords))
    diffs = [round(xs[i + 1] - xs[i], 2) for i in range(len(xs) - 1) if (xs[i + 1] - xs[i]) > 20]
    if not diffs:
        return 57.5
    return float(statistics.median(diffs))


def standardize_pdf_direct(
    src_path: str | Path,
    target_spec: dict[str, Any],
    box_slots: list[dict[str, Any]] | None,
    out_pdf: str | Path,
    sheet_name: str | None = None,
    crop_top_pt: float = 0.0,
    apply_pages: str = "first",
) -> dict[str, Any]:
    """Method B: Standardize any PDF/Excel/Word directly onto exact target PDF geometry with vector signature boxes."""
    src = Path(src_path).resolve()
    dst = Path(out_pdf).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)

    temp_pdf: Path | None = None
    src_doc = None
    out_doc = None
    log: list[str] = []

    try:
        if src.suffix.lower() != ".pdf":
            fd, tname = tempfile.mkstemp(prefix="vdm_esign_src_", suffix=".pdf")
            os.close(fd)
            temp_pdf = Path(tname)
            log.append(f"Xuất PDF tạm từ {src.name}...")
            export_office_to_pdf(src, temp_pdf, sheet_name=sheet_name)
            pdf_input = temp_pdf
        else:
            pdf_input = src

        dst_w, dst_h = get_page_size_pt(target_spec.get("paper_size", "A4"), target_spec.get("orientation", "portrait"))
        margins = target_spec.get("margins") or DEFAULT_MARGINS
        m_left = float(margins.get("left", 0.4)) * 72.0
        m_right = float(margins.get("right", 0.2)) * 72.0
        m_top = float(margins.get("top", 0.4)) * 72.0
        m_bottom = float(margins.get("bottom", 0.4)) * 72.0

        coords = sorted(target_spec.get("coords") or [], key=lambda c: int(c["order_no"]))
        slot_map = {int(s["order_no"]): s for s in (box_slots or [])}
        box_w = compute_box_width_pt(coords)
        stamp_h = 44.0
        title_h = 22.0

        # Identify which boxes are enabled
        visible_boxes = []
        for c in coords:
            ono = int(c["order_no"])
            slot = slot_map.get(ono)
            enabled = slot.get("enabled", True) if slot is not None else True
            label = slot.get("label", c.get("label", "")) if slot is not None else c.get("label", "")
            if enabled:
                visible_boxes.append({"order_no": ono, "x": float(c["x"]), "y": float(c["y"]), "label": label})

        # Calculate bottom edge of signature frame in fitz (top-left origin) coords
        if visible_boxes:
            header_bottom = max((dst_h - b["y"]) + stamp_h / 2.0 for b in visible_boxes) + 8.0
        else:
            header_bottom = m_top

        src_doc = fitz.open(str(pdf_input))
        out_doc = fitz.open()
        total_pages = len(src_doc)
        log.append(f"Chuẩn hóa {total_pages} trang → {target_spec.get('paper_size')} {target_spec.get('orientation')} ({dst_w:.1f}×{dst_h:.1f} pt).")

        for pno in range(total_pages):
            src_page = src_doc[pno]
            src_rect = src_page.rect
            clip = fitz.Rect(src_rect)

            draw_frame = (
                (apply_pages == "all")
                or (apply_pages == "first" and pno == 0)
                or (apply_pages == "last" and pno == total_pages - 1)
            )

            eff_crop_top = crop_top_pt
            if crop_top_pt > 0 and crop_top_pt < src_rect.height - 20:
                clip = fitz.Rect(src_rect.x0, src_rect.y0 + crop_top_pt, src_rect.x1, src_rect.y1)
            elif crop_top_pt <= 0 and draw_frame and visible_boxes:
                detected = _detect_old_signature_frame(src_page)
                if detected is not None:
                    if detected["mode"] == "crop":
                        eff_crop_top = float(detected["crop_top_pt"])
                        clip = fitz.Rect(src_rect.x0, src_rect.y0 + eff_crop_top, src_rect.x1, src_rect.y1)
                        log.append(f"Trang {pno + 1}: tự phát hiện & cắt bỏ khung ký cũ (y ≤ {eff_crop_top:.1f} pt).")
                    elif detected["mode"] == "redact":
                        for rr in detected["redact_rects"]:
                            src_page.add_redact_annot(rr, fill=(1, 1, 1))
                        src_page.apply_redactions(
                            images=fitz.PDF_REDACT_IMAGE_NONE,
                            graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,
                        )
                        log.append(f"Trang {pno + 1}: tự phát hiện & che sạch khung ký cũ (giữ nguyên logo/nội dung bên cạnh).")

            body_top = max(m_top, header_bottom) if (draw_frame and visible_boxes) else m_top
            body_rect = fitz.Rect(m_left, body_top, dst_w - m_right, dst_h - m_bottom)
            # Keep content crisp and aligned top-left within body_rect
            dst_page = out_doc.new_page(width=dst_w, height=dst_h)
            scale_x = body_rect.width / max(1.0, clip.width)
            scale_y = body_rect.height / max(1.0, clip.height)
            scale = min(scale_x, scale_y)
            placed_w = clip.width * scale
            placed_h = clip.height * scale
            place_rect = fitz.Rect(body_rect.x0, body_rect.y0, body_rect.x0 + placed_w, body_rect.y0 + placed_h)
            dst_page.show_pdf_page(place_rect, src_doc, pno, clip=clip, keep_proportion=True)

            # Draw vector signature boxes centered directly over exact VDM CoordinatesX/Y
            if draw_frame and visible_boxes:
                for b in visible_boxes:
                    cx = b["x"]
                    cy = dst_h - b["y"]
                    x0 = cx - box_w / 2.0
                    x1 = cx + box_w / 2.0
                    y_stamp_bot = cy + stamp_h / 2.0
                    y_stamp_top = cy - stamp_h / 2.0
                    y_title_top = y_stamp_top - title_h

                    title_rect = fitz.Rect(x0, y_title_top, x1, y_stamp_top)
                    stamp_rect = fitz.Rect(x0, y_stamp_top, x1, y_stamp_bot)
                    dst_page.draw_rect(title_rect, color=(0, 0, 0), fill=(1, 1, 1), width=0.75)
                    dst_page.draw_rect(stamp_rect, color=(0, 0, 0), fill=(1, 1, 1), width=0.75)
                    _draw_centered_multiline(dst_page, title_rect, b["label"], fontsize=7.0, color=(0, 0, 0), bold=True)

        out_doc.save(str(dst), deflate=True)
        log.append(f"Hoàn tất Phương pháp B: {dst.name} (đã vẽ {len(visible_boxes)} ô ký khớp 100% tọa độ VDM).")
        return {"pdf_path": str(dst), "pages": total_pages, "visible_boxes": len(visible_boxes), "log": log}
    finally:
        if out_doc is not None:
            try:
                out_doc.close()
            except Exception:
                pass
        if src_doc is not None:
            try:
                src_doc.close()
            except Exception:
                pass
        if temp_pdf is not None and temp_pdf.exists():
            try:
                temp_pdf.unlink()
            except Exception:
                pass


def render_pdf_preview_png(
    pdf_path: str | Path,
    page_index: int = 0,
    zoom: float = 1.2,
    target_spec: dict[str, Any] | None = None,
    box_slots: list[dict[str, Any]] | None = None,
    show_stamps: bool = True,
    show_qr_seq: bool = True,
) -> dict[str, Any]:
    """Render a PDF page to PNG bytes with optional simulated VDM red stamps (r=18pt) overlaid in memory."""
    doc = fitz.open(str(pdf_path))
    try:
        total_pages = len(doc)
        if total_pages == 0:
            raise ValueError("File PDF không có trang nào.")
        pidx = max(0, min(page_index, total_pages - 1))
        page = doc[pidx]
        rect = page.rect
        pw, ph = rect.width, rect.height

        # Work on a 1-page in-memory copy so we never mutate the real file
        mem = fitz.open()
        mem.insert_pdf(doc, from_page=pidx, to_page=pidx)
        mp = mem[0]

        audit_issues: list[str] = []
        in_bounds = 0
        total_checked = 0

        if target_spec:
            exp_w, exp_h = get_page_size_pt(target_spec.get("paper_size", "A4"), target_spec.get("orientation", "portrait"))
            if abs(pw - exp_w) > 12 or abs(ph - exp_h) > 12:
                audit_issues.append(f"Lệch khổ giấy: thực tế {pw:.0f}×{ph:.0f}pt ≠ chuẩn {exp_w:.0f}×{exp_h:.0f}pt")

            slot_map = {int(s["order_no"]): s for s in (box_slots or [])}
            coords = sorted(target_spec.get("coords") or [], key=lambda c: int(c["order_no"]))

            if show_stamps and coords:
                for c in coords:
                    ono = int(c["order_no"])
                    slot = slot_map.get(ono)
                    enabled = slot.get("enabled", True) if slot is not None else True
                    cx = float(c["x"])
                    cy = ph - float(c["y"])
                    total_checked += 1
                    inside = (0 <= cx <= pw) and (0 <= cy <= ph)
                    if inside:
                        in_bounds += 1
                    else:
                        audit_issues.append(f"Dấu #{ono} ({c['x']},{c['y']}) vượt ngoài trang!")

                    if enabled:
                        # Red circle mirroring EDPServlet.vdm_createSeal(r=18pt)
                        shape = mp.new_shape()
                        shape.draw_circle(fitz.Point(cx, cy), STAMP_RADIUS_PT)
                        shape.finish(color=(0.9, 0.05, 0.05), fill=(1.0, 0.92, 0.92), fill_opacity=0.25, width=1.4)
                        shape.commit()
                        _draw_centered_multiline(
                            mp,
                            fitz.Rect(cx - 17, cy - 12, cx + 17, cy + 12),
                            f"ESIGN\nHERE #{ono}",
                            fontsize=6.5,
                            color=(0.85, 0.0, 0.0),
                            bold=True,
                        )
                    else:
                        # Faint dashed outline for hidden slot so user sees spacing
                        shape = mp.new_shape()
                        shape.draw_circle(fitz.Point(cx, cy), STAMP_RADIUS_PT)
                        shape.finish(color=(0.55, 0.55, 0.55), dashes="[3 3] 0", width=0.7)
                        shape.commit()

            if show_qr_seq:
                seq_x, seq_y = target_spec.get("seqno_xy", [35, 5])
                auto_x, auto_y = target_spec.get("autonomy_xy", [150, 5])
                qr_x, qr_y = target_spec.get("qr_xy", [0, 0])
                qr_w, qr_h = target_spec.get("qr_size", [30, 30])

                # SeqNo & AutonomyCode positions (bottom-left origin -> top-left)
                for lbl, px, py, bw in (("SeqNo", seq_x, seq_y, 90), ("AutonomyCode", auto_x, auto_y, 90)):
                    ty = ph - float(py) - 12.0
                    r_box = fitz.Rect(float(px), max(2.0, ty), float(px) + bw, max(14.0, ty + 12.0))
                    sh = mp.new_shape()
                    sh.draw_rect(r_box)
                    sh.finish(color=(0.12, 0.38, 0.72), dashes="[2 2] 0", width=0.8)
                    sh.commit()
                    _draw_centered_multiline(mp, r_box, lbl, fontsize=5.8, color=(0.12, 0.38, 0.72), bold=True)

                # QR Code box
                qx = float(qr_x) if float(qr_x) > 0 else (pw - float(qr_w) - 4.0)
                qy = (ph - float(qr_y) - float(qr_h)) if float(qr_y) > 0 else 4.0
                qr_rect = fitz.Rect(qx, max(2.0, qy), qx + float(qr_w), max(2.0, qy) + float(qr_h))
                sh = mp.new_shape()
                sh.draw_rect(qr_rect)
                sh.finish(color=(0.12, 0.38, 0.72), fill=(0.88, 0.94, 1.0), fill_opacity=0.35, width=0.9)
                sh.commit()
                _draw_centered_multiline(mp, qr_rect, "QR", fontsize=7.0, color=(0.12, 0.38, 0.72), bold=True)

        pix = mp.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
        png_bytes = pix.tobytes("png")
        mem.close()

        paper_lbl = f"{pw:.0f}×{ph:.0f} pt"
        if abs(pw - 595.28) < 10 and abs(ph - 841.89) < 10:
            paper_lbl = f"A4 Dọc ({pw:.0f}×{ph:.0f} pt)"
        elif abs(pw - 841.89) < 10 and abs(ph - 595.28) < 10:
            paper_lbl = f"A4 Ngang ({pw:.0f}×{ph:.0f} pt)"
        elif abs(pw - 841.89) < 10 and abs(ph - 1190.55) < 10:
            paper_lbl = f"A3 Dọc ({pw:.0f}×{ph:.0f} pt)"
        elif abs(pw - 1190.55) < 10 and abs(ph - 841.89) < 10:
            paper_lbl = f"A3 Ngang ({pw:.0f}×{ph:.0f} pt)"

        if audit_issues:
            status = "WARN"
            audit_text = " | ".join(audit_issues)
        elif target_spec and total_checked > 0:
            status = "PASS"
            audit_text = f"Khớp chuẩn {paper_lbl} — {in_bounds}/{total_checked} vị trí dấu nằm gọn trong trang."
        else:
            status = "INFO"
            audit_text = f"Trang {pidx+1}/{total_pages} — {paper_lbl}"

        return {
            "png_bytes": png_bytes,
            "total_pages": total_pages,
            "page_index": pidx,
            "page_size_pt": (pw, ph),
            "page_size_label": paper_lbl,
            "audit_status": status,
            "audit_text": audit_text,
        }
    finally:
        doc.close()
