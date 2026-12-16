"""Generate and verify Academy 17: Đại Học Viện Kế Toán – Thuế – Kiểm Toán – Kế Toán Quản Trị & Chuẩn Mực Quốc Tế IFRS Toàn Diện 2026.

Usage:
    python -B -X utf8 thuvien_giaotrinh_v6/academies/a14_accounting_tax_audit_v6/generate_a14_accounting_tax_audit_v6.py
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
from thuvien_giaotrinh_v6.academies.a14_accounting_tax_audit_v6.accounting_courses_part1 import COURSES_PART1
from thuvien_giaotrinh_v6.academies.a14_accounting_tax_audit_v6.accounting_courses_part2 import COURSES_PART2
from thuvien_giaotrinh_v6.academies.a14_accounting_tax_audit_v6.accounting_courses_part3 import COURSES_PART3

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a14_accounting_tax_audit_v6",
    "unified_prefix": "accounting_tax_audit",
    "academy_title": (
        "Đại Học Viện Kế Toán – Thuế – Kiểm Toán – Kế Toán Quản Trị & Chuẩn Mực Quốc Tế IFRS Toàn Diện 2026"
    ),
    "domain": (
        "Kế Toán Tài Chính TT 99/2025/TT-BTC (Thay TT 200) & TT 133, Hóa Đơn Điện Tử NĐ 70/2025, "
        "Thuế GTGT 48/2024 – TNDN 67/2025 – TNCN – Nhà Thầu FCT – Chuyển Giá NĐ 132, Hộ Kinh Doanh Bỏ Thuế Khoán 2026, "
        "Giá Thành Sản Xuất & Chuyên Ngành, Kế Toán Quản Trị, Thanh Tra Thuế, Kiểm Toán VSA/ISA, Forensic & IFRS Hợp Nhất"
    ),
    "archetype": "accounting_finance",
    "pedagogy_mode": "business_finance",
    "init_dldata": True,
    "legacy_sources": [
        "Tổng hợp Chế độ Kế toán Thông tư 99/2025/TT-BTC (hiệu lực 01/01/2026), TT 133/2016, Luật GTGT 48/2024, Luật TNDN 67/2025, NĐ 70/2025, VSA/ISA, COSO & IFRS/IAS",
    ],
    "rationale": (
        "Xây dựng Học Viện V6 #17 chuyên sâu trọn đời nghề Kế toán – Thuế – Kiểm toán – Quản trị – IFRS cập nhật toàn bộ cải cách pháp luật Việt Nam 2025–2026: "
        "chuyển đổi từ Thông tư 200/2014 sang Thông tư 99/2025/TT-BTC (71 tài khoản cấp 1, `TK 215` Tài sản sinh học, `TK 332` Phải trả cổ tức, "
        "`TK 419` Cổ phiếu mua lại, `TK 171` Repo, `TK 82112` Pillar 2, đổi tên Báo cáo tình hình tài chính mã số cố định và quyền tự chủ Quy chế nội bộ); "
        "làm chủ Luật Thuế GTGT 48/2024/QH15 (thanh toán không dùng tiền mặt từ 01/07/2025, sàn TMĐT nộp thay, miễn 200tr), "
        "Luật Thuế TNDN 67/2025/QH15 (biểu thuế suất 15%/17%/20% & Pillar 2), NĐ 70/2025 HĐĐT & xóa bỏ thuế khoán Hộ kinh doanh 2026; "
        "giá thành sản xuất + 5 ngành đặc thù (Xây lắp, XNK, TMĐT, F&B, Phần mềm), Kế toán quản trị `ABC/CVP/Variance`, "
        "25 bước soát xét chống thanh tra thuế, Kiểm toán độc lập `VSA/ISA` & `Forensic Accounting`, chuyển đổi `IFRS` (`15, 16, 9, 36`) + Hợp nhất tập đoàn và thực hành Kế toán Trưởng."
    ),
    "latest_trends": [
        "Cập nhật 100% chế độ kế toán Thông tư 99/2025/TT-BTC (hiệu lực 01/01/2026 thay TT 200/2014) kết hợp đối chiếu TT 133/2016 và IFRS/IAS",
        "Thực chiến cải cách thuế Việt Nam 2025–2026: Luật Thuế GTGT 48/2024/QH15, Luật Thuế TNDN 67/2025/QH15 (`15%–17%–20%`), NĐ 70/2025 HĐĐT & Hộ kinh doanh bỏ thuế khoán 2026",
        "Kết hợp 5 lớp năng lực cấp cao: Bút toán Nợ/Có chuẩn – Kế toán quản trị FP&A – Soát xét thanh tra thuế – Kiểm toán Forensic (`Beneish/Benford`) – Hợp nhất `IFRS` & AI đối soát XML an toàn",
    ],
    "hardware_or_legal_notes": [
        "Nội dung cập nhật theo Thông tư 99/2025/TT-BTC (ban hành 27/10/2025, hiệu lực 01/01/2026 thay TT 200/2014), TT 133/2016/TT-BTC, Luật GTGT 48/2024/QH15, Luật TNDN 67/2025/QH15, NĐ 70/2025/NĐ-CP và IFRS/IAS.",
        "Tài liệu chỉ phục vụ đào tạo phân tích nghiệp vụ kế toán – thuế – kiểm toán thực hành; không thay thế văn bản tư vấn pháp lý, tư vấn thuế hoặc ý kiến kiểm toán độc lập chính thức.",
    ],
}

ALL_COURSES: list[dict[str, Any]] = [
    *COURSES_PART1,
    *COURSES_PART2,
    *COURSES_PART3,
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
