"""Generate and verify Academy 04: Đại Học Viện Khoa Học Ẩm Thực & Đầu Bếp Chuyên Nghiệp.

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a04_culinary_arts_v6/generate_a04_culinary_arts_v6.py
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
from thuvien_giaotrinh_v6.academies.a04_culinary_arts_v6.courses.c1_food_science_knife_heat import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a04_culinary_arts_v6.courses.c2_vietnamese_savory_heritage import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a04_culinary_arts_v6.courses.c3_vietnamese_noodles_cakes import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a04_culinary_arts_v6.courses.c4_asian_culinary_mastery import COURSE_SPEC as C4_SPEC
from thuvien_giaotrinh_v6.academies.a04_culinary_arts_v6.courses.c5_western_artisan_patisserie import COURSE_SPEC as C5_SPEC
from thuvien_giaotrinh_v6.academies.a04_culinary_arts_v6.courses.c6_nutrition_menu_costing_capstone import COURSE_SPEC as C6_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a04_culinary_arts_v6",
    "unified_prefix": "culinary",
    "academy_title": "Đại Học Viện Khoa Học Ẩm Thực & Đầu Bếp Chuyên Nghiệp (Việt – Á – Âu & Patisserie)",
    "domain": "Food Science, Knife & Heat Mastery, Vietnamese Regional Cuisine, Asian & Western Culinary Arts, Artisan Sourdough, Patisserie & Kitchen Costing",
    "archetype": "engineering_diy",
    "legacy_sources": ["roadmap_nau_an_sieu_chi_tiet.md (5220d)"],
    "rationale": (
        "Chuyển đổi và nâng cấp toàn diện `roadmap_nau_an_sieu_chi_tiet.md` (5.220 ngày không dấu nhân bản 348 chủ đề × 15 ngày) thành Đại Học Viện Ẩm Thực V6 "
        "tiếng Việt có dấu chuẩn xác 100%, 0% trùng lặp gồm 6 Khóa học chuyên sâu: từ An toàn thực phẩm HACCP, kỹ thuật dao & hóa lý thực phẩm (`Maillard`, nhũ tương, lên men), "
        "trọn bộ Quốc hồn món mặn, món nước & bánh truyền thống Việt Nam 3 miền, tinh hoa Châu Á (Nhật, Trung, Hàn, Thái, Ấn), bếp Âu cổ điển (`Mother Sauces`, `Sous-vide`, `Pasta`, `Pizza`), "
        "nghệ thuật bánh mì men tự nhiên `Sourdough` & `Patisserie` Pháp, đến Dinh dưỡng vòng đời, `Meal-Prep`, tính `Food Cost %` và Đại Đồ Án Tiệc 9 Món."
    ),
    "latest_trends": [
        "Khoa học ẩm thực hiện đại (Food Science): Phản ứng Maillard, kiểm soát gradient nhiệt Reverse Sear / Sous-Vide, nhũ tương tinh bột & lên men tự nhiên",
        "Bảo tồn & chuẩn hóa định lượng Quốc hồn Ẩm thực Việt Nam Bắc – Trung – Nam bằng nhiệt kế, cân gram và tỷ lệ ngũ vị rõ ràng",
        "Artisan Baking & Patisserie tại gia: Baker's Percentage, men tự nhiên Sourdough nồi gang, cán bơ 27 lớp Croissant & Tempering Chocolate",
        "Dinh dưỡng thực chứng & Kinh tế bếp chuyên nghiệp: Tinh bột kháng hạ GI, Meal-Prep cấp đông chuẩn HACCP, Butcher's Yield Test & Menu Engineering",
    ],
    "hardware_or_legal_notes": [
        "Thực hành hoàn toàn với dụng cụ nhà bếp gia đình phổ thông, cân tiểu ly điện tử, nhiệt kế thăm tâm thực phẩm và đồ bảo hộ chống bỏng/trượt.",
        "Luôn tuân thủ nghiêm ngặt quy tắc vệ sinh an toàn thực phẩm (tách thớt sống–chín, nấu đủ tâm nhiệt diệt khuẩn, bảo quản lạnh dưới 4°C).",
    ],
}

ALL_COURSES: list[dict[str, Any]] = [
    C1_SPEC,
    C2_SPEC,
    C3_SPEC,
    C4_SPEC,
    C5_SPEC,
    C6_SPEC,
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
        print(f"  [{'PASS' if c_ok else 'FAIL'}] {c['course_id']:36s} | {c['total_days']:3d}d | Health {c['health_score']}/100 ({c['audit_errors']}E/{c['audit_warnings']}W/{c['audit_infos']}I) | L1+L2={p.get('beginner_l1_l2_pct')}% HandsOn={p.get('hands_on_pct')}%")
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
    print(f"  [{'PASS' if u_ok else 'FAIL'}] {u['course_id']:36s} | {u['total_days']:3d}d | Health {u['health_score']}/100 ({u['audit_errors']}E/{u['audit_warnings']}W/{u['audit_infos']}I) | L1+L2={up.get('beginner_l1_l2_pct')}% HandsOn={up.get('hands_on_pct')}%")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
