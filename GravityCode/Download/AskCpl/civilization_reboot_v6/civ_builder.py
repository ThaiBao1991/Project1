"""Shared V6 Modular Academy Builder for Post-War Civilization Reboot (14 Courses, ~1,300+ Days).

Converts structured declarative Course -> Chapter -> Unit -> Day definitions into:
  - `<course_id>.v6.json`   (Canonical AskCpl V6 schema with locked Unit Contracts)
  - `<course_id>.md`        (Addon & Auto-AI compatible Vietnamese Non-Interactive Markdown)
  - `<course_id>.toc.md`    (Hierarchical Table of Contents)
  - `<course_id>.audit.md`  (11-rule Quality Gate Audit report)
  - `academy_manifest.json` (Machine-readable 14-course manifest)
  - `MASTER_INDEX.md`       (Human-readable Learning Path & Tech-Tree Guide)
"""

from __future__ import annotations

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
    "HÃY IN RA TOÀN BỘ bài giảng nguyên lý, thông số kỹ thuật/định lượng, quy trình từng bước từ vật liệu thô, "
    "sơ đồ Mermaid, hộp cảnh báo an toàn bảo hộ, bài tập thực địa VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline.)"
)

_STAGE1_SUFFIXES = (
    "Cơ Sở Khoa Học & Bản Vẽ Định Lượng",
    "Nguyên Lý Vật Lý – Hóa Học & Tuyển Chọn Phôi",
    "Tính Toán Thông Số & Chuẩn Bị Vật Tư Gốc",
    "Phân Tích Cơ Chế & Thiết Kế Khuôn Mẫu",
    "Định Mức Nguyên Liệu & Sơ Đồ Nguyên Lý",
)

_STAGE2_SUFFIXES = (
    "Gia Công Phôi & Lắp Ráp Thực Địa",
    "Chế Tạo Chi Tiết & Ghép Nối Hoàn Chỉnh",
    "Thi Công Từng Bước & Căn Chỉnh Cơ Khí",
    "Thực Hành Chế Tác & Dựng Cụm Nguyên Mẫu",
    "Tạo Hình, Xử Lý Vật Liệu & Lắp Đặt",
)

_STAGE3_SUFFIXES = (
    "Đo Kiểm Dung Sai, Thử Tải & Xử Lý Lỗi",
    "Hiệu Chuẩn Thông Số, Nghiệm Thu & Bảo Trì",
    "Chạy Thử Chịu Tải, Bắt Bệnh & Khắc Phục Sự Cố",
    "Kiểm Định Chất Lượng Đầu Ra & Vận Hành Bền Bỉ",
    "Đo Đạc Thực Nghiệm, Chẩn Đoán Hư Hỏng & Tinh Chỉnh",
)

_DELIV1_TEMPLATES = (
    "Bản vẽ thông số & định mức vật tư: {subject} ({kw})",
    "Hồ sơ tính toán thiết kế & chọn phôi cho {subject} ({kw})",
    "Bảng tra kích thước, nhiệt độ & nguyên liệu gốc: {subject} ({kw})",
    "Sơ đồ cấu tạo chi tiết & quy chuẩn đầu vào: {subject} ({kw})",
    "Thiết kế kỹ thuật & phương án vật liệu tại chỗ: {subject} ({kw})",
)

_DELIV3_TEMPLATES = (
    "Thực nghiệm đo kiểm & bắt bệnh thực địa: {scope} ({kw})",
    "Nghiệm thu chịu tải & hiệu chuẩn sai số: {scope} ({kw})",
    "Quy trình kiểm định đầu ra & xử lý 5 sự cố cho {scope} ({kw})",
    "Đo đạc hiệu suất, thử bền & bảo dưỡng định kỳ: {scope} ({kw})",
    "Chẩn đoán lỗi vận hành & tinh chỉnh thực tế: {scope} ({kw})",
)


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
    minutes: int = 55,
    diagram_hint: str = "",
    visual_queries: list[str] | None = None,
    risk_flags: list[str] | None = None,
    prereqs: list[str] | None = None,
    materials: list[str] | None = None,
) -> dict[str, Any]:
    """Construct a concrete, safety-aware, equipment-substitute-ready micro-Day specification."""
    safety_note = "Tuân thủ quy chuẩn an toàn bảo hộ PPE, thông gió, kính bảo hộ, găng tay và phương án mô phỏng/thay thế bằng vật liệu sẵn có."
    scope_full = in_scope.strip()
    if "an toàn" not in scope_full.lower() and "bảo hộ" not in scope_full.lower():
        scope_full = f"{scope_full} ({safety_note})"
    elif "mô phỏng" not in scope_full.lower() and "thay thế" not in scope_full.lower():
        scope_full = f"{scope_full} (kèm phương án thay thế từ vật liệu sẵn có tại chỗ)."

    det = list(details or [])
    if len(det) < 2:
        parts = [p.strip() for p in re.split(r"[;•]", in_scope) if p.strip()]
        det = (
            parts[:2]
            if len(parts) >= 2
            else [
                in_scope.strip(),
                f"Thực thi bằng phương án thay thế tại chỗ và kiểm định an toàn: {concrete_project.strip()}",
            ]
        )
    done_criteria = list(
        dod
        or [
            f"Hoàn thiện đầu ra thực địa có thông số đo kiểm rõ ràng: {concrete_project.strip()}",
            f"Kiểm chứng bảo hộ PPE, nhận diện rủi ro hư hỏng và vật liệu thay thế cho: {in_scope.strip()[:90]}",
        ]
    )
    kws = list(keywords or [])
    if not kws:
        kws = [w for w in re.findall(r"[A-Za-z0-9_]{3,}", topic_id)[:4]] or ["civilization_tech"]
    rflags = list(risk_flags or ["Kiểm tra bảo hộ PPE, thông gió và an toàn thao tác trước khi thực hành"])

    return {
        "topic_id": topic_id,
        "title": title.strip(),
        "in_scope": scope_full,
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
        "materials": list(materials or ["Vật liệu tự nhiên/tái chế tại chỗ", "Dụng cụ tự chế từ bước trước", "Đồ bảo hộ PPE cơ bản"]),
        "prerequisites": list(prereqs or []),
        "risk_flags": rflags,
        "visual_spec": {
            "needed": True,
            "type": "diagram_mermaid",
            "kind": "mermaid",
            "description": diagram_hint or f"Sơ đồ mặt cắt cấu tạo & lưu đồ quy trình cho: {title}",
            "queries": list(visual_queries or [f"{' '.join(kws[:3])} diagram"]),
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
    units: list[Any],
) -> dict[str, Any]:
    flat_units: list[dict[str, Any]] = []
    for item in units:
        if isinstance(item, list):
            flat_units.extend(item)
        elif isinstance(item, dict):
            flat_units.append(item)
    return {
        "chapter_id": chapter_id,
        "title": title.strip(),
        "goal": goal.strip(),
        "units": flat_units,
    }


def u_from_rows(
    uid: str,
    title: str,
    goal: str,
    rows: list[tuple],
    *,
    diff: str = "intermediate",
    expand_stages: bool = True,
) -> dict[str, Any] | list[dict[str, Any]]:
    """Build dedicated V6 Unit(s) from structured topic rows.

    When `expand_stages=True` (default), each engineering/agricultural/craft topic row becomes
    its own tightly-bounded V6 Unit (2 Days for `concept`, 3 Days for practical build milestones:
    Blueprint -> Fabrication -> Calibration/Stress-Test; 1 Day for `review`/`capstone`).
    This guarantees strict Unit Contracts (`already_covered_in_unit` / `next_day_preview`) per
    machine/process and zero cross-row boilerplate collisions.
    """
    if not expand_stages:
        days = []
        for row in rows:
            tid, dtitle, scope, proj, kws, lv = row[:6]
            lt = row[6] if len(row) > 6 else "implementation"
            rf = row[7] if len(row) > 7 else None
            days.append(make_day(tid, dtitle, scope, proj, keywords=list(kws or [tid]), difficulty=lv, lesson_type=lt, risk_flags=rf))
        return make_unit(uid, title, goal, days, difficulty=diff)

    units_list: list[dict[str, Any]] = []
    for r_idx, row in enumerate(rows):
        tid, dtitle, scope, proj, kws, lv = row[:6]
        lt = row[6] if len(row) > 6 else "implementation"
        rf = row[7] if len(row) > 7 else None
        base_kws = list(kws or [tid])
        k0 = base_kws[0] if len(base_kws) > 0 else tid
        k1 = base_kws[1] if len(base_kws) > 1 else f"{tid}_fab"
        k2 = base_kws[2] if len(base_kws) > 2 else f"{tid}_qc"
        k3 = base_kws[3] if len(base_kws) > 3 else None

        sub_uid = f"{uid}_{tid}"
        if lt in ("review", "capstone"):
            d_single = make_day(tid, dtitle, scope, proj, keywords=base_kws, difficulty=lv, lesson_type=lt, risk_flags=rf)
            units_list.append(make_unit(sub_uid, dtitle, scope, [d_single], difficulty=diff))
            continue

        scope_clean = scope.strip().rstrip(".")
        proj_clean = proj.strip().rstrip(".")
        v_idx = r_idx % 5

        if lt == "concept":
            d1 = make_day(
                f"{tid}_p1",
                f"{dtitle} — Phần 1: {_STAGE1_SUFFIXES[v_idx]} ({k0})",
                f"Phân tích nguyên lý gốc, điều kiện biên và định lượng nền tảng của: {scope_clean}.",
                _DELIV1_TEMPLATES[v_idx].format(subject=dtitle[:85], kw=k0),
                keywords=[k0, f"{tid}_theory"],
                difficulty=max(1, lv - 1),
                lesson_type="concept",
                risk_flags=rf,
            )
            d2 = make_day(
                f"{tid}_p2",
                f"{dtitle} — Phần 2: Áp Dụng Thực Địa & Tình Huống Biên ({k1})",
                f"Triển khai quy trình thực tế, khảo sát hiện trường và giải quyết tình huống biên: {scope_clean}.",
                proj_clean,
                keywords=[k1, f"{tid}_practice"] + ([k2] if len(base_kws) > 2 else []),
                difficulty=lv,
                lesson_type="worked_example",
                risk_flags=rf,
            )
            units_list.append(make_unit(sub_uid, f"{title} · {dtitle}", scope_clean, [d1, d2], difficulty=diff))
            continue

        d1 = make_day(
            f"{tid}_p1",
            f"{dtitle} — Phần 1: {_STAGE1_SUFFIXES[v_idx]} ({k0})",
            f"Cơ sở khoa học, nhận diện nguyên liệu tự nhiên/tái chế và tính toán kích thước–tỷ lệ cho: {scope_clean}.",
            _DELIV1_TEMPLATES[v_idx].format(subject=dtitle[:85], kw=k0),
            keywords=[k0, f"{tid}_spec"],
            difficulty=max(1, lv - 1),
            lesson_type="concept",
            risk_flags=rf,
        )
        d2 = make_day(
            f"{tid}_p2",
            f"{dtitle} — Phần 2: {_STAGE2_SUFFIXES[v_idx]} ({k1})",
            f"Quy trình từng bước gia công phôi, xử lý nhiệt/hóa/cơ và lắp ghép hoàn chỉnh: {scope_clean}.",
            proj_clean,
            keywords=[k1, f"{tid}_build"],
            difficulty=lv,
            lesson_type="implementation",
            risk_flags=rf,
        )
        d3 = make_day(
            f"{tid}_p3",
            f"{dtitle} — Phần 3: {_STAGE3_SUFFIXES[v_idx]} ({k2})",
            f"Đo kiểm thông số đầu ra, thử tải thực nghiệm, chẩn đoán hư hỏng và bảo dưỡng dài hạn cho {dtitle}: {scope_clean}.",
            _DELIV3_TEMPLATES[v_idx].format(scope=scope_clean[:95], kw=k2),
            keywords=[k2, f"{tid}_verify"] + ([k3] if k3 else []),
            difficulty=min(5, lv + 1 if lv < 4 else lv),
            lesson_type="lab_practice",
            risk_flags=rf,
        )
        units_list.append(make_unit(sub_uid, f"{title} · {dtitle}", scope_clean, [d1, d2, d3], difficulty=diff))

    return units_list


def build_course_v6(course_spec: dict[str, Any]) -> dict[str, Any]:
    """Assemble, number continuously, smooth difficulty jumps, wire prerequisites, and lock Unit Contracts."""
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
            for d_raw in u["days"]:
                day_num += 1
                d = dict(d_raw)
                tid = slugify_id(d.get("topic_id") or f"{course_id}_d{day_num}", prefix=f"{course_id}_d{day_num}", max_len=52)
                base_tid = tid
                sfx = 2
                while tid in seen_topic_ids:
                    tid = f"{base_tid}_{sfx}"
                    sfx += 1

                explicit_prereqs = [p for p in (d.get("prerequisites") or []) if p in seen_topic_ids]
                if not explicit_prereqs and prev_topic_id and day_num > 1:
                    explicit_prereqs = [prev_topic_id]

                cur_diff = int(d.get("difficulty_level") or 2)
                if prev_diff is not None and d.get("lesson_type") != "capstone" and (cur_diff - prev_diff) >= 2:
                    cur_diff = prev_diff + 1
                prev_diff = cur_diff

                d["day"] = day_num
                d["difficulty_level"] = cur_diff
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

            units_out.append(
                {
                    "unit_id": u_id,
                    "title": u_title,
                    "goal": u.get("goal") or "",
                    "difficulty": u.get("difficulty") or "intermediate",
                    "split_strategy": "component" if len(days_out) > 1 else "single",
                    "disjoint_objectives": [x["in_scope"] for x in days_out],
                    "days": days_out,
                }
            )
        chapters_out.append(
            {
                "chapter_id": ch_id,
                "title": ch_title,
                "goal": ch.get("goal") or "",
                "units": units_out,
            }
        )

    raw_cur = {
        "schema_version": 6,
        "course": {
            "course_id": course_id,
            "title": course_title,
            "domain": course_spec.get("domain") or course_title,
            "archetype": "survival_tech_tree",
            "category": course_spec.get("category") or "specialized",
            "prerequisites_courses": list(course_spec.get("prerequisites_courses") or []),
            "minutes_per_day": int(course_spec.get("minutes_per_day") or 55),
            "summary": course_spec.get("summary") or "",
            "learning_outcomes": list(course_spec.get("learning_outcomes") or []),
            "hardware_notes": list(course_spec.get("hardware_notes") or []),
        },
        "domain_profile": {
            "title": course_title,
            "domain": course_spec.get("domain") or course_title,
            "archetype": "survival_tech_tree",
            "total_days": day_num,
            "persona": course_spec.get("persona")
            or "Tổng Công Trình Sư Tái Thiết Văn Minh, Nông Học, Luyện Kim, Cơ Khí & Bán Dẫn Thực Chiến",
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
    cid = course.get("course_id") or "civ_v6"
    days = flatten_days(cur)
    lines = [
        f"# {course.get('title', 'Civilization Reboot Academy')}",
        "",
        f"> **Mã khóa:** `{cid}` · **Tổng số ngày:** {len(days)} ngày (~{course.get('minutes_per_day', 55)} phút/ngày)",
        f"> **Tiên quyết khóa:** {', '.join(course.get('prerequisites_courses') or []) or 'Không (xuất phát từ bàn tay trắng)'}",
        f"> **Mục tiêu:** {course.get('summary', '')}",
        "",
    ]
    if course.get("hardware_notes"):
        lines.append("> **Nguyên tắc an toàn & thực địa:** " + " | ".join(course["hardware_notes"]))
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
        lines.append(
            "YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, ĐỊNH LƯỢNG RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE."
        )
        lines.append(
            f"Khóa học: {course.get('title', '')} | Chương: {ch_title} | Unit: {d.get('unit_title', '')} | "
            f"Loại bài: {d.get('lesson_type', 'implementation')} (~{d.get('estimated_minutes', 55)} phút)."
        )
        lines.append(
            "Đóng vai Tổng Công trình sư Tái thiết Văn minh (kết hợp tinh hoa Thiên Công Khai Vật, The Knowledge của Lewis Dartnell và kỹ thuật thực nghiệm hiện đại): "
            "giải thích từ nguyên lý vật lý/hóa học/sinh học/kinh tế gốc rễ, cách nhận diện nguyên liệu thô ngoài tự nhiên hoặc từ phế liệu, "
            "kích thước/nhiệt độ/tỷ lệ pha trộn cụ thể, các lỗi làm hỏng phổ biến và cách kiểm định chất lượng đầu ra."
        )
        lines.append(f"- **Phạm vi hôm nay (`in_scope`):** {d.get('in_scope', '')}")
        prior = d.get("already_covered_in_unit") or []
        if prior:
            lines.append(f"- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** {'; '.join(prior[-4:])}")
        if d.get("next_day_preview"):
            lines.append(f"- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** {d['next_day_preview']}")
        lines.append(f"- **Sản phẩm / Quy trình thực địa bắt buộc (`concrete_project`):** {d.get('concrete_project', '')}")
        lines.append(f"- **Tiêu chí hoàn thành:** {'; '.join(d.get('definition_of_done') or [])}")
        v_desc = (d.get("visual_spec") or {}).get("description") or ""
        if v_desc:
            lines.append(f"- **Sơ đồ Mermaid minh họa bắt buộc:** {v_desc}")
        if d.get("risk_flags"):
            lines.append(f"- **Cảnh báo an toàn bảo hộ (PPE) & Pháp lý:** {', '.join(d['risk_flags'])}")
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
    """Build all 14 modular courses + unified complete roadmap, run cross-course dedup + 11-rule audit."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    for stale in out.glob("civilization_complete_*"):
        try:
            stale.unlink()
        except OSError:
            pass

    shared_dedup = DedupIndex()
    cross_dup_hits: list[dict[str, Any]] = []
    manifest_courses: list[dict[str, Any]] = []
    all_built: list[tuple[dict[str, Any], dict[str, Any]]] = []

    for spec in course_specs:
        cur = build_course_v6(spec)
        cid = spec["course_id"]
        days = flatten_days(cur)

        for d in days:
            hits = [h for h in shared_dedup.check_candidate(d) if h["severity"] == "error"]
            for h in hits:
                cross_dup_hits.append(
                    {
                        "course_id": cid,
                        "day": d["day"],
                        "title": d["title"],
                        "other_day": h["other_day"],
                        "other_title": h["other_title"],
                        "other_chapter": h["other_chapter"],
                        "reasons": h["reasons"],
                    }
                )
        shared_dedup.add_many(days)

        rep = audit_curriculum(
            cur,
            domain_profile={"domain": spec["title"], "archetype": "survival_tech_tree"},
            minutes_per_day_budget=int(spec.get("minutes_per_day") or 55),
            strict_pacing=True,
        )
        all_built.append((cur, rep))

        v6_path = out / f"{cid}.v6.json"
        md_path = out / f"{cid}.md"
        toc_path = out / f"{cid}.toc.md"
        audit_path = out / f"{cid}.audit.md"

        atomic_write_json(v6_path, cur)
        write_text_atomic(md_path, render_course_markdown(cur))
        write_text_atomic(toc_path, render_curriculum_toc(cur))
        write_text_atomic(audit_path, render_audit_report_markdown(rep))

        manifest_courses.append(
            {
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
                "v6_json": v6_path.name,
                "markdown_md": md_path.name,
                "toc_md": toc_path.name,
                "audit_md": audit_path.name,
            }
        )

    total_days_all = sum(c["total_days"] for c in manifest_courses)
    unified_id = f"civilization_complete_{total_days_all}d"
    unified_cur = merge_academy_into_single_curriculum(
        [cur for cur, _ in all_built],
        academy_title=academy_meta["academy_title"],
        course_id=unified_id,
        domain="Sinh tồn hậu chiến & Tái thiết Văn minh từ con số 0 đến Công nghiệp, Điện lạnh, Xe hơi, Máy bay, Bán dẫn & CPU",
        archetype="survival_tech_tree",
        summary=academy_meta.get("rationale", ""),
        minutes_per_day=55,
        hardware_notes=academy_meta.get("hardware_or_legal_notes", []),
    )
    unified_rep = audit_curriculum(
        unified_cur,
        domain_profile={"domain": unified_cur["course"]["domain"], "archetype": "survival_tech_tree"},
        minutes_per_day_budget=55,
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
        "archetype": "survival_tech_tree",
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
