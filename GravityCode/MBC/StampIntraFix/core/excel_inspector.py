# -*- coding: utf-8 -*-
"""Direct OOXML inspector and drift diagnostics for Excel (.xlsx/.xlsm/.xls) forms."""

from __future__ import annotations

import re
import struct
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

from . import DEFAULT_E114_LABELS, DEFAULT_MARGINS

NS = {
    "s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "pr": "http://schemas.openxmlformats.org/package/2006/relationships",
    "xdr": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
}

EMU_PER_MM = 36000.0
SIGN_KEYWORDS = (
    "phụ trách",
    "phu trach",
    "creator",
    "tổ trưởng",
    "to truong",
    "leader",
    "trưởng phòng",
    "truong phong",
    "manager",
    "giám đốc",
    "giam doc",
    "president",
    "xác nhận",
    "xác nhận",
    "xac nhan",
    "check",
    "công nhận",
    "cong nhan",
    "approval",
    "gdnm",
    "tlgđ",
)


def _normalize_zip_target(base_dir: str, target: str) -> str:
    target = target.replace("\\", "/")
    if target.startswith("/"):
        return target.lstrip("/")
    parts = [p for p in (base_dir.rstrip("/") + "/" + target).split("/") if p]
    out: list[str] = []
    for p in parts:
        if p == ".":
            continue
        if p == "..":
            if out:
                out.pop()
        else:
            out.append(p)
    return "/".join(out)


def _read_rels(zf: zipfile.ZipFile, rels_path: str) -> dict[str, str]:
    rels: dict[str, str] = {}
    if rels_path not in zf.namelist():
        return rels
    base = rels_path.rsplit("/_rels/", 1)[0]
    root = ET.fromstring(zf.read(rels_path))
    for rel in root:
        rid = rel.attrib.get("Id")
        tgt = rel.attrib.get("Target")
        if rid and tgt:
            rels[rid] = _normalize_zip_target(base, tgt)
    return rels


def _parse_devmode(blob: bytes) -> dict[str, Any]:
    info: dict[str, Any] = {"name": "", "orient": None, "paper_size": None, "dpi": None}
    try:
        if len(blob) >= 96:
            name = blob[:64].decode("utf-16le", errors="ignore").split("\x00")[0].strip()
            orient, psize, _plen, _pwid, _scale, _copies, _defsrc, dpi = struct.unpack_from("<hhhhhhhh", blob, 76)
            info = {"name": name, "orient": orient, "paper_size": psize, "dpi": dpi}
    except Exception:
        pass
    return info


def _get_shape_text(sp_elem: ET.Element) -> str:
    """Extract text from an xdr:sp element, preserving <a:br/> line breaks."""
    tx_body = sp_elem.find("xdr:txBody", NS)
    if tx_body is None:
        return ""
    lines: list[str] = []
    for p in tx_body.findall("a:p", NS):
        buf = ""
        for ch in p:
            tag = ch.tag.split("}")[-1]
            if tag == "r":
                t = ch.find("a:t", NS)
                if t is not None and t.text:
                    buf += t.text
            elif tag == "br":
                lines.append(buf.strip())
                buf = ""
        if buf.strip():
            lines.append(buf.strip())
    return "\n".join(ln for ln in lines if ln).strip()


def _is_shape_visible(sp_elem: ET.Element) -> bool:
    """Return True if shape outline is visible (no <a:noFill/> inside <a:ln>)."""
    ln = sp_elem.find("xdr:spPr/a:ln", NS)
    if ln is None:
        return False
    return ln.find("a:noFill", NS) is None


def _extract_signature_group(zf: zipfile.ZipFile, drawing_path: str | None) -> dict[str, Any]:
    empty: dict[str, Any] = {"found": False, "boxes": []}
    if not drawing_path or drawing_path not in zf.namelist():
        return empty

    root = ET.fromstring(zf.read(drawing_path))
    anchors = list(root)
    chosen_anchor = None
    chosen_grp = None
    for a in anchors:
        tag = a.tag.split("}")[-1]
        if tag not in ("twoCellAnchor", "oneCellAnchor", "absoluteAnchor"):
            continue
        sp_texts = " ".join(_get_shape_text(sp) for sp in a.findall(".//xdr:sp", NS)).lower()
        if any(kw in sp_texts for kw in SIGN_KEYWORDS):
            chosen_anchor = a
            chosen_grp = a.find("xdr:grpSp", NS)
            break

    if chosen_anchor is None:
        return empty

    fr = chosen_anchor.find("xdr:from", NS)
    to = chosen_anchor.find("xdr:to", NS)
    from_col = int(fr.find("xdr:col", NS).text) if fr is not None and fr.find("xdr:col", NS) is not None else 0
    from_col_off = int(fr.find("xdr:colOff", NS).text) if fr is not None and fr.find("xdr:colOff", NS) is not None else 0
    from_row = int(fr.find("xdr:row", NS).text) if fr is not None and fr.find("xdr:row", NS) is not None else 0
    from_row_off = int(fr.find("xdr:rowOff", NS).text) if fr is not None and fr.find("xdr:rowOff", NS) is not None else 0
    to_row = int(to.find("xdr:row", NS).text) if to is not None and to.find("xdr:row", NS) is not None else from_row

    # Collect geometry of every direct sub-group / shape in global EMU coordinates
    def _parse_xfrm(elem: ET.Element) -> tuple[float, float, float, float, float, float, float, float]:
        xf = elem.find("xdr:grpSpPr/a:xfrm", NS)
        if xf is None:
            xf = elem.find("xdr:spPr/a:xfrm", NS)
        if xf is None:
            return (0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 1.0, 1.0)
        off = xf.find("a:off", NS)
        ext = xf.find("a:ext", NS)
        choff = xf.find("a:chOff", NS)
        chext = xf.find("a:chExt", NS)
        x = float(off.attrib.get("x", 0)) if off is not None else 0.0
        y = float(off.attrib.get("y", 0)) if off is not None else 0.0
        cx = float(ext.attrib.get("cx", 1)) if ext is not None else 1.0
        cy = float(ext.attrib.get("cy", 1)) if ext is not None else 1.0
        chx = float(choff.attrib.get("x", 0)) if choff is not None else 0.0
        chy = float(choff.attrib.get("y", 0)) if choff is not None else 0.0
        chcx = float(chext.attrib.get("cx", cx or 1)) if chext is not None else (cx or 1.0)
        chcy = float(chext.attrib.get("cy", cy or 1)) if chext is not None else (cy or 1.0)
        return (x, y, cx, cy, chx, chy, chcx or 1.0, chcy or 1.0)

    def _collect_text_boxes(
        node: ET.Element,
        parent_map: tuple[float, float, float, float, float, float, float, float] | None,
        out_boxes: list[dict[str, Any]],
    ) -> None:
        tag = node.tag.split("}")[-1]
        if tag == "grpSp":
            x, y, cx, cy, chx, chy, chcx, chcy = _parse_xfrm(node)
            if parent_map is not None:
                px, py, pcx, pcy, pchx, pchy, pchcx, pchcy = parent_map
                gx = (x - pchx) * (pcx / pchcx) + px
                gy = (y - pchy) * (pcy / pchcy) + py
                gcx = cx * (pcx / pchcx)
                gcy = cy * (pcy / pchcy)
            else:
                gx, gy, gcx, gcy = x, y, cx, cy
            cur_map = (gx, gy, gcx, gcy, chx, chy, chcx, chcy)
            for child in node:
                _collect_text_boxes(child, cur_map, out_boxes)
        elif tag == "sp":
            txt = _get_shape_text(node)
            if not txt:
                return
            x, y, cx, cy, *_ = _parse_xfrm(node)
            if parent_map is not None:
                px, py, pcx, pcy, pchx, pchy, pchcx, pchcy = parent_map
                gx = (x - pchx) * (pcx / pchcx) + px
                gy = (y - pchy) * (pcy / pchcy) + py
                gcx = cx * (pcx / pchcx)
                gcy = cy * (pcy / pchcy)
            else:
                gx, gy, gcx, gcy = x, y, cx, cy
            vis = _is_shape_visible(node)
            out_boxes.append(
                {
                    "x_mm": round(gx / EMU_PER_MM, 2),
                    "y_mm": round(gy / EMU_PER_MM, 2),
                    "width_mm": round(gcx / EMU_PER_MM, 2),
                    "height_mm": round(gcy / EMU_PER_MM, 2),
                    "visible": vis,
                    "label": txt,
                }
            )

    raw_boxes: list[dict[str, Any]] = []
    if chosen_grp is not None:
        gx, gy, gcx, gcy, *_ = _parse_xfrm(chosen_grp)
        _collect_text_boxes(chosen_grp, None, raw_boxes)
    else:
        gx = gy = gcx = gcy = 0.0
        for child in chosen_anchor:
            _collect_text_boxes(child, None, raw_boxes)

    # Sort left -> right by x_mm; deduplicate overlapping invisible+visible at same center if needed
    raw_boxes.sort(key=lambda b: (b["x_mm"], 0 if b["visible"] else 1))
    # Guess right-to-left OrderNo for visible boxes (0 = rightmost)
    vis_boxes = sorted([b for b in raw_boxes if b["visible"]], key=lambda b: -b["x_mm"])
    vis_order = {id(b): idx for idx, b in enumerate(vis_boxes)}
    for idx, b in enumerate(raw_boxes):
        b["index_lr"] = idx
        b["order_no_guess"] = vis_order.get(id(b), None)

    return {
        "found": True,
        "edit_as": chosen_anchor.attrib.get("editAs", "twoCell"),
        "from_col": from_col,
        "from_col_off_mm": round(from_col_off / EMU_PER_MM, 2),
        "from_row": from_row,
        "from_row_off_mm": round(from_row_off / EMU_PER_MM, 2),
        "to_row": to_row,
        "off_x_mm": round(gx / EMU_PER_MM, 2),
        "off_y_mm": round(gy / EMU_PER_MM, 2),
        "width_mm": round(gcx / EMU_PER_MM, 2),
        "height_mm": round(gcy / EMU_PER_MM, 2),
        "visible_count": len(vis_boxes),
        "total_boxes": len(raw_boxes),
        "boxes": raw_boxes,
    }


def list_excel_sheets(xlsx_path: str | Path) -> list[dict[str, Any]]:
    """List sheets in an .xlsx/.xlsm workbook without launching Excel."""
    p = Path(xlsx_path)
    if not p.exists() or p.suffix.lower() not in (".xlsx", ".xlsm"):
        return []
    with zipfile.ZipFile(p, "r") as zf:
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = _read_rels(zf, "xl/_rels/workbook.xml.rels")
        sheets = []
        for idx, sh in enumerate(wb.findall(".//s:sheets/s:sheet", NS)):
            rid = sh.attrib.get(f"{{{NS['r']}}}id", "")
            sheets.append(
                {
                    "index": idx,
                    "name": sh.attrib.get("name", f"Sheet{idx+1}"),
                    "hidden": sh.attrib.get("state", "visible") != "visible",
                    "xml_path": rels.get(rid, f"xl/worksheets/sheet{idx+1}.xml"),
                }
            )
        return sheets


def inspect_excel(xlsx_path: str | Path, sheet_name: str | None = None) -> dict[str, Any]:
    """Inspect an Excel file's OOXML properties and signature frame geometry."""
    p = Path(xlsx_path)
    ext = p.suffix.lower()
    if ext == ".xls":
        return {
            "path": str(p),
            "is_legacy_xls": True,
            "sheets": [{"index": 0, "name": "(ActiveSheet)", "hidden": False}],
            "selected_sheet": "(ActiveSheet)",
            "paper_size": "?",
            "orientation": "?",
            "scale": None,
            "fit_to_page": False,
            "margins": dict(DEFAULT_MARGINS),
            "normal_font": {"name": "(Cần Excel COM)", "size": 0},
            "print_area": None,
            "auto_filter": None,
            "row1_height": 0.0,
            "col_count": 0,
            "total_col_width_chars": 0.0,
            "printer_info": {},
            "signature_group": {"found": False, "boxes": []},
            "warnings": ["File .xls đời cũ — sẽ tự đọc & chuyển sang .xlsx chuẩn khi xử lý qua Excel COM."],
        }

    with zipfile.ZipFile(p, "r") as zf:
        names = set(zf.namelist())
        wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
        wb_rels = _read_rels(zf, "xl/_rels/workbook.xml.rels")

        sheets: list[dict[str, Any]] = []
        for idx, sh in enumerate(wb_xml.findall(".//s:sheets/s:sheet", NS)):
            rid = sh.attrib.get(f"{{{NS['r']}}}id", "")
            sheets.append(
                {
                    "index": idx,
                    "name": sh.attrib.get("name", f"Sheet{idx+1}"),
                    "hidden": sh.attrib.get("state", "visible") != "visible",
                    "xml_path": wb_rels.get(rid, f"xl/worksheets/sheet{idx+1}.xml"),
                }
            )

        # Pick target sheet
        target_sh = None
        if sheet_name:
            for sh in sheets:
                if sh["name"] == sheet_name:
                    target_sh = sh
                    break
        if target_sh is None:
            for sh in sheets:
                if not sh["hidden"]:
                    target_sh = sh
                    break
        if target_sh is None and sheets:
            target_sh = sheets[0]

        sh_xml_path = target_sh["xml_path"] if target_sh else "xl/worksheets/sheet1.xml"
        sh_index = target_sh["index"] if target_sh else 0
        sh_name = target_sh["name"] if target_sh else "Sheet1"

        sh_root = ET.fromstring(zf.read(sh_xml_path))
        sh_dir, sh_file = sh_xml_path.rsplit("/", 1)
        sh_rels = _read_rels(zf, f"{sh_dir}/_rels/{sh_file}.rels")

        # Defined names (Print_Area, AutoFilter)
        print_area = None
        for dn in wb_xml.findall(".//s:definedName", NS):
            if dn.attrib.get("name") == "_xlnm.Print_Area":
                lsi = dn.attrib.get("localSheetId")
                if lsi is not None and lsi.isdigit() and int(lsi) == sh_index:
                    print_area = (dn.text or "").strip()

        af_elem = sh_root.find("s:autoFilter", NS)
        auto_filter = af_elem.attrib.get("ref") if af_elem is not None else None

        # PageSetup & fitToPage
        ps_pr = sh_root.find("s:sheetPr/s:pageSetUpPr", NS)
        fit_to_page = ps_pr is not None and ps_pr.attrib.get("fitToPage") in ("1", "true", "True")

        ps_elem = sh_root.find("s:pageSetup", NS)
        paper_code = ps_elem.attrib.get("paperSize", "9") if ps_elem is not None else "9"
        paper_size = "A3" if paper_code == "8" else ("A4" if paper_code == "9" else f"Code {paper_code}")
        orientation = ps_elem.attrib.get("orientation", "portrait").lower() if ps_elem is not None else "portrait"
        scale_raw = ps_elem.attrib.get("scale") if ps_elem is not None else None
        scale = int(scale_raw) if scale_raw and scale_raw.isdigit() else 100
        fit_w = ps_elem.attrib.get("fitToWidth") if ps_elem is not None else None
        fit_h = ps_elem.attrib.get("fitToHeight") if ps_elem is not None else None

        # Margins
        margins = dict(DEFAULT_MARGINS)
        mg_elem = sh_root.find("s:pageMargins", NS)
        if mg_elem is not None:
            for k in ("left", "right", "top", "bottom", "header", "footer"):
                if k in mg_elem.attrib:
                    try:
                        margins[k] = float(mg_elem.attrib[k])
                    except ValueError:
                        pass

        # Normal style font
        normal_font = {"name": "Calibri", "size": 11.0}
        if "xl/styles.xml" in names:
            st_root = ET.fromstring(zf.read("xl/styles.xml"))
            fonts = st_root.findall(".//s:fonts/s:font", NS)
            cell_style_xfs = st_root.findall(".//s:cellStyleXfs/s:xf", NS)
            normal_font_id = 0
            for cs in st_root.findall(".//s:cellStyles/s:cellStyle", NS):
                if cs.attrib.get("name") == "Normal" or cs.attrib.get("builtinId") == "0":
                    xf_id = int(cs.attrib.get("xfId", "0"))
                    if xf_id < len(cell_style_xfs):
                        normal_font_id = int(cell_style_xfs[xf_id].attrib.get("fontId", "0"))
                    break
            if normal_font_id < len(fonts):
                f_el = fonts[normal_font_id]
                n_el = f_el.find("s:name", NS)
                sz_el = f_el.find("s:sz", NS)
                normal_font = {
                    "name": n_el.attrib.get("val", "Calibri") if n_el is not None else "Calibri",
                    "size": float(sz_el.attrib.get("val", "11")) if sz_el is not None else 11.0,
                }

        # Row 1 height
        row1_height = 0.0
        for r in sh_root.findall(".//s:sheetData/s:row", NS):
            if r.attrib.get("r") == "1":
                try:
                    row1_height = float(r.attrib.get("ht", "15"))
                except ValueError:
                    row1_height = 15.0
                break

        # Column widths summary
        cols = sh_root.findall(".//s:cols/s:col", NS)
        col_count = 0
        total_w = 0.0
        for c in cols:
            cmin = int(c.attrib.get("min", "1"))
            cmax = int(c.attrib.get("max", str(cmin)))
            w = float(c.attrib.get("width", "10.0"))
            col_count = max(col_count, cmax)
            total_w += w * (cmax - cmin + 1)

        # Drawing & Printer settings linked from this sheet
        drawing_path = None
        printer_info: dict[str, Any] = {}
        for tgt in sh_rels.values():
            if "drawings/drawing" in tgt and tgt.endswith(".xml") and tgt in names:
                drawing_path = tgt
            elif "printerSettings/" in tgt and tgt.endswith(".bin") and tgt in names:
                printer_info = _parse_devmode(zf.read(tgt))

        sig_grp = _extract_signature_group(zf, drawing_path)

        # Count merged cells & drawing anchors for complex-layout protection warning
        merge_count = len(sh_root.findall(".//s:mergeCells/s:mergeCell", NS))
        body_shape_count = 0
        if drawing_path and drawing_path in names:
            try:
                dr_root = ET.fromstring(zf.read(drawing_path))
                body_shape_count = (
                    len(dr_root.findall("xdr:oneCellAnchor", NS))
                    + len(dr_root.findall("xdr:twoCellAnchor", NS))
                    + len(dr_root.findall("xdr:absoluteAnchor", NS))
                )
            except Exception:
                body_shape_count = 0

        return {
            "path": str(p),
            "is_legacy_xls": False,
            "sheets": sheets,
            "selected_sheet": sh_name,
            "selected_sheet_index": sh_index,
            "paper_size_code": paper_code,
            "paper_size": paper_size,
            "orientation": orientation,
            "scale": scale,
            "fit_to_page": fit_to_page,
            "fit_to_width": fit_w,
            "fit_to_height": fit_h,
            "margins": margins,
            "normal_font": normal_font,
            "print_area": print_area,
            "auto_filter": auto_filter,
            "row1_height": row1_height,
            "col_count": col_count,
            "total_col_width_chars": round(total_w, 1),
            "merge_count": merge_count,
            "body_shape_count": body_shape_count,
            "printer_info": printer_info,
            "signature_group": sig_grp,
            "drawing_path": drawing_path,
            "warnings": [],
        }


def extract_box_slots_from_inspection(info: dict[str, Any], num_seals: int = 8) -> list[dict[str, Any]]:
    """Build 8-slot customization list (OrderNo 0 = rightmost -> num_seals-1 = leftmost)."""
    sig = info.get("signature_group", {}) if info else {}
    vis_boxes = sorted([b for b in sig.get("boxes", []) if b.get("visible")], key=lambda b: -float(b.get("x_mm", 0)))

    # Special clean mapping: visible boxes mapped from RIGHT to LEFT starting at OrderNo 0
    slots: list[dict[str, Any]] = []
    for ono in range(max(1, num_seals)):
        if ono < len(vis_boxes):
            slots.append(
                {
                    "order_no": ono,
                    "enabled": True,
                    "label": vis_boxes[ono].get("label", DEFAULT_E114_LABELS.get(ono, f"Duyệt {ono}")),
                }
            )
        else:
            slots.append(
                {
                    "order_no": ono,
                    "enabled": len(vis_boxes) == 0,  # if no frame detected, default all enabled
                    "label": DEFAULT_E114_LABELS.get(ono, f"Duyệt {ono}"),
                }
            )
    return slots


def _fmt_margins(m: dict[str, float]) -> str:
    return f"L={m.get('left',0):.2g} R={m.get('right',0):.2g} T={m.get('top',0):.2g} B={m.get('bottom',0):.2g}"


def _orient_vn(o: str) -> str:
    return "Ngang" if (o or "").lower() == "landscape" else "Dọc"


def diagnose_against_target(src_info: dict[str, Any], target_spec: dict[str, Any]) -> list[dict[str, str]]:
    """Return list of diagnostic rows comparing current file against target eSign standard."""
    rows: list[dict[str, str]] = []
    if not src_info:
        return rows
    if src_info.get("is_legacy_xls"):
        rows.append(
            {
                "item": "Định dạng file",
                "current": ".xls (97-2003)",
                "expected": ".xlsx chuẩn",
                "status": "WARN",
                "detail": "Sẽ tự động chuyển sang .xlsx mới qua Excel COM.",
            }
        )
        return rows

    exp_scale = int(target_spec.get("scale_pct", 80))
    exp_paper = str(target_spec.get("paper_size", "A4")).upper()
    exp_orient = str(target_spec.get("orientation", "portrait")).lower()
    exp_margins = target_spec.get("margins", DEFAULT_MARGINS)

    # 1. Scaling / FitToPage
    if src_info.get("fit_to_page"):
        rows.append(
            {
                "item": "1. Tỉ lệ in (Scaling)",
                "current": f"Fit to page (nhớ {src_info.get('scale')}%)",
                "expected": f"Adjust to {exp_scale}% (TẮT Fit)",
                "status": "FAIL",
                "detail": "Nguyên nhân #1 gây lệch ô dấu giữa 2 máy!",
            }
        )
    elif int(src_info.get("scale") or 100) != exp_scale:
        rows.append(
            {
                "item": "1. Tỉ lệ in (Scaling)",
                "current": f"Adjust to {src_info.get('scale')}%",
                "expected": f"Adjust to {exp_scale}%",
                "status": "FAIL",
                "detail": "Sai % thu phóng chuẩn → tọa độ dấu bị dịch.",
            }
        )
    else:
        rows.append(
            {
                "item": "1. Tỉ lệ in (Scaling)",
                "current": f"Adjust to {src_info.get('scale')}% (Tắt Fit)",
                "expected": f"Adjust to {exp_scale}%",
                "status": "PASS",
                "detail": "Khóa cứng tỉ lệ in chuẩn.",
            }
        )

    # 2. Normal Font
    nf = src_info.get("normal_font", {})
    nf_name = str(nf.get("name", ""))
    nf_size = float(nf.get("size", 11))
    if nf_name.lower() != "calibri":
        rows.append(
            {
                "item": "2. Font mặc định Normal",
                "current": f"{nf_name} {nf_size:g}",
                "expected": "Calibri 11",
                "status": "FAIL",
                "detail": f"Font '{nf_name}' có thể thiếu trên máy khác → đổi độ rộng cột!",
            }
        )
    else:
        rows.append(
            {
                "item": "2. Font mặc định Normal",
                "current": f"{nf_name} {nf_size:g}",
                "expected": "Calibri 11",
                "status": "PASS",
                "detail": "Font chuẩn Windows.",
            }
        )

    # 3. Signature frame anchor
    sig = src_info.get("signature_group", {})
    if not sig.get("found"):
        rows.append(
            {
                "item": "3. Điểm neo khung ký",
                "current": "Chưa có khung ký",
                "expected": "Neo A1 (col=0, row=0), absolute",
                "status": "WARN",
                "detail": "Sẽ chèn mới khung ký chuẩn vào góc A1.",
            }
        )
    else:
        fc, fr = int(sig.get("from_col", 0)), int(sig.get("from_row", 0))
        to_r = int(sig.get("to_row", 0))
        ea = str(sig.get("edit_as", ""))
        off_x = float(sig.get("off_x_mm", 0))
        cur_txt = f"col={fc}, row={fr}→{to_r}, X={off_x:.1f}mm ({ea})"
        if fc != 0 or fr != 0 or off_x > 5.0 or ea != "absolute":
            rows.append(
                {
                    "item": "3. Điểm neo khung ký",
                    "current": cur_txt,
                    "expected": "col=0, row=0, X<2mm (absolute)",
                    "status": "FAIL",
                    "detail": "Khung ký không neo tại A1 → bị trượt theo độ rộng cột!",
                }
            )
        else:
            rows.append(
                {
                    "item": "3. Điểm neo khung ký",
                    "current": cur_txt,
                    "expected": "col=0, row=0, absolute",
                    "status": "PASS",
                    "detail": f"Khung neo chuẩn góc A1 ({sig.get('visible_count',0)} ô hiện).",
                }
            )

    # 4. Paper size & Orientation
    cur_p = str(src_info.get("paper_size", "?")).upper()
    cur_o = str(src_info.get("orientation", "?")).lower()
    if cur_p != exp_paper or cur_o != exp_orient:
        rows.append(
            {
                "item": "4. Khổ giấy & Hướng",
                "current": f"{cur_p} {_orient_vn(cur_o)}",
                "expected": f"{exp_paper} {_orient_vn(exp_orient)}",
                "status": "FAIL",
                "detail": "Khác khổ giấy/hướng với loại eSign đã chọn.",
            }
        )
    else:
        rows.append(
            {
                "item": "4. Khổ giấy & Hướng",
                "current": f"{cur_p} {_orient_vn(cur_o)}",
                "expected": f"{exp_paper} {_orient_vn(exp_orient)}",
                "status": "PASS",
                "detail": "Khớp khổ giấy đích.",
            }
        )

    # 5. Margins
    cur_m = src_info.get("margins", {})
    m_diff = any(abs(float(cur_m.get(k, 0)) - float(exp_margins.get(k, 0))) > 0.02 for k in ("left", "right", "top", "bottom"))
    rows.append(
        {
            "item": "5. Lề trang (Margins)",
            "current": _fmt_margins(cur_m),
            "expected": _fmt_margins(exp_margins),
            "status": "FAIL" if m_diff else "PASS",
            "detail": "Lề khác chuẩn làm dịch toàn bộ khung dấu." if m_diff else "Khớp lề chuẩn.",
        }
    )

    # 6. Print Area & AutoFilter
    pa = src_info.get("print_area")
    af = src_info.get("auto_filter")
    if not pa:
        rows.append(
            {
                "item": "6. Vùng in (Print_Area)",
                "current": f"Chưa đặt (AutoFilter: {af or 'không'})",
                "expected": "Khóa vùng dữ liệu thực",
                "status": "WARN",
                "detail": "Nên khóa Print_Area bỏ cột trống thừa.",
            }
        )
    else:
        rows.append(
            {
                "item": "6. Vùng in (Print_Area)",
                "current": pa,
                "expected": "Khóa vùng dữ liệu thực",
                "status": "PASS",
                "detail": "Đã có Print_Area.",
            }
        )

    # Extra info: saved printer
    pinfo = src_info.get("printer_info") or {}
    if pinfo.get("name"):
        rows.append(
            {
                "item": "Info: Máy in lưu kèm",
                "current": pinfo.get("name", ""),
                "expected": "(Độc lập máy in)",
                "status": "WARN",
                "detail": "Nếu máy khác thiếu A3 trên máy in mặc định dễ bị co PDF.",
            }
        )

    return rows


def build_target_spec_from_ref_excel(ref_path: str | Path, catalog_items: list[dict[str, Any]]) -> dict[str, Any]:
    """Build a target spec dict directly from a user-selected reference Excel file."""
    from .catalog import find_by_doc_code, guess_doc_code_from_filename

    info = inspect_excel(ref_path)
    guessed = guess_doc_code_from_filename(ref_path)
    matched = find_by_doc_code(guessed, catalog_items) if guessed else None

    if not matched:
        # Try matching Excel E114 standard by paper size & orientation
        ps = info.get("paper_size", "A4")
        ori = info.get("orientation", "portrait")
        for it in catalog_items:
            if it.get("file_kind") == "excel" and it.get("doc_code", "").startswith("E114-"):
                if it.get("paper_size") == ps and it.get("orientation") == ori:
                    matched = it
                    break

    spec: dict[str, Any] = {
        "doc_code": (matched or {}).get("doc_code", guessed or "CUSTOM-REF"),
        "name_vn": (matched or {}).get("name_vn", Path(ref_path).stem),
        "file_kind": "excel",
        "paper_size": info.get("paper_size", "A4") if info.get("paper_size") in ("A4", "A3") else "A4",
        "orientation": info.get("orientation", "portrait") if info.get("orientation") in ("portrait", "landscape") else "portrait",
        "scale_pct": int(info.get("scale") or 80),
        "margins": dict(info.get("margins") or DEFAULT_MARGINS),
        "row1_height": float(info.get("row1_height") or 90.6),
        "number_seal": (matched or {}).get("number_seal", max(1, int(info.get("signature_group", {}).get("visible_count") or 8))),
        "template_file": str(Path(ref_path).resolve()),
        "coords": list((matched or {}).get("coords", [])),
        "seqno_xy": list((matched or {}).get("seqno_xy", [35, 5])),
        "autonomy_xy": list((matched or {}).get("autonomy_xy", [150, 5])),
        "qr_xy": list((matched or {}).get("qr_xy", [0, 0])),
        "qr_size": list((matched or {}).get("qr_size", [30, 30])),
    }
    return spec
