# -*- coding: utf-8 -*-
"""Catalog manager for VDM eSign document types and stamp coordinates."""

from __future__ import annotations

import json
import os
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

from . import CATALOG_PATH, DEFAULT_E114_LABELS, DEFAULT_MARGINS, TEMPLATES_DIR

DOC_CODE_RE = re.compile(r"\b(E[A-Z0-9]{2,4}-\d{3})\b", re.IGNORECASE)

_SS_NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def classify_item(doc_code: str, name_vn: str, file_resource: str, file_name: str) -> tuple[str, str]:
    """Return (file_kind, category) for a catalog entry."""
    probe = f"{file_resource} {file_name}".lower()
    if ".xlsx" in probe or ".xlsm" in probe or ".xls" in probe:
        file_kind = "excel"
    elif ".docx" in probe or ".doc" in probe:
        file_kind = "word"
    elif ".pptx" in probe or ".ppt" in probe:
        file_kind = "ppt"
    else:
        file_kind = "other"

    code_u = doc_code.upper()
    if code_u.startswith("E114-") and file_kind == "excel":
        cat = "Excel chuẩn E114"
    elif code_u.startswith("E114-") and file_kind == "word":
        cat = "Word chuẩn E114"
    elif file_kind == "ppt":
        cat = "PowerPoint"
    else:
        cat = "Biểu mẫu phòng ban"
    return file_kind, cat


def read_excel_template_setup(xlsx_path: Path) -> dict[str, Any]:
    """Read paper_size, orientation, scale_pct, margins, row1_height directly from an .xlsx template."""
    result: dict[str, Any] = {
        "paper_size": "A4",
        "orientation": "portrait",
        "scale_pct": 80,
        "margins": dict(DEFAULT_MARGINS),
        "row1_height": 90.6,
    }
    if not xlsx_path.exists() or xlsx_path.suffix.lower() not in (".xlsx", ".xlsm"):
        return result
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            if "xl/worksheets/sheet1.xml" not in zf.namelist():
                return result
            root = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
            ps = root.find("s:pageSetup", _SS_NS)
            if ps is not None:
                paper_code = ps.attrib.get("paperSize", "9")
                result["paper_size"] = "A3" if paper_code == "8" else "A4"
                result["orientation"] = ps.attrib.get("orientation", "portrait").lower()
                scale_val = ps.attrib.get("scale")
                if scale_val and scale_val.isdigit():
                    result["scale_pct"] = int(scale_val)
            mg = root.find("s:pageMargins", _SS_NS)
            if mg is not None:
                for k in ("left", "right", "top", "bottom", "header", "footer"):
                    if k in mg.attrib:
                        try:
                            result["margins"][k] = float(mg.attrib[k])
                        except ValueError:
                            pass
            rows = root.findall(".//s:sheetData/s:row", _SS_NS)
            for r in rows:
                if r.attrib.get("r") == "1" and "ht" in r.attrib:
                    try:
                        result["row1_height"] = float(r.attrib["ht"])
                    except ValueError:
                        pass
                    break
    except Exception:
        pass
    return result


def infer_paper_and_orient(
    doc_code: str,
    name_vn: str,
    file_kind: str,
    coords: list[dict[str, Any]],
    template_path: Path | None,
) -> dict[str, Any]:
    """Infer paper_size, orientation, scale_pct, margins, row1_height for any VDM eSign form."""
    if file_kind == "excel" and template_path and template_path.exists():
        return read_excel_template_setup(template_path)

    res: dict[str, Any] = {
        "paper_size": "A4",
        "orientation": "portrait",
        "scale_pct": 80,
        "margins": dict(DEFAULT_MARGINS),
        "row1_height": 90.6,
    }
    text = f"{doc_code} {name_vn}".lower()
    if "a3" in text:
        res["paper_size"] = "A3"
    elif "a4" in text:
        res["paper_size"] = "A4"
    if "ngang" in text or "landscape" in text or file_kind == "ppt":
        res["orientation"] = "landscape"
    elif "dọc" in text or "doc" in text or "portrait" in text:
        res["orientation"] = "portrait"
    elif coords:
        max_x = max(float(c.get("x", 0)) for c in coords)
        max_y = max(float(c.get("y", 0)) for c in coords)
        if max_y > 850:
            res["paper_size"] = "A3"
            res["orientation"] = "portrait"
        elif max_x > 850:
            res["paper_size"] = "A3"
            res["orientation"] = "landscape"
        elif max_x > 600:
            res["paper_size"] = "A4"
            res["orientation"] = "landscape"
    return res


def match_template_file(doc_code: str, file_resource: str, file_name: str) -> str:
    """Find matching template filename inside TEMPLATES_DIR."""
    candidates = []
    if file_resource:
        candidates.append(os.path.basename(file_resource.replace("//", "/").replace("\\", "/")))
    if file_name:
        candidates.append(os.path.basename(file_name.replace("//", "/").replace("\\", "/")))
    candidates.append(f"EDP_ESIGN_{doc_code}_Form.xlsx")
    candidates.append(f"EDP_ESIGN_{doc_code}_Form.docx")
    candidates.append(f"EDP_ESIGN_{doc_code}_Form.pptx")

    existing = {p.name.lower(): p.name for p in TEMPLATES_DIR.iterdir() if p.is_file()} if TEMPLATES_DIR.exists() else {}
    for cand in candidates:
        if not cand or cand in ("0",):
            continue
        if cand.lower() in existing:
            return existing[cand.lower()]
    # Fallback by DocCode substring
    code_l = doc_code.lower()
    for low_name, real_name in sorted(existing.items()):
        if code_l in low_name and "_v1" not in low_name:
            return real_name
    return ""


def build_default_coords_labels(coords: list[dict[str, Any]], doc_code: str) -> list[dict[str, Any]]:
    """Attach sensible default labels to coordinate entries."""
    out = []
    is_e114_8 = doc_code.upper().startswith("E114-") and len(coords) >= 6
    for c in sorted(coords, key=lambda x: int(x["order_no"])):
        ono = int(c["order_no"])
        lbl = c.get("label")
        if not lbl:
            if is_e114_8 and ono in DEFAULT_E114_LABELS:
                lbl = DEFAULT_E114_LABELS[ono]
            elif ono == 0:
                lbl = "Phụ trách\nCreator"
            else:
                lbl = f"Duyệt {ono}\nCheck {ono}"
        out.append(
            {
                "order_no": ono,
                "x": int(float(c["x"])),
                "y": int(float(c["y"])),
                "label": lbl,
            }
        )
    return out


def load_catalog(path: Path | None = None) -> list[dict[str, Any]]:
    """Load catalog JSON list from disk."""
    p = path or CATALOG_PATH
    if not p.exists():
        return []
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict) and "items" in data:
        return list(data["items"])
    if isinstance(data, list):
        return data
    return []


def save_catalog(items: list[dict[str, Any]], path: Path | None = None) -> Path:
    """Save catalog JSON list to disk (UTF-8 No BOM)."""
    p = path or CATALOG_PATH
    p.parent.mkdir(parents=True, exist_ok=True)
    items_sorted = sorted(items, key=lambda x: str(x.get("doc_code", "")).upper())
    payload = {
        "schema_version": 1,
        "source": "imdb_vdm.dbo.VDM_EDP_ESIGN_DocumentList & VDM_EDP_ESIGN_Coordinates",
        "count": len(items_sorted),
        "items": items_sorted,
    }
    with open(p, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    return p


def find_by_doc_code(doc_code: str, items: list[dict[str, Any]] | None = None) -> dict[str, Any] | None:
    if not doc_code:
        return None
    target = doc_code.strip().upper()
    pool = items if items is not None else load_catalog()
    for it in pool:
        if str(it.get("doc_code", "")).upper() == target:
            return it
    return None


def guess_doc_code_from_filename(path_or_name: str | Path) -> str | None:
    name = Path(path_or_name).name
    m = DOC_CODE_RE.search(name)
    if m:
        return m.group(1).upper()
    return None


def add_or_update_item(item: dict[str, Any], path: Path | None = None) -> list[dict[str, Any]]:
    items = load_catalog(path)
    code_u = str(item.get("doc_code", "")).strip().upper()
    if not code_u:
        raise ValueError("Mã DocCode không được để trống.")
    item["doc_code"] = code_u
    updated = False
    for idx, existing in enumerate(items):
        if str(existing.get("doc_code", "")).upper() == code_u:
            items[idx] = item
            updated = True
            break
    if not updated:
        items.append(item)
    save_catalog(items, path)
    return items


def delete_item(doc_code: str, path: Path | None = None) -> list[dict[str, Any]]:
    code_u = doc_code.strip().upper()
    items = [it for it in load_catalog(path) if str(it.get("doc_code", "")).upper() != code_u]
    save_catalog(items, path)
    return items


def get_template_path(item: dict[str, Any] | None) -> Path | None:
    if not item:
        return None
    tname = str(item.get("template_file", "")).strip()
    if not tname:
        return None
    p = Path(tname)
    if p.is_absolute() and p.exists():
        return p
    local_p = TEMPLATES_DIR / tname
    if local_p.exists():
        return local_p
    return None


def parse_tsv_to_catalog_items(
    doc_tsv_text: str,
    coord_tsv_text: str,
    existing_items: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Convert raw TSV dumps of DocumentList and Coordinates into normalized catalog entries."""
    existing_map = {str(it.get("doc_code", "")).upper(): it for it in (existing_items or [])}
    coords_map: dict[str, list[dict[str, Any]]] = {}

    for line in coord_tsv_text.lstrip("\ufeff").splitlines():
        line = line.lstrip("\ufeff").strip()
        if not line:
            continue
        parts = line.split("\t")
        if len(parts) < 4:
            continue
        code = parts[0].strip().upper()
        try:
            ono = int(float(parts[1].strip()))
            cx = int(float(parts[2].strip()))
            cy = int(float(parts[3].strip()))
        except ValueError:
            continue
        coords_map.setdefault(code, []).append({"order_no": ono, "x": cx, "y": cy})

    synced_codes: set[str] = set()
    result: list[dict[str, Any]] = []

    for line in doc_tsv_text.lstrip("\ufeff").splitlines():
        line = line.lstrip("\ufeff").rstrip("\r\n")
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) < 9:
            continue
        doc_code = parts[0].strip().upper()
        dep_code = parts[1].strip()
        name_vn = parts[2].strip()
        name_jp = parts[3].strip()
        file_name = parts[5].strip() if len(parts) > 5 else ""
        file_res = parts[6].strip() if len(parts) > 6 else ""
        try:
            num_seal = int(float(parts[7].strip() or "0"))
        except ValueError:
            num_seal = 0
        try:
            valid = int(float(parts[8].strip() or "1"))
        except ValueError:
            valid = 1

        def _fint(idx: int, default: int) -> int:
            if len(parts) <= idx or not parts[idx].strip():
                return default
            try:
                return int(float(parts[idx].strip()))
            except ValueError:
                return default

        seq_x, seq_y = _fint(9, 35), _fint(10, 5)
        auto_x, auto_y = _fint(11, 150), _fint(12, 5)
        qr_x, qr_y = _fint(13, 0), _fint(14, 0)
        qr_w, qr_h = _fint(15, 30), _fint(16, 30)

        synced_codes.add(doc_code)
        old = existing_map.get(doc_code, {})
        file_kind, category = classify_item(doc_code, name_vn, file_res, file_name)
        tpl_file = match_template_file(doc_code, file_res, file_name) or old.get("template_file", "")
        tpl_path = (TEMPLATES_DIR / tpl_file) if tpl_file and (TEMPLATES_DIR / tpl_file).exists() else None

        raw_coords = coords_map.get(doc_code, old.get("coords", []))
        # Preserve custom labels from existing catalog if present
        old_labels = {int(c["order_no"]): c.get("label") for c in old.get("coords", []) if "order_no" in c and c.get("label")}
        merged_coords = []
        for c in raw_coords:
            ono = int(c["order_no"])
            merged_coords.append(
                {
                    "order_no": ono,
                    "x": int(float(c["x"])),
                    "y": int(float(c["y"])),
                    "label": old_labels.get(ono, ""),
                }
            )
        coords_final = build_default_coords_labels(merged_coords, doc_code)
        setup = infer_paper_and_orient(doc_code, f"{name_vn} {file_name}", file_kind, coords_final, tpl_path)

        result.append(
            {
                "doc_code": doc_code,
                "dep_code": dep_code,
                "name_vn": name_vn,
                "name_jp": name_jp,
                "file_kind": file_kind,
                "category": category,
                "paper_size": setup["paper_size"],
                "orientation": setup["orientation"],
                "scale_pct": setup["scale_pct"],
                "margins": setup["margins"],
                "row1_height": setup["row1_height"],
                "number_seal": num_seal or len(coords_final),
                "valid": bool(valid),
                "template_file": tpl_file,
                "file_name_orig": file_name,
                "file_resource_orig": file_res,
                "coords": coords_final,
                "seqno_xy": [seq_x, seq_y],
                "autonomy_xy": [auto_x, auto_y],
                "qr_xy": [qr_x, qr_y],
                "qr_size": [qr_w, qr_h],
                "custom": False,
            }
        )

    # Preserve custom items created by the user
    for code, it in existing_map.items():
        if code not in synced_codes and it.get("custom"):
            result.append(it)

    return sorted(result, key=lambda x: str(x.get("doc_code", "")).upper())


def sync_from_sql(
    server: str = "192.168.48.204",
    database: str = "imdb_vdm",
    timeout: int = 12,
) -> tuple[list[dict[str, Any]], str]:
    """Read-only sync from SQL Server imdb_vdm using sqlcmd -f 65001."""
    q_docs = (
        "SET NOCOUNT ON; SELECT DocCode,ISNULL(DepCode,''),ISNULL(DocNameVN,''),ISNULL(DocNameJP,''),"
        "ISNULL(FileType,''),ISNULL(FileName,''),ISNULL(FileResource,''),ISNULL(NumberSeal,0),ISNULL(Valid,0),"
        "ISNULL(CoordinatesX_SeqNo,35),ISNULL(CoordinatesY_SeqNo,5),"
        "ISNULL(CoordinatesX_AutonomyCode,150),ISNULL(CoordinatesY_AutonomyCode,5),"
        "ISNULL(CoordinatesX_QrCode,0),ISNULL(CoordinatesY_QrCode,0),"
        "ISNULL(ScaleW_QrCode,30),ISNULL(ScaleH_QrCode,30) "
        "FROM dbo.VDM_EDP_ESIGN_DocumentList ORDER BY DocCode"
    )
    q_coords = (
        "SET NOCOUNT ON; SELECT DocCode,OrderNo,CoordinatesX,CoordinatesY,Valid "
        "FROM dbo.VDM_EDP_ESIGN_Coordinates WHERE Valid=1 ORDER BY DocCode,OrderNo"
    )

    def _run(query: str) -> str:
        cmd = ["sqlcmd", "-S", server, "-d", database, "-E", "-f", "65001", "-h", "-1", "-W", "-s", "\t", "-Q", query]
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8-sig", errors="replace", timeout=timeout)
        if proc.returncode != 0:
            err = (proc.stderr or proc.stdout or "").strip()
            raise RuntimeError(f"sqlcmd lỗi ({proc.returncode}): {err}")
        return proc.stdout

    doc_tsv = _run(q_docs)
    coord_tsv = _run(q_coords)
    existing = load_catalog()
    merged = parse_tsv_to_catalog_items(doc_tsv, coord_tsv, existing)
    save_catalog(merged)
    msg = f"Đã đồng bộ {len(merged)} loại văn bản & tọa độ từ {server}/{database}."
    return merged, msg
