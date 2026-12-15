"""Hierarchical curriculum schema, Unit complexity splitter, and bidirectional adapters.

Supports a clear 4-level syllabus structure:
    Course -> Chapter (Module) -> Unit (Topic) -> Day (Atomic Lesson)

Backward compatible with:
  - Legacy V5 flat skeleton JSON (``{"domain_profile": ..., "skeleton": [...]}``)
  - Legacy Markdown roadmaps (``## Day X — Title`` with Prompt / Bài tập / Tags)

Dependency-free (Python standard library only) so it can be imported safely
from CLI tools, unit tests, Web Bridge workers, and Tkinter UI.
"""

from __future__ import annotations

import json
import math
import os
import re
import tempfile
import unicodedata
from collections import defaultdict, deque
from pathlib import Path
from typing import Any, Iterable

SCHEMA_VERSION = 6

LESSON_TYPES = (
    "concept",
    "worked_example",
    "lab_practice",
    "pitfalls_debug",
    "review",
    "capstone",
    "extraction",
    "epilogue",
)

SPLIT_STRATEGIES = (
    "single",
    "component",
    "mastery",
    "partition",
)

VISUAL_TYPES = (
    "diagram_mermaid",
    "photo_wiki",
    "web_ai_illustration",
    "table_comparison",
    "svg_card",
    "none",
)

_LEGACY_KIND_MAP = {
    "lesson": "concept",
    "concept": "concept",
    "theory": "concept",
    "example": "worked_example",
    "case_study": "worked_example",
    "worked_example": "worked_example",
    "implementation": "lab_practice",
    "hands_on": "lab_practice",
    "project": "lab_practice",
    "practice": "lab_practice",
    "lab": "lab_practice",
    "lab_practice": "lab_practice",
    "debug": "pitfalls_debug",
    "pitfalls": "pitfalls_debug",
    "troubleshooting": "pitfalls_debug",
    "pitfalls_debug": "pitfalls_debug",
    "review": "review",
    "capstone": "capstone",
    "extraction": "extraction",
}


def estimate_topic_day_floor(
    key_topics: list[str] | None,
    *,
    minutes_per_day: int = 60,
    depth: str = "standard",
    category: str = "applied",
) -> int:
    """Estimate a realistic minimum day floor from distinct ecosystems/topics to prevent cramming.

    Ensures a branch/chapter listing N distinct major frameworks or sub-domains is never
    squeezed into 1 day per framework in standard/master/academy modes.
    """
    topics = [str(t).strip() for t in (key_topics or []) if str(t).strip()]
    if not topics:
        return 5 if category != "capstone" else 3

    # Count distinct sub-items even when a single string lists "Vue 3, Svelte 5, Angular"
    expanded: list[str] = []
    for item in topics:
        parts = [p.strip() for p in re.split(r"[,;/|]|\s+\+\s+", item) if p.strip()]
        expanded.extend(parts[:12])
    distinct_count = len({p.casefold() for p in expanded}) or len(topics)

    daily_min = max(20, min(240, _as_int(minutes_per_day, 60)))
    time_factor = 60.0 / float(daily_min)
    depth_key = (depth or "standard").strip().lower()
    per_topic_days = {
        "compact": 1.2,
        "standard": 2.0,
        "master": 3.0,
        "comprehensive": 3.2,
        "academy": 3.5,
    }.get(depth_key, 2.0)
    if category == "core":
        per_topic_days *= 1.15
    elif category == "capstone":
        per_topic_days = max(1.5, per_topic_days * 0.8)

    raw_floor = math.ceil(distinct_count * per_topic_days * min(1.5, max(0.65, time_factor)))
    # Include 1 spaced review day per ~7 days
    with_reviews = raw_floor + max(1, raw_floor // 7)
    return max(3, min(180, with_reviews))


def slugify_id(text: str, prefix: str = "item", max_len: int = 48) -> str:
    """Create a deterministic ASCII snake_case identifier from Vietnamese/Unicode text."""
    import hashlib
    raw = str(text or "").replace("đ", "d").replace("Đ", "D")
    norm = unicodedata.normalize("NFKD", raw)
    ascii_only = "".join(ch for ch in norm if not unicodedata.combining(ch))
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", ascii_only).strip("_").lower()
    if not cleaned:
        cleaned = prefix
    if cleaned[0].isdigit():
        cleaned = f"{prefix}_{cleaned}"
    if len(cleaned) > max_len:
        digest = hashlib.sha1(cleaned.encode("utf-8")).hexdigest()[:6]
        keep = max(4, max_len - 7)
        cleaned = f"{cleaned[:keep].rstrip('_')}_{digest}"
    return cleaned or prefix


def _as_str(value: Any, default: str = "") -> str:
    if value is None:
        return default
    return str(value).strip()


def _as_str_list(value: Any) -> list[str]:
    if isinstance(value, str):
        s = value.strip()
        return [s] if s else []
    if not isinstance(value, list):
        return []
    out: list[str] = []
    for item in value:
        s = _as_str(item)
        if s:
            out.append(s)
    return out


def _as_int(value: Any, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def normalize_lesson_type(value: Any, title: str = "") -> str:
    raw = _as_str(value).casefold()
    # Respect explicit canonical V6 lesson_type (including explicit "concept") without overriding via title keywords
    if raw in LESSON_TYPES:
        return raw
    if raw in _LEGACY_KIND_MAP:
        mapped = _LEGACY_KIND_MAP[raw]
        if mapped != "concept":
            return mapped
    t = (title or "").casefold()
    if "capstone" in t or "dự án tổng" in t or "tổng kết khóa" in t:
        return "capstone"
    if t.startswith("ôn tập") or "cumulative review" in t or "kiểm tra tổng hợp" in t:
        return "review"
    if any(w in t for w in ("lỗi thường gặp", "xử lý sự cố", "debug", "chẩn đoán", "bẫy")):
        return "pitfalls_debug"
    if any(w in t for w in ("ví dụ thực tế", "case study", "tình huống mẫu", "định khoản mẫu")):
        return "worked_example"
    if any(w in t for w in ("thực hành", "chế tạo", "lắp ráp", "xây dựng", "viết chương trình", "lab")):
        return "lab_practice"
    return _LEGACY_KIND_MAP.get(raw, "concept")


def normalize_visual_spec(raw: Any, title: str = "", keywords: list[str] | None = None) -> dict[str, Any]:
    if isinstance(raw, dict):
        vtype = _as_str(raw.get("type") or raw.get("kind"), "none").casefold()
        if vtype not in VISUAL_TYPES:
            vtype = "diagram_mermaid" if "mermaid" in vtype or "diagram" in vtype else "none"
        queries = _as_str_list(raw.get("queries") or raw.get("search_queries"))
        return {
            "needed": bool(raw.get("needed", vtype != "none")),
            "type": vtype,
            "description": _as_str(raw.get("description") or raw.get("purpose")),
            "queries": queries or list(keywords or [])[:3],
        }
    return {
        "needed": False,
        "type": "none",
        "description": "",
        "queries": list(keywords or [])[:3],
    }


def compute_unit_day_budget(
    sub_components: list[str] | None = None,
    minutes_per_day: int = 45,
    estimated_minutes_total: int | None = None,
    practice_intensity: int = 1,
    risk_level: int = 1,
    include_pitfalls_day: bool = False,
    include_review_day: bool = False,
    max_days: int = 15,
) -> dict[str, Any]:
    """Compute a justified day count and split strategy for a large Unit.

    Hard anti-inflation rule:
      - Never allocate more days than distinct, non-overlapping sub-objectives.
      - Respects the learner's ``minutes_per_day`` budget.
    """
    daily_min = max(15, min(240, _as_int(minutes_per_day, 45)))
    clean_subs = [s.strip() for s in (sub_components or []) if str(s).strip()]

    # Deduplicate sub-components case-insensitively while preserving order
    seen: set[str] = set()
    unique_subs: list[str] = []
    for s in clean_subs:
        k = s.casefold()
        if k not in seen:
            seen.add(k)
            unique_subs.append(s)

    if len(unique_subs) <= 1:
        # Either truly atomic (1 day) or mastery-progression split if heavy practice/risk
        total_min = _as_int(estimated_minutes_total, daily_min)
        if total_min <= int(daily_min * 1.35) and practice_intensity <= 1 and risk_level <= 1:
            return {
                "recommended_days": 1,
                "split_strategy": "single",
                "disjoint_objectives": unique_subs or ["Làm chủ khái niệm và hoàn thành bài tập kiểm chứng"],
                "rationale": f"Chủ đề gọn (≤ {daily_min} phút), đủ học trọn vẹn trong 1 Day.",
            }
        # Mastery split with strictly disjoint roles
        base_name = unique_subs[0] if unique_subs else "Chủ đề"
        roles = [
            ("concept", f"Bản chất & nguyên lý cốt lõi: {base_name}"),
            ("worked_example", f"Phân tích ví dụ thực tế trọn vẹn (Input → Output): {base_name}"),
        ]
        if practice_intensity >= 2 or total_min > daily_min * 2:
            roles.append(("lab_practice", f"Thực hành áp dụng & tạo đầu ra kiểm chứng: {base_name}"))
        if include_pitfalls_day or risk_level >= 2:
            roles.append(("pitfalls_debug", f"Lỗi thường gặp, rủi ro an toàn & xử lý sự cố: {base_name}"))
        if include_review_day:
            roles.append(("review", f"Ôn tập tổng hợp & tình huống kiểm tra: {base_name}"))
        max_by_time = max(2, math.ceil(total_min / daily_min)) if estimated_minutes_total else len(roles)
        chosen = roles[: min(len(roles), max_by_time, max_days)]
        return {
            "recommended_days": len(chosen),
            "split_strategy": "mastery",
            "slot_types": [r[0] for r in chosen],
            "disjoint_objectives": [r[1] for r in chosen],
            "rationale": (
                f"Unit đơn khối nhưng sâu ({total_min} phút, thực hành={practice_intensity}, rủi ro={risk_level}) "
                f"→ tách theo chiều sâu thành thạo thành {len(chosen)} Day vai trò rời nhau."
            ),
        }

    # Multi-component Unit: each sub-component is an orthogonal slice.
    # If daily_min is very large (>= 90m), small sub-components can be paired,
    # otherwise 1 sub-component = 1 Day (never inflating past disjoint objectives).
    objectives = list(unique_subs)
    slot_types = ["concept" if i == 0 else "lab_practice" for i in range(len(objectives))]
    if include_pitfalls_day or risk_level >= 3:
        objectives.append("Lỗi thường gặp, biên giới áp dụng & xử lý sự cố toàn Unit")
        slot_types.append("pitfalls_debug")
    if include_review_day and len(unique_subs) >= 3:
        objectives.append("Tổng hợp liên kết các thành phần & mini-case kiểm chứng")
        slot_types.append("review")

    # Pack if daily budget is large and estimated total minutes clearly fit in fewer days
    if estimated_minutes_total and daily_min >= 90:
        time_cap = max(1, math.ceil(estimated_minutes_total / daily_min))
        if time_cap < len(objectives):
            # Merge adjacent sub-components cleanly instead of truncating knowledge
            group_size = math.ceil(len(objectives) / time_cap)
            packed_obj = []
            packed_types = []
            for idx in range(0, len(objectives), group_size):
                chunk = objectives[idx : idx + group_size]
                packed_obj.append(" + ".join(chunk))
                packed_types.append(slot_types[idx])
            objectives = packed_obj
            slot_types = packed_types

    objectives = objectives[:max_days]
    slot_types = slot_types[:max_days]
    return {
        "recommended_days": len(objectives),
        "split_strategy": "component",
        "slot_types": slot_types,
        "disjoint_objectives": objectives,
        "rationale": (
            f"Unit gồm {len(unique_subs)} thành phần độc lập → chia theo cấu trúc thành "
            f"{len(objectives)} Day không chồng lấn (mỗi Day ~{daily_min} phút)."
        ),
    }


def _normalize_day_item(
    raw: dict[str, Any],
    fallback_day: int,
    chapter_id: str,
    chapter_title: str,
    unit_id: str,
    unit_title: str,
) -> dict[str, Any]:
    day_num = _as_int(raw.get("day"), fallback_day)
    title = _as_str(raw.get("title") or raw.get("topic"), f"Bài học ngày {day_num}")
    topic_id = _as_str(raw.get("topic_id")) or slugify_id(f"{title}_d{day_num}", prefix=f"day_{day_num}")
    lesson_type = normalize_lesson_type(raw.get("lesson_type") or raw.get("kind"), title=title)
    details = _as_str_list(raw.get("details"))
    keywords = _as_str_list(raw.get("keywords"))
    core_concepts = _as_str_list(raw.get("core_concepts")) or keywords[:4]
    concrete_example = _as_str(raw.get("concrete_example") or raw.get("concrete_project") or raw.get("deliverable"))
    deliverable = _as_str(raw.get("deliverable") or raw.get("concrete_project") or concrete_example)
    in_scope = _as_str(raw.get("in_scope")) or ("; ".join(details[:3]) if details else title)

    item = {
        "day": day_num,
        "chapter_id": _as_str(raw.get("chapter_id"), chapter_id),
        "chapter_title": _as_str(raw.get("chapter_title") or raw.get("phase"), chapter_title),
        "unit_id": _as_str(raw.get("unit_id"), unit_id),
        "unit_title": _as_str(raw.get("unit_title"), unit_title),
        "topic_id": topic_id,
        "title": title,
        "topic": title,  # alias for V5 compatibility
        "phase": _as_str(raw.get("phase") or raw.get("chapter_title"), chapter_title),
        "lesson_type": lesson_type,
        "kind": _as_str(raw.get("kind"), lesson_type),
        "estimated_minutes": _as_int(raw.get("estimated_minutes"), 30),
        "difficulty_level": max(1, min(5, _as_int(raw.get("difficulty_level"), 2))),
        "in_scope": in_scope,
        "already_covered_in_unit": _as_str_list(raw.get("already_covered_in_unit")),
        "next_day_preview": _as_str(raw.get("next_day_preview")),
        "core_concepts": core_concepts,
        "concrete_example": concrete_example,
        "concrete_project": _as_str(raw.get("concrete_project") or deliverable),
        "deliverable": deliverable,
        "materials": _as_str_list(raw.get("materials")),
        "definition_of_done": _as_str_list(raw.get("definition_of_done")),
        "details": details,
        "keywords": keywords or core_concepts,
        "prerequisites": _as_str_list(raw.get("prerequisites")),
        "visual_spec": normalize_visual_spec(raw.get("visual_spec"), title=title, keywords=keywords or core_concepts),
        "risk_flags": _as_str_list(raw.get("risk_flags")),
        "source_files": _as_str_list(raw.get("source_files")),
        "page_range": _as_str(raw.get("page_range")),
        "prompt": _as_str(raw.get("prompt")),
        "exercises": _as_str_list(raw.get("exercises")),
        "tags": _as_str_list(raw.get("tags")),
    }
    if raw.get("pedagogy_mode"):
        item["pedagogy_mode"] = _as_str(raw.get("pedagogy_mode"))
    if raw.get("plot_anchors"):
        pa = raw.get("plot_anchors")
        item["plot_anchors"] = (
            [str(x).strip() for x in pa if str(x).strip()]
            if isinstance(pa, (list, tuple))
            else _as_str(pa)
        )
    return item


def build_unit_contracts(curriculum: dict[str, Any]) -> dict[str, Any]:
    """Populate ``already_covered_in_unit`` and ``next_day_preview`` on every Day.

    Ensures each multi-day Unit locks boundaries between consecutive days so
    the AI never repeats yesterday's content or steals tomorrow's scope.
    """
    for chapter in curriculum.get("chapters", []):
        for unit in chapter.get("units", []):
            days = unit.get("days", [])
            prior_summaries: list[str] = []
            for idx, day_obj in enumerate(days):
                day_obj["already_covered_in_unit"] = list(prior_summaries)
                if idx + 1 < len(days):
                    nxt = days[idx + 1]
                    day_obj["next_day_preview"] = f"Day {nxt['day']}: {nxt['title']} ({nxt.get('in_scope', '')[:120]})"
                else:
                    day_obj["next_day_preview"] = ""
                summary = f"Day {day_obj['day']} ({day_obj['title']}): {day_obj.get('in_scope', '')[:100]}"
                prior_summaries.append(summary)
    return curriculum


def normalize_curriculum(data: dict[str, Any]) -> dict[str, Any]:
    """Normalize either a V6 hierarchical curriculum or a legacy V5 skeleton into canonical V6."""
    if not isinstance(data, dict):
        raise ValueError("Curriculum payload phải là dict JSON.")

    domain_profile = dict(data.get("domain_profile") or {})
    course_meta = dict(data.get("course") or {})
    title = _as_str(course_meta.get("title") or domain_profile.get("title") or data.get("domain"), "Untitled Course")
    domain_profile.setdefault("title", title)
    course_meta.setdefault("title", title)
    course_meta.setdefault("domain", _as_str(data.get("domain") or domain_profile.get("domain") or title))
    course_meta.setdefault("archetype", _as_str(domain_profile.get("archetype") or course_meta.get("archetype")))
    pedagogy_mode = _as_str(course_meta.get("pedagogy_mode") or domain_profile.get("pedagogy_mode"))
    if pedagogy_mode:
        course_meta["pedagogy_mode"] = pedagogy_mode
        domain_profile["pedagogy_mode"] = pedagogy_mode
    course_meta.setdefault("minutes_per_day", _as_int(course_meta.get("minutes_per_day") or domain_profile.get("minutes_per_day"), 45))
    course_meta.setdefault("learning_outcomes", _as_str_list(course_meta.get("learning_outcomes")))
    course_meta.setdefault("prerequisites", _as_str_list(course_meta.get("prerequisites")))

    chapters_out: list[dict[str, Any]] = []

    if isinstance(data.get("chapters"), list) and data["chapters"]:
        day_counter = 1
        for ch_idx, raw_ch in enumerate(data["chapters"], start=1):
            if not isinstance(raw_ch, dict):
                continue
            ch_title = _as_str(raw_ch.get("title") or raw_ch.get("name"), f"Chương {ch_idx}")
            ch_id = _as_str(raw_ch.get("chapter_id") or raw_ch.get("id")) or f"ch_{ch_idx:02d}_{slugify_id(ch_title, 'ch', 24)}"
            raw_units = raw_ch.get("units")
            units_out: list[dict[str, Any]] = []

            if isinstance(raw_units, list) and raw_units:
                for u_idx, raw_u in enumerate(raw_units, start=1):
                    if not isinstance(raw_u, dict):
                        continue
                    u_title = _as_str(raw_u.get("title") or raw_u.get("name"), f"Học phần {ch_idx}.{u_idx}")
                    u_id = _as_str(raw_u.get("unit_id") or raw_u.get("id")) or f"{ch_id}_u{u_idx:02d}"
                    raw_days = raw_u.get("days") if isinstance(raw_u.get("days"), list) else []
                    norm_days = []
                    for rd in raw_days:
                        if not isinstance(rd, dict):
                            continue
                        nd = _normalize_day_item(rd, day_counter, ch_id, ch_title, u_id, u_title)
                        day_counter = max(day_counter + 1, nd["day"] + 1)
                        norm_days.append(nd)
                    strategy = _as_str(raw_u.get("split_strategy"), "single" if len(norm_days) <= 1 else "component")
                    if strategy not in SPLIT_STRATEGIES:
                        strategy = "component" if len(norm_days) > 1 else "single"
                    units_out.append({
                        "unit_id": u_id,
                        "title": u_title,
                        "goal": _as_str(raw_u.get("goal")),
                        "split_strategy": strategy,
                        "disjoint_objectives": _as_str_list(raw_u.get("disjoint_objectives")) or [d["title"] for d in norm_days],
                        "days": norm_days,
                    })
            elif isinstance(raw_ch.get("days"), list):
                # Chapter directly holds days -> wrap into 1 default unit per distinct unit_id or single unit
                u_id = f"{ch_id}_u01"
                u_title = ch_title
                norm_days = []
                for rd in raw_ch["days"]:
                    if not isinstance(rd, dict):
                        continue
                    nd = _normalize_day_item(rd, day_counter, ch_id, ch_title, u_id, u_title)
                    day_counter = max(day_counter + 1, nd["day"] + 1)
                    norm_days.append(nd)
                units_out.append({
                    "unit_id": u_id,
                    "title": u_title,
                    "goal": _as_str(raw_ch.get("goal")),
                    "split_strategy": "component" if len(norm_days) > 1 else "single",
                    "disjoint_objectives": [d["title"] for d in norm_days],
                    "days": norm_days,
                })

            ch_entry = {
                "chapter_id": ch_id,
                "chapter_num": _as_int(raw_ch.get("chapter_num"), ch_idx),
                "title": ch_title,
                "goal": _as_str(raw_ch.get("goal")),
                "scope_in": _as_str_list(raw_ch.get("scope_in")),
                "scope_out": _as_str_list(raw_ch.get("scope_out")),
                "prerequisites": _as_str_list(raw_ch.get("prerequisites")),
                "difficulty": max(1, min(5, _as_int(raw_ch.get("difficulty"), 2))),
                "safety_or_policy_notes": _as_str(raw_ch.get("safety_or_policy_notes")),
                "units": units_out,
            }
            if raw_ch.get("module_id"):
                ch_entry["module_id"] = _as_str(raw_ch.get("module_id"))
            if raw_ch.get("module_title"):
                ch_entry["module_title"] = _as_str(raw_ch.get("module_title"))
            chapters_out.append(ch_entry)
    elif isinstance(data.get("skeleton"), list):
        # Legacy V5 flat skeleton -> group contiguous/unique phases into Chapters
        phase_map_by_name: dict[str, dict[str, Any]] = {}
        for p in (data.get("phase_map") or {}).get("phases", []) if isinstance(data.get("phase_map"), dict) else []:
            if isinstance(p, dict) and p.get("name"):
                phase_map_by_name[_as_str(p["name"])] = p

        chapter_buckets: list[tuple[str, list[dict[str, Any]]]] = []
        chapter_lookup: dict[str, int] = {}
        for idx, raw_day in enumerate(data["skeleton"], start=1):
            if not isinstance(raw_day, dict):
                continue
            pname = _as_str(raw_day.get("phase") or raw_day.get("chapter_title"), "Chương 1: Nền tảng")
            if pname not in chapter_lookup:
                chapter_lookup[pname] = len(chapter_buckets)
                chapter_buckets.append((pname, []))
            chapter_buckets[chapter_lookup[pname]][1].append(raw_day)

        for ch_idx, (pname, raw_days) in enumerate(chapter_buckets, start=1):
            pmeta = phase_map_by_name.get(pname, {})
            ch_id = _as_str(pmeta.get("id")) or f"ch_{ch_idx:02d}_{slugify_id(pname, 'ch', 24)}"
            # Group days into Units if unit_id present, else detect multi-part prefix (e.g., "X - Phần 1", "X P2")
            units_out = _group_legacy_days_into_units(raw_days, ch_id, pname)
            chapters_out.append({
                "chapter_id": ch_id,
                "chapter_num": ch_idx,
                "title": pname,
                "goal": _as_str(pmeta.get("goal")),
                "scope_in": _as_str_list(pmeta.get("scope_in")),
                "scope_out": _as_str_list(pmeta.get("scope_out")),
                "prerequisites": _as_str_list(pmeta.get("prerequisites")),
                "difficulty": max(1, min(5, _as_int(pmeta.get("difficulty"), 2))),
                "safety_or_policy_notes": _as_str(pmeta.get("safety_or_policy_notes")),
                "units": units_out,
            })
    else:
        raise ValueError("Curriculum phải có trường 'chapters' (V6) hoặc 'skeleton' (V5).")

    curriculum = {
        "schema_version": SCHEMA_VERSION,
        "course": course_meta,
        "domain_profile": domain_profile,
        "coverage": data.get("coverage", []),
        "chapters": chapters_out,
    }
    build_unit_contracts(curriculum)
    total_days = len(flatten_days(curriculum))
    curriculum["course"]["total_days"] = total_days
    curriculum["domain_profile"]["total_days"] = total_days
    return curriculum


_MULTIPART_PREFIX_RE = re.compile(
    r"^(?P<base>.+?)\s*(?:[-–—:]\s*(?:phần|p\.?|bước|giai đoạn)\s*\d+|\b(?:p|phần)\s*\d+\s*:)",
    re.IGNORECASE,
)


def _group_legacy_days_into_units(
    raw_days: list[dict[str, Any]], chapter_id: str, chapter_title: str
) -> list[dict[str, Any]]:
    units: list[dict[str, Any]] = []
    current_unit: dict[str, Any] | None = None

    for idx, rd in enumerate(raw_days, start=1):
        title = _as_str(rd.get("title") or rd.get("topic"), f"Bài {idx}")
        explicit_uid = _as_str(rd.get("unit_id"))
        m = _MULTIPART_PREFIX_RE.match(title)
        inferred_base = m.group("base").strip(" :-–—") if m else ""

        if explicit_uid:
            u_key = explicit_uid
            u_title = _as_str(rd.get("unit_title"), title)
        elif inferred_base and len(inferred_base) >= 6:
            u_key = f"{chapter_id}_u_{slugify_id(inferred_base, 'u', 28)}"
            u_title = inferred_base
        else:
            u_key = f"{chapter_id}_u{len(units) + 1:02d}"
            u_title = title

        if current_unit is not None and current_unit["unit_id"] == u_key:
            nd = _normalize_day_item(rd, idx, chapter_id, chapter_title, u_key, current_unit["title"])
            current_unit["days"].append(nd)
            current_unit["split_strategy"] = "component"
            current_unit["disjoint_objectives"].append(nd["title"])
        else:
            nd = _normalize_day_item(rd, idx, chapter_id, chapter_title, u_key, u_title)
            current_unit = {
                "unit_id": u_key,
                "title": u_title,
                "goal": "",
                "split_strategy": "single",
                "disjoint_objectives": [nd["title"]],
                "days": [nd],
            }
            units.append(current_unit)
    return units


def iter_days(curriculum: dict[str, Any]) -> Iterable[dict[str, Any]]:
    for ch in curriculum.get("chapters", []):
        for unit in ch.get("units", []):
            for day in unit.get("days", []):
                yield day


def flatten_days(curriculum: dict[str, Any]) -> list[dict[str, Any]]:
    return list(iter_days(curriculum))


def to_legacy_v5_plan(curriculum: dict[str, Any]) -> dict[str, Any]:
    """Convert canonical V6 curriculum into V5 ``{"domain_profile", "coverage", "skeleton"}``."""
    skeleton = []
    for day in iter_days(curriculum):
        item = dict(day)
        item["topic"] = day["title"]
        item["phase"] = day["chapter_title"]
        item["kind"] = day.get("kind") or day.get("lesson_type") or "lesson"
        skeleton.append(item)
    return {
        "domain_profile": dict(curriculum.get("domain_profile") or {}),
        "coverage": list(curriculum.get("coverage") or []),
        "skeleton": skeleton,
    }


def parse_markdown_roadmap(markdown_text: str, title: str = "") -> dict[str, Any]:
    """Parse an AskCpl ``## Day X — Title`` Markdown roadmap into canonical V6 (with V6 metadata roundtrip)."""
    text = (markdown_text or "").replace("\r\n", "\n").replace("\r", "\n").replace("\x00", "")
    # Prefer the real top-level H1 course title inside the Markdown over raw file stem
    m_h1 = re.search(r"(?m)^#\s+(?!Chương\b|Phase\b|Module\b)(.+)$", text, re.IGNORECASE)
    if m_h1:
        extracted_h1 = re.sub(r"^Roadmap:\s*", "", m_h1.group(1).strip(), flags=re.IGNORECASE).strip()
        if extracted_h1 and (not title or re.fullmatch(r"[a-z0-9_-]+", title.strip())):
            title = extracted_h1
    if not title:
        m_title = re.search(r"(?m)^#\s+(.+)$", text)
        title = m_title.group(1).strip() if m_title else "Imported Roadmap"

    # Optional phase headings `## Phase ...` or `# Chương ...` before Day headings
    lines = text.splitlines()
    current_phase = "Chương 1: Tổng quan"
    phase_by_pos: list[tuple[int, str]] = []
    offset = 0
    for line in lines:
        if re.match(r"^#{1,3}\s+(?:Phase|Chương|Module|Phần)\b", line, re.IGNORECASE):
            phase_by_pos.append((offset, re.sub(r"^#+\s*", "", line).strip()))
        offset += len(line) + 1

    day_re = re.compile(r"(?m)^##\s+Day\s+(\d+)[a-zA-Z]?\s*[—–-]\s*(.+?)\s*$")
    matches = list(day_re.finditer(text))
    skeleton: list[dict[str, Any]] = []
    phase_idx = 0
    seen_day_nums: set[int] = set()
    has_duplicate_days = False

    for idx, match in enumerate(matches):
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end]
        day_num = int(match.group(1))
        if day_num in seen_day_nums:
            has_duplicate_days = True
        seen_day_nums.add(day_num)
        day_title = match.group(2).strip()

        while phase_idx < len(phase_by_pos) and phase_by_pos[phase_idx][0] < match.start():
            current_phase = phase_by_pos[phase_idx][1]
            phase_idx += 1

        sources: list[str] = []
        m_src = re.search(r"<!--\s*sources:\s*([^>]+)\s*-->", body, re.IGNORECASE)
        if m_src:
            sources = [s.strip() for s in m_src.group(1).split(",") if s.strip()]
        m_pages = re.search(r"<!--\s*pages:\s*([0-9\-]+)\s*-->", body, re.IGNORECASE)
        page_range = m_pages.group(1).strip() if m_pages else ""

        m_prompt = re.search(r"\*\*Prompt:\*\*(.*?)(?=\*\*Bài tập:\*\*|\*\*Tags:\*\*|\Z)", body, re.DOTALL)
        prompt_text = m_prompt.group(1).strip() if m_prompt else ""

        m_ex = re.search(r"\*\*Bài tập:\*\*(.*?)(?=\*\*Tags:\*\*|\Z)", body, re.DOTALL)
        exercises: list[str] = []
        if m_ex:
            for ln in m_ex.group(1).splitlines():
                cleaned = re.sub(r"^\s*[-*•]\s*", "", ln).strip()
                if cleaned and cleaned != "---":
                    exercises.append(cleaned)

        m_tags = re.search(r"\*\*Tags:\*\*(.*?)(?=\n---|\Z)", body, re.DOTALL)
        tags = re.findall(r"#[^\s,#]+", m_tags.group(1)) if m_tags else []
        keywords = [t.lstrip("#") for t in tags if not re.match(r"^#(roadmap|day\d+)$", t, re.IGNORECASE)]

        # Roundtrip V6 structured metadata rendered by v6_library_builder / academy_builder
        m_unit = re.search(r"\bUnit:\s*([^|\n]+)", prompt_text)
        unit_title_val = m_unit.group(1).strip() if m_unit else ""
        m_ltype = re.search(r"Loại\s*bài:\s*([a-z_]+)", prompt_text, re.IGNORECASE)
        raw_ltype = m_ltype.group(1).strip().lower() if m_ltype else ""
        m_mins = re.search(r"~(\d+)\s*phút", prompt_text, re.IGNORECASE)
        est_mins = int(m_mins.group(1)) if m_mins else 60
        m_diff = re.search(r"Độ\s*khó\s*([1-5])\s*/\s*5", prompt_text, re.IGNORECASE)
        diff_lvl = int(m_diff.group(1)) if m_diff else None
        m_risk = re.search(r"(?:Lưu ý an toàn|Cảnh báo\s*/\s*Lưu ý đặc thù|Cảnh báo an toàn bảo hộ)[^:]*:\*\*\s*(.+)", prompt_text)
        risk_flags = [x.strip() for x in re.split(r"[;,]", m_risk.group(1)) if x.strip()] if m_risk else []

        m_scope = re.search(r"Phạm vi(?:\s+trọng\s+tâm)?\s+hôm nay[^:]*:\*\*\s*(.+)", prompt_text)
        m_proj = re.search(r"(?:Sản phẩm|Ví dụ/Đầu ra)[^:]*:\*\*\s*(.+)", prompt_text)
        m_dod = re.search(r"Tiêu chí hoàn thành[^:]*:\*\*\s*(.+)", prompt_text)
        m_vis = re.search(r"Sơ đồ Mermaid[^:]*:\*\*\s*(.+)", prompt_text)

        concrete_ex = (m_proj.group(1).strip() if m_proj else "") or (exercises[-1] if exercises else "")
        in_scope_val = (m_scope.group(1).strip() if m_scope else "") or day_title
        dod_list = [x.strip() for x in m_dod.group(1).split(";") if x.strip()] if m_dod else []
        vis_spec = {"needed": True, "type": "diagram_mermaid", "description": m_vis.group(1).strip()} if m_vis else None

        ltype_norm = normalize_lesson_type(raw_ltype, title=day_title)
        item_dict: dict[str, Any] = {
            "day": day_num,
            "topic_id": slugify_id(f"{day_title}_d{idx + 1}", prefix=f"day_{idx + 1}"),
            "topic": day_title,
            "phase": current_phase,
            "kind": ltype_norm,
            "lesson_type": ltype_norm,
            "estimated_minutes": est_mins,
            "in_scope": in_scope_val,
            "concrete_example": concrete_ex,
            "deliverable": concrete_ex,
            "definition_of_done": dod_list,
            "details": exercises[:3] or [day_title],
            "keywords": keywords[:6],
            "prerequisites": [],
            "source_files": sources,
            "page_range": page_range,
            "prompt": prompt_text,
            "exercises": exercises,
            "tags": tags,
        }
        if unit_title_val:
            item_dict["unit_title"] = unit_title_val
            item_dict["unit_id"] = slugify_id(f"{current_phase}_{unit_title_val}", prefix="unit")
        if diff_lvl is not None:
            item_dict["difficulty_level"] = diff_lvl
        if risk_flags:
            item_dict["risk_flags"] = risk_flags
        if vis_spec:
            item_dict["visual_spec"] = vis_spec
        skeleton.append(item_dict)

    # Auto-renumber duplicate expanded sub-days (e.g. legacy "(Phần k/n)" files) sequentially
    if has_duplicate_days:
        for seq_i, item in enumerate(skeleton, start=1):
            item["orig_day"] = item["day"]
            item["day"] = seq_i

    m_course_min = re.search(r"~(\d+)\s*phút/ngày", text, re.IGNORECASE)
    course_mins = int(m_course_min.group(1)) if m_course_min else 60

    return normalize_curriculum({
        "domain_profile": {"title": title, "total_days": len(skeleton), "minutes_per_day": course_mins},
        "skeleton": skeleton,
    })


def render_curriculum_toc(curriculum: dict[str, Any]) -> str:
    """Render a readable hierarchical Markdown TOC (Course -> Chapter -> Unit -> Day)."""
    norm = normalize_curriculum(curriculum) if "chapters" not in curriculum else curriculum
    course = norm.get("course", {})
    lines = [
        f"# Giáo trình: {course.get('title') or 'Untitled'}",
        "",
        f"- **Lĩnh vực:** {course.get('domain') or 'N/A'}",
        f"- **Nhóm ngành (Archetype):** {course.get('archetype') or 'auto'}",
        f"- **Tổng thời lượng:** {len(norm.get('chapters', []))} Chương · {course.get('total_days', 0)} Ngày (~{course.get('minutes_per_day', 45)} phút/ngày)",
        "",
    ]
    if course.get("learning_outcomes"):
        lines.append("## Mục tiêu đầu ra toàn khóa")
        for oc in course["learning_outcomes"]:
            lines.append(f"- {oc}")
        lines.append("")

    for ch in norm.get("chapters", []):
        ch_days = [d for u in ch.get("units", []) for d in u.get("days", [])]
        day_span = f"Day {ch_days[0]['day']}–{ch_days[-1]['day']}" if ch_days else "0 Day"
        lines.append(f"## Chương {ch.get('chapter_num', '')}: {ch.get('title')} ({day_span} · Độ khó {ch.get('difficulty', 2)}/5)")
        if ch.get("goal"):
            lines.append(f"> **Mục tiêu:** {ch['goal']}")
        if ch.get("scope_in"):
            lines.append(f"- *Trong phạm vi:* {', '.join(ch['scope_in'])}")
        if ch.get("scope_out"):
            lines.append(f"- *Ngoài phạm vi (tránh trùng):* {', '.join(ch['scope_out'])}")
        if ch.get("safety_or_policy_notes"):
            lines.append(f"- ⚠️ *Lưu ý an toàn/chính sách:* {ch['safety_or_policy_notes']}")
        for unit in ch.get("units", []):
            udays = unit.get("days", [])
            if len(udays) > 1:
                lines.append(f"### Unit: {unit.get('title')} ({len(udays)} ngày · chiến lược `{unit.get('split_strategy')}`)")
            for d in udays:
                vtype = (d.get("visual_spec") or {}).get("type", "none")
                vtag = f" · 🖼️ `{vtype}`" if vtype and vtype != "none" else ""
                lines.append(
                    f"- **Day {d['day']}** [{d.get('lesson_type', 'concept')} · {d.get('estimated_minutes', 30)}p{vtag}]: "
                    f"{d['title']}"
                )
        lines.append("")
    return ("\n".join(lines).rstrip() + "\n").replace("\x00", "\\0")


def render_curriculum_markdown(
    curriculum: dict[str, Any], lessons_by_day: dict[int, dict[str, Any]] | None = None
) -> str:
    """Export canonical V6 curriculum to standard ``## Day X — Title`` Markdown."""
    norm = normalize_curriculum(curriculum) if "chapters" not in curriculum else curriculum
    lessons = lessons_by_day or {}
    lines = [f"# Roadmap: {norm.get('course', {}).get('title') or 'Untitled'}", ""]
    for ch in norm.get("chapters", []):
        lines.append(f"### Chương {ch.get('chapter_num', '')}: {ch.get('title')}")
        lines.append("")
        for unit in ch.get("units", []):
            for d in unit.get("days", []):
                day_num = d["day"]
                lobj = lessons.get(day_num, {})
                prompt = _as_str(lobj.get("prompt") or d.get("prompt"))
                if not prompt:
                    prior = "; ".join(d.get("already_covered_in_unit") or [])
                    prior_clause = f" KHÔNG lặp lại phần đã học trong Unit: [{prior}]." if prior else ""
                    next_clause = f" KHÔNG lấn sang ngày kế tiếp: [{d['next_day_preview']}]." if d.get("next_day_preview") else ""
                    prompt = (
                        f"LUÔN TRẢ LỜI BẰNG TIẾNG VIỆT. Chủ đề: {d['title']} (Chương: {ch['title']} | Loại: {d['lesson_type']}). "
                        f"Phạm vi duy nhất hôm nay: {d['in_scope']}. "
                        f"Ví dụ/Đầu ra bắt buộc: {d.get('concrete_example') or d.get('deliverable') or d['title']}."
                        f"{prior_clause}{next_clause} "
                        f"Hoàn thành khi: {'; '.join(d.get('definition_of_done') or ['Hiểu và tự kiểm chứng ví dụ'])}. "
                        f"Bắt buộc có ví dụ cụ thể từng bước (Input → Output), cảnh báo lỗi/an toàn nếu liên quan, "
                        f"và in toàn bộ bài tập kèm đáp án mẫu cùng lúc (KHÔNG tạo quiz tương tác chờ trả lời)."
                    )
                exercises = _as_str_list(lobj.get("exercises")) or _as_str_list(d.get("exercises")) or [
                    f"Thực hành: {d.get('deliverable') or d['title']}",
                    "Đối chiếu kết quả với checklist hoàn thành và xử lý trường hợp biên",
                ]
                tags = _as_str_list(lobj.get("tags")) or _as_str_list(d.get("tags")) or [
                    "#roadmap",
                    f"#day{day_num}",
                    f"#{d.get('lesson_type', 'concept')}",
                    *[f"#{slugify_id(k, 'kw', 24)}" for k in (d.get("keywords") or [])[:4]],
                ]
                lines.append(f"## Day {day_num} — {d['title']}")
                if d.get("source_files"):
                    lines.append(f"<!-- sources: {', '.join(d['source_files'])} -->")
                if d.get("page_range"):
                    lines.append(f"<!-- pages: {d['page_range']} -->")
                lines.extend([
                    "**Prompt:**",
                    prompt,
                    "",
                    "**Bài tập:**",
                    *[f"- {ex}" for ex in exercises],
                    "",
                    "**Tags:**",
                    " ".join(tags),
                    "",
                    "---",
                    "",
                ])
    return "\n".join(lines).replace("\x00", "\\0")


def check_prerequisite_dag(days: list[dict[str, Any]]) -> dict[str, Any]:
    """Validate prerequisite graph: missing IDs, forward references, and cycles."""
    by_id: dict[str, dict[str, Any]] = {}
    for d in days:
        tid = _as_str(d.get("topic_id"))
        if tid and tid not in by_id:
            by_id[tid] = d

    missing: list[tuple[int, str, str]] = []
    forward: list[tuple[int, str, str, int]] = []
    edges: dict[str, list[str]] = defaultdict(list)

    for d in days:
        dnum = _as_int(d.get("day"), 0)
        tid = _as_str(d.get("topic_id"))
        for req in _as_str_list(d.get("prerequisites")):
            if req == tid:
                continue
            if req not in by_id:
                missing.append((dnum, tid, req))
            else:
                req_day = _as_int(by_id[req].get("day"), 0)
                if req_day >= dnum:
                    forward.append((dnum, tid, req, req_day))
                edges[tid].append(req)

    # Detect cycles via 3-color DFS
    state: dict[str, int] = {}
    cycles: list[list[str]] = []
    stack: list[str] = []

    def dfs(node: str) -> None:
        state[node] = 1
        stack.append(node)
        for nxt in edges.get(node, []):
            st = state.get(nxt, 0)
            if st == 1:
                idx = stack.index(nxt)
                cycles.append(stack[idx:] + [nxt])
            elif st == 0:
                dfs(nxt)
        stack.pop()
        state[node] = 2

    for tid in list(by_id.keys()):
        if state.get(tid, 0) == 0:
            dfs(tid)

    return {
        "valid": not (missing or forward or cycles),
        "missing": missing,
        "forward": forward,
        "cycles": cycles,
    }


def topological_sort_days(days: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return days ordered so prerequisites always precede dependents (stable on original day order; never drops duplicate/empty IDs)."""
    by_key: dict[str, dict[str, Any]] = {}
    orig_pos: dict[str, int] = {}
    first_key_for_tid: dict[str, str] = {}
    for idx, d in enumerate(days):
        tid = _as_str(d.get("topic_id"))
        key = tid if (tid and tid not in by_key) else f"__pos_{idx}_{tid or 'anon'}"
        by_key[key] = d
        orig_pos[key] = idx
        if tid and tid not in first_key_for_tid:
            first_key_for_tid[tid] = key

    indegree: dict[str, int] = {k: 0 for k in by_key}
    dependents: dict[str, list[str]] = defaultdict(list)

    for key, d in by_key.items():
        for req in _as_str_list(d.get("prerequisites")):
            req_key = first_key_for_tid.get(req)
            if req_key and req_key != key:
                dependents[req_key].append(key)
                indegree[key] += 1

    ready = sorted([k for k, deg in indegree.items() if deg == 0], key=lambda t: orig_pos[t])
    q = deque(ready)
    ordered_keys: list[str] = []
    while q:
        cur = q.popleft()
        ordered_keys.append(cur)
        newly_ready = []
        for dep in dependents.get(cur, []):
            indegree[dep] -= 1
            if indegree[dep] == 0:
                newly_ready.append(dep)
        if newly_ready:
            merged = sorted(list(q) + newly_ready, key=lambda t: orig_pos[t])
            q = deque(merged)

    if len(ordered_keys) != len(by_key):
        raise ValueError("Đồ thị prerequisites có vòng lặp, không thể sắp xếp topo.")
    return [by_key[k] for k in ordered_keys]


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


def save_curriculum(path: str | Path, curriculum: dict[str, Any]) -> None:
    norm = normalize_curriculum(curriculum) if "chapters" not in curriculum else curriculum
    atomic_write_json(path, norm)


def load_curriculum(path: str | Path, *, prefer_v6_sibling: bool = True) -> dict[str, Any]:
    p = Path(path)
    if p.suffix.lower() == ".md":
        if prefer_v6_sibling:
            sibling_v6 = p.with_suffix(".v6.json")
            if sibling_v6.is_file():
                data = json.loads(sibling_v6.read_text(encoding="utf-8"))
                return normalize_curriculum(data)
        return parse_markdown_roadmap(p.read_text(encoding="utf-8"), title=p.stem)
    data = json.loads(p.read_text(encoding="utf-8"))
    return normalize_curriculum(data)
