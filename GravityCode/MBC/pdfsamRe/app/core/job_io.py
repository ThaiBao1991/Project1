"""CSV / XML file list import-export and PDFsam Environment (Job Profile) I/O."""

from __future__ import annotations

import csv
import datetime as _dt
import json
import os
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


def load_file_list_csv(csv_path: str) -> list[dict[str, str]]:
    """Load PDF paths from a CSV file (compatible with PDFsam list.csv)."""
    results: list[dict[str, str]] = []
    with open(csv_path, "r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        for row in reader:
            cleaned = [cell.strip() for cell in row if cell.strip()]
            if not cleaned:
                continue
            # PDFsam list.csv puts comma-separated file paths on a line, e.g. f:\a.pdf,f:\b.pdf
            # Also support optional single-item rows with metadata if all non-first cells aren't .pdf
            if len(cleaned) >= 2 and all(c.lower().endswith(".pdf") for c in cleaned):
                for cell in cleaned:
                    results.append({"path": cell, "password": "", "pages": "All"})
            elif len(cleaned) >= 2 and not cleaned[1].lower().endswith(".pdf"):
                results.append(
                    {
                        "path": cleaned[0],
                        "password": cleaned[1] if len(cleaned) >= 2 else "",
                        "pages": cleaned[2] if len(cleaned) >= 3 and cleaned[2] else "All",
                    }
                )
            else:
                for cell in cleaned:
                    results.append({"path": cell, "password": "", "pages": "All"})
    return results


def load_file_list_xml(xml_path: str) -> list[dict[str, str]]:
    """Load PDF paths from PDFsam list.xml (<file> and <fileset dir=... usecurrentdir=...>)."""
    tree = ET.parse(xml_path)
    root = tree.getroot()
    xml_dir = str(Path(xml_path).resolve().parent)
    results: list[dict[str, str]] = []

    def _add_file_elem(elem: ET.Element, base_dir: str | None) -> None:
        val = (elem.attrib.get("value") or elem.attrib.get("name") or "").strip()
        if not val:
            return
        resolved = val if os.path.isabs(val) or not base_dir else os.path.join(base_dir, val)
        results.append(
            {
                "path": resolved,
                "password": elem.attrib.get("password", ""),
                "pages": elem.attrib.get("pageselection") or "All",
            }
        )

    for child in root:
        tag = child.tag.lower()
        if tag == "file":
            _add_file_elem(child, None)
        elif tag == "fileset":
            use_cur = child.attrib.get("usecurrentdir", "").lower() == "true"
            fs_dir = child.attrib.get("dir", "").strip()
            base_dir = xml_dir if use_cur else (fs_dir or xml_dir)
            for sub in child.findall("file"):
                _add_file_elem(sub, base_dir)

    return results


def save_file_list_xml(items: list[dict[str, str]], xml_path: str) -> str:
    """Export file list in PDFsam-compatible <filelist> XML format."""
    root = ET.Element("filelist")
    for item in items:
        attrib: dict[str, str] = {"value": str(item.get("path", ""))}
        pw = item.get("password", "")
        if pw:
            attrib["password"] = pw
        pages = item.get("pages") or "All"
        if pages and pages.lower() != "all":
            attrib["pageselection"] = pages
        ET.SubElement(root, "file", attrib)

    _indent_xml(root)
    tree = ET.ElementTree(root)
    Path(xml_path).parent.mkdir(parents=True, exist_ok=True)
    tree.write(xml_path, encoding="utf-8", xml_declaration=True)
    return xml_path


def save_environment(state: dict[str, Any], path: str) -> str:
    """Save job profile / environment as .json (full) or .xml (PDFsam compatible)."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.suffix.lower() == ".xml":
        root = ET.Element(
            "pdfsam_saved_jobs",
            {
                "version": "1.0.0-py",
                "savedate": _dt.datetime.now().strftime("%d-%b-%Y"),
                "selection": str(state.get("active_module", "merge")),
            },
        )
        modules = state.get("modules", {})
        for mod_key, mod_data in modules.items():
            plugin_el = ET.SubElement(root, "plugin", {"name": mod_key, "class": mod_key})
            payload_el = ET.SubElement(plugin_el, "json_state")
            payload_el.text = json.dumps(mod_data, ensure_ascii=False)
        _indent_xml(root)
        ET.ElementTree(root).write(str(p), encoding="utf-8", xml_declaration=True)
        return str(p)

    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, p)
    return str(p)


def load_environment(path: str) -> dict[str, Any]:
    """Load a saved .json profile or PDFsam .xml environment file."""
    p = Path(path)
    if p.suffix.lower() == ".xml":
        tree = ET.parse(str(p))
        root = tree.getroot()
        active_mod = root.attrib.get("selection", "merge")
        # Map Java class names if loading a legacy PDFsam 2.2.1 XML
        legacy_map = {
            "MergeMainGUI": "merge",
            "SplitMainGUI": "split",
            "MixMainGUI": "mix",
            "RotateMainGUI": "rotate",
            "VPageReorderMainGUI": "visual_reorder",
            "VComposerMainGUI": "visual_composer",
        }
        for cls_name, mod_id in legacy_map.items():
            if cls_name in active_mod:
                active_mod = mod_id
                break

        modules: dict[str, Any] = {}
        for plugin_el in root.findall("plugin"):
            name = plugin_el.attrib.get("name") or plugin_el.attrib.get("class") or ""
            json_el = plugin_el.find("json_state")
            if json_el is not None and json_el.text:
                try:
                    modules[name] = json.loads(json_el.text)
                    continue
                except Exception:
                    pass
            # Parse legacy PDFsam XML elements
            mod_id = name
            for cls_name, mapped in legacy_map.items():
                if cls_name in name or cls_name in plugin_el.attrib.get("class", ""):
                    mod_id = mapped
                    break
            parsed = _parse_legacy_plugin_xml(plugin_el)
            if mod_id:
                modules[mod_id] = parsed
        return {"active_module": active_mod, "modules": modules}

    raw = p.read_text(encoding="utf-8")
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Invalid environment JSON structure.")
    return data


def _parse_legacy_plugin_xml(plugin_el: ET.Element) -> dict[str, Any]:
    state: dict[str, Any] = {}
    fl = plugin_el.find("filelist")
    if fl is not None:
        files = []
        for f in fl.findall("file"):
            files.append(
                {
                    "path": f.attrib.get("name") or f.attrib.get("value") or "",
                    "password": f.attrib.get("password", ""),
                    "pages": f.attrib.get("pageselection", "All"),
                }
            )
        state["files"] = files
    for child in plugin_el:
        if child.tag == "filelist":
            continue
        if "value" in child.attrib:
            state[child.tag] = child.attrib["value"]
    return state


def _indent_xml(elem: ET.Element, level: int = 0) -> None:
    indent = "\n" + level * "  "
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = indent + "  "
        for child in elem:
            _indent_xml(child, level + 1)
        if not elem[-1].tail or not elem[-1].tail.strip():
            elem[-1].tail = indent
    if level and (not elem.tail or not elem.tail.strip()):
        elem.tail = indent
