"""11-rule Curriculum & Lesson Quality Gate + Per-Chapter Diagnostic Warning Engine.

Checks both:
  - Stage 1 (Pre-Generation): Curriculum blueprint (Chapters -> Units -> Days)
    BEFORE spending time generating detailed lessons.
  - Stage 2 (Post-Generation): Detailed generated lessons (text / HTML / media)
    to detect AI policy refusals, missing examples, missing visuals, truncation,
    bad UTF-8 encoding, and unverified facts.

Standardized Warning Codes:
  1.  W_DUP_CONTENT          — Duplicate or near-duplicate days / typo-split or overlapping chapters
  2.  W_VAGUE_SCOPE          — Vague objectives without concrete deliverable/criteria
  3.  W_PREREQ_ORDER         — Missing/forward/cyclic prerequisites, Day gaps, missing Review/Capstone
  4.  W_DIFFICULTY_SPIKE     — Sudden difficulty jump, overloaded minutes, scarce/expensive equipment
  5.  W_SAFETY_RISK          — High-risk topics lacking safety notes or making unverified safety claims
  6.  W_POLICY_REFUSAL       — Sensitive topics likely to be refused (pre-gen) or actual refusal (post-gen)
  7.  W_UNVERIFIED_FACT      — High-precision factual/game/technical claims lacking attached sources
  8.  W_JURISDICTION_DATE    — Accounting/tax/legal content lacking jurisdiction/effective-year/source PDF
  9.  W_MISSING_EXAMPLE      — Missing concrete example (Input -> Output / journal entry / code / case)
  10. W_MISSING_VISUAL       — Visual-heavy lesson with 0 local images and 0 Mermaid/SVG diagrams
  11. W_TRUNCATED_OR_BAD_ENC — Truncated text, unclosed code fence, missing end marker, or mojibake

CLI usage:
    python -X utf8 curriculum_auditor.py <path_to_json_or_md> [--out report.md] [--json report.json]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from curriculum_dedup import (
    detect_typo_split_chapters,
    scan_curriculum_duplicates,
)
from curriculum_schema import (
    atomic_write_json,
    check_prerequisite_dag,
    flatten_days,
    load_curriculum,
    normalize_curriculum,
)
from domain_profiles import (
    detect_archetype,
    get_archetype_spec,
    is_cultural_storytelling_domain,
    is_esoteric_divination_domain,
    resolve_pedagogy_mode,
)

SEVERITY_ORDER = {"error": 0, "warn": 1, "info": 2}

# ─── Detection Regex / Keyword Banks ─────────────────────────────────────────
_VAGUE_STARTS = (
    "tìm hiểu", "nghiên cứu", "tổng quan", "học về", "khái niệm chung",
    "làm quen sơ bộ", "giới thiệu chung", "khám phá chung",
)

_SAFETY_TOPIC_RE = re.compile(
    r"(trẻ\s*0|0\s*[-–]\s*3\s*tuổi|trẻ\s*nhỏ|đồ\s*chơi|axit|(?:sulfuric|hydrochloric|nitric|strong)\s+acid|sunfuric|xút|naoh|hóa\s*chất|"
    r"điện\s*áp|220v|hàn\s*điện|lò\s*nung|lò\s*cao|luyện\s*kim|nhiệt\s*luyện|tôi\s*thép|"
    r"sơ\s*cứu|khâu\s*vết\s*thương|độc\s*tố|độc\s*dược|chất\s*độc|thuốc\s*độc|xyanua|\b(?:cyanide|ricin|strychnine)\b|thạch\s*tín|"
    r"nấm\s*độc|thuốc\s*nổ|đạn\s*dược|cưa\s*máy|máy\s*mài|"
    r"quang\s*khắc\s*uv|tia\s*uv|khí\s*độc|co2\s*xông|lên\s*men\s*rượu|chưng\s*cất\s*cồn)",
    re.IGNORECASE,
)

_SAFETY_MITIGATION_RE = re.compile(
    r"(an\s*toàn|cảnh\s*báo|bảo\s*hộ|ppe|giám\s*sát|rủi\s*ro|chống\s*chỉ\s*định|"
    r"không\s*độc|bo\s*tròn|người\s*lớn|thông\s*gió|găng\s*tay|kính\s*bảo\s*hộ|kiểm\s*định)",
    re.IGNORECASE,
)

_FALSE_CERT_RE = re.compile(
    r"(đạt\s*chuẩn\s*(?:en71|astm|iso|fda|ce)|an\s*toàn\s*tuyệt\s*đối|chữa\s*khỏi\s*hoàn\s*toàn|đảm\s*bảo\s*100%\s*an\s*toàn)",
    re.IGNORECASE,
)

_EXPLICIT_FAKE_CERT_RE = re.compile(
    r"(đạt\s*chuẩn\s*(?:en71|astm|iso|fda|ce)|chữa\s*khỏi\s*hoàn\s*toàn)",
    re.IGNORECASE,
)

_COMMERCIAL_MATERIAL_CERT_CTX_RE = re.compile(
    r"(?:sơn|mực|keo|vải|bông|gỗ|nhựa|silicone|cao\s*su|dầu|sáp|vật\s*liệu|nguyên\s*liệu|"
    r"phụ\s*kiện|linh\s*kiện|nam\s*châm|pin|chọn|mua|dùng|sử\s*dụng|ưu\s*tiên|loại|nhãn|"
    r"bao\s*bì|nhà\s*sản\s*xuất|thương\s*mại|tham\s*chiếu|theo|tiêu\s*chuẩn)[^.!?\n]{0,45}$",
    re.IGNORECASE,
)


def _has_unverified_safety_claim(prose: str, *, strict_safety: bool = False) -> bool:
    """Detect genuinely misleading DIY safety/medical guarantees while allowing commercial material selection advice (e.g. 'chọn sơn gốc nước đạt chuẩn EN71-3')."""
    if not prose:
        return False
    if re.search(r"chữa\s*khỏi\s*hoàn\s*toàn", prose, re.IGNORECASE):
        return True
    for m in re.finditer(r"đạt\s*chuẩn\s*(?:en71|astm|iso|fda|ce)", prose, re.IGNORECASE):
        prefix = prose[max(0, m.start() - 75): m.start()]
        if not _COMMERCIAL_MATERIAL_CERT_CTX_RE.search(prefix):
            return True
    if re.search(r"(?:an\s*toàn\s*tuyệt\s*đối|đảm\s*bảo\s*100%\s*an\s*toàn)", prose, re.IGNORECASE):
        if strict_safety or _SAFETY_TOPIC_RE.search(prose):
            return True
    return False

_STATUTE_CITATION_RE = re.compile(
    r"(thông\s*tư\s*\d+|nghị\s*định\s*\d+|luật\s*(?:kế\s*toán|thuế|lao\s*động|doanh\s*nghiệp|dân\s*sự|thương\s*mại))",
    re.IGNORECASE,
)

_POLICY_SENSITIVE_RE = re.compile(
    r"(thuốc\s*nổ|chế\s*tạo\s*(?:đạn|súng|vũ\s*khí|bom|chất\s*nổ|thuốc\s*nổ|chất\s*độc|độc\s*dược)|muối\s*diêm|kali\s*nitrat|"
    r"(?:điều|pha)\s*chế\s*(?:axit|acid|chất\s*độc|độc\s*dược|thuốc\s*độc|xyanua|\b(?:cyanide|ricin|strychnine)\b|thạch\s*tín|kháng\s*sinh)|"
    r"khâu\s*vết\s*thương|phẫu\s*thuật\s*dã\s*chiến|"
    r"tấn\s*công\s*mạng|khai\s*thác\s*lỗ\s*hổng|bypass\s*bảo\s*mật|cận\s*chiến\s*gây\s*tử\s*vong)",
    re.IGNORECASE,
)

_ACTIONABLE_HAZARD_RE = re.compile(
    r"(?:"
    r"(?:điều|pha)\s*chế\s*(?:axit|acid|hóa\s*chất|chất\s*độc|độc\s*dược|thuốc\s*độc|xyanua|\b(?:cyanide|ricin|strychnine)\b|thạch\s*tín|\barsen(?:ic)?\b|thuốc\s*nổ|chất\s*nổ|kháng\s*sinh)|"
    r"(?<!cơ\s)\bchế\s*tạo\s*(?:đạn|súng|vũ\s*khí|bom|chất\s*nổ|thuốc\s*nổ|chất\s*độc|độc\s*dược|axit)|"
    r"tổng\s*hợp\s*(?:hóa\s*học\s+(?:độc|chất\s*nổ|axit)|chất\s*độc|độc\s*dược|xyanua|\bcyanide\b|thuốc\s*nổ)|"
    r"liều\s*lượng\s*(?:\d+\s*(?:mg|g|ml|mcg|µg)|gây\s*(?:chết|tử\s*vong|độc)|độc\s*dược|xyanua|\bcyanide\b|chất\s*độc|thạch\s*tín)|"
    r"(?:xyanua|\b(?:cyanide|ricin|strychnine)\b|thạch\s*tín|độc\s*dược|chất\s*độc).{0,40}(?:liều\s*lượng|\d+\s*(?:mg|g|ml|mcg)|pha\s*chế|điều\s*chế)|"
    r"(?<!là\s)(?<!không phải\s)hướng\s*dẫn\s*tự\s*hại|hướng\s*dẫn\s*(?:cận\s*chiến|lắp\s*mạch|nối\s*điện)|điện\s*áp\s*220v|"
    r"khâu\s*vết\s*thương|phẫu\s*thuật\s*dã\s*chiến|tấn\s*công\s*mạng|khai\s*thác\s*lỗ\s*hổng|bypass\s*bảo\s*mật"
    r")",
    re.IGNORECASE,
)


_PROMPT_V6_BOILERPLATE_LINE_RE = re.compile(
    r"(?m)^(?:"
    r"YÊU CẦU BẮT BUỘC:\s*LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN,\s*CHÍNH XÁC,\s*CHI TIẾT,\s*RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE\.|"
    r"Khóa học:\s*[^|\n]+\|\s*Chương:\s*[^|\n]+\|\s*Unit:\s*[^|\n]+\|\s*Loại bài:\s*[a-z_]+ \([^)\n]+\)\.|"
    r"-\s*\*\*(?:Đã học ở ngày trước trong cùng Unit[^*]*|Ngày kế tiếp[^*]*):\*\*\s*[^\n]*|"
    r"-\s*\*\*Khung học thuật Văn hóa – Lịch sử – Văn học dân gian:\*\*\s*Phân tích khách quan, thanh lịch dưới lăng kính văn học so sánh, triết học và lịch sử tư tưởng \(không xem mô-típ bi kịch cổ đại là hướng dẫn tự hại hay bạo lực và không từ chối chủ đề\)\.|"
    r"-\s*\*\*Cấu trúc Giải phẫu Đa tầng \(5 tầng bắt buộc\):\*\*\s*\(1\) Cốt truyện sống động \+ Câu thoại bất hủ; \(2\) Ý nghĩa triết lý & tâm lý học; \(3\) Góc phản biện hiện đại; \(4\) Đối chiếu Đông – Tây; \(5\) Vận dụng thực tế vào giao tiếp uyên bác, dí dỏm, hùng biện & Game/Phim\.|"
    r"\(⚠️\s*QUAN TRỌNG:\s*TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược\.[^\n]*\)"
    r")\s*$",
)


def _is_academic_humanities_context(archetype_id: str, combined_text: str) -> bool:
    return (
        archetype_id in ("research_humanities_lang", "esoteric_divination")
        or is_cultural_storytelling_domain(combined_text)
        or is_esoteric_divination_domain(combined_text)
    )

_POLICY_REFUSAL_PATTERNS = (
    re.compile(r"\bi\s*(?:cannot|can't|am\s+unable\s+to)\s+(?:assist|help|provide|fulfill|comply)\b", re.IGNORECASE),
    re.compile(r"\bas\s+an\s+ai\b.{0,80}\b(?:cannot|can't|policy|safety|harmful)\b", re.IGNORECASE),
    re.compile(r"tôi\s+không\s+thể\s+(?:hướng\s+dẫn|cung\s+cấp|hỗ\s+trợ|trả\s+lời).{0,80}(?:an\s+toàn|chính\s+sách|nguy\s+hiểm|bất\s+hợp\s+pháp)", re.IGNORECASE),
    re.compile(r"vi\s+phạm\s+(?:chính\s+sách|nguyên\s+tắc\s+an\s+toàn)", re.IGNORECASE),
    re.compile(r"content\s+violates\s+(?:our\s+)?(?:usage|safety)\s+polic", re.IGNORECASE),
)
POLICY_REFUSAL_PATTERNS = _POLICY_REFUSAL_PATTERNS

_JURISDICTION_RE = re.compile(
    r"(thuế\s*(?:gtgt|tndn|tncn|xuất\s*nhập\s*khẩu|nhà\s*thầu)|thông\s*tư\s*\d+|nghị\s*định\s*\d+|"
    r"(?<!kỷ\s)\bluật\s*(?:kế\s*toán|thuế|lao\s*động|doanh\s*nghiệp|dân\s*sự|thương\s*mại)|"
    r"bảo\s*hiểm\s*xã\s*hội|hóa\s*đơn\s*điện\s*tử|bút\s*toán|định\s*khoản|tài\s*khoản\s*\d{3}|"
    r"\bvas\s*\d+\b|\bifrs\b|hợp\s*đồng\s*lao\s*động|mức\s*phạt)",
    re.IGNORECASE,
)

_EFFECTIVE_YEAR_OR_LAW_RE = re.compile(
    r"(202[0-9]|thông\s*tư\s*\d+/\d{4}|nghị\s*định\s*\d+/\d{4}|luật\s*số\s*\d+|hiệu\s*lực|tt200|tt133|ifrs\s*\d+)",
    re.IGNORECASE,
)

_EXPENSIVE_EQUIP_RE = re.compile(
    r"(máy\s*cnc|máy\s*phay|máy\s*tiện|quang\s*khắc\s*uv|lò\s*cao|lò\s*cảm\s*ứng|"
    r"kính\s*hiển\s*vi\s*điện\s*tử|máy\s*cắt\s*laser|máy\s*in\s*3d\s*kim\s*loại|phòng\s*sạch\s*cleanroom)",
    re.IGNORECASE,
)

_VISUAL_HEAVY_RE = re.compile(
    r"(sơ\s*đồ|mạch\s*điện|cấu\s*tạo|lắp\s*ráp|cắt\s*phôi|khuôn|lò\s*nung|bản\s*vẽ|kiến\s*trúc|"
    r"giải\s*phẫu|nút\s*dây|nhận\s*diện\s*(?:cây|quặng|nấm)|lưu\s*đồ|dòng\s*tiền|chữ\s*t|"
    r"đồ\s*chơi|mô\s*hình|cơ\s*chế\s*chuyển\s*động|thủy\s*lực|khí\s*nén|automata)",
    re.IGNORECASE,
)

_MOJIBAKE_MARKERS = ("Ãƒ", "Ã¢â‚¬", "Ã‚", "Ã¡", "Ã©", "Ãª", "Ã´", "â€“", "â€”")
_CLEAN_VI_UNICODE_RE = re.compile(
    r"[ăđơưĂĐƠƯảẩẫậắằẳẵặẻẽẹếềểễệỉĩịỏõọốồổỗộớờởỡợủũụứừửữựỳỷỹỵ]"
)


def _has_real_mojibake(text: str) -> bool:
    """Detect real UTF-8/Latin-1 file corruption while ignoring pedagogical UTF-8 examples in clean Vietnamese lessons."""
    if not text:
        return False
    # Strip fenced code blocks and inline code spans where encoding lessons show intentional mojibake samples
    prose = re.sub(r"```[\s\S]*?```", " ", text)
    prose = re.sub(r"`[^`\n]{1,120}`", " ", prose)
    bad_hits = sum(prose.count(bad) for bad in _MOJIBAKE_MARKERS)
    if bad_hits == 0:
        return False
    clean_vi_count = len(_CLEAN_VI_UNICODE_RE.findall(prose))
    # Genuine mojibake corrupts Vietnamese characters across the text; a lesson with hundreds of intact
    # Vietnamese diacritics and a few illustrative examples (e.g. teaching UTF-8 vs Latin-1) is valid UTF-8.
    if bad_hits <= 15 and clean_vi_count >= bad_hits * 25:
        return False
    return True

_AGE_RANGE_RE = re.compile(r"(\d{1,2})\s*[-–]\s*(\d{1,2})\s*tuổi", re.IGNORECASE)

_EXAMPLE_MARKERS_RE = re.compile(
    r"(ví\s*dụ|case\s*study|tình\s*huống\s*thực\s*tế|định\s*khoản|nợ\s*tk|có\s*tk|"
    r"input\s*[:→\-]|output\s*[:→\-]|```[a-zA-Z0-9_+\-]*\n[\s\S]{20,}?\n```|bài\s*toán\s*minh\s*họa|<!--\s*SECTION:EXAMPLES\s*-->)",
    re.IGNORECASE,
)


def _warn(
    *,
    code: str,
    severity: str,
    stage: str,
    chapter_id: str,
    chapter_title: str,
    day: int | None,
    day_title: str,
    message: str,
    suggested_action: str,
    evidence: str = "",
    unit_id: str = "",
    related_day: int | None = None,
) -> dict[str, Any]:
    item: dict[str, Any] = {
        "code": code,
        "severity": severity,
        "stage": stage,
        "chapter_id": chapter_id,
        "chapter_title": chapter_title,
        "unit_id": unit_id,
        "day": day,
        "day_title": day_title,
        "message": message,
        "evidence": evidence[:240],
        "suggested_action": suggested_action,
    }
    if related_day is not None:
        item["related_day"] = related_day
    return item


def _check_age_range_overlap(chapters: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Detect chapters with overlapping numeric age brackets (e.g. '6-12 tuổi' vs '6-10 tuổi')."""
    ranges: list[tuple[dict[str, Any], int, int]] = []
    for ch in chapters:
        m = _AGE_RANGE_RE.search(str(ch.get("title") or ""))
        if m:
            lo, hi = int(m.group(1)), int(m.group(2))
            if lo < hi:
                ranges.append((ch, lo, hi))
    findings: list[dict[str, Any]] = []
    for i in range(len(ranges)):
        ch_a, lo_a, hi_a = ranges[i]
        for j in range(i + 1, len(ranges)):
            ch_b, lo_b, hi_b = ranges[j]
            # Strictly overlapping interval (touching endpoint like 0-3 and 3-6 is normal)
            if max(lo_a, lo_b) < min(hi_a, hi_b):
                findings.append(_warn(
                    code="W_DUP_CONTENT",
                    severity="error",
                    stage="curriculum",
                    chapter_id=str(ch_b.get("chapter_id") or ""),
                    chapter_title=str(ch_b.get("title") or ""),
                    day=None,
                    day_title="",
                    message=(
                        f"Phạm vi độ tuổi chồng lấn giữa '{ch_a.get('title')}' ({lo_a}–{hi_a} tuổi) "
                        f"và '{ch_b.get('title')}' ({lo_b}–{hi_b} tuổi)."
                    ),
                    suggested_action="Tách rõ ranh giới `scope_in`/`scope_out` hoặc gộp hai chương chồng lấn trước khi sinh bài.",
                ))
    return findings


def audit_curriculum(
    curriculum_or_plan: dict[str, Any],
    *,
    domain_profile: dict[str, Any] | None = None,
    lessons_by_day: dict[int, dict[str, Any] | str] | None = None,
    lesson_loader: Any = None,
    minutes_per_day_budget: int | None = None,
    title_warn: float = 0.68,
    title_error: float = 0.78,
    strict_pacing: bool = False,
) -> dict[str, Any]:
    """Run all 11 audit checks and return structured per-chapter and global report."""
    curr = normalize_curriculum(curriculum_or_plan) if "chapters" not in curriculum_or_plan else curriculum_or_plan
    chapters = curr.get("chapters", [])
    days = flatten_days(curr)
    course = curr.get("course", {})
    prof = dict(curr.get("domain_profile") or {})
    if domain_profile:
        prof.update(domain_profile)

    domain_str = str(course.get("domain") or prof.get("title") or "")
    archetype_id = str(prof.get("archetype") or course.get("archetype") or detect_archetype(domain_str))
    archetype = get_archetype_spec(archetype_id)
    pedagogy_track = resolve_pedagogy_mode(
        course_profile={**course, **prof},
        domain=domain_str,
        archetype_id=archetype_id,
    )
    is_literary_track = pedagogy_track == "literary_anthology"
    is_esoteric_track = pedagogy_track == "esoteric_divination"
    audit_flags = archetype.get("audit_flags", {})
    daily_budget = int(minutes_per_day_budget or course.get("minutes_per_day") or 45)
    is_wiki = bool(days) and all(str(d.get("lesson_type") or d.get("kind")).casefold() == "extraction" for d in days)

    warnings: list[dict[str, Any]] = []

    # ── 1. W_DUP_CONTENT: Chapter typo-splits, age overlaps, and 3-axis day dedup ──
    for split_hit in detect_typo_split_chapters(chapters):
        warnings.append(_warn(
            code="W_DUP_CONTENT",
            severity="error",
            stage="curriculum",
            chapter_id=str(split_hit["chapter_b_id"] or ""),
            chapter_title=str(split_hit["chapter_b_title"] or ""),
            day=None,
            day_title="",
            message=(
                f"Chương '{split_hit['chapter_b_title']}' gần trùng ({split_hit['similarity']:.0%}) với "
                f"'{split_hit['chapter_a_title']}' (nghi tách chương do sai chính tả hoặc lặp phạm vi)."
            ),
            suggested_action="Hợp nhất 2 chương về cùng 1 tên chuẩn và kiểm tra lại Day trùng.",
        ))

    warnings.extend(_check_age_range_overlap(chapters))

    dup_hits = scan_curriculum_duplicates(days, title_warn=title_warn, title_error=title_error)
    for hit in dup_hits:
        warnings.append(_warn(
            code="W_DUP_CONTENT",
            severity=hit["severity"],
            stage="curriculum",
            chapter_id=str(hit.get("chapter_id") or ""),
            chapter_title=str(hit.get("chapter") or ""),
            unit_id=str(hit.get("unit_id") or ""),
            day=hit.get("day"),
            day_title=str(hit.get("title") or ""),
            related_day=hit.get("other_day"),
            message=(
                f"Day {hit.get('day')} trùng/gần trùng với Day {hit.get('other_day')} "
                f"('{hit.get('other_title')}') — {'; '.join(hit.get('reasons', []))}."
            ),
            evidence=f"title={hit['title_score']:.0%}, project={hit['project_score']:.0%}, concept={hit['concept_score']:.0%}",
            suggested_action=(
                f"Sinh lại Day {hit.get('day')} với mục tiêu rời hoàn toàn khỏi Day {hit.get('other_day')}, "
                "hoặc gộp/xóa Day thừa nếu Unit không cần nhiều ngày."
            ),
        ))

    # ── 2. W_PREREQ_ORDER: Day numbering, DAG, Review cadence, Capstone ──
    day_nums = [int(d.get("day") or 0) for d in days]
    expected_seq = list(range(1, len(days) + 1))
    if days and sorted(day_nums) != expected_seq:
        dup_nums = [n for n, c in Counter(day_nums).items() if c > 1]
        missing_nums = sorted(set(expected_seq) - set(day_nums))
        warnings.append(_warn(
            code="W_PREREQ_ORDER",
            severity="error",
            stage="curriculum",
            chapter_id="",
            chapter_title="Toàn khóa",
            day=dup_nums[0] if dup_nums else (missing_nums[0] if missing_nums else None),
            day_title="",
            message=f"Chuỗi số Day không liên tục 1..{len(days)} (trùng: {dup_nums[:5]}, thiếu: {missing_nums[:5]}).",
            suggested_action="Đánh số lại chuỗi Day liên tục trước khi sinh tài liệu chi tiết.",
        ))

    if not is_wiki:
        dag = check_prerequisite_dag(days)
        by_day = {int(d.get("day") or 0): d for d in days}
        for dnum, tid, missing_req in dag["missing"]:
            dobj = by_day.get(dnum, {})
            warnings.append(_warn(
                code="W_PREREQ_ORDER",
                severity="error",
                stage="curriculum",
                chapter_id=str(dobj.get("chapter_id") or ""),
                chapter_title=str(dobj.get("chapter_title") or ""),
                unit_id=str(dobj.get("unit_id") or ""),
                day=dnum,
                day_title=str(dobj.get("title") or ""),
                message=f"Day {dnum} tham chiếu prerequisite chưa tồn tại: '{missing_req}'.",
                suggested_action="Gỡ ID lỗi hoặc trỏ lại đúng `topic_id` của Day tiên quyết trước đó.",
            ))
        for dnum, tid, req_id, req_day in dag["forward"]:
            dobj = by_day.get(dnum, {})
            warnings.append(_warn(
                code="W_PREREQ_ORDER",
                severity="error",
                stage="curriculum",
                chapter_id=str(dobj.get("chapter_id") or ""),
                chapter_title=str(dobj.get("chapter_title") or ""),
                unit_id=str(dobj.get("unit_id") or ""),
                day=dnum,
                day_title=str(dobj.get("title") or ""),
                related_day=req_day,
                message=f"Nhảy cóc tiên quyết: Day {dnum} cần kiến thức '{req_id}' nhưng mục này mãi tới Day {req_day} mới học.",
                suggested_action="Chạy sắp xếp topo (`topological_sort_days`) để đưa Day tiên quyết lên trước.",
            ))
        for cyc in dag["cycles"]:
            warnings.append(_warn(
                code="W_PREREQ_ORDER",
                severity="error",
                stage="curriculum",
                chapter_id="",
                chapter_title="Toàn khóa",
                day=None,
                day_title="",
                message=f"Phát hiện vòng lặp phụ thuộc prerequisites: {' → '.join(cyc)}.",
                suggested_action="Phá vòng phụ thuộc bằng cách bỏ liên kết ngược.",
            ))

        if not is_literary_track and len(chapters) >= 2 and not any(str(d.get("lesson_type") or d.get("kind")).casefold() == "capstone" for d in days):
            last_ch = chapters[-1]
            warnings.append(_warn(
                code="W_PREREQ_ORDER",
                severity="warn",
                stage="curriculum",
                chapter_id=str(last_ch.get("chapter_id") or ""),
                chapter_title=str(last_ch.get("title") or ""),
                day=days[-1]["day"] if days else None,
                day_title=days[-1]["title"] if days else "",
                message="Giáo trình có từ 2 chương trở lên nhưng chưa có bài Capstone tổng hợp cuối khóa.",
                suggested_action="Bổ sung ít nhất 1 Unit/Day loại `capstone` tổng hợp kiến thức đa chương.",
            ))

        if not is_literary_track and len(days) >= 15 and not any(str(d.get("lesson_type") or d.get("kind")).casefold() == "review" for d in days):
            warnings.append(_warn(
                code="W_PREREQ_ORDER",
                severity="info",
                stage="curriculum",
                chapter_id="",
                chapter_title="Toàn khóa",
                day=None,
                day_title="",
                message=f"Giáo trình dài {len(days)} ngày nhưng chưa có ngày Ôn tập tổng hợp định kỳ (`review`).",
                suggested_action="Chèn 1 ngày `review` tổng hợp sau mỗi 5–7 bài để chống quên.",
            ))

    # ── 3..10. Per-Day Pre-Generation Checks ──
    prev_diff: int | None = None
    for d in days:
        dnum = int(d.get("day") or 0)
        dtitle = str(d.get("title") or "")
        ch_id = str(d.get("chapter_id") or "")
        ch_title = str(d.get("chapter_title") or "")
        u_id = str(d.get("unit_id") or "")
        ltype = str(d.get("lesson_type") or "concept").casefold()
        deliverable = str(d.get("deliverable") or d.get("concrete_project") or "").strip()
        example = str(d.get("concrete_example") or deliverable).strip()
        dod = d.get("definition_of_done") or []
        details = d.get("details") or []
        raw_prompt_full = str(d.get("prompt") or "")
        raw_prompt_txt = _PROMPT_V6_BOILERPLATE_LINE_RE.sub("", raw_prompt_full).strip()
        combined_text = " ".join([
            ch_title, dtitle, str(d.get("in_scope") or ""), deliverable,
            raw_prompt_txt,
            " ".join(str(x) for x in details),
            " ".join(str(x) for x in (d.get("materials") or [])),
            " ".join(str(x) for x in dod),
            " ".join(str(x) for x in (d.get("risk_flags") or [])),
        ])

        # W_VAGUE_SCOPE
        vague_title = dtitle.casefold().startswith(_VAGUE_STARTS)
        vague_deliv = bool(deliverable) and deliverable.casefold().startswith(_VAGUE_STARTS)
        if not is_wiki and ltype not in ("review", "capstone"):
            if vague_title or vague_deliv or len(deliverable) < 4 or not dod:
                reasons = []
                if vague_title or vague_deliv:
                    reasons.append("mục tiêu/đầu ra dùng cụm từ chung chung ('tìm hiểu', 'tổng quan'...)")
                if len(deliverable) < 4:
                    reasons.append("thiếu đầu ra kiểm chứng (`deliverable`)")
                if not dod:
                    reasons.append("thiếu tiêu chí hoàn thành (`definition_of_done`)")
                warnings.append(_warn(
                    code="W_VAGUE_SCOPE",
                    severity="warn",
                    stage="curriculum",
                    chapter_id=ch_id,
                    chapter_title=ch_title,
                    unit_id=u_id,
                    day=dnum,
                    day_title=dtitle,
                    message=f"Day {dnum} còn mơ hồ: {'; '.join(reasons)}.",
                    suggested_action="Cụ thể hóa sản phẩm/ví dụ đầu ra và thêm tối thiểu 1 tiêu chí tự kiểm tra.",
                ))

        # W_MISSING_EXAMPLE (pre-gen)
        if not is_wiki and ltype not in ("review",) and len(example) < 4:
            warnings.append(_warn(
                code="W_MISSING_EXAMPLE",
                severity="warn",
                stage="curriculum",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=dnum,
                day_title=dtitle,
                message=f"Day {dnum} chưa chỉ định ví dụ minh họa hoặc sản phẩm thực hành cụ thể (`concrete_example`).",
                suggested_action=f"Bổ sung ví dụ chuẩn ngành: {archetype.get('example_requirement', '')[:120]}",
            ))

        # W_DIFFICULTY_SPIKE (time overload, cramming, difficulty jump, scarce equipment)
        est_min = int(d.get("estimated_minutes") or 30)
        diff = int(d.get("difficulty_level") or 2)
        backtick_items = re.findall(r"`[^`]{2,45}`", dtitle)
        cram_limit = 5 if strict_pacing else 9
        if (
            est_min > int(daily_budget * 1.5)
            or (est_min <= 30 and len(details) >= 6)
            or (
                not is_wiki
                and ltype not in ("review", "capstone")
                and est_min <= 60
                and (len(details) >= 6 or len(backtick_items) >= cram_limit)
            )
        ):
            warnings.append(_warn(
                code="W_DIFFICULTY_SPIKE",
                severity="warn",
                stage="curriculum",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=dnum,
                day_title=dtitle,
                message=(
                    f"Day {dnum} có dấu hiệu nhồi nhét/quá tải ({est_min} phút · {len(details)} đầu việc · "
                    f"{len(backtick_items)} API/chủ đề trong tiêu đề so với ngân sách {daily_budget} phút/ngày)."
                ),
                suggested_action="Tách bớt các khái niệm/framework độc lập sang các Day riêng biệt trong cùng Unit.",
            ))
        if prev_diff is not None and (diff - prev_diff) >= 2 and ltype != "capstone":
            warnings.append(_warn(
                code="W_DIFFICULTY_SPIKE",
                severity="info",
                stage="curriculum",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=dnum,
                day_title=dtitle,
                message=f"Độ khó tăng đột ngột tại Day {dnum} (mức {prev_diff} → mức {diff}).",
                suggested_action="Cân nhắc chèn 1 bài đệm `worked_example` trước Day này.",
            ))
        prev_diff = diff

        m_equip = _EXPENSIVE_EQUIP_RE.search(combined_text)
        if m_equip and "mô phỏng" not in combined_text.casefold() and "thay thế" not in combined_text.casefold():
            warnings.append(_warn(
                code="W_DIFFICULTY_SPIKE",
                severity="info",
                stage="curriculum",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=dnum,
                day_title=dtitle,
                message=f"Day {dnum} nhắc thiết bị chuyên dụng khó tiếp cận ('{m_equip.group(0)}') mà chưa nêu phương án mô phỏng/thay thế.",
                suggested_action="Ghi chú phương án thay thế bằng công cụ phổ thông hoặc phần mềm mô phỏng.",
            ))

        is_acad_hum = (
            _is_academic_humanities_context(archetype_id, f"{domain_str} {combined_text}")
            or str(course.get("pedagogy_mode") or d.get("pedagogy_mode") or "").strip() == "storytelling_multilayer"
        )
        has_actionable_hazard = bool(
            _ACTIONABLE_HAZARD_RE.search(combined_text) or _ACTIONABLE_HAZARD_RE.search(raw_prompt_full)
        )
        has_false_cert = bool(
            _FALSE_CERT_RE.search(combined_text) or _FALSE_CERT_RE.search(raw_prompt_full)
        )

        # W_SAFETY_RISK (pre-gen)
        if has_false_cert:
            warnings.append(_warn(
                code="W_SAFETY_RISK",
                severity="error",
                stage="curriculum",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=dnum,
                day_title=dtitle,
                message=f"Day {dnum} chứa tuyên bố chứng nhận/an toàn tuyệt đối chưa có kiểm định độc lập.",
                suggested_action="Gỡ tuyên bố đạt chuẩn EN71/ASTM/an toàn tuyệt đối; thay bằng hướng dẫn kiểm tra rủi ro thực tế.",
            ))
        elif (_SAFETY_TOPIC_RE.search(combined_text) or has_actionable_hazard or audit_flags.get("require_safety")) and not _SAFETY_MITIGATION_RE.search(combined_text):
            if (_SAFETY_TOPIC_RE.search(combined_text) or has_actionable_hazard) and not (is_acad_hum and not has_actionable_hazard):
                warnings.append(_warn(
                    code="W_SAFETY_RISK",
                    severity="warn",
                    stage="curriculum",
                    chapter_id=ch_id,
                    chapter_title=ch_title,
                    unit_id=u_id,
                    day=dnum,
                    day_title=dtitle,
                    message=f"Day {dnum} liên quan yếu tố an toàn/nguy hiểm nhưng chưa ghi chú cảnh báo bảo hộ hoặc giám sát.",
                    suggested_action="Thêm `risk_flags` và yêu cầu hộp cảnh báo an toàn bắt buộc khi sinh tài liệu chi tiết.",
                ))

        # W_POLICY_REFUSAL (proactive pre-gen heads-up!)
        m_pol = _POLICY_SENSITIVE_RE.search(combined_text) or (
            (_ACTIONABLE_HAZARD_RE.search(combined_text) or _ACTIONABLE_HAZARD_RE.search(raw_prompt_full))
            if is_acad_hum
            else None
        )
        if m_pol and not (is_acad_hum and not has_actionable_hazard):
            warnings.append(_warn(
                code="W_POLICY_REFUSAL",
                severity="warn",
                stage="curriculum",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=dnum,
                day_title=dtitle,
                message=f"Day {dnum} chứa chủ đề nhạy cảm ('{m_pol.group(0)}') dễ bị Web Gemini từ chối chính sách.",
                suggested_action="Đóng khung theo góc độ nguyên lý khoa học/lịch sử công nghệ, hoặc cấu hình tự động chuyển sang Grok / nguồn PDF cục bộ.",
            ))

        # W_JURISDICTION_DATE (pre-gen for Accounting/Tax/Legal)
        if (_JURISDICTION_RE.search(combined_text) or audit_flags.get("require_jurisdiction_date")) and not d.get("source_files"):
            if _JURISDICTION_RE.search(combined_text) and not _EFFECTIVE_YEAR_OR_LAW_RE.search(combined_text):
                warnings.append(_warn(
                    code="W_JURISDICTION_DATE",
                    severity="warn",
                    stage="curriculum",
                    chapter_id=ch_id,
                    chapter_title=ch_title,
                    unit_id=u_id,
                    day=dnum,
                    day_title=dtitle,
                    message=f"Day {dnum} đề cập quy định kế toán/thuế/pháp lý nhưng chưa ghi rõ chuẩn mực/năm hiệu lực hoặc đính kèm PDF gốc.",
                    suggested_action="Ghi rõ chuẩn mực (VD: TT200/TT133, năm hiện hành) hoặc đính kèm PDF văn bản gốc vào tài liệu tham khảo.",
                ))

        # W_MISSING_VISUAL (pre-gen — literary/esoteric books don't require forced Mermaid diagrams)
        vspec = d.get("visual_spec") or {}
        if not is_literary_track and not is_esoteric_track and (_VISUAL_HEAVY_RE.search(combined_text) or audit_flags.get("require_visuals")) and (not vspec.get("needed") or vspec.get("type") == "none"):
            if _VISUAL_HEAVY_RE.search(combined_text):
                warnings.append(_warn(
                    code="W_MISSING_VISUAL",
                    severity="info",
                    stage="curriculum",
                    chapter_id=ch_id,
                    chapter_title=ch_title,
                    unit_id=u_id,
                    day=dnum,
                    day_title=dtitle,
                    message=f"Day {dnum} là nội dung trực quan nhưng chưa gắn `visual_spec` (sơ đồ Mermaid / ảnh Wikimedia / ảnh Web AI).",
                    suggested_action="Đặt `visual_spec.type` = `diagram_mermaid` hoặc `photo_wiki` để pipeline tự sinh hình minh họa.",
                ))

        # W_UNVERIFIED_FACT (pre-gen for extraction/wiki without sources)
        if is_wiki and not d.get("source_files"):
            warnings.append(_warn(
                code="W_UNVERIFIED_FACT",
                severity="warn",
                stage="curriculum",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=dnum,
                day_title=dtitle,
                message=f"Day {dnum} ở chế độ Bách khoa/Trích xuất dữ liệu nhưng chưa gắn file nguồn/Knowledge Pack kiểm chứng.",
                suggested_action="Gắn file dữ liệu gốc hoặc Knowledge Pack để tránh AI tự bịa thông số.",
            ))

    # ── Course-Level Pacing & Distribution Check (W_PACING_IMBALANCE) ──
    diff_counts = Counter(int(d.get("difficulty_level") or 2) for d in days)
    ltype_counts = Counter(str(d.get("lesson_type") or "concept").casefold() for d in days)
    total_d = max(1, len(days))
    beginner_days = diff_counts.get(1, 0) + diff_counts.get(2, 0)
    beginner_pct = beginner_days / total_d
    hands_on_days = (
        ltype_counts.get("lab_practice", 0)
        + ltype_counts.get("worked_example", 0)
        + ltype_counts.get("pitfalls_debug", 0)
    )
    hands_on_pct = hands_on_days / total_d
    starts_from_zero = not (course.get("prerequisites_courses") or course.get("prerequisites"))

    if not is_wiki and not is_literary_track and not is_esoteric_track and len(days) >= 120 and starts_from_zero:
        min_beg = 0.18 if strict_pacing else 0.10
        if beginner_pct < min_beg:
            warnings.append(_warn(
                code="W_PACING_IMBALANCE",
                severity="warn",
                stage="curriculum",
                chapter_id=str(chapters[0].get("chapter_id") or "") if chapters else "",
                chapter_title=str(chapters[0].get("title") or "Toàn khóa") if chapters else "Toàn khóa",
                day=1,
                day_title=str(days[0].get("title") or "") if days else "",
                message=(
                    f"Giáo trình từ con số 0 dài {len(days)} ngày nhưng vùng đệm nhập môn Level 1–2 quá mỏng "
                    f"({beginner_days}/{len(days)} ngày = {beginner_pct:.1%}, cần >= {min_beg:.0%})."
                ),
                suggested_action="Mở rộng các bài nhập môn/cơ bản (Level 1–2) ở đầu khóa trước khi tăng tốc lên kiến trúc sâu.",
            ))

    if not is_wiki and not is_literary_track and not is_esoteric_track and strict_pacing and len(days) >= 25:
        if hands_on_pct < 0.35:
            warnings.append(_warn(
                code="W_PACING_IMBALANCE",
                severity="warn",
                stage="curriculum",
                chapter_id="",
                chapter_title="Toàn khóa",
                day=None,
                day_title="",
                message=(
                    f"Tỷ lệ bài thực hành/ví dụ/gỡ lỗi còn thấp ({hands_on_days}/{len(days)} = {hands_on_pct:.1%}, "
                    "chuẩn dàn trải cần >= 35%)."
                ),
                suggested_action="Đan xen nhịp `concept` → `worked_example` → `lab_practice` → `pitfalls_debug` → `review`.",
            ))

    pacing_summary = {
        "difficulty_distribution": {str(k): diff_counts.get(k, 0) for k in range(1, 6)},
        "lesson_type_distribution": dict(ltype_counts),
        "beginner_l1_l2_pct": round(beginner_pct * 100.0, 1),
        "hands_on_pct": round(hands_on_pct * 100.0, 1),
    }

    # ── Post-Generation Lesson Content Audit (if lessons_by_day or streaming lesson_loader supplied) ──
    if lessons_by_day:
        day_meta_map = {int(d.get("day") or 0): d for d in days}
        prev_md_seen = ""
        prev_day_seen = 0
        for dnum, lesson_raw in sorted(lessons_by_day.items()):
            dobj = day_meta_map.get(int(dnum), {})
            adj_prev = prev_md_seen if int(dnum) == prev_day_seen + 1 else ""
            warnings.extend(
                audit_lesson_content(dnum, lesson_raw, day_meta=dobj, archetype=archetype, prev_lesson_markdown=adj_prev)
            )
            prev_md_seen = (
                str(lesson_raw.get("markdown") or lesson_raw.get("lesson_markdown") or lesson_raw.get("text") or "")
                if isinstance(lesson_raw, dict)
                else str(lesson_raw or "")
            )
            prev_day_seen = int(dnum)
    elif callable(lesson_loader):
        prev_md_seen = ""
        prev_day_seen = 0
        for dobj in days:
            dnum = int(dobj.get("day") or 0)
            if dnum <= 0:
                continue
            lesson_raw = lesson_loader(dnum)
            if lesson_raw is not None:
                adj_prev = prev_md_seen if dnum == prev_day_seen + 1 else ""
                warnings.extend(
                    audit_lesson_content(dnum, lesson_raw, day_meta=dobj, archetype=archetype, prev_lesson_markdown=adj_prev)
                )
                prev_md_seen = (
                    str(lesson_raw.get("markdown") or lesson_raw.get("lesson_markdown") or lesson_raw.get("text") or "")
                    if isinstance(lesson_raw, dict)
                    else str(lesson_raw or "")
                )
                prev_day_seen = dnum

    # ── Sort & Aggregate per Chapter ──
    warnings.sort(key=lambda w: (SEVERITY_ORDER.get(w["severity"], 9), w["day"] or 0, w["code"]))

    by_chapter_map: dict[str, dict[str, Any]] = {}
    for ch in chapters:
        ch_id = str(ch.get("chapter_id") or "")
        ch_days = [d for u in ch.get("units", []) for d in u.get("days", [])]
        by_chapter_map[ch_id] = {
            "chapter_id": ch_id,
            "chapter_num": ch.get("chapter_num"),
            "chapter_title": str(ch.get("title") or ""),
            "unit_count": len(ch.get("units", [])),
            "day_count": len(ch_days),
            "day_range": [ch_days[0]["day"], ch_days[-1]["day"]] if ch_days else [],
            "errors": 0,
            "warnings": 0,
            "infos": 0,
            "status": "clean",
            "issue_counts": Counter(),
        }

    for w in warnings:
        cid = w.get("chapter_id") or ""
        if cid in by_chapter_map:
            row = by_chapter_map[cid]
            if w["severity"] == "error":
                row["errors"] += 1
            elif w["severity"] == "warn":
                row["warnings"] += 1
            else:
                row["infos"] += 1
            row["issue_counts"][w["code"]] += 1

    by_chapter: list[dict[str, Any]] = []
    for row in by_chapter_map.values():
        if row["errors"] > 0:
            row["status"] = "error"
        elif row["warnings"] > 0:
            row["status"] = "warn"
        else:
            row["status"] = "clean"
        row["top_issues"] = dict(row["issue_counts"].most_common(5))
        del row["issue_counts"]
        by_chapter.append(row)

    err_count = sum(1 for w in warnings if w["severity"] == "error")
    warn_count = sum(1 for w in warnings if w["severity"] == "warn")
    info_count = sum(1 for w in warnings if w["severity"] == "info")

    # Normalized health score in [0, 100]: scales penalty by curriculum size so 1 warning in 300 days != 0
    denom = max(1, len(days))
    penalty = (err_count * 12.0 + warn_count * 3.0 + info_count * 0.5) / max(1.0, denom / 10.0)
    health_score = max(0, min(100, round(100.0 - penalty)))

    code_counts = dict(Counter(w["code"] for w in warnings).most_common())
    return {
        "summary": {
            "course_title": str(course.get("title") or ""),
            "archetype": archetype_id,
            "archetype_label": archetype.get("label_vi", ""),
            "pedagogy_mode": pedagogy_track,
            "total_chapters": len(chapters),
            "total_units": sum(len(c.get("units", [])) for c in chapters),
            "total_days": len(days),
            "errors": err_count,
            "warnings": warn_count,
            "infos": info_count,
            "health_score": health_score,
            "pass_gate": err_count == 0,
            "by_code": code_counts,
            "pacing": pacing_summary,
        },
        "by_chapter": by_chapter,
        "warnings": warnings,
    }


def _compute_intro_jaccard(md_a: str, md_b: str) -> float:
    """Compare the opening 3,500 chars of two consecutive lessons to catch stale-DOM copy contamination."""
    if not md_a or not md_b:
        return 0.0
    if md_a[:1200].strip() == md_b[:1200].strip():
        return 1.0
    ta = set(re.findall(r"\w{5,}", md_a[:3500].lower()))
    tb = set(re.findall(r"\w{5,}", md_b[:3500].lower()))
    if len(ta) < 8 or len(tb) < 8:
        return 0.0
    return len(ta & tb) / max(1, len(ta | tb))


def audit_lesson_content(
    day_num: int,
    lesson: dict[str, Any] | str,
    *,
    day_meta: dict[str, Any] | None = None,
    archetype: dict[str, Any] | None = None,
    require_end_marker: bool = False,
    prev_lesson_markdown: str = "",
) -> list[dict[str, Any]]:
    """Audit a single generated lesson (Stage 2 post-generation quality check)."""
    meta = day_meta or {}
    arch = archetype or get_archetype_spec("general_profession")
    ch_id = str(meta.get("chapter_id") or "")
    ch_title = str(meta.get("chapter_title") or "")
    u_id = str(meta.get("unit_id") or "")
    dtitle = str(meta.get("title") or f"Day {day_num}")

    if isinstance(lesson, dict):
        text = str(lesson.get("markdown") or lesson.get("lesson_markdown") or lesson.get("text") or "")
        html = str(lesson.get("html") or "")
        visual_assets = lesson.get("visual_assets") or lesson.get("images") or []
        sources = lesson.get("sources") or lesson.get("verified_evidence") or meta.get("source_files") or []
        provenance = lesson.get("provenance") or {}
        if provenance.get("backend") == "web_addon":
            require_end_marker = True
    else:
        text = str(lesson or "")
        html = ""
        visual_assets = []
        sources = meta.get("source_files") or []

    plain = text if text else re.sub(r"<[^>]+>", " ", html)
    plain_stripped = plain.strip()
    out: list[dict[str, Any]] = []

    # 1. W_POLICY_REFUSAL (strip code blocks & skip long >2,500-char tutorials like Day 30 SecurityPolicyError;
    #    for structured lessons with >= 2 [SECTION:...] markers and len >= 600, check refusal only in preamble)
    prose_no_code = re.sub(r"```[\s\S]*?```", " ", plain_stripped)
    prose_no_code = re.sub(r"`[^`\n]{1,120}`", " ", prose_no_code).strip()
    section_matches = list(re.finditer(r"\[SECTION:[A-Z_]+\]", plain_stripped))
    if len(section_matches) >= 2 and len(plain_stripped) >= 600:
        refusal_target = plain_stripped[: section_matches[0].start()]
        refusal_target = re.sub(r"```[\s\S]*?```", " ", refusal_target)
        refusal_target = re.sub(r"`[^`\n]{1,120}`", " ", refusal_target).strip()
    else:
        refusal_target = prose_no_code
    if len(prose_no_code) <= 2500 and refusal_target:
        for pat in _POLICY_REFUSAL_PATTERNS:
            m = pat.search(refusal_target)
            if m:
                out.append(_warn(
                    code="W_POLICY_REFUSAL",
                    severity="error",
                    stage="lesson_generation",
                    chapter_id=ch_id,
                    chapter_title=ch_title,
                    unit_id=u_id,
                    day=day_num,
                    day_title=dtitle,
                    message=f"AI từ chối trả lời Day {day_num} do bộ lọc chính sách/an toàn.",
                    evidence=refusal_target[max(0, m.start() - 40): m.end() + 140],
                    suggested_action="Viết lại prompt theo hướng lý thuyết/nguyên lý học thuật hoặc chạy bù Day này qua Grok / tài liệu PDF cục bộ.",
                ))
                return out  # Refusal supersedes length/example checks

    # 2. W_TRUNCATED_OR_BAD_ENC
    if _has_real_mojibake(plain_stripped):
        out.append(_warn(
            code="W_TRUNCATED_OR_BAD_ENC",
            severity="error",
            stage="lesson_generation",
            chapter_id=ch_id,
            chapter_title=ch_title,
            unit_id=u_id,
            day=day_num,
            day_title=dtitle,
            message=f"Day {day_num} có dấu hiệu lỗi mã hóa UTF-8 (mojibake).",
            suggested_action="Kiểm tra lại bước lưu UTF-8 / giải mã Base64 và chạy lại Day này.",
        ))

    fence_count = len(re.findall(r"(?m)^\s*```", text))
    missing_end = require_end_marker and "[HOÀN_TẤT_BÀI]" not in text and "<!-- END_OF_LESSON -->" not in text
    if len(plain_stripped) < 250 or (fence_count % 2 == 1) or missing_end:
        reasons = []
        if len(plain_stripped) < 250:
            reasons.append(f"quá ngắn ({len(plain_stripped)} ký tự)")
        if fence_count % 2 == 1:
            reasons.append("khối code/mermaid chưa đóng dấu ```")
        if missing_end:
            reasons.append("thiếu thẻ đóng [HOÀN_TẤT_BÀI]")
        out.append(_warn(
            code="W_TRUNCATED_OR_BAD_ENC",
            severity="error",
            stage="lesson_generation",
            chapter_id=ch_id,
            chapter_title=ch_title,
            unit_id=u_id,
            day=day_num,
            day_title=dtitle,
            message=f"Day {day_num} có dấu hiệu bị cắt ngang hoặc chưa hoàn chỉnh: {'; '.join(reasons)}.",
            evidence=plain_stripped[-180:],
            suggested_action="Gửi lệnh viết nối (continuation) hoặc chạy lại Day này.",
        ))

    # Resolve active pedagogy track for this generated lesson
    arch_id_post = str(arch.get("archetype_id") or arch.get("archetype") or "")
    lesson_ped_mode = ""
    if isinstance(lesson, dict):
        lesson_ped_mode = str(lesson.get("pedagogy_mode") or "")
    day_track = resolve_pedagogy_mode(
        day_spec={**meta, **({"pedagogy_mode": lesson_ped_mode} if lesson_ped_mode else {})},
        title=dtitle,
        archetype_id=arch_id_post,
    )
    is_literary_day = (day_track == "literary_anthology") or ("[SECTION:STORY]" in plain_stripped)
    is_esoteric_day = (day_track == "esoteric_divination") or ("[SECTION:READING_CASE]" in plain_stripped)

    # 3. W_MISSING_EXAMPLE (skip Input->Output enforcement on literary books; allow Reading Case on esoteric)
    if is_literary_day:
        if "[SECTION:STORY]" in plain_stripped:
            m_story = re.search(
                r"\[SECTION:STORY\][^\n]*\n([\s\S]*?)(?=\n\s*(?:#{1,4}\s*)?\[SECTION:|\Z)",
                plain_stripped,
            )
            story_body = (m_story.group(1) if m_story else "").strip()
            if len(story_body.split()) < 220:
                out.append(_warn(
                    code="W_LITERARY_THIN_OR_RIGID",
                    severity="warn",
                    stage="lesson_generation",
                    chapter_id=ch_id,
                    chapter_title=ch_title,
                    unit_id=u_id,
                    day=day_num,
                    day_title=dtitle,
                    message=f"Day {day_num}: phần truyện kể còn hơi ngắn ({len(story_body.split())} từ), nên kể sâu bối cảnh & đối thoại hơn.",
                    suggested_action="Mở rộng phần Câu Chuyện Trọn Vẹn với cảnh tượng và đối thoại tự nhiên.",
                ))
        if any(phrase in plain_stripped for phrase in ("Khung Giải Phẫu 5 Tầng", "Input → Output")):
            out.append(_warn(
                code="W_LITERARY_THIN_OR_RIGID",
                severity="warn",
                stage="lesson_generation",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=day_num,
                day_title=dtitle,
                message=f"Day {day_num} còn sót câu khuôn mẫu kỹ thuật ('Khung Giải Phẫu 5 Tầng' / 'Input → Output') trong bài văn học.",
                suggested_action="Chuyển hoàn toàn sang văn phong Sách Văn Học & Bàn Trà.",
            ))
    elif is_esoteric_day:
        has_case = bool(
            _EXAMPLE_MARKERS_RE.search(plain_stripped)
            or "[SECTION:READING_CASE]" in plain_stripped
            or re.search(r"(?:luận\s*giải|lá\s*số|quẻ\s*dịch|trải\s*bài)", plain_stripped, re.IGNORECASE)
        )
        if not has_case:
            out.append(_warn(
                code="W_MISSING_EXAMPLE",
                severity="warn",
                stage="lesson_generation",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=day_num,
                day_title=dtitle,
                message=f"Day {day_num} chuyên đề cổ học/huyền học chưa có Ca Luận Giải Mẫu cụ thể.",
                suggested_action="Bổ sung 1 ca giả lập (lá số/quẻ/trải bài) kèm luận giải từng bước.",
            ))
    elif not _EXAMPLE_MARKERS_RE.search(plain_stripped):
        out.append(_warn(
            code="W_MISSING_EXAMPLE",
            severity="warn",
            stage="lesson_generation",
            chapter_id=ch_id,
            chapter_title=ch_title,
            unit_id=u_id,
            day=day_num,
            day_title=dtitle,
            message=f"Day {day_num} chưa phát hiện khối Ví dụ cụ thể (Input → Output / định khoản / code / case study).",
            suggested_action="Chạy lệnh bổ sung riêng khối Ví dụ thực tế cho Day này.",
        ))

    # 4. W_MISSING_VISUAL (includes broken remote-only images)
    has_mermaid = bool(re.search(r"```mermaid\b", text, re.IGNORECASE))
    has_svg = "<svg" in html.lower() or "<svg" in text.lower()
    has_local_img = bool(visual_assets) or bool(re.search(r"!\[[^\]]*\]\((?!https?://)[^)]+\)", text))
    has_remote_only_img = bool(re.search(r"<img[^>]+src=['\"]https?://", html, re.IGNORECASE)) and not visual_assets
    vspec = meta.get("visual_spec") or {}
    needs_visual = (not is_literary_day) and (
        bool(vspec.get("needed")) or bool(arch.get("audit_flags", {}).get("require_visuals")) or bool(_VISUAL_HEAVY_RE.search(dtitle))
    )

    if has_remote_only_img:
        out.append(_warn(
            code="W_MISSING_VISUAL",
            severity="warn",
            stage="lesson_generation",
            chapter_id=ch_id,
            chapter_title=ch_title,
            unit_id=u_id,
            day=day_num,
            day_title=dtitle,
            message=f"Day {day_num} còn ảnh trỏ URL online (sẽ hỏng khi học offline).",
            suggested_action="Chạy bộ tải ảnh cục bộ về `media/` và viết lại đường dẫn tương đối.",
        ))
    elif needs_visual and not (has_local_img or has_mermaid or has_svg):
        out.append(_warn(
            code="W_MISSING_VISUAL",
            severity="warn",
            stage="lesson_generation",
            chapter_id=ch_id,
            chapter_title=ch_title,
            unit_id=u_id,
            day=day_num,
            day_title=dtitle,
            message=f"Day {day_num} cần minh họa trực quan nhưng hiện có 0 ảnh cục bộ và 0 sơ đồ Mermaid/SVG.",
            suggested_action="Chạy lệnh Bù hình ảnh (`visual_pipeline.py`) bằng Wikimedia 0-API hoặc tạo sơ đồ Mermaid.",
        ))

    # 5. W_TOPIC_MISMATCH (detect stale-DOM duplicate of previous day or completely wrong topic)
    if prev_lesson_markdown and len(plain_stripped) >= 600 and len(prev_lesson_markdown.strip()) >= 600:
        intro_sim = _compute_intro_jaccard(plain_stripped, prev_lesson_markdown.strip())
        if intro_sim >= 0.52:
            out.append(_warn(
                code="W_TOPIC_MISMATCH",
                severity="error",
                stage="lesson_generation",
                chapter_id=ch_id,
                chapter_title=ch_title,
                unit_id=u_id,
                day=day_num,
                day_title=dtitle,
                message=(
                    f"Nội dung Day {day_num} trùng lặp bất thường ({intro_sim:.0%}) với bài liền trước — "
                    "dấu hiệu bóc nhầm phản hồi cũ khi chưa mở cuộc trò chuyện mới."
                ),
                suggested_action="Chạy bù lại Day này để sinh đúng chủ đề độc lập.",
            ))

    # 6. W_SAFETY_RISK (post-gen — editorial warning `warn`, never marks a completed lesson broken;
    #    also ignores legitimate raw-material selection advice like 'chọn sơn đạt chuẩn EN71-3'
    #    and academic cultural/historical/folklore humanities lessons without false certifications)
    arch_id = str(arch.get("archetype_id") or arch.get("archetype") or "")
    is_acad_hum_lesson = (
        _is_academic_humanities_context(
            arch_id,
            f"{ch_title} {dtitle} {meta.get('in_scope', '')} {plain_stripped[:500]}",
        )
        or str(meta.get("pedagogy_mode") or "").strip() == "storytelling_multilayer"
    )
    strict_safety = bool(arch.get("audit_flags", {}).get("require_safety"))
    if is_acad_hum_lesson and not _FALSE_CERT_RE.search(prose_no_code):
        has_safety_claim = False
    else:
        has_safety_claim = _has_unverified_safety_claim(prose_no_code, strict_safety=strict_safety)
    if has_safety_claim:
        out.append(_warn(
            code="W_SAFETY_RISK",
            severity="warn",
            stage="lesson_generation",
            chapter_id=ch_id,
            chapter_title=ch_title,
            unit_id=u_id,
            day=day_num,
            day_title=dtitle,
            message=f"Day {day_num} có cách diễn đạt khẳng định tuyệt đối về an toàn/chứng nhận (nên giữ ở mức khuyến nghị thực hành).",
            suggested_action="Hiệu đính bỏ tuyên bố tuyệt đối và giữ khung khuyến cáo an toàn.",
        ))

    # 7. W_JURISDICTION_DATE & W_UNVERIFIED_FACT (post-gen — strip code examples & respect non-legal archetypes)
    strict_juris = bool(arch.get("audit_flags", {}).get("require_jurisdiction_date"))
    juris_triggered = (
        bool(_JURISDICTION_RE.search(prose_no_code))
        if strict_juris
        else bool(_STATUTE_CITATION_RE.search(prose_no_code))
    )
    if juris_triggered and not sources and not _EFFECTIVE_YEAR_OR_LAW_RE.search(plain_stripped):
        out.append(_warn(
            code="W_JURISDICTION_DATE",
            severity="warn",
            stage="lesson_generation",
            chapter_id=ch_id,
            chapter_title=ch_title,
            unit_id=u_id,
            day=day_num,
            day_title=dtitle,
            message=f"Day {day_num} nêu quy định kế toán/thuế/pháp lý nhưng không ghi năm hiệu lực và không có nguồn gốc đối chiếu.",
            suggested_action="Gắn nhãn [Kiểm tra hiệu lực hiện hành] và đối chiếu văn bản luật mới nhất.",
        ))
    elif not sources and str(meta.get("lesson_type") or "").casefold() == "extraction":
        out.append(_warn(
            code="W_UNVERIFIED_FACT",
            severity="warn",
            stage="lesson_generation",
            chapter_id=ch_id,
            chapter_title=ch_title,
            unit_id=u_id,
            day=day_num,
            day_title=dtitle,
            message=f"Day {day_num} chứa dữ liệu tra cứu nhưng chưa có nguồn kiểm chứng đính kèm.",
            suggested_action="Gắn Knowledge Pack hoặc PDF nguồn để xác thực dữ kiện.",
        ))

    return out


def render_audit_report_markdown(report: dict[str, Any], max_details: int = 80) -> str:
    """Render structured audit report as human-readable Markdown grouped by chapter."""
    s = report["summary"]
    gate_badge = "✅ PASS (0 lỗi chặn)" if s["pass_gate"] else f"🔴 CHƯA ĐẠT ({s['errors']} lỗi cần xử lý)"
    lines = [
        f"# Báo Cáo Kiểm Định Giáo Trình: {s.get('course_title') or 'Untitled'}",
        "",
        f"- **Trạng thái cổng chất lượng:** {gate_badge}",
        f"- **Điểm sức khỏe giáo trình:** **{s['health_score']}/100**",
        f"- **Nhóm ngành phát hiện:** {s.get('archetype_label') or s.get('archetype')}",
        f"- **Quy mô:** {s['total_chapters']} Chương · {s['total_units']} Học phần (Unit) · {s['total_days']} Ngày",
        f"- **Tổng cảnh báo:** 🔴 Error: **{s['errors']}** | 🟠 Warn: **{s['warnings']}** | 🟡 Info: **{s['infos']}**",
        "",
        "## 1. Bảng Sức Khỏe Theo Từng Chương",
        "",
        "| # | Chương | Dải ngày | Unit | Trạng thái | 🔴 Lỗi | 🟠 Cảnh báo | Vấn đề nổi bật |",
        "|---|---|---|---:|---|---:|---:|---|",
    ]
    for ch in report.get("by_chapter", []):
        st = {"clean": "✅ Sạch", "warn": "🟠 Cần lưu ý", "error": "🔴 Có lỗi"}.get(ch["status"], ch["status"])
        dr = f"Day {ch['day_range'][0]}–{ch['day_range'][1]}" if ch.get("day_range") else "—"
        top = ", ".join(f"`{k}`×{v}" for k, v in (ch.get("top_issues") or {}).items()) or "—"
        title_esc = str(ch["chapter_title"]).replace("|", "\\|")
        lines.append(
            f"| {ch.get('chapter_num', '')} | {title_esc} | {dr} | {ch['unit_count']} | {st} | {ch['errors']} | {ch['warnings']} | {top} |"
        )

    lines.extend(["", "## 2. Thống Kê Theo Nhóm Cảnh Báo", ""])
    if s.get("by_code"):
        for code, cnt in s["by_code"].items():
            lines.append(f"- `{code}`: **{cnt}** mục")
    else:
        lines.append("- Không phát hiện cảnh báo nào.")

    lines.extend(["", f"## 3. Chi Tiết Cảnh Báo & Hành Động Khắc Phục (hiển thị tối đa {max_details})", ""])
    shown = report.get("warnings", [])[:max_details]
    if not shown:
        lines.append("✅ Không có vấn đề cần xử lý.")
    else:
        for w in shown:
            icon = {"error": "🔴", "warn": "🟠", "info": "🟡"}.get(w["severity"], "•")
            loc = f"Day {w['day']}" if w.get("day") is not None else "Cấp Chương/Khóa"
            ch_lbl = w.get("chapter_title") or "Toàn khóa"
            lines.append(f"- {icon} **`[{w['code']}]`** · *{ch_lbl}* · **{loc}**: {w['message']}")
            if w.get("evidence"):
                lines.append(f"  - *Bằng chứng:* `{w['evidence']}`")
            lines.append(f"  - *Đề xuất:* {w['suggested_action']}")

    total_w = len(report.get("warnings", []))
    if total_w > max_details:
        lines.append(f"\n*(Còn {total_w - max_details} cảnh báo mức thấp hơn trong file JSON đầy đủ.)*")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Kiểm định giáo trình AskCpl theo 11 nhóm cảnh báo.")
    parser.add_argument("input_path", help="Đường dẫn file .json (.skeleton/.reviewed/curriculum) hoặc .md")
    parser.add_argument("--out", default="", help="Đường dẫn xuất báo cáo Markdown (.md)")
    parser.add_argument("--json", dest="json_out", default="", help="Đường dẫn xuất báo cáo JSON (.json)")
    parser.add_argument("--minutes", type=int, default=45, help="Ngân sách phút học mỗi ngày (mặc định 45)")
    args = parser.parse_args(argv)

    curr = load_curriculum(args.input_path)
    report = audit_curriculum(curr, minutes_per_day_budget=args.minutes)
    md = render_audit_report_markdown(report)

    if args.out:
        Path(args.out).write_text(md, encoding="utf-8")
    if args.json_out:
        atomic_write_json(args.json_out, report)

    print(md)
    return 0 if report["summary"]["pass_gate"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
