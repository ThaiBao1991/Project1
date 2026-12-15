"""Generate and verify Academy 02: Học Viện Tự Động Hóa Office, Power Query/BI, Excel VBA & Access ERP Doanh Nghiệp.

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a02_office_vba_bi_v6/generate_a02_office_vba_bi_v6.py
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
from thuvien_giaotrinh_v6.academies.a02_office_vba_bi_v6.courses.c1_excel_dynamic_financial import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a02_office_vba_bi_v6.courses.c2_power_query_dax_bi import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a02_office_vba_bi_v6.courses.c3_excel_vba_automation import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a02_office_vba_bi_v6.courses.c4_access_sql_multiuser_lan import COURSE_SPEC as C4_SPEC
from thuvien_giaotrinh_v6.academies.a02_office_vba_bi_v6.courses.c5_sqlserver_upsizing_hybrid import COURSE_SPEC as C5_SPEC
from thuvien_giaotrinh_v6.academies.a02_office_vba_bi_v6.courses.c6_modern_officejs_python_ai_erp import COURSE_SPEC as C6_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a02_office_vba_bi_v6",
    "unified_prefix": "office_vba",
    "academy_title": "Học Viện Tự Động Hóa Office, Power Query/BI, Excel VBA & Access ERP Doanh Nghiệp",
    "domain": "Modern Excel Dynamic Arrays, Power Query M, Power Pivot DAX, Excel VBA, Access Multi-User LAN, SQL Server Upsizing, Office Scripts & Python in Excel",
    "archetype": "software_it",
    "legacy_sources": [
        "roadmap_excel_vba_1000.md",
        "roadmap_excel_vba_365.md",
        "roadmap_access_vba_600.md",
        "roadmap_access_vba.md",
        "roadmap_power_query.md",
    ],
    "rationale": (
        "Hợp nhất và nâng cấp toàn diện 5 lộ trình Office cũ (`excel_vba_1000`, `excel_vba_365`, `access_vba_600`, `access_vba`, `power_query`) "
        "vốn bị nhân bản `Phần 1/30..30/30` thành một Học viện Kỹ nghệ Tự động hóa Doanh nghiệp 6 Khóa liên thông (0% trùng lặp, 100% nguyên tử): "
        "từ Excel 365 Mảng động (`LET/LAMBDA`) & Mô hình Tài chính, sang đường ống dữ liệu `Power Query M` & `Power Pivot DAX`, tiến sâu vào `Excel VBA` "
        "mảng `Variant` tốc độ cao & `UserForm`, xây dựng CSDL quan hệ `Access 3NF` đa người dùng mạng `LAN`, di trú lên `SQL Server / PostgreSQL`, "
        "và đón đầu kỷ nguyên `Office Scripts`, `Python in Excel`, `Office.js`, `VietQR`, hóa đơn điện tử `XML` cùng Đại Đồ Án `OmniOffice Mini-ERP`."
    ),
    "latest_trends": [
        "Excel 365 Functional Programming: XLOOKUP, FILTER, VSTACK, LET, LAMBDA, BYROW, SCAN, REDUCE, PIVOTBY & GROUPBY",
        "Power Query M Engine (Query Folding, REST Pagination, Custom Functions) & Star Schema Power Pivot DAX Time Intelligence",
        "High-Speed 64-bit Excel VBA: PtrSafe WinAPI, 2D Variant Arrays, Scripting.Dictionary In-Memory Joins, Class Modules & Fluent Ribbon .xlam",
        "Enterprise Access Architecture: Strict 3NF, DAO Atomic Transactions, Persistent .laccdb LAN Connection & DSN-Less SQL Server / PostgreSQL Upsizing",
        "Cloud & Modern Extensibility: Office Scripts (TypeScript) + Power Automate, Python in Excel (=PY), Office.js Add-ins, VietQR EMVCo & E-Invoice XML",
    ],
    "hardware_notes": [
        "Thực hành trọn vẹn trên máy tính Windows phổ thông (RAM 8–16GB) cài Microsoft Office / Microsoft 365.",
    ],
    "hardware_or_legal_notes": [
        "Mọi bài thực hành chạy mượt trên máy tính cá nhân Windows thông thường (RAM 8–16GB) với bộ Microsoft Office / Microsoft 365.",
        "Các bài nghiệp vụ kế toán, chứng từ kho, sổ quỹ và hóa đơn điện tử tham chiếu chuẩn mực hiện hành (TT200/TT133, IFRS hiệu lực 2025–2026).",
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
