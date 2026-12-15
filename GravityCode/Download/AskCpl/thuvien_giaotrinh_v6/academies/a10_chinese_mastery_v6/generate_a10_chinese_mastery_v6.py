"""Generate and verify Academy 10: Học Viện Tiếng Trung Toàn Diện (Từ Pinyin Đến HSK 7–9, Ngoại Thương & Biên Phiên Dịch).

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a10_chinese_mastery_v6/generate_a10_chinese_mastery_v6.py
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
from thuvien_giaotrinh_v6.academies.a10_chinese_mastery_v6.courses.c1_pinyin_radicals_hsk1_3 import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a10_chinese_mastery_v6.courses.c2_hsk4_5_chengyu_modern_life import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a10_chinese_mastery_v6.courses.c3_trade_supply_chain_tech_mandarin import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a10_chinese_mastery_v6.courses.c4_hsk6_hsk7_9_classical_discourse import COURSE_SPEC as C4_SPEC
from thuvien_giaotrinh_v6.academies.a10_chinese_mastery_v6.courses.c5_translation_interpretation_capstone import COURSE_SPEC as C5_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a10_chinese_mastery_v6",
    "unified_prefix": "chinese",
    "academy_title": "Học Viện Tiếng Trung Toàn Diện (Từ Pinyin & Chiết Tự Đến HSK 7–9, Ngoại Thương & Biên Phiên Dịch)",
    "domain": "Mandarin Chinese Pinyin & Radicals, HSK 1-6 & New HSK 7-9, Cross-Border Trade/OEM/Logistics, Tech Mandarin & Professional ZH-VI Translation/Interpreting",
    "archetype": "research_humanities_lang",
    "legacy_sources": ["roadmap_chinese_2500_v2.md", "roadmap_chinese_1000.md"],
    "rationale": (
        "Nâng cấp toàn diện lộ trình `roadmap_chinese_2500_v2.md` (vốn nhân khuôn mẫu 7 ngày máy móc) thành Học viện Tiếng Trung Thực chiến 5 Khóa học liên thông "
        "(0% lặp khuôn, mỗi ngày giải quyết trọn vẹn 1 hiện tượng ngữ âm/chiết tự/ngữ pháp/tình huống thương mại thật): từ chuẩn hóa `Pinyin` biến điệu & 214 Bộ thủ `HSK 1–3`, "
        "tiến lên `HSK 4–5` Thành ngữ & đời sống số hiện đại, đi sâu vào Tiếng Trung Ngoại thương `1688/OEM/Incoterms/C/O Form E` & Công nghệ cao (AI, Bán dẫn, Xe điện), "
        "chinh phục văn ngôn học thuật `HSK 6 / HSK 7–9` và khép lại bằng Kỹ nghệ Biên phiên dịch Hợp đồng – Nhà máy – Hội đồng quản trị."
    ),
    "latest_trends": [
        "Phương pháp chiết tự 214 Bộ thủ kết hợp đối chiếu âm Hán–Việt có kiểm soát chống bẫy từ đồng hình lệch nghĩa",
        "Tiếng Trung thương mại thực chiến 2026: Thẩm định xưởng OEM/ODM, WeChat/DingTalk nghiệp vụ, TMĐT xuyên biên giới & thuật ngữ AI/Bán dẫn/EV",
        "Đón đầu khung năng lực cao cấp mới HSK 7–9 (Bậc 3): Hư từ văn ngôn sống trong báo chí, phân tích 病句, viết 缩写 & tiểu luận số liệu",
        "Biên phiên dịch chuyên gia Trung–Việt: Tháo gỡ định ngữ dài nhiều tầng, hợp đồng pháp lý (定金 vs 订金), báo cáo tài chính & tốc ký phiên dịch đuổi",
    ],
    "hardware_or_legal_notes": [
        "Học và tra cứu hoàn toàn offline kết hợp luyện phát âm, viết chữ Hán và hệ thống thẻ nhớ ngắt quãng SM-2 trong Offline Knowledge Studio.",
        "Các bài hợp đồng ngoại thương, hải quan C/O Form E và báo cáo tài chính đối chiếu quy chuẩn Incoterms 2020 và chuẩn mực kế toán hiệu lực 2025–2026.",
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
