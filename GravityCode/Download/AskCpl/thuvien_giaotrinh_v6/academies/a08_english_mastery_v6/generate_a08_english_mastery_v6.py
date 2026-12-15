"""Generate and verify Academy 08: Học Viện Tiếng Anh Toàn Diện (Từ Ngữ Âm IPA Đến C1–C2, Tiếng Anh Công Nghệ, IELTS 8.0+ & Biên Phiên Dịch).

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a08_english_mastery_v6/generate_a08_english_mastery_v6.py
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ASKCPL_ROOT = HERE.parents[2]
if str(ASKCPL_ROOT) not in sys.path:
    sys.path.insert(0, str(ASKCPL_ROOT))

from thuvien_giaotrinh_v6.v6_library_builder import build_and_verify_academy
from thuvien_giaotrinh_v6.academies.a08_english_mastery_v6.courses.c1_ipa_connected_speech_a1_a2 import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a08_english_mastery_v6.courses.c2_b1_b2_fluency_grammar_discourse import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a08_english_mastery_v6.courses.c3_business_tech_software_english import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a08_english_mastery_v6.courses.c4_academic_c1_c2_ielts_rhetoric import COURSE_SPEC as C4_SPEC
from thuvien_giaotrinh_v6.academies.a08_english_mastery_v6.courses.c5_translation_executive_capstone import COURSE_SPEC as C5_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a08_english_mastery_v6",
    "unified_prefix": "english",
    "academy_title": "Học Viện Tiếng Anh Toàn Diện (Từ Ngữ Âm IPA & Connected Speech Đến C1–C2, Tiếng Anh Công Nghệ, IELTS 8.0+ & Biên Phiên Dịch)",
    "domain": "English Articulatory Phonetics (44 IPA), Connected Speech, CEFR A1-C2 Mastery, Software & Executive Business English, IELTS 8.0+ Rhetoric & EN-VI Translation/Interpreting",
    "archetype": "research_humanities_lang",
    "legacy_sources": ["roadmap_english_2500_v2.md (2500d)", "roadmap_english_2500.md (2500d)"],
    "rationale": (
        "Chuyển đổi triệt để hai lộ trình cũ `roadmap_english_2500_v2.md` & `roadmap_english_2500.md` (vốn nhân bản cơ học vòng lặp 7 ngày × 12 chủ đề) "
        "thành Học viện Tiếng Anh Thực chiến 5 Khóa học liên thông (346 ngày nguyên tử, 0% trùng lặp khuôn mẫu): khởi đầu bằng Giải phẫu khẩu hình `44 âm IPA` + nối âm `Connected Speech` & giao tiếp `A1–A2+`, "
        "tiến lên kiến trúc câu phức & `Phrasal Verbs` nhận thức `B1–B2+`, đi sâu vào Tiếng Anh Điều hành – Đàm phán Harvard & Kỹ nghệ Phần mềm (`Agile, Code Review, RFC/ADR, Post-Mortem`), "
        "chinh phục văn phong học thuật `C1–C2 / IELTS 8.0+` & Hùng biện Aristotle, và khép lại bằng Biên phiên dịch Pháp lý – Tài chính – Cabin Anh ↔ Việt."
    ),
    "latest_trends": [
        "Ngữ âm học thực nghiệm cho người Việt: Triệt tiêu hóa thạch âm cuối, làm chủ Schwa /ə/, Flap T và Connected Speech giải mã tốc độ bản xứ",
        "Tiếng Anh Kỹ nghệ Phần mềm & Lãnh đạo Toàn cầu 2026: Email BLUF, Diplomatic Code Review, viết kiến trúc RFC/ADR, Blameless Post-Mortem & phỏng vấn lương quốc tế",
        "Tư duy học thuật C1–C2 thực chất (0% văn mẫu học vẹt): Nominalization, Epistemic Hedging, Shell Nouns, phản biện ngụy biện Steelmanning & IELTS 8.0+",
        "Biên phiên dịch chuyên gia thời đại AI: Khử sạch bệnh Translationese, dịch hợp đồng MSA/IFRS 2025–2026, bản địa hóa L10n, hậu biên tập MTPE & tốc ký Rozan",
    ],
    "hardware_or_legal_notes": [
        "Tối ưu 100% cho tự học và tra cứu offline kết hợp luyện ghi âm đối chiếu IPA và thẻ ôn tập ngắt quãng SM-2 trong AskCpl Offline Studio.",
        "Các bài dịch hợp đồng thương mại và báo cáo tài chính đối chiếu thông lệ quốc tế, chuẩn mực IFRS và Thông tư 200 hiệu lực 2025–2026.",
    ],
}

ALL_COURSES: list[dict[str, Any]] = [
    C1_SPEC,
    C2_SPEC,
    C3_SPEC,
    C4_SPEC,
    C5_SPEC,
]


def build_academy(output_dir: str | Path | None = None) -> dict[str, Any]:
    out = Path(output_dir) if output_dir is not None else (HERE / "output")
    return build_and_verify_academy(ACADEMY_META, ALL_COURSES, out)


def main() -> int:
    manifest = build_academy(HERE / "output")
    print(f"=== {manifest['academy_title']} ===")
    print(f"Courses: {manifest['total_courses']} | Total Days: {manifest['total_days']} | Cross-Course Dup Errors: {manifest['cross_course_duplicate_errors']}")
    all_ok = manifest["cross_course_duplicate_errors"] == 0
    for c in manifest["courses"]:
        p = c.get("pacing", {})
        c_ok = (
            c["health_score"] == 100
            and c["audit_errors"] == 0
            and c["audit_warnings"] == 0
            and c["audit_infos"] == 0
            and bool(c["markdown_ok"])
            and c["mojibake"] == 0
        )
        if not c_ok:
            all_ok = False
        print(f"  [{'PASS' if c_ok else 'FAIL'}] {c['course_id']:38s} | {c['total_days']:3d}d | Health {c['health_score']}/100 ({c['audit_errors']}E/{c['audit_warnings']}W/{c['audit_infos']}I) | L1+L2={p.get('beginner_l1_l2_pct')}% HandsOn={p.get('hands_on_pct')}%")
    u = manifest["unified_course"]
    up = u.get("pacing", {})
    u_ok = (
        u["health_score"] == 100
        and u["audit_errors"] == 0
        and u["audit_warnings"] == 0
        and u["audit_infos"] == 0
        and bool(u["markdown_ok"])
        and u["mojibake"] == 0
    )
    if not u_ok:
        all_ok = False
    print(f"  [{'PASS' if u_ok else 'FAIL'}] {u['course_id']:38s} | {u['total_days']:3d}d | Health {u['health_score']}/100 ({u['audit_errors']}E/{u['audit_warnings']}W/{u['audit_infos']}I) | L1+L2={up.get('beginner_l1_l2_pct')}% HandsOn={up.get('hands_on_pct')}%")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
