"""Generate and verify Academy 18: Đại Học Viện Y Khoa & Bác Sĩ Đa Khoa Toàn Diện (Chuẩn Y1–Y6 & Kỳ Thi Năng Lực Hành Nghề Quốc Gia 2027).

Usage:
    python -B -X utf8 thuvien_giaotrinh_v6/academies/a15_general_medicine_md_v6/generate_a15_general_medicine_md_v6.py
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
from thuvien_giaotrinh_v6.academies.a15_general_medicine_md_v6.medical_courses_part1 import COURSES_PART1
from thuvien_giaotrinh_v6.academies.a15_general_medicine_md_v6.medical_courses_part2 import COURSES_PART2
from thuvien_giaotrinh_v6.academies.a15_general_medicine_md_v6.medical_courses_part3 import COURSES_PART3
from thuvien_giaotrinh_v6.academies.a15_general_medicine_md_v6.medical_courses_part4 import COURSES_PART4

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a15_general_medicine_md_v6",
    "unified_prefix": "general_medicine_md",
    "academy_title": (
        "Đại Học Viện Y Khoa & Bác Sĩ Đa Khoa Toàn Diện (Chuẩn Y1–Y6 & Kỳ Thi Năng Lực Hành Nghề Quốc Gia 2027)"
    ),
    "domain": (
        "Y Khoa Lâm Sàng Bác Sĩ Đa Khoa Toàn Diện: Giải Phẫu – Sinh Lý – Bệnh Học – Vi Sinh – Dược Lý Lâm Sàng, "
        "Triệu Chứng Học – Xét Nghiệm – ECG – X-Quang, Nội Khoa Toàn Diện, Nhi Khoa & Sơ Sinh, Tai Mũi Họng, "
        "Chấn Thương Chỉnh Hình Xương Khớp & Cột Sống, Ngoại Tổng Quát, Sản Phụ Khoa, Mắt – Da Liễu – RHM, Tâm Thần – Lão Khoa, Hồi Sức Cấp Cứu – Chống Độc & OSCE"
    ),
    "archetype": "health_legal_advisory",
    "pedagogy_mode": "clinical_medicine",
    "init_dldata": True,
    "legacy_sources": [
        "Giáo trình chuẩn Y1–Y6 Bác sĩ Đa khoa Việt Nam, Hướng dẫn Chẩn đoán & Điều trị Bộ Y tế VN, Dược Thư Quốc Gia & Luật Khám bệnh, chữa bệnh 15/2023/QH15 (2027)",
    ],
    "rationale": (
        "Xây dựng Học Viện V6 #18 bao quát trọn vẹn 16 chuyên khoa Bác sĩ Đa khoa theo trục sư phạm `clinical_medicine`: "
        "(1) Y sinh cơ sở (`Gray's`, `Guyton`, `Robbins`, Vi sinh – KST nhiệt đới VN, Dược lý `Katzung` – chống kháng thuốc `AMR`, Triệu chứng học – `CBC/ABG/ECG/X-quang/POCUS`); "
        "(2) Nội khoa (Tim mạch, Hô hấp, Tiêu hóa – Gan mật, Nội tiết – Thận, Thần kinh – Đột quỵ, Huyết học `Thalassemia`, Cơ xương khớp & Truyền nhiễm `Dengue`/`Sepsis-3`); "
        "(3) Chuyên khoa trọng điểm: Nhi khoa & Sơ sinh (`Nelson` / `IMCI` / Tay chân miệng / Sốt xuất huyết nhi / Liều `mg/kg`), Tai – Mũi – Họng (`Cummings ENT` / `AOM/OME`, `BPPV`, `NPC`, dị vật), Chấn thương chỉnh hình xương – khớp – cột sống (`Gustilo`, `Salter-Harris`, Chèn ép khoang `6P`, `Chùm đuôi ngựa`), Ngoại tổng quát – Tiết niệu – Bỏng, Sản phụ khoa (5 cấp cứu sản khoa + `PALM-COEIN`), Nhãn khoa – Da liễu `STIs` – Răng hàm mặt, Tâm thần – Lão khoa `Beers` – Y học gia đình `EBM`; "
        "(4) Hồi sức Cấp cứu – Chống độc (`ACLS`, Phản vệ `TT 51/2017/TT-BYT`, `ATLS`, Rắn độc VN, `NAC/Atropine/Methanol/CO`) & Đại đồ án 16 trạm `OSCE` theo `Luật 15/2023/QH15`."
    ),
    "latest_trends": [
        "Áp dụng track sư phạm Y khoa mới `clinical_medicine`: mọi bài đều gắn Clinical Vignette giả lập 4 bước, bảng chẩn đoán phân biệt, lưu đồ Mermaid & Cờ Đỏ Cấp Cứu (Red Flags)",
        "Cập nhật Luật Khám bệnh, chữa bệnh 15/2023/QH15 và kỳ kiểm tra đánh giá năng lực hành nghề Bác sĩ của Hội đồng Y khoa Quốc gia từ 01/01/2027",
        "Bao phủ sâu Phác đồ Bộ Y tế VN đặc thù (Tay Chân Miệng 1–4, Sốt Xuất Huyết Dengue, Phản vệ TT 51/2017/TT-BYT, Lao quốc gia `GeneXpert`, Thalassemia, Sốt mò, Rắn độc VN)",
    ],
    "hardware_or_legal_notes": [
        "Nội dung bám sát Luật Khám bệnh, chữa bệnh số 15/2023/QH15, Thông tư 51/2017/TT-BYT về phản vệ, Hướng dẫn Bộ Y tế Việt Nam và Dược Thư Quốc Gia.",
        "Khuyến cáo đạo đức & pháp lý bắt buộc: Đây là giáo trình đào tạo y khoa học thuật phục vụ học tập – ôn thi; KHÔNG dùng để tự chẩn đoán hoặc tự ý kê đơn thay thế bác sĩ hành nghề trực tiếp.",
    ],
}

ALL_COURSES: list[dict[str, Any]] = [
    *COURSES_PART1,
    *COURSES_PART2,
    *COURSES_PART3,
    *COURSES_PART4,
]


def build_academy(output_dir: str | Path | None = None) -> dict[str, Any]:
    out = Path(output_dir) if output_dir is not None else (HERE / "output")
    return build_and_verify_academy(ACADEMY_META, ALL_COURSES, out)


def main() -> int:
    manifest = build_academy(HERE / "output")
    print(f"=== {manifest['academy_title']} ===")
    print(
        f"Courses: {manifest['total_courses']} | Total Days: {manifest['total_days']} | "
        f"Cross-Course Dup Errors: {manifest['cross_course_duplicate_errors']}"
    )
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
        print(
            f"  [{'PASS' if c_ok else 'FAIL'}] {c['course_id']:44s} | {c['total_days']:3d}d | "
            f"Health {c['health_score']}/100 ({c['audit_errors']}E/{c['audit_warnings']}W/{c['audit_infos']}I) | "
            f"L1+L2={p.get('beginner_l1_l2_pct')}% HandsOn={p.get('hands_on_pct')}%"
        )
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
    print(
        f"  [{'PASS' if u_ok else 'FAIL'}] {u['course_id']:44s} | {u['total_days']:3d}d | "
        f"Health {u['health_score']}/100 ({u['audit_errors']}E/{u['audit_warnings']}W/{u['audit_infos']}I) | "
        f"L1+L2={up.get('beginner_l1_l2_pct')}% HandsOn={up.get('hands_on_pct')}%"
    )
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
