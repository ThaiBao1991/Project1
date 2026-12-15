"""Generate and verify Academy 03: Học Viện NTT Data intra-mart (Ver.7.2 -> iAP Accel Platform) Thực Chiến.

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a03_intramart_enterprise_v6/generate_a03_intramart_enterprise_v6.py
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
from thuvien_giaotrinh_v6.academies.a03_intramart_enterprise_v6.courses.c1_arch_setup_security_master import (
    COURSE_SPEC as C1_SPEC,
)
from thuvien_giaotrinh_v6.academies.a03_intramart_enterprise_v6.courses.c2_script_java_frameworks import (
    COURSE_SPEC as C2_SPEC,
)
from thuvien_giaotrinh_v6.academies.a03_intramart_enterprise_v6.courses.c3_workflow_forma_bis_logic import (
    COURSE_SPEC as C3_SPEC,
)
from thuvien_giaotrinh_v6.academies.a03_intramart_enterprise_v6.courses.c4_ui_iframe_integration_qa import (
    COURSE_SPEC as C4_SPEC,
)
from thuvien_giaotrinh_v6.academies.a03_intramart_enterprise_v6.courses.c5_ops_migration_erp_capstone import (
    COURSE_SPEC as C5_SPEC,
)

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a03_intramart_enterprise_v6",
    "unified_prefix": "intramart",
    "academy_title": "Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến",
    "domain": "NTT Data intra-mart WebPlatform Ver.7.2 & iAP Accel Platform Enterprise Engineering",
    "archetype": "software_it",
    "legacy_sources": ["roadmap_intramart_72.md"],
    "rationale": (
        "Nâng cấp toàn diện lộ trình `roadmap_intramart_72.md` (169 ngày cũ lặp khung 1..15) thành Học viện Thực chiến V6 gồm 5 Khóa học độc lập liên thông "
        "(0% trùng lặp, 100% nguyên tử, Điểm sức khỏe 100/100) bao phủ trọn vẹn cả hệ thống bảo trì `WebPlatform / AppFramework Ver.7.2` lẫn nền tảng hiện hành "
        "`iAP Accel Platform 2025–2026`: từ kiến trúc 3 tầng, dựng môi trường Docker, cấu hình Logging/JIS2004, Portal/ViewCreator, Access Security và "
        "`Application Common Master` đa thời điểm – kiêm nhiệm, tiến lên `Script Development Model (SSJS)`, `JavaEE / SAStruts + S2JDBC`, `TERASOLUNA Spring MVC + MyBatis3`, "
        "`Jobnet`, trái tim phê duyệt `IM-Workflow` + Plugin + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner`, giao diện đa tầng `iframe` chuẩn `CSP`, "
        "biểu mẫu chứng từ Nhật `Chohyo PDF / POI SXSSF`, `SSO (SAML/OIDC)`, kiểm thử `Playwright`, tối ưu `JVM/Deadlock`, đóng gói `.imm`, chiến lược di trú "
        "`Ver.7.2 → iAP` và Đại Đồ Án 10 ngày Hệ Thống Phê Duyệt Nhân Sự – Mua Sắm Đa Pháp Nhân."
    ),
    "latest_trends": [
        "Đối chiếu song song intra-mart WebPlatform/AppFramework Ver.7.2 (bảo trì & nâng cấp) với iAP Accel Platform 2025–2026",
        "Kiến trúc chuẩn TERASOLUNA Server Framework (Spring MVC + MyBatis3 + REST OpenAPI) song hành cùng Script Development Model (SSJS)",
        "Tự động hóa quy trình phê duyệt điện tử Ringisho với IM-Workflow Plugin, IM-FormaDesigner, IM-BIS & IM-LogicDesigner",
        "Xử lý chuẩn ký tự Kanji mở rộng JIS2004 / MS932, biểu mẫu Chohyo PDF có khung dấu Hanko (IM-PDFDesigner) & Apache POI SXSSF",
        "Giao tiếp an toàn xuyên đa tầng iframe tuân thủ Content-Security-Policy (CSP), tích hợp OIDC/SAML 2.0 SSO & kiểm thử tự động Playwright sinh UAT Evidence",
        "Đóng gói mô-đun .imm chuẩn eBuilder/Maven, khử Deadlock giờ cao điểm chốt sổ và đường ống di trú In-Flight Matters từ Ver.7.2 sang iAP",
    ],
    "hardware_or_legal_notes": [
        "Thực hành mượt trên máy tính cá nhân phổ thông (RAM 8–16GB) qua môi trường Docker Compose mô phỏng cục bộ (Tomcat/Resin + PostgreSQL UTF-8 + Keycloak).",
        "Không sử dụng địa chỉ máy chủ nội bộ hay tài khoản quản trị riêng của khách hàng; mọi cấu hình đều dùng biến môi trường và dữ liệu mẫu độc lập.",
        "Các nghiệp vụ hợp đồng nhân sự, hóa đơn và lưu trữ chứng từ đối chiếu rõ quy định kiểm soát nội bộ và chuẩn mực kế toán hiệu lực 2025–2026.",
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
    out_dir = HERE / "output"
    manifest = build_academy(out_dir)
    print(f"=== {manifest['academy_title']} ===")
    print(
        f"Courses: {manifest['total_courses']} | Total Days: {manifest['total_days']} | "
        f"Cross-Course Dup Errors: {manifest['cross_course_duplicate_errors']}"
    )
    all_ok = manifest["cross_course_duplicate_errors"] == 0
    for c in manifest["courses"]:
        p = c.get("pacing", {})
        c_ok = (
            bool(c["pass_gate"])
            and c["health_score"] == 100
            and c["audit_errors"] == 0
            and c["audit_warnings"] == 0
            and c["audit_infos"] == 0
            and bool(c["markdown_ok"])
            and c["mojibake"] == 0
        )
        if not c_ok:
            all_ok = False
        print(
            f"  [{'PASS' if c_ok else 'FAIL'}] {c['course_id']:36s} | {c['total_days']:3d}d | "
            f"Health {c['health_score']:3d}/100 ({c['audit_errors']}E/{c['audit_warnings']}W/{c['audit_infos']}I) | "
            f"L1+L2={p.get('beginner_l1_l2_pct')}% hands_on={p.get('hands_on_pct')}% | MD={c['markdown_ok']}"
        )
    u = manifest["unified_course"]
    up = u.get("pacing", {})
    u_ok = (
        bool(u["pass_gate"])
        and u["health_score"] == 100
        and u["audit_errors"] == 0
        and u["audit_warnings"] == 0
        and u["audit_infos"] == 0
        and bool(u["markdown_ok"])
        and u["mojibake"] == 0
    )
    if not u_ok:
        all_ok = False
    print(
        f"  [{'PASS' if u_ok else 'FAIL'}] {u['course_id']:36s} | {u['total_days']:3d}d | "
        f"Health {u['health_score']:3d}/100 ({u['audit_errors']}E/{u['audit_warnings']}W/{u['audit_infos']}I) | "
        f"L1+L2={up.get('beginner_l1_l2_pct')}% hands_on={up.get('hands_on_pct')}% | MD={u['markdown_ok']}"
    )
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
