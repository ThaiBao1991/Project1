# -*- coding: utf-8 -*-
"""Method A: Standardize Excel workbook via win32com Excel COM and export crisp PDF."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any, Callable

from . import (
    DEFAULT_MARGINS,
    TEMPLATES_DIR,
    XL_ORIENTATION,
    XL_PAPER_SIZE,
    col_index_to_letter,
    get_page_size_in,
    get_page_size_pt,
)
from .excel_inspector import SIGN_KEYWORDS


def _ensure_exact_pdf_page_size(
    pdf_path: Path,
    paper_size: str,
    orientation: str,
    log: list[str],
) -> None:
    """Fix Windows 'Microsoft Print to PDF' silently emitting US Letter (612x792) instead of A4 (595x842)."""
    import fitz

    exp_w, exp_h = get_page_size_pt(paper_size, orientation)
    src = fitz.open(str(pdf_path))
    try:
        if len(src) == 0:
            return
        r0 = src[0].rect
        if abs(r0.width - exp_w) <= 5.0 and abs(r0.height - exp_h) <= 5.0:
            return
        tmp_path = pdf_path.with_suffix(".exact_tmp.pdf")
        dst = fitz.open()
        try:
            for pno in range(len(src)):
                sr = src[pno].rect
                dp = dst.new_page(width=exp_w, height=exp_h)
                # Keep top-left anchored at 1:1 scale so header signature frame stays aligned with bottom-left VDM coords
                dp.show_pdf_page(fitz.Rect(0, 0, sr.width, sr.height), src, pno, keep_proportion=True)
            dst.save(str(tmp_path), deflate=True)
        finally:
            dst.close()
        src.close()
        tmp_path.replace(pdf_path)
        log.append(
            f"Đã tự chuẩn lại khổ PDF từ {r0.width:.0f}×{r0.height:.0f}pt (VD: US Letter) → "
            f"{exp_w:.0f}×{exp_h:.0f}pt ({paper_size} {orientation}) để giữ chuẩn tọa độ dấu!"
        )
        return
    except Exception as exc:
        log.append(f"Lưu ý chuẩn hóa khổ PDF: {exc}")
    finally:
        try:
            if not src.is_closed:
                src.close()
        except Exception:
            pass

# Excel constants
XL_FREE_FLOATING = 3  # editAs="absolute"
XL_GROUP = 6  # msoGroup
XL_FILE_XLSX = 51  # xlOpenXMLWorkbook
XL_FIXED_FORMAT_PDF = 0


def _collect_shape_text(shape: Any) -> str:
    """Safely collect all text inside a shape or grouped shape."""
    chunks: list[str] = []
    try:
        if shape.Type == XL_GROUP:
            for i in range(1, shape.GroupItems.Count + 1):
                chunks.append(_collect_shape_text(shape.GroupItems(i)))
        else:
            got = False
            try:
                if shape.TextFrame2.HasText:
                    t = shape.TextFrame2.TextRange.Text
                    if t:
                        chunks.append(str(t))
                        got = True
            except Exception:
                pass
            if not got:
                try:
                    t = shape.TextFrame.Characters().Text
                    if t:
                        chunks.append(str(t))
                except Exception:
                    pass
    except Exception:
        pass
    return " ".join(chunks)


def _find_signature_shape(ws: Any, max_top: float = 160.0) -> Any | None:
    """Find the signature block Group/Shape near the top of a worksheet."""
    best = None
    best_score = 0
    try:
        cnt = ws.Shapes.Count
    except Exception:
        return None
    for i in range(1, cnt + 1):
        try:
            sh = ws.Shapes(i)
            if sh.Top > max_top:
                continue
            txt = _collect_shape_text(sh).lower()
            hits = sum(1 for kw in SIGN_KEYWORDS if kw in txt)
            if hits >= 2 and hits > best_score:
                best = sh
                best_score = hits
            elif hits >= 1 and best is None:
                best = sh
                best_score = hits
        except Exception:
            continue
    return best


def _remove_old_signature_shapes(ws: Any, max_top: float = 160.0) -> int:
    """Remove old signature shapes at the top of the sheet without touching body images."""
    removed = 0
    try:
        cnt = ws.Shapes.Count
    except Exception:
        return 0
    for i in range(cnt, 0, -1):
        try:
            sh = ws.Shapes(i)
            if sh.Top > max_top:
                continue
            txt = _collect_shape_text(sh).lower()
            hits = sum(1 for kw in SIGN_KEYWORDS if kw in txt)
            if hits >= 2 or (sh.Type == XL_GROUP and hits >= 1):
                sh.Delete()
                removed += 1
        except Exception:
            continue
    return removed


def _customize_group_slots(group_shape: Any, box_slots: list[dict[str, Any]] | None, log: list[str]) -> None:
    """Toggle visibility & labels of signature boxes inside pasted group WITHOUT moving/resizing other boxes."""
    if not box_slots:
        return

    slot_map = {int(s["order_no"]): s for s in box_slots}

    # Collect leaf textboxes inside the outer group with their absolute coordinates
    leaves: list[dict[str, Any]] = []
    try:
        gi_count = group_shape.GroupItems.Count
    except Exception:
        return

    for idx in range(1, gi_count + 1):
        try:
            item = group_shape.GroupItems(idx)
            if item.Type == XL_GROUP:
                continue
            leaves.append(
                {
                    "item": item,
                    "left": float(item.Left),
                    "top": float(item.Top),
                    "width": float(item.Width),
                    "height": float(item.Height),
                }
            )
        except Exception:
            continue

    if not leaves:
        return

    # Cluster leaves by horizontal center (tolerance 12 pt) -> each column is 1 signature box (title + stamp area)
    leaves.sort(key=lambda d: d["left"] + d["width"] / 2.0)
    columns: list[list[dict[str, Any]]] = []
    for lf in leaves:
        cx = lf["left"] + lf["width"] / 2.0
        if not columns or abs(cx - (columns[-1][0]["left"] + columns[-1][0]["width"] / 2.0)) > 12.0:
            columns.append([lf])
        else:
            columns[-1].append(lf)

    # Map RIGHT -> LEFT as OrderNo 0, 1, 2, ...
    columns_rtl = list(reversed(columns))
    log.append(f"Tùy biến khung ký: phát hiện {len(columns_rtl)} cột ô ký trong mẫu chuẩn.")

    for ono, col_items in enumerate(columns_rtl):
        slot = slot_map.get(ono)
        if slot is None:
            continue
        enabled = bool(slot.get("enabled", True))
        label = str(slot.get("label", "")).strip()
        # Title textbox is the upper box (smaller Top), stamp area is the lower box
        col_items.sort(key=lambda d: d["top"])

        if not enabled:
            for d in col_items:
                it = d["item"]
                try:
                    it.Line.Visible = 0
                except Exception:
                    pass
                try:
                    it.Fill.Visible = 0
                except Exception:
                    pass
                try:
                    it.TextFrame2.TextRange.Text = ""
                except Exception:
                    try:
                        it.TextFrame.Characters().Text = ""
                    except Exception:
                        pass
        else:
            for pos, d in enumerate(col_items):
                it = d["item"]
                try:
                    it.Line.Visible = -1
                    it.Line.ForeColor.RGB = 0
                    it.Line.Weight = 0.75
                except Exception:
                    pass
                try:
                    it.Fill.Visible = -1
                    it.Fill.Solid()
                    it.Fill.ForeColor.RGB = 0xFFFFFF
                except Exception:
                    pass
                if pos == 0 and label:
                    try:
                        tr = it.TextFrame2.TextRange
                        tr.Text = label
                        tr.Font.Name = "Calibri"
                        tr.Font.Size = 8
                        tr.Font.Bold = -1
                        tr.Font.Fill.ForeColor.RGB = 0
                        tr.ParagraphFormat.Alignment = 2  # msoAlignCenter
                    except Exception:
                        try:
                            it.TextFrame.Characters().Text = label
                            it.TextFrame.Characters().Font.Size = 8
                            it.TextFrame.Characters().Font.Bold = True
                        except Exception:
                            pass


def _ooxml_sheet_stats(xlsx_path: Path | None, sheet_name: str) -> tuple[int, int, int, int]:
    """Fast OOXML scan returning (merge_count, max_merge_row, max_merge_col, max_shape_row)."""
    import xml.etree.ElementTree as ET
    import zipfile

    if xlsx_path is None or not xlsx_path.exists() or xlsx_path.suffix.lower() not in (".xlsx", ".xlsm"):
        return (0, 0, 0, 0)
    merge_count = 0
    max_mr = 0
    max_mc = 0
    max_sr = 0
    try:
        ns = {
            "s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
            "xdr": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            names = set(zf.namelist())
            wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
            rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            rmap = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels_root if "Id" in rel.attrib and "Target" in rel.attrib}
            target = None
            for sh in wb_root.findall(".//s:sheet", ns):
                if sh.attrib.get("name") == sheet_name:
                    rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                    t = rmap.get(rid or "", "")
                    if t:
                        t = t.replace("\\", "/").lstrip("/")
                        target = t if t.startswith("xl/") else f"xl/{t}"
                    break
            if target and target in names:
                sroot = ET.fromstring(zf.read(target))
                merges = sroot.findall(".//s:mergeCells/s:mergeCell", ns)
                merge_count = len(merges)
                for mc in merges:
                    ref = mc.attrib.get("ref", "")
                    if ":" in ref:
                        end_ref = ref.split(":")[-1]
                        letters = "".join(ch for ch in end_ref if ch.isalpha())
                        digits = "".join(ch for ch in end_ref if ch.isdigit())
                        if digits:
                            max_mr = max(max_mr, int(digits))
                        if letters:
                            ci = 0
                            for ch in letters:
                                ci = ci * 26 + (ord(ch.upper()) - 64)
                            max_mc = max(max_mc, ci)
                # Also check worksheet drawing bottom row bounds
                base_dir, fname = target.rsplit("/", 1)
                srels_path = f"{base_dir}/_rels/{fname}.rels"
                if srels_path in names:
                    sr_root = ET.fromstring(zf.read(srels_path))
                    for rel in sr_root:
                        rt = rel.attrib.get("Target", "").replace("\\", "/")
                        if "drawing" not in rt:
                            continue
                        dr_path = rt.lstrip("/") if rt.startswith("/") else f"{base_dir}/{rt}"
                        # Normalize ..
                        parts: list[str] = []
                        for seg in dr_path.split("/"):
                            if seg in ("", "."):
                                continue
                            if seg == "..":
                                if parts:
                                    parts.pop()
                            else:
                                parts.append(seg)
                        dr_norm = "/".join(parts)
                        if dr_norm in names:
                            dr_root = ET.fromstring(zf.read(dr_norm))
                            for row_el in dr_root.findall(".//xdr:row", ns):
                                if row_el.text and row_el.text.strip().isdigit():
                                    max_sr = max(max_sr, int(row_el.text.strip()) + 1)
    except Exception:
        pass
    return (merge_count, max_mr, max_mc, max_sr)


def _find_real_used_bounds(ws: Any, ooxml_xlsx: Path | None = None, row_offset: int = 0) -> tuple[int, int]:
    """Return (last_row, last_col) that actually contain values, merges, or shapes (fast, ignores empty AutoFilter cols)."""
    last_row = 1
    last_col = 1
    try:
        ur = ws.UsedRange
        ur_rows = int(ur.Row + ur.Rows.Count - 1)
        ur_cols = int(ur.Column + ur.Columns.Count - 1)
    except Exception:
        return (1, 1)

    max_r = min(ur_rows, 5000)
    max_c = min(ur_cols, 100)
    try:
        vals = ws.Range(ws.Cells(1, 1), ws.Cells(max_r, max_c)).Value
        if vals is not None:
            if not isinstance(vals, tuple):
                vals = ((vals,),)
            for r_idx, row_vals in enumerate(vals, start=1):
                if not isinstance(row_vals, tuple):
                    row_vals = (row_vals,)
                for c_idx, v in enumerate(row_vals, start=1):
                    if v is not None and str(v).strip() != "":
                        if r_idx > last_row:
                            last_row = r_idx
                        if c_idx > last_col:
                            last_col = c_idx
    except Exception:
        last_row, last_col = ur_rows, ur_cols

    # Use instant OOXML scan for merged cells & shape bounds (avoids 308×16 slow COM loops!)
    _mcnt, max_mr, max_mc, max_sr = _ooxml_sheet_stats(ooxml_xlsx, str(ws.Name))
    if max_mr > 0:
        last_row = max(last_row, max_mr + row_offset)
    if max_mc > 0:
        last_col = max(last_col, max_mc)
    if max_sr > 0:
        last_row = max(last_row, max_sr + row_offset)

    # Small-count COM shape fallback for legacy .xls or newly added shapes
    try:
        sc = ws.Shapes.Count
        if sc <= 20:
            for i in range(1, sc + 1):
                sh = ws.Shapes(i)
                try:
                    br_cell = sh.BottomRightCell
                    br_r = int(br_cell.Row)
                    br_c = int(br_cell.Column)
                    if br_r > last_row:
                        last_row = br_r
                    if float(sh.Top) > 160.0 and br_c > last_col:
                        last_col = br_c
                except Exception:
                    pass
    except Exception:
        pass

    return (max(1, last_row), max(1, last_col))


def _count_ooxml_merges(xlsx_path: Path, sheet_name: str) -> int:
    """Fast OOXML mergeCell count for a worksheet (0 if unavailable or legacy .xls)."""
    return _ooxml_sheet_stats(xlsx_path, sheet_name)[0]


def _row_has_merge(ws: Any, row_idx: int) -> bool:
    try:
        return ws.Rows(row_idx).MergeCells is not False
    except Exception:
        return False


def _detect_complex_layout(ws: Any, xlsx_path: Path) -> tuple[bool, int, int]:
    """Return (is_complex, merge_count, body_shape_count) to protect merged/icon forms from AutoFit distortion."""
    body_shapes = 0
    try:
        cnt = ws.Shapes.Count
        if cnt > 20:
            # Avoid looping thousands of skill icons in COM; subtract at most 1 top signature group
            body_shapes = max(0, cnt - 1)
        else:
            for i in range(1, cnt + 1):
                try:
                    if float(ws.Shapes(i).Top) > 160.0:
                        body_shapes += 1
                except Exception:
                    continue
    except Exception:
        body_shapes = 0

    merge_count = _count_ooxml_merges(xlsx_path, str(ws.Name))
    is_complex = (merge_count >= 10) or (body_shapes > 5)
    return (is_complex, merge_count, body_shapes)


def _row_has_data(ws: Any, row_idx: int, max_col: int) -> bool:
    try:
        vals = ws.Range(ws.Cells(row_idx, 1), ws.Cells(row_idx, max(1, min(max_col, 60)))).Value
        if vals is None:
            return False
        if not isinstance(vals, tuple):
            return str(vals).strip() != ""
        for rv in vals:
            if isinstance(rv, tuple):
                if any(v is not None and str(v).strip() != "" for v in rv):
                    return True
            elif rv is not None and str(rv).strip() != "":
                return True
    except Exception:
        return False
    return False


def _resolve_ref_excel(target_spec: dict[str, Any], ref_xlsx_path: str | Path | None) -> Path:
    if ref_xlsx_path and Path(ref_xlsx_path).exists() and Path(ref_xlsx_path).suffix.lower() in (".xlsx", ".xlsm"):
        return Path(ref_xlsx_path).resolve()
    tpl = str(target_spec.get("template_file", "")).strip()
    if tpl:
        tp = Path(tpl)
        if tp.is_absolute() and tp.exists() and tp.suffix.lower() in (".xlsx", ".xlsm"):
            return tp.resolve()
        local_tp = TEMPLATES_DIR / tpl
        if local_tp.exists() and local_tp.suffix.lower() in (".xlsx", ".xlsm"):
            return local_tp.resolve()
    # Fallback by paper_size + orientation to official E114 Excel template
    ps = str(target_spec.get("paper_size", "A4")).upper()
    ori = str(target_spec.get("orientation", "portrait")).lower()
    code_map = {
        ("A4", "portrait"): "EDP_ESIGN_E114-005_Form.xlsx",
        ("A4", "landscape"): "EDP_ESIGN_E114-006_Form.xlsx",
        ("A3", "portrait"): "EDP_ESIGN_E114-007_Form.xlsx",
        ("A3", "landscape"): "EDP_ESIGN_E114-008_Form.xlsx",
    }
    fallback = TEMPLATES_DIR / code_map.get((ps, ori), "EDP_ESIGN_E114-005_Form.xlsx")
    if not fallback.exists():
        raise FileNotFoundError(f"Không tìm thấy file Excel mẫu chuẩn cho {ps} {ori}: {fallback}")
    return fallback.resolve()


def fix_excel_and_export_pdf(
    src_path: str | Path,
    sheet_name: str | None,
    target_spec: dict[str, Any],
    ref_xlsx_path: str | Path | None,
    box_slots: list[dict[str, Any]] | None,
    out_dir: str | Path,
    auto_fit_cols: bool = True,
    custom_suffix: str | None = None,
    progress_cb: Callable[[str], None] | None = None,
) -> dict[str, Any]:
    """Method A: Standardize Excel workbook copy + export PDF with exact VDM page setup."""
    import pythoncom
    import win32com.client

    def _emit(msg: str) -> None:
        log.append(msg)
        if progress_cb:
            progress_cb(msg)

    src = Path(src_path).resolve()
    out_root = Path(out_dir).resolve()
    out_root.mkdir(parents=True, exist_ok=True)

    doc_code = str(target_spec.get("doc_code", "CUSTOM")).strip().upper()
    suffix = custom_suffix if custom_suffix else f"_eSign_{doc_code}"
    is_legacy_xls = src.suffix.lower() == ".xls"
    out_ext = ".xlsm" if src.suffix.lower() == ".xlsm" else ".xlsx"
    out_xlsx = out_root / f"{src.stem}{suffix}{out_ext}"
    out_pdf = out_root / f"{src.stem}{suffix}.pdf"

    # Never overwrite the source file
    if out_xlsx.resolve() == src:
        out_xlsx = out_root / f"{src.stem}{suffix}_new{out_ext}"
        out_pdf = out_root / f"{src.stem}{suffix}_new.pdf"

    ref_file = _resolve_ref_excel(target_spec, ref_xlsx_path)
    log: list[str] = []
    warnings: list[str] = []

    if not is_legacy_xls:
        shutil.copy2(src, out_xlsx)
        _emit(f"Sao chép an toàn → {out_xlsx.name}")
    else:
        _emit(f"File .xls đời cũ → sẽ mở và chuyển sang {out_xlsx.name}")

    pythoncom.CoInitialize()
    excel = None
    wb_out = None
    wb_ref = None
    try:
        excel = win32com.client.DispatchEx("Excel.Application")
        excel.Visible = False
        excel.DisplayAlerts = False
        excel.AskToUpdateLinks = False
        excel.EnableEvents = False

        if is_legacy_xls:
            wb_out = excel.Workbooks.Open(str(src), UpdateLinks=0)
            wb_out.SaveAs(str(out_xlsx), FileFormat=XL_FILE_XLSX)
        else:
            wb_out = excel.Workbooks.Open(str(out_xlsx), UpdateLinks=0)

        if sheet_name and sheet_name != "(ActiveSheet)":
            ws = wb_out.Worksheets(sheet_name)
        else:
            ws = wb_out.ActiveSheet
        ws.Activate()
        _emit(f"Đang chuẩn hóa sheet: {ws.Name}")

        # 1. Standardize Normal style font -> Calibri 11
        try:
            normal_style = wb_out.Styles("Normal")
            normal_style.Font.Name = "Calibri"
            normal_style.Font.Size = 11
            _emit("Font Normal → Calibri 11")
        except Exception as exc:
            warnings.append(f"Không đổi được font Normal: {exc}")

        # 2. Remove old signature frame at top
        removed_cnt = _remove_old_signature_shapes(ws, max_top=160.0)
        if removed_cnt:
            _emit(f"Đã gỡ {removed_cnt} khung ký cũ bị lệch ở đầu trang.")

        # 3. Ensure Row 1 is free for signature frame
        row_offset = 0
        last_row, last_col = _find_real_used_bounds(ws, ooxml_xlsx=src, row_offset=0)
        if _row_has_data(ws, 1, last_col):
            ws.Rows(1).Insert()
            row_offset = 1
            last_row += 1
            _emit("Hàng 1 có dữ liệu → đã chèn thêm 1 hàng trống phía trên.")

        row1_h = float(target_spec.get("row1_height", 90.6))
        ws.Rows(1).RowHeight = row1_h

        # Collapse completely blank spacer rows 2..3 so title sits nicely right below the frame
        for spacer_r in (2, 3):
            if spacer_r < last_row and not _row_has_data(ws, spacer_r, last_col):
                try:
                    ws.Rows(spacer_r).RowHeight = 6
                except Exception:
                    pass

        # 4. Copy signature frame from reference Excel & pin at A1 (absolute)
        wb_ref = excel.Workbooks.Open(str(ref_file), UpdateLinks=0, ReadOnly=True)
        ws_ref = wb_ref.Worksheets(1)
        ref_sig = _find_signature_shape(ws_ref, max_top=160.0)
        if ref_sig is None:
            raise RuntimeError(f"Không tìm thấy khung ô ký trên sheet 1 của file mẫu: {ref_file.name}")

        ref_left = float(ref_sig.Left) if float(ref_sig.Left) <= 5.0 else 0.6
        ref_top = float(ref_sig.Top) if float(ref_sig.Top) <= 5.0 else 0.6
        ref_w = float(ref_sig.Width)
        ref_h = float(ref_sig.Height)

        import time as _time

        last_copy_err: Exception | None = None
        for _try in range(4):
            try:
                ref_sig.Copy()
                wb_out.Activate()
                ws.Activate()
                ws.Paste()
                last_copy_err = None
                break
            except Exception as exc:
                last_copy_err = exc
                _time.sleep(0.45)
        if last_copy_err is not None:
            raise RuntimeError(
                f"Không thể sao chép khung ký qua Clipboard Windows ({last_copy_err}). "
                "Vui lòng thử lại hoặc dùng Phương pháp B."
            ) from last_copy_err
        pasted = ws.Shapes(ws.Shapes.Count)
        pasted.Placement = XL_FREE_FLOATING
        pasted.Left = ref_left
        pasted.Top = ref_top
        pasted.Width = ref_w
        pasted.Height = ref_h

        _customize_group_slots(pasted, box_slots, log)

        # Re-lock outer geometry after child edits
        pasted.Placement = XL_FREE_FLOATING
        pasted.Left = ref_left
        pasted.Top = ref_top
        pasted.Width = ref_w
        pasted.Height = ref_h
        _emit(f"Đã neo khung ký chuẩn từ {ref_file.name} tại A1 ({ref_left:.1f}, {ref_top:.1f} pt, absolute).")

        # Close ref workbook before saving output
        wb_ref.Close(SaveChanges=False)
        wb_ref = None

        # 5. Recompute clean data bounds & lock Print_Area without empty AutoFilter cols
        last_row, last_col = _find_real_used_bounds(ws, ooxml_xlsx=src, row_offset=row_offset)
        pa = f"$A$1:${col_index_to_letter(last_col)}${last_row}"
        ws.PageSetup.PrintArea = pa
        try:
            ws.ResetAllPageBreaks()
        except Exception:
            pass
        _emit(f"Khóa Print_Area sạch cột trống: {pa}")

        # 6. Auto-scale columns so content fits 1 page wide at locked scale_pct (e.g., 80%)
        #    Protect complex forms (many merged cells or embedded shapes/icons) from destructive resize & AutoFit!
        paper_size = str(target_spec.get("paper_size", "A4")).upper()
        orientation = str(target_spec.get("orientation", "portrait")).lower()
        scale_pct = int(target_spec.get("scale_pct", 80))
        margins = target_spec.get("margins") or DEFAULT_MARGINS
        m_left = float(margins.get("left", 0.4))
        m_right = float(margins.get("right", 0.2))
        m_top = float(margins.get("top", 0.4))
        m_bottom = float(margins.get("bottom", 0.4))
        m_header = float(margins.get("header", 0.2))
        m_footer = float(margins.get("footer", 0.2))

        is_complex, merge_cnt, body_shape_cnt = _detect_complex_layout(ws, src)

        if auto_fit_cols and is_complex:
            msg = (
                f"Phát hiện bố cục phức tạp ({merge_cnt} ô gộp, {body_shape_cnt} hình/icon neo). "
                "Đã TỰ ĐỘNG GIỮ NGUYÊN độ rộng cột, chiều cao dòng và vị trí icon để tránh vỡ ô/chồng icon! "
                "Nếu cần ép vừa khổ nhỏ hơn (VD: A3 → A4 Dọc), hãy dùng Phương pháp B (PDF trực tiếp)."
            )
            _emit(msg)
            warnings.append(msg)
        elif auto_fit_cols and last_col >= 1:
            paper_w_in, _paper_h_in = get_page_size_in(paper_size, orientation)
            printable_pts = (paper_w_in - m_left - m_right) * 72.0
            max_excel_pts = (printable_pts / (scale_pct / 100.0)) * 0.90
            col_widths_pts = [float(ws.Columns(c).Width) for c in range(1, last_col + 1)]
            total_pts = sum(col_widths_pts)

            if total_pts > max_excel_pts and total_pts > 0:
                init_ratio = max_excel_pts / total_pts
                for _attempt in range(4):
                    col_widths_pts = [float(ws.Columns(c).Width) for c in range(1, last_col + 1)]
                    total_pts = sum(col_widths_pts)
                    if total_pts <= max_excel_pts:
                        break
                    ratio = max_excel_pts / total_pts
                    for c in range(1, last_col + 1):
                        cur_cw = float(ws.Columns(c).ColumnWidth)
                        new_cw = max(3.5, cur_cw * ratio)
                        ws.Columns(c).ColumnWidth = new_cw
                _emit(f"Tự co tỷ lệ {last_col} cột (hệ số ≈ {init_ratio:.2f}) để vừa 1 trang ngang ở {scale_pct}%.")
                if init_ratio < 0.55:
                    warnings.append(
                        f"Bảng gốc rất rộng (co {init_ratio*100:.0f}% mới vừa {paper_size} {orientation} {scale_pct}%). "
                        f"Gợi ý chuyển sang A3 Ngang (E114-008) hoặc Phương pháp B (PDF trực tiếp)."
                    )

                # WrapText & AutoFit height ONLY on non-merged data rows (NEVER touch Row 1 or merged rows!)
                try:
                    data_rng = ws.Range(ws.Cells(2, 1), ws.Cells(last_row, last_col))
                    data_rng.WrapText = True
                    skipped_merged = 0
                    for r_idx in range(2, min(last_row + 1, 500)):
                        if _row_has_merge(ws, r_idx):
                            skipped_merged += 1
                            continue
                        ws.Rows(r_idx).AutoFit()
                        rh = float(ws.Rows(r_idx).RowHeight)
                        if rh > 16.0:
                            ws.Rows(r_idx).RowHeight = min(409.0, rh + 4.0)
                    if skipped_merged:
                        _emit(f"Giữ nguyên chiều cao {skipped_merged} hàng có ô gộp để tránh cắt chữ.")
                except Exception as exc:
                    warnings.append(f"Lưu ý AutoFit chiều cao dòng: {exc}")

        # 7. Lock PageSetup in strict COM order (FitToPagesWide/Tall=False BEFORE Zoom!)
        ps = ws.PageSetup
        ps.Orientation = XL_ORIENTATION.get(orientation, 1)
        ps.PaperSize = XL_PAPER_SIZE.get(paper_size, 9)
        ps.LeftMargin = m_left * 72.0
        ps.RightMargin = m_right * 72.0
        ps.TopMargin = m_top * 72.0
        ps.BottomMargin = m_bottom * 72.0
        ps.HeaderMargin = m_header * 72.0
        ps.FooterMargin = m_footer * 72.0
        ps.CenterHorizontally = False
        ps.CenterVertically = False
        ps.FitToPagesWide = False
        ps.FitToPagesTall = False
        ps.Zoom = scale_pct
        _emit(f"Khóa PageSetup: {paper_size} {orientation}, Zoom={scale_pct}%, FitToPage=OFF.")

        # Re-confirm signature frame after column resize & PageSetup!
        pasted.Placement = XL_FREE_FLOATING
        pasted.Left = ref_left
        pasted.Top = ref_top
        pasted.Width = ref_w
        pasted.Height = ref_h

        # 8. Save new workbook and export PDF
        wb_out.Save()
        ws.ExportAsFixedFormat(XL_FIXED_FORMAT_PDF, str(out_pdf), Quality=0, IncludeDocProperties=True, IgnorePrintAreas=False)
        _ensure_exact_pdf_page_size(out_pdf, paper_size, orientation, log)
        _emit(f"Đã xuất PDF chuẩn: {out_pdf.name}")

        return {
            "xlsx_path": str(out_xlsx),
            "pdf_path": str(out_pdf),
            "warnings": warnings,
            "log": log,
        }
    finally:
        if wb_ref is not None:
            try:
                wb_ref.Close(SaveChanges=False)
            except Exception:
                pass
        if wb_out is not None:
            try:
                wb_out.Close(SaveChanges=False)
            except Exception:
                pass
        if excel is not None:
            try:
                excel.Quit()
            except Exception:
                pass
        pythoncom.CoUninitialize()
