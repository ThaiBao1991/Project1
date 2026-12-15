"""Generate and verify Academy 05: Học Viện Khoa Học Vận Động, Tăng Cơ – Giảm Mỡ Bảo Vệ Khớp & Dinh Dưỡng Thể Hình.

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a05_fitness_longevity_v6/generate_a05_fitness_longevity_v6.py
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
from thuvien_giaotrinh_v6.academies.a05_fitness_longevity_v6.courses.c1_anatomy_joint_safe_foundation import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a05_fitness_longevity_v6.courses.c2_hypertrophy_home_gym_calisthenics import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a05_fitness_longevity_v6.courses.c3_cardio_vo2max_mobility_posture import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a05_fitness_longevity_v6.courses.c4_nutrition_recovery_periodization import COURSE_SPEC as C4_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a05_fitness_longevity_v6",
    "unified_prefix": "fitness",
    "academy_title": "Học Viện Khoa Học Vận Động, Tăng Cơ – Giảm Mỡ Bảo Vệ Khớp & Dinh Dưỡng Thể Hình",
    "domain": "Joint-Safe Biomechanics, Muscle Hypertrophy, Home & Gym Resistance Training, Calisthenics, Zone 2 & VO2Max Cardio, Mobility & Vietnamese Nutrition",
    "archetype": "health_legal_advisory",
    "legacy_sources": ["roadmap_fitness_365days.md (365d lặp 7 tiêu đề)"],
    "rationale": (
        "Thiết kế mới hoàn toàn thay thế `roadmap_fitness_365days.md` (vốn chỉ lặp lại đúng 7 tiêu đề buổi tập suốt 52 tuần gây trùng lặp 98% khi sinh bài học AI) "
        "thành Học viện Khoa học Vận động & Dinh dưỡng 4 Khóa học nguyên tử 0% trùng lặp: từ sàng lọc sức khỏe `PAR-Q+`, cơ sinh học bảo vệ khớp gối – cột sống – vai & "
        "7 mẫu chuyển động gốc, sang sinh lý tăng cơ `Hypertrophy` tại nhà/phòng Gym & `Calisthenics`, tim mạch `Zone 2 / VO2Max` êm khớp & mở biên độ `Mobility` văn phòng, "
        "đến dinh dưỡng `TDEE/Macros` bằng bữa cơm Việt Nam và chu kỳ hóa 52 tuần bền vững."
    ),
    "latest_trends": [
        "Cơ sinh học bảo vệ khớp thực chứng: Hô hấp cơ hoành 360° Bracing, mặt phẳng xương bả vai 45°, kiềng 3 điểm bàn chân & biến thể thân thiện khớp gối",
        "Khoa học tăng cơ hiện đại: Sức căng cơ học ở vị trí cơ giãn dài (Stretch-Mediated Hypertrophy), điều tiết cường độ 1–3 RIR & tăng tải lũy tiến kép",
        "Tuổi thọ tim mạch & Công thái học: Nền tảng hiếu khí Zone 2 (80/20), giao thức nâng VO2Max ít chấn động khớp & mở đốt sống ngực/khớp hông",
        "Dinh dưỡng bền vững thực phẩm Việt: Tính TDEE thực nghiệm theo trung bình trượt 7 ngày, đủ đạm dễ nấu, giấc ngủ phục hồi & tuần giảm tải Deload",
    ],
    "hardware_or_legal_notes": [
        "Tài liệu mang tính chất giáo dục khoa học vận động và dinh dưỡng tham khảo, KHÔNG thay thế chẩn đoán hay chỉ định điều trị của bác sĩ chuyên khoa.",
        "Luôn khởi động kỹ, giữ dự trữ an toàn 1–3 RIR và ngưng tập ngay nếu xuất hiện cơn đau nhói khớp, chóng mặt, hụt hơi bất thường hoặc tức ngực.",
    ],
}

ALL_COURSES: list[dict[str, Any]] = [
    C1_SPEC,
    C2_SPEC,
    C3_SPEC,
    C4_SPEC,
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
        print(f"  [{'PASS' if c_ok else 'FAIL'}] {c['course_id']:40s} | {c['total_days']:3d}d | Health {c['health_score']}/100 ({c['audit_errors']}E/{c['audit_warnings']}W/{c['audit_infos']}I) | L1+L2={p.get('beginner_l1_l2_pct')}% HandsOn={p.get('hands_on_pct')}%")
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
    print(f"  [{'PASS' if u_ok else 'FAIL'}] {u['course_id']:40s} | {u['total_days']:3d}d | Health {u['health_score']}/100 ({u['audit_errors']}E/{u['audit_warnings']}W/{u['audit_infos']}I) | L1+L2={up.get('beginner_l1_l2_pct')}% HandsOn={up.get('hands_on_pct')}%")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
