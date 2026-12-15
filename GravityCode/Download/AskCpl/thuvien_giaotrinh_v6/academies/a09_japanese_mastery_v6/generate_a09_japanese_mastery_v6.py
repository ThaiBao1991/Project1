"""Generate and verify Academy 09: Học Viện Tiếng Nhật Toàn Diện (Từ Kana & Pitch Accent Đến JLPT N1, Kính Ngữ Thương Mại, IT BrSE & Biên Phiên Dịch).

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a09_japanese_mastery_v6/generate_a09_japanese_mastery_v6.py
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
from thuvien_giaotrinh_v6.academies.a09_japanese_mastery_v6.courses.c1_kana_pitch_radicals_n5_n4 import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a09_japanese_mastery_v6.courses.c2_n3_intermediate_kanji_immersion import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a09_japanese_mastery_v6.courses.c3_keigo_business_it_brse import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a09_japanese_mastery_v6.courses.c4_n2_n1_advanced_discourse_nuance import COURSE_SPEC as C4_SPEC
from thuvien_giaotrinh_v6.academies.a09_japanese_mastery_v6.courses.c5_translation_interpretation_capstone import COURSE_SPEC as C5_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a09_japanese_mastery_v6",
    "unified_prefix": "japanese",
    "academy_title": "Học Viện Tiếng Nhật Toàn Diện (Từ Kana & Tokyo Pitch Accent Đến JLPT N1, Kính Ngữ BJT, IT BrSE & Biên Phiên Dịch)",
    "domain": "Japanese Mora & Tokyo Pitch Accent, 2136 Joyo Kanji, JLPT N5-N1 Mastery, Corporate Keigo (BJT J1), IT BrSE System Engineering & JP-VI Translation/Interpreting",
    "archetype": "research_humanities_lang",
    "legacy_sources": ["roadmap_japanese_2500_v2.md (2500d)", "roadmap_japanese_1000.md (1000d)"],
    "rationale": (
        "Nâng cấp toàn diện hai lộ trình cũ `roadmap_japanese_2500_v2.md` & `roadmap_japanese_1000.md` (vốn nhân bản khuôn mẫu 7 ngày lặp đi lặp lại) "
        "thành Học viện Tiếng Nhật Thực chiến 5 Khóa học liên thông (348 ngày nguyên tử, 0% trùng lặp): từ chuẩn hóa nhịp `Mora` + `Tokyo Pitch Accent` + chiết tự Kanji `N5–N4`, "
        "vượt tường trung cấp `N3` (ma trận điều kiện, văn nói rút gọn `〜ちゃう`, 45 bẫy False Friends Hán–Việt), làm chủ 5 nhánh `Kính ngữ doanh nghiệp (BJT J1)` & toàn bộ vòng đời `Kỹ sư Cầu nối IT BrSE` (`基本/詳細設計, Q&Aシート, UAT, なぜなぜ分析`), "
        "chinh phục `2.136 Thường dụng Hán tự` + đại trường văn `評論文 JLPT N1`, đến Biên phiên dịch Pháp lý – Sản xuất `5S/現場` – Quy đổi số `万・億 ↔ Triệu・Tỷ` tức thì."
    ),
    "latest_trends": [
        "Ngữ âm học chuẩn Tokyo ngay từ sơ cấp: Nhịp phách Mora, vô thanh hóa nguyên âm và 4 mô hình cao độ Tokyo Pitch Accent",
        "Tiếng Nhật Doanh nghiệp & Kỹ sư Cầu nối CNTT (Senior BrSE) 2026: Kính ngữ tương đối ウチ・ソト, viết Q&Aシート sắc bén, thiết kế BD/DD, báo cáo なぜなぜ分析 & DX/AI",
        "Đột phá 2.136 Thường dụng Hán tự & JLPT N1: Học qua họ thanh phù đồng âm, giải phẫu cấu trúc nhị nguyên 評論文, đọc Sách trắng & viết 小論文",
        "Biên phiên dịch chuyên gia Nhật–Việt: Đảo trục câu SOV ↔ SVO 0% mùi dịch máy, khôi phục chủ ngữ ẩn, tốc ký Kanji+Rozan & đổi số 万・億 trong 0.5 giây",
    ],
    "hardware_or_legal_notes": [
        "Tối ưu 100% cho tự học offline kết hợp luyện Pitch Accent, chiết tự Kanji và ôn tập ngắt quãng SM-2 trong AskCpl Offline Studio.",
        "Các bài hợp đồng 甲・乙, hóa đơn インボイス制度 và báo cáo tài chính đối chiếu chuẩn mực J-GAAP, IFRS và Thông tư 200 hiệu lực 2025–2026.",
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
