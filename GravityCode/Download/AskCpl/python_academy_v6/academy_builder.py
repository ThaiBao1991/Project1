"""Shared V6 Modular Academy Builder for Python Mastery Academy (9 Courses, 0% Repetition).

Converts structured declarative Course -> Chapter -> Unit -> Day definitions into:
  - `<course_id>.v6.json`        (Canonical AskCpl V6 schema with locked Unit Contracts)
  - `<course_id>.md`             (Addon & Auto-AI compatible Vietnamese Non-Interactive Markdown)
  - `<course_id>.toc.md`         (Hierarchical Table of Contents)
  - `<course_id>.audit.md`       (11-rule Quality Gate Audit report with strict_pacing=True)
  - `python_complete_<N>d.*`     (Unified 1-folder full-universe Python curriculum)
  - `academy_manifest.json`      (Machine-readable 9-course manifest)
  - `MASTER_INDEX.md`            (Human-readable Learning Path & Branch Guide)
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any

ASKCPL_ROOT = Path(__file__).resolve().parent.parent
if str(ASKCPL_ROOT) not in sys.path:
    sys.path.insert(0, str(ASKCPL_ROOT))

from curriculum_auditor import audit_curriculum, render_audit_report_markdown
from curriculum_dedup import DedupIndex
from curriculum_schema import (
    atomic_write_json,
    build_unit_contracts,
    flatten_days,
    normalize_curriculum,
    render_curriculum_toc,
    slugify_id,
)
from roadmap_discovery import merge_academy_into_single_curriculum, render_academy_master_index

NON_INTERACTIVE_RULE = (
    "(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. "
    "HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)"
)

PEDAGOGICAL_CYCLE = ("concept", "worked_example", "lab_practice", "lab_practice", "pitfalls_debug")


def sanitize_day_title(title: str, max_backticks: int = 4) -> str:
    """Ensure Day titles have at most `max_backticks` inline backtick spans while preserving readable text."""
    cleaned = title.strip()
    spans = list(re.finditer(r"`([^`]+)`", cleaned))
    if len(spans) <= max_backticks:
        return cleaned
    out: list[str] = []
    last = 0
    for idx, m in enumerate(spans):
        out.append(cleaned[last : m.start()])
        out.append(m.group(0) if idx < max_backticks else m.group(1))
        last = m.end()
    out.append(cleaned[last:])
    return "".join(out)


def make_day(
    topic_id: str,
    title: str,
    in_scope: str,
    concrete_project: str,
    *,
    details: list[str] | None = None,
    dod: list[str] | None = None,
    keywords: list[str] | None = None,
    lesson_type: str = "implementation",
    difficulty: int = 2,
    minutes: int = 60,
    diagram_hint: str = "",
    visual_queries: list[str] | None = None,
    risk_flags: list[str] | None = None,
    prereqs: list[str] | None = None,
    materials: list[str] | None = None,
) -> dict[str, Any]:
    """Declarative helper to construct a rich, concrete micro-Day specification."""
    clean_title = sanitize_day_title(title, max_backticks=4)
    det = list(details or [])
    if len(det) < 2:
        # Derive distinct concrete steps directly from in_scope & concrete_project (never generic filler)
        parts = [p.strip() for p in re.split(r"[;•]", in_scope) if p.strip()]
        det = (parts[:2] if len(parts) >= 2 else [in_scope, f"Triển khai & kiểm chứng {concrete_project}"])
    done_criteria = list(dod or [
        f"Hoàn thành và chạy kiểm chứng sản phẩm: {concrete_project}",
        f"Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: {in_scope[:90]}",
    ])
    kws = list(keywords or [])
    if not kws:
        kws = [w for w in re.findall(r"[A-Za-z0-9_+#.-]{2,}", clean_title)[:4]] or ["python"]
    return {
        "topic_id": topic_id,
        "title": clean_title,
        "in_scope": in_scope.strip(),
        "concrete_project": concrete_project.strip(),
        "concrete_example": concrete_project.strip(),
        "deliverable": concrete_project.strip(),
        "details": det[:3],
        "definition_of_done": done_criteria[:3],
        "keywords": kws[:6],
        "core_concepts": kws[:4],
        "lesson_type": lesson_type,
        "kind": "review" if lesson_type == "review" else ("capstone" if lesson_type == "capstone" else "lesson"),
        "difficulty_level": max(1, min(5, int(difficulty))),
        "estimated_minutes": int(minutes),
        "materials": list(materials or ["Python 3.14+", "uv / pytest"]),
        "prerequisites": list(prereqs or []),
        "risk_flags": list(risk_flags or []),
        "visual_spec": {
            "needed": True,
            "type": "diagram_mermaid",
            "kind": "mermaid",
            "description": diagram_hint or f"Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: {clean_title}",
            "queries": list(visual_queries or [f"{' '.join(kws[:3])} python architecture diagram"]),
        },
    }


def make_unit(
    unit_id: str,
    title: str,
    goal: str,
    days: list[dict[str, Any]],
    *,
    difficulty: str = "intermediate",
    split_strategy: str = "component",
) -> dict[str, Any]:
    """Declarative Unit grouping related disjoint micro-Days."""
    return {
        "unit_id": unit_id,
        "title": title.strip(),
        "goal": goal.strip(),
        "difficulty": difficulty,
        "split_strategy": split_strategy if len(days) > 1 else "single",
        "days": days,
    }


def make_chapter(
    chapter_id: str,
    title: str,
    goal: str,
    units: list[dict[str, Any]],
) -> dict[str, Any]:
    """Declarative Chapter grouping coherent Units."""
    return {
        "chapter_id": chapter_id,
        "title": title.strip(),
        "goal": goal.strip(),
        "units": units,
    }


def unit_from_rows(uid: str, title: str, goal: str, rows: list[tuple], *, diff: str = "intermediate") -> dict[str, Any]:
    """Compact declarative helper converting `(topic_id, title, in_scope, project, kws, lv[, lesson_type, risk_flags])` rows.

    When `lesson_type` is omitted or `"implementation"`, automatically distributes slots across
    `("concept", "worked_example", "lab_practice", "lab_practice", "pitfalls_debug")` based on day index inside the unit.
    """
    days: list[dict[str, Any]] = []
    for idx, row in enumerate(rows):
        tid, dtitle, scope, proj, kws, lv = row[:6]
        explicit_lt = row[6] if len(row) > 6 and row[6] else None
        if not explicit_lt or explicit_lt == "implementation":
            lt = PEDAGOGICAL_CYCLE[idx % len(PEDAGOGICAL_CYCLE)]
        else:
            lt = explicit_lt
        rf = row[7] if len(row) > 7 else []
        days.append(
            make_day(
                tid,
                dtitle,
                scope,
                proj,
                keywords=kws,
                difficulty=lv,
                lesson_type=lt,
                risk_flags=rf,
            )
        )
    return make_unit(uid, title, goal, days, difficulty=diff)


def build_course_v6(course_spec: dict[str, Any]) -> dict[str, Any]:
    """Assemble, number continuously, map pedagogical lesson types, smooth difficulty, wire prereqs, and lock Unit Contracts."""
    course_id = course_spec["course_id"]
    course_title = course_spec["title"]
    chapters_raw = course_spec["chapters"]

    day_num = 0
    seen_topic_ids: set[str] = set()
    prev_topic_id: str | None = None
    prev_diff: int | None = None
    chapters_out: list[dict[str, Any]] = []

    for ch_idx, ch in enumerate(chapters_raw, start=1):
        ch_id = ch.get("chapter_id") or f"{course_id}_ch{ch_idx:02d}"
        ch_title = ch["title"]
        units_out: list[dict[str, Any]] = []
        for u_idx, u in enumerate(ch["units"], start=1):
            u_id = u.get("unit_id") or f"{ch_id}_u{u_idx:02d}"
            u_title = u["title"]
            days_out: list[dict[str, Any]] = []
            for d_idx, d_raw in enumerate(u["days"]):
                day_num += 1
                d = dict(d_raw)
                d["title"] = sanitize_day_title(str(d.get("title") or ""), max_backticks=4)

                raw_lt = str(d.get("lesson_type") or "").strip().lower()
                if not raw_lt or raw_lt == "implementation":
                    d["lesson_type"] = PEDAGOGICAL_CYCLE[d_idx % len(PEDAGOGICAL_CYCLE)]
                    d["kind"] = "lesson"

                tid = slugify_id(d.get("topic_id") or f"{course_id}_d{day_num}", prefix=f"{course_id}_d{day_num}", max_len=48)
                base_tid = tid
                sfx = 2
                while tid in seen_topic_ids:
                    tid = f"{base_tid}_{sfx}"
                    sfx += 1

                # Keep valid explicit prereqs; otherwise chain gently to immediate predecessor inside course
                explicit_prereqs = [p for p in (d.get("prerequisites") or []) if p in seen_topic_ids]
                if not explicit_prereqs and prev_topic_id and day_num > 1:
                    explicit_prereqs = [prev_topic_id]

                raw_diff = max(1, min(5, int(d.get("difficulty_level") or 2)))
                if prev_diff is not None and d.get("lesson_type") != "capstone" and (raw_diff - prev_diff) >= 2:
                    raw_diff = prev_diff + 1
                prev_diff = raw_diff

                d["day"] = day_num
                d["difficulty_level"] = raw_diff
                d["topic_id"] = tid
                d["chapter_id"] = ch_id
                d["chapter_title"] = ch_title
                d["phase"] = ch_title
                d["unit_id"] = u_id
                d["unit_title"] = u_title
                d["topic"] = d["title"]
                d["prerequisites"] = explicit_prereqs
                seen_topic_ids.add(tid)
                prev_topic_id = tid
                days_out.append(d)

            units_out.append({
                "unit_id": u_id,
                "title": u_title,
                "goal": u.get("goal") or "",
                "difficulty": u.get("difficulty") or "intermediate",
                "split_strategy": "component" if len(days_out) > 1 else "single",
                "disjoint_objectives": [x["in_scope"] for x in days_out],
                "days": days_out,
            })
        chapters_out.append({
            "chapter_id": ch_id,
            "title": ch_title,
            "goal": ch.get("goal") or "",
            "units": units_out,
        })

    raw_cur = {
        "schema_version": 6,
        "course": {
            "course_id": course_id,
            "title": course_title,
            "domain": course_spec.get("domain") or course_title,
            "archetype": "software_it",
            "category": course_spec.get("category") or "specialized",
            "prerequisites_courses": list(course_spec.get("prerequisites_courses") or []),
            "minutes_per_day": int(course_spec.get("minutes_per_day") or 60),
            "summary": course_spec.get("summary") or "",
            "learning_outcomes": list(course_spec.get("learning_outcomes") or []),
            "hardware_notes": list(course_spec.get("hardware_notes") or []),
        },
        "domain_profile": {
            "title": course_title,
            "domain": course_spec.get("domain") or course_title,
            "archetype": "software_it",
            "total_days": day_num,
            "persona": course_spec.get("persona") or "Kiến trúc sư Phần mềm & Giảng viên Python/AI Thực Chiến",
        },
        "coverage": [{"area": ch["title"], "required": True} for ch in chapters_out],
        "chapters": chapters_out,
    }
    cur = normalize_curriculum(raw_cur)
    cur = build_unit_contracts(cur)
    return cur


def render_course_markdown(cur: dict[str, Any]) -> str:
    """Render Addon & Auto-AI compatible Markdown with strict Unit Contracts & Non-Interactive rules."""
    course = cur.get("course") or {}
    cid = course.get("course_id") or "python_v6"
    days = flatten_days(cur)
    lines = [
        f"# {course.get('title', 'Python Academy Course')}",
        "",
        f"> **Mã khóa:** `{cid}` · **Tổng số ngày:** {len(days)} ngày (~{course.get('minutes_per_day', 60)} phút/ngày)",
        f"> **Tiên quyết khóa:** {', '.join(course.get('prerequisites_courses') or []) or 'Không (bắt đầu từ con số 0)'}",
        f"> **Mục tiêu:** {course.get('summary', '')}",
        "",
    ]
    if course.get("hardware_notes"):
        lines.append("> **Lưu ý phần cứng / môi trường:** " + " | ".join(course["hardware_notes"]))
        lines.append("")

    last_ch = ""
    for d in days:
        ch_title = d.get("chapter_title") or ""
        if ch_title and ch_title != last_ch:
            lines.append(f"# {ch_title}")
            lines.append("")
            last_ch = ch_title

        dnum = d["day"]
        lines.append(f"## Day {dnum} — {d['title']}")
        lines.append("**Prompt:**")
        lines.append("YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.")
        lines.append(f"Khóa học: {course.get('title', '')} | Chương: {ch_title} | Unit: {d.get('unit_title', '')} | Loại bài: {d.get('lesson_type', 'implementation')} (~{d.get('estimated_minutes', 60)} phút).")
        lines.append(f"- **Phạm vi hôm nay (`in_scope`):** {d.get('in_scope', '')}")
        prior = d.get("already_covered_in_unit") or []
        if prior:
            lines.append(f"- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** {'; '.join(prior[-4:])}")
        if d.get("next_day_preview"):
            lines.append(f"- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** {d['next_day_preview']}")
        lines.append(f"- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** {d.get('concrete_project', '')}")
        lines.append(f"- **Tiêu chí hoàn thành:** {'; '.join(d.get('definition_of_done') or [])}")
        v_desc = (d.get("visual_spec") or {}).get("description") or ""
        if v_desc:
            lines.append(f"- **Sơ đồ Mermaid minh họa bắt buộc:** {v_desc}")
        if d.get("risk_flags"):
            lines.append(f"- **Cảnh báo / Lưu ý đặc thù:** {', '.join(d['risk_flags'])}")
        lines.append(NON_INTERACTIVE_RULE)
        lines.append("")
        lines.append("**Bài tập:**")
        for idx, step in enumerate(d.get("details") or [], start=1):
            lines.append(f"- Bài {idx}: {step}")
        lines.append(f"- Sản phẩm đầu ra kiểm chứng: {d.get('concrete_project', '')}")
        lines.append("")
        tags = [f"#{cid}", f"#day{dnum}"] + [
            f"#{re.sub(r'[^a-zA-Z0-9_]+', '_', str(k).lower()).strip('_')}"
            for k in (d.get("keywords") or [])[:5]
            if re.sub(r"[^a-zA-Z0-9_]+", "_", str(k).lower()).strip("_")
        ]
        dedup_tags = list(dict.fromkeys(tags))
        lines.append(f"**Tags:** {' '.join(dedup_tags)}")
        lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def write_text_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    safe_text = str(text or "").replace("\x00", "\\0")
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(safe_text, encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def build_and_verify_academy(
    academy_meta: dict[str, Any],
    course_specs: list[dict[str, Any]],
    output_dir: str | Path,
) -> dict[str, Any]:
    """Build all modular courses, run cross-course dedup + 11-rule audit, and export all files."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    shared_dedup = DedupIndex()
    cross_dup_hits: list[dict[str, Any]] = []
    manifest_courses: list[dict[str, Any]] = []
    all_built: list[tuple[dict[str, Any], dict[str, Any]]] = []

    for spec in course_specs:
        cur = build_course_v6(spec)
        cid = spec["course_id"]
        days = flatten_days(cur)

        # Cross-course duplicate check against all previously built courses
        for d in days:
            hits = [h for h in shared_dedup.check_candidate(d) if h["severity"] == "error"]
            for h in hits:
                cross_dup_hits.append({
                    "course_id": cid,
                    "day": d["day"],
                    "title": d["title"],
                    "other_day": h["other_day"],
                    "other_title": h["other_title"],
                    "other_chapter": h["other_chapter"],
                    "reasons": h["reasons"],
                })
        shared_dedup.add_many(days)

        # 11-rule Quality Gate Audit for this course (strict_pacing=True)
        rep = audit_curriculum(
            cur,
            domain_profile={"domain": spec["title"], "archetype": "software_it"},
            minutes_per_day_budget=int(spec.get("minutes_per_day") or 60),
            strict_pacing=True,
        )
        all_built.append((cur, rep))

        # Write 4 artifacts per course
        v6_path = out / f"{cid}.v6.json"
        md_path = out / f"{cid}.md"
        toc_path = out / f"{cid}.toc.md"
        audit_path = out / f"{cid}.audit.md"

        atomic_write_json(v6_path, cur)
        write_text_atomic(md_path, render_course_markdown(cur))
        write_text_atomic(toc_path, render_curriculum_toc(cur))
        write_text_atomic(audit_path, render_audit_report_markdown(rep))

        manifest_courses.append({
            "course_id": cid,
            "title": spec["title"],
            "category": spec.get("category", "specialized"),
            "prerequisites_courses": list(spec.get("prerequisites_courses") or []),
            "total_days": len(days),
            "chapters": len(cur.get("chapters") or []),
            "health_score": rep["summary"]["health_score"],
            "pass_gate": rep["summary"]["pass_gate"],
            "audit_errors": rep["summary"]["errors"],
            "audit_warnings": rep["summary"]["warnings"],
            "audit_infos": rep["summary"]["infos"],
            "pacing": rep["summary"].get("pacing", {}),
            "v6_json": v6_path.name,
            "markdown_md": md_path.name,
            "toc_md": toc_path.name,
            "audit_md": audit_path.name,
        })

    # Also build & verify the Unified 1-Folder Curriculum (all modules -> Day 1..N in ONE index.html!)
    total_days_all = sum(c["total_days"] for c in manifest_courses)
    unified_id = f"python_complete_{total_days_all}d"
    # Clean up stale python_complete_<oldN>d.* files so output/ stays 100% clean
    for stale in out.glob("python_complete_*"):
        if not stale.name.startswith(f"{unified_id}."):
            try:
                stale.unlink()
            except OSError:
                pass

    unified_cur = merge_academy_into_single_curriculum(
        [cur for cur, _ in all_built],
        academy_title=academy_meta["academy_title"],
        course_id=unified_id,
        domain=(
            "Python Toàn Diện 2026 — CS0, Core/C/Rust, AI/LLM, Web, App/Media, Game, Blockchain, "
            "IoT/Compiler, Big Data/Quant/Quantum, Agents/MCP/DSPy, Temporal.io, Python Web UI, FinTech/Ledger"
        ),
        archetype="software_it",
        summary=academy_meta.get("rationale", ""),
        minutes_per_day=60,
        hardware_notes=academy_meta.get("hardware_or_legal_notes", []),
    )
    # Smooth any inter-course boundary upward difficulty jumps for non-capstone days
    u_prev_diff: int | None = None
    for ch in unified_cur.get("chapters") or []:
        for u in ch.get("units") or []:
            for d in u.get("days") or []:
                cur_d = int(d.get("difficulty_level") or 2)
                if u_prev_diff is not None and d.get("lesson_type") != "capstone" and (cur_d - u_prev_diff) >= 2:
                    cur_d = u_prev_diff + 1
                    d["difficulty_level"] = cur_d
                u_prev_diff = cur_d

    unified_rep = audit_curriculum(
        unified_cur,
        domain_profile={"domain": unified_cur["course"]["domain"], "archetype": "software_it"},
        minutes_per_day_budget=60,
        strict_pacing=True,
    )
    u_v6_path = out / f"{unified_id}.v6.json"
    u_md_path = out / f"{unified_id}.md"
    u_toc_path = out / f"{unified_id}.toc.md"
    u_audit_path = out / f"{unified_id}.audit.md"
    atomic_write_json(u_v6_path, unified_cur)
    write_text_atomic(u_md_path, render_course_markdown(unified_cur))
    write_text_atomic(u_toc_path, render_curriculum_toc(unified_cur))
    write_text_atomic(u_audit_path, render_audit_report_markdown(unified_rep))

    manifest = {
        "schema_version": 6,
        "academy_title": academy_meta["academy_title"],
        "archetype": "software_it",
        "rationale": academy_meta.get("rationale", ""),
        "latest_trends": academy_meta.get("latest_trends", []),
        "hardware_or_legal_notes": academy_meta.get("hardware_or_legal_notes", []),
        "total_courses": len(manifest_courses),
        "total_days": total_days_all,
        "cross_course_duplicate_errors": len(cross_dup_hits),
        "cross_course_duplicates": cross_dup_hits[:30],
        "unified_course": {
            "course_id": unified_id,
            "title": academy_meta["academy_title"],
            "total_days": len(flatten_days(unified_cur)),
            "chapters": len(unified_cur.get("chapters") or []),
            "modules": len(unified_cur.get("modules") or []),
            "health_score": unified_rep["summary"]["health_score"],
            "pass_gate": unified_rep["summary"]["pass_gate"],
            "audit_errors": unified_rep["summary"]["errors"],
            "audit_warnings": unified_rep["summary"]["warnings"],
            "audit_infos": unified_rep["summary"]["infos"],
            "pacing": unified_rep["summary"].get("pacing", {}),
            "v6_json": u_v6_path.name,
            "markdown_md": u_md_path.name,
            "toc_md": u_toc_path.name,
            "audit_md": u_audit_path.name,
        },
        "courses": manifest_courses,
    }
    atomic_write_json(out / "academy_manifest.json", manifest)
    write_text_atomic(out / "MASTER_INDEX.md", render_academy_master_index(manifest))
    return manifest
