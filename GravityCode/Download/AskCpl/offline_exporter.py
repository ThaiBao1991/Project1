"""Offline Knowledge Studio Exporter for AskCpl.

Packages a generated course into a 100% offline, zero-CDN, RAM-safe study &
research portal that works BOTH:
  1. Direct 1-click double-click (`file:///.../index.html`) via lazy-loaded
     `data/days/day_XXXX.js` script tags (zero CORS error, never bloats index.html!)
  2. Local HTTP server / PWA (`fetch()` + `sw.js` Service Worker caching)

Also supports exporting a single portable `.zip` archive or consolidated Markdown.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import zipfile
from datetime import datetime
from pathlib import Path
from typing import Any

from curriculum_auditor import audit_curriculum
from curriculum_schema import flatten_days, load_curriculum, normalize_curriculum
from domain_profiles import resolve_pedagogy_mode
from lesson_schema import (
    atomic_write_json,
    list_canonical_day_numbers,
    load_canonical_day,
    load_session_meta,
)

VIEWER_TEMPLATE_DIR = Path(__file__).resolve().parent / "offline_viewer"


def _write_text_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def _safe_js_json(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def _strip_html(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html or "")).strip()


def export_offline_studio(
    out_dir: str | Path,
    *,
    curriculum: dict[str, Any] | None = None,
    warnings_report: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Build or refresh the complete 100% offline Study & Research Studio in `out_dir`."""
    root = Path(out_dir)
    data_dir = root / "data"
    days_out_dir = data_dir / "days"
    days_out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Load curriculum (provided, or saved in data/curriculum.json, or synthesized from canonical days)
    if curriculum is not None:
        curr = normalize_curriculum(curriculum) if "chapters" not in curriculum else curriculum
    elif (data_dir / "curriculum.json").is_file():
        curr = load_curriculum(data_dir / "curriculum.json")
    else:
        day_nums = list_canonical_day_numbers(root)
        skel = []
        for dn in day_nums:
            rec = load_canonical_day(root, dn) or {}
            skel.append({
                "day": dn,
                "topic_id": rec.get("topic_id") or f"day_{dn}",
                "topic": rec.get("title") or f"Day {dn}",
                "phase": rec.get("chapter_title") or "Chương 1",
                "kind": rec.get("lesson_type") or "concept",
            })
        curr = normalize_curriculum({"domain_profile": {"title": root.name}, "skeleton": skel})

    # 2. Stream generated canonical days ONE BY ONE (low-RAM mode for 8GB PCs: never hold all 679 HTML bodies in memory!)
    day_light_meta: dict[int, dict[str, Any]] = {}
    search_index: list[dict[str, Any]] = []
    glossary_map: dict[str, dict[str, Any]] = {}
    all_flashcards: list[dict[str, Any]] = []

    for d_spec in flatten_days(curr):
        dn = int(d_spec["day"])
        rec = load_canonical_day(root, dn)
        if not rec:
            continue
        prov = rec.get("provenance") or {}
        warns = rec.get("warnings") or []
        day_light_meta[dn] = {
            "status": prov.get("status") or "complete",
            "provider": prov.get("provider") or "",
            "visuals": len(rec.get("visual_assets") or []) + len(rec.get("mermaid_blocks") or []),
        }
        # Strip duplicate raw_html from lazy JS wrapper so Offline Studio uses 50% less Chrome RAM!
        slim_rec = {k: v for k, v in rec.items() if k != "raw_html"} if rec.get("html") else rec
        day_js = f"window.__ASKCPL_LOAD_DAY__&&window.__ASKCPL_LOAD_DAY__({dn},{_safe_js_json(slim_rec)});\n"
        _write_text_atomic(days_out_dir / f"day_{dn:04d}.js", day_js)

        plain_excerpt = _strip_html(rec.get("html") or "")[:360]
        search_index.append({
            "day": dn,
            "chapter_id": rec.get("chapter_id") or d_spec.get("chapter_id") or "",
            "chapter_title": rec.get("chapter_title") or d_spec.get("chapter_title") or "",
            "unit_id": rec.get("unit_id") or d_spec.get("unit_id") or "",
            "title": rec.get("title") or d_spec.get("title") or f"Day {dn}",
            "lesson_type": rec.get("lesson_type") or d_spec.get("lesson_type") or "concept",
            "keywords": list(d_spec.get("keywords") or []),
            "summary": (rec.get("summary") or plain_excerpt)[:260],
            "excerpt": plain_excerpt,
            "provider": prov.get("provider") or "",
            "backend": prov.get("backend") or "",
            "status": prov.get("status") or "complete",
            "visuals": day_light_meta[dn]["visuals"],
            "flashcards": len(rec.get("flashcards") or []),
            "warning_codes": sorted({str(w.get("code")) for w in warns if w.get("code")}),
            "error_count": sum(1 for w in warns if w.get("severity") == "error"),
            "warning_count": sum(1 for w in warns if w.get("severity") == "warn"),
        })

        for g in rec.get("glossary") or []:
            term = str(g.get("term") or "").strip()
            defn = str(g.get("definition") or "").strip()
            if not term or not defn:
                continue
            key = term.casefold()
            if key not in glossary_map:
                glossary_map[key] = {"term": term, "definition": defn, "days": []}
            if dn not in glossary_map[key]["days"]:
                glossary_map[key]["days"].append(dn)

        for fc in rec.get("flashcards") or []:
            if fc.get("q") and fc.get("a"):
                all_flashcards.append({
                    "id": f"d{dn}_{len(all_flashcards)}",
                    "day": dn,
                    "day_title": rec.get("title") or f"Day {dn}",
                    "chapter_title": rec.get("chapter_title") or "",
                    "q": fc["q"],
                    "a": fc["a"],
                })
        del rec, slim_rec

    # 3. Warnings report (fresh streaming audit covering both curriculum & generated lessons)
    if warnings_report is None:
        warnings_report = audit_curriculum(curr, lesson_loader=lambda dnum: load_canonical_day(root, dnum))

    # 4. Build lightweight hierarchical course_manifest (NO HTML bodies!)
    meta = load_session_meta(root)
    chapters_manifest = []
    module_order: list[str] = []
    module_acc: dict[str, dict[str, Any]] = {}
    for ch in curr.get("chapters", []):
        units_m = []
        ch_days_nums: list[int] = []
        ch_gen_count = 0
        for u in ch.get("units", []):
            days_m = []
            for d in u.get("days", []):
                dn = int(d["day"])
                ch_days_nums.append(dn)
                lmeta = day_light_meta.get(dn)
                if lmeta is not None:
                    ch_gen_count += 1
                mrow = (meta.get("days") or {}).get(str(dn)) or {}
                days_m.append({
                    "day": dn,
                    "topic_id": d.get("topic_id") or "",
                    "title": d.get("title") or f"Day {dn}",
                    "lesson_type": d.get("lesson_type") or "concept",
                    "estimated_minutes": int(d.get("estimated_minutes") or 45),
                    "difficulty_level": int(d.get("difficulty_level") or 2),
                    "generated": lmeta is not None,
                    "status": lmeta["status"] if lmeta else "pending",
                    "provider": lmeta["provider"] if lmeta else "",
                    "visuals": lmeta["visuals"] if lmeta else 0,
                    "errors": mrow.get("error_count", 0),
                    "warnings": mrow.get("warning_count", 0),
                    "warning_codes": mrow.get("warning_codes", []),
                    "prerequisites": list(d.get("prerequisites") or []),
                })
            units_m.append({
                "unit_id": u.get("unit_id") or "",
                "title": u.get("title") or "",
                "split_strategy": u.get("split_strategy") or "single",
                "days": days_m,
            })
        mod_id = str(ch.get("module_id") or "")
        mod_title = str(ch.get("module_title") or "")
        ch_row = {
            "chapter_id": ch.get("chapter_id") or "",
            "chapter_num": ch.get("chapter_num"),
            "title": ch.get("title") or "",
            "goal": ch.get("goal") or "",
            "scope_in": list(ch.get("scope_in") or []),
            "scope_out": list(ch.get("scope_out") or []),
            "difficulty": int(ch.get("difficulty") or 2),
            "units": units_m,
        }
        if mod_id:
            ch_row["module_id"] = mod_id
            ch_row["module_title"] = mod_title
            if mod_id not in module_acc:
                module_order.append(mod_id)
                module_acc[mod_id] = {
                    "module_id": mod_id,
                    "module_num": len(module_order),
                    "title": mod_title or mod_id,
                    "day_start": min(ch_days_nums) if ch_days_nums else 0,
                    "day_end": max(ch_days_nums) if ch_days_nums else 0,
                    "total_days": 0,
                    "generated_days": 0,
                    "chapter_count": 0,
                }
            m = module_acc[mod_id]
            if ch_days_nums:
                m["day_start"] = min(m["day_start"], min(ch_days_nums)) if m["day_start"] else min(ch_days_nums)
                m["day_end"] = max(m["day_end"], max(ch_days_nums))
            m["total_days"] += len(ch_days_nums)
            m["generated_days"] += ch_gen_count
            m["chapter_count"] += 1
        chapters_manifest.append(ch_row)

    modules_manifest = [module_acc[mid] for mid in module_order]

    course_meta_out = dict(curr.get("course") or {})
    ped_mode = resolve_pedagogy_mode(course_profile=course_meta_out, domain=str(course_meta_out.get("domain") or course_meta_out.get("title") or ""))
    course_meta_out["pedagogy_mode"] = ped_mode
    course_meta_out["book_mode_default"] = ped_mode in ("literary_anthology", "esoteric_divination")

    manifest = {
        "schema_version": 2,
        "exported_at": datetime.now().isoformat(timespec="seconds"),
        "course": course_meta_out,
        "stats": {
            "total_modules": len(modules_manifest),
            "total_chapters": len(chapters_manifest),
            "total_days": len(flatten_days(curr)),
            "generated_days": len(day_light_meta),
            "total_flashcards": len(all_flashcards),
            "total_glossary": len(glossary_map),
            "health_score": warnings_report["summary"]["health_score"],
            "errors": warnings_report["summary"]["errors"],
            "warnings": warnings_report["summary"]["warnings"],
        },
        "modules": modules_manifest,
        "chapters": chapters_manifest,
        "flashcards": all_flashcards,
    }

    glossary_list = sorted(glossary_map.values(), key=lambda x: x["term"].casefold())

    # 5. Write dual JSON + JS files (zero-CORS file:// support + HTTP fetch() support)
    atomic_write_json(data_dir / "course_manifest.json", manifest)
    _write_text_atomic(data_dir / "course_manifest.js", f"window.__ASKCPL_MANIFEST__={_safe_js_json(manifest)};\n")

    atomic_write_json(data_dir / "warnings_report.json", warnings_report)
    _write_text_atomic(data_dir / "warnings_report.js", f"window.__ASKCPL_WARNINGS__={_safe_js_json(warnings_report)};\n")

    atomic_write_json(data_dir / "glossary.json", glossary_list)
    _write_text_atomic(data_dir / "glossary.js", f"window.__ASKCPL_GLOSSARY__={_safe_js_json(glossary_list)};\n")

    atomic_write_json(data_dir / "search_index.json", search_index)
    _write_text_atomic(data_dir / "search_index.js", f"window.__ASKCPL_SEARCH__={_safe_js_json(search_index)};\n")

    # 6. Copy static Offline Knowledge Studio shell files (0 external CDN!)
    if VIEWER_TEMPLATE_DIR.is_dir():
        for name in ("index.html", "app.js", "style.css", "mermaid_lite.js", "sw.js", "manifest.json", "icon.svg"):
            src = VIEWER_TEMPLATE_DIR / name
            if src.is_file():
                shutil.copy2(src, root / name)

    return {
        "ok": True,
        "out_dir": str(root),
        "index_html": str(root / "index.html"),
        "generated_days": len(day_light_meta),
        "total_days": manifest["stats"]["total_days"],
        "manifest_bytes": (data_dir / "course_manifest.json").stat().st_size,
        "health_score": manifest["stats"]["health_score"],
    }


def export_portable_zip(out_dir: str | Path, zip_path: str | Path | None = None) -> Path:
    """Bundle the complete Offline Knowledge Studio into a single portable `.zip` file."""
    root = Path(out_dir).resolve()
    target = Path(zip_path) if zip_path else root / "export" / f"{root.name}_offline.zip"
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for fp in sorted(root.rglob("*")):
            if not fp.is_file():
                continue
            rel = fp.relative_to(root)
            if rel.parts and rel.parts[0] == "export":
                continue
            zf.write(fp, arcname=f"{root.name}/{rel.as_posix()}")
    return target


def export_course_markdown(out_dir: str | Path, md_path: str | Path | None = None) -> Path:
    """Export all generated canonical lessons into a single readable offline Markdown book."""
    root = Path(out_dir).resolve()
    target = Path(md_path) if md_path else root / "export" / f"{root.name}_full_book.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    manifest_p = root / "data" / "course_manifest.json"
    title = root.name
    if manifest_p.is_file():
        try:
            title = (json.loads(manifest_p.read_text(encoding="utf-8")).get("course") or {}).get("title") or title
        except Exception:
            pass
    parts = [f"# {title}\n\n*Xuất tự động từ AskCpl Offline Knowledge Studio ({datetime.now().strftime('%d/%m/%Y %H:%M')})*\n"]
    for dn in list_canonical_day_numbers(root):
        rec = load_canonical_day(root, dn)
        if not rec:
            continue
        parts.append(f"\n---\n\n## Day {dn} — {rec.get('title', '')}\n")
        parts.append(f"> Chương: {rec.get('chapter_title', '')} | Nguồn sinh: {(rec.get('provenance') or {}).get('provider', '')}\n\n")
        parts.append(str(rec.get("markdown") or "").replace("[HOÀN_TẤT_BÀI]", "").strip() + "\n")
        for asset in rec.get("visual_assets") or []:
            parts.append(f"\n![{asset.get('alt', '')}](../{asset.get('rel_path', '')})\n")
    _write_text_atomic(target, "\n".join(parts))
    return target
