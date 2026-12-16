"""Generate and verify Academy 16: Đại Học Viện Lịch Sử Thương Mại, Mọi Xu Thế Kinh Doanh, Quản Trị Dòng Tiền, Thống Trị Thị Trường & Khởi Nghiệp Sinh Lời Từ Con Số 0.

Usage:
    python -B -X utf8 thuvien_giaotrinh_v6/academies/a13_business_trends_wealth_v6/generate_a13_business_trends_wealth_v6.py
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
from thuvien_giaotrinh_v6.academies.a13_business_trends_wealth_v6.business_courses_part1 import COURSES_PART1
from thuvien_giaotrinh_v6.academies.a13_business_trends_wealth_v6.business_courses_part2 import COURSES_PART2
from thuvien_giaotrinh_v6.academies.a13_business_trends_wealth_v6.business_courses_part3 import COURSES_PART3

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a13_business_trends_wealth_v6",
    "unified_prefix": "business_trends_wealth",
    "academy_title": (
        "Đại Học Viện Lịch Sử Thương Mại, Mọi Xu Thế Kinh Doanh, Quản Trị Dòng Tiền, "
        "Thống Trị Thị Trường & Khởi Nghiệp Sinh Lời Từ Con Số 0"
    ),
    "domain": (
        "Lịch Sử Thương Mại Cổ Đại Đến Hiện Đại, Mọi Xu Thế Kinh Doanh 2026+, Kiếm Thêm Tiền Khi Đang Đi Làm, "
        "Tầm Nhìn Chiến Lược 5–20 Năm, Quản Trị Dòng Tiền P&L & Thuế VN 2026, Thống Trị Thị Trường 7 Powers, "
        "Quản Trị Nhân Sự – Cổ Đông – Hợp Đồng, Case Study 4 Tầng, Khởi Nghiệp Từ 0đ, Bản Đồ 14 Ngành Buôn Bán & Tái Đầu Tư Tài Sản"
    ),
    "archetype": "business_management",
    "pedagogy_mode": "business_finance",
    "init_dldata": True,
    "legacy_sources": [
        "Tổng hợp Kinh tế học Lịch sử Thương mại, 7 Powers, Quản trị Dòng tiền P&L, Luật DN/Thuế VN 2025–2026 & Chiến lược Khởi nghiệp 14 Nhóm Ngành (Bản Mới 2026)",
    ],
    "rationale": (
        "Xây dựng Học Viện V6 #16 chuyên sâu toàn diện về Kinh Doanh – Tài Chính – Xu Thế – Quản Trị – Đầu Tư theo đúng chuẩn sư phạm "
        "`business_finance` (mọi bài giảng bắt buộc có bảng tính Lời–Lỗ / P&L bằng số tiền thật và đối chiếu 1 Case Thắng vs 1 Case Thua): "
        "đi từ nỗi đau thực tế & kiểm chứng 0đ–5tr, kiếm thêm 5–30tr+/tháng khi đang đi làm, tiến hóa thương mại từ Lưỡng Hà–Venice–VOC 1602 đến kỷ nguyên AI 2026+, "
        "12 quy luật bất biến + la bàn 5 tín hiệu xu thế, tầm nhìn 5–20 năm & chiến lược Bán Xẻng, quản trị dòng tiền `CCC` & thuế VN 2025–2026, "
        "7 Quyền lực thống trị hợp pháp & M&A, quản trị con người – SOP – cổ đông Vesting – bẫy hợp đồng, kho Case Study 4 tầng + 15 dấu hiệu phá sản, "
        "lộ trình từ 0đ → 50tr → 500tr → 5 Tỷ+, phân tích P&L 14 nhóm ngành buôn bán thời nay, cỗ máy định giá tăng lãi ròng và tái đầu tư danh mục bền vững."
    ),
    "latest_trends": [
        "Định tuyến sư phạm `business_finance`: mọi bài học bắt buộc bảng P&L / Unit Economics / Định khoản hoặc Dòng tiền bằng số tiền VNĐ/USD thật + đối chiếu Ca Thắng vs Ca Thua",
        "Chiến lược `AI Solo Company & OMO` thời 2025–2026+: đội tinh gọn 1–5 người kết hợp AI tự động hóa, tối ưu `CCC` và kiểm soát hoàn đơn/thuế TMĐT mới",
        "Khung quản trị cổ đông chuẩn (`Vesting 4 năm / Cliff 1 năm`, `Buy-Sell`), kiểm soát thất thoát 3 chiều & tuân thủ Luật Doanh nghiệp / Thuế / Cạnh tranh VN 2025–2026",
    ],
    "hardware_or_legal_notes": [
        "Tài liệu chỉ phục vụ đào tạo phân tích kinh doanh, quản trị dòng tiền và đầu tư dựa trên số liệu thực chứng; không thay thế tư vấn đầu tư tài chính, kiểm toán thuế hay tư vấn pháp lý chính thức.",
        "Các quy định về Thuế Hộ kinh doanh, Công ty TNHH, TT200/TT133/IFRS, Hóa đơn điện tử, Lao động & Luật Cạnh tranh được trình bày theo khung hiệu lực Việt Nam 2025–2026.",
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
