"""Generate and verify Academy 11: Học Viện Tiếng Hàn Toàn Diện (Từ Hangul & Biến Âm Batchim Đến TOPIK 6, Doanh Nghiệp FDI/IT & Biên Phiên Dịch).

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a11_korean_mastery_v6/generate_a11_korean_mastery_v6.py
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
from thuvien_giaotrinh_v6.academies.a11_korean_mastery_v6.courses.c1_hangul_batchim_topik1_2 import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a11_korean_mastery_v6.courses.c2_speech_levels_topik3_4_fluency import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a11_korean_mastery_v6.courses.c3_corporate_fdi_it_manufacturing import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a11_korean_mastery_v6.courses.c4_topik5_6_academic_essay_media import COURSE_SPEC as C4_SPEC
from thuvien_giaotrinh_v6.academies.a11_korean_mastery_v6.courses.c5_interpretation_localization_capstone import COURSE_SPEC as C5_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a11_korean_mastery_v6",
    "unified_prefix": "korean",
    "academy_title": "Học Viện Tiếng Hàn Toàn Diện (Từ Hangul & 9 Biến Âm Batchim Đến TOPIK 6, Doanh Nghiệp FDI/Bán Dẫn/IT & Biên Phiên Dịch)",
    "domain": "Korean Hangul & 9 Phonological Rules, Sino-Korean (Hanja) Matrix, TOPIK I & II (Levels 1-6 + Essay Q54), Korean FDI/Semiconductor/IT Corporate & KO-VI Translation/Interpreting",
    "archetype": "research_humanities_lang",
    "legacy_sources": ["roadmap_korean_2500_v2.md (2500d)", "roadmap_korean_2500.md (2500d)"],
    "rationale": (
        "Nâng cấp toàn diện hai lộ trình cũ `roadmap_korean_2500_v2.md` & `roadmap_korean_2500.md` (vốn lặp cơ học khuôn 7 ngày × 12 chủ đề) "
        "thành Học viện Tiếng Hàn Thực chiến 5 Khóa học liên thông (346 ngày nguyên tử, 0% trùng lặp): từ khoa học chữ `Hangul` + cao độ Seoul + trọn bộ `9 quy tắc biến âm Batchim` & `7 bất quy tắc TOPIK I`, "
        "mở khóa 60% từ vựng qua mật mã chuyển âm `Hán–Việt ↔ Hán–Hàn (-p→ㅂ, -t→ㄹ, -c→ㄱ)` & kính ngữ `TOPIK 3–4`, đi sâu vào Tập đoàn FDI Hàn Quốc (`기안서/품의서, 개조식, Bán dẫn/QA 4M, 화면설계서 IT, 자기소개서`), "
        "chinh phục đại luận văn `700 chữ Câu 54 원고지 TOPIK 6`, đến Biên phiên dịch Pháp lý `갑・을` – Hiện trường – Quy đổi số `만・억・조` trong 0.5 giây."
    ),
    "latest_trends": [
        "Ngữ âm học thực nghiệm chuẩn Seoul: Phân biệt phụ âm thường–căng–bật hơi bằng cao độ Tonogenesis và tự động hóa 9 quy tắc biến âm Batchim",
        "Đột phá từ vựng Hán–Hàn cho người Việt: Ma trận đối ứng âm Hán–Việt ↔ Hán–Hàn kết hợp bộ lọc 40 bẫy đồng nguyên khác nghĩa",
        "Tiếng Hàn Tập đoàn FDI & Công nghệ cao 2026: Văn phong báo cáo 1 trang 원페이지 보고서, phê duyệt 전자결재, nhà máy Bán dẫn/SMT/QA 4M & đặc tả R&D CNTT",
        "Đỉnh cao TOPIK 6 & Biên phiên dịch Hàn–Việt: Kỹ thuật viết Câu 53–54 trên 원고지, dịch hợp đồng K-IFRS/TT200 2025–2026 & phản xạ đổi số 만・억・조 tức thì",
    ],
    "hardware_or_legal_notes": [
        "Tối ưu 100% cho tự học offline kết hợp luyện ghi âm biến âm, viết giấy ô vuông 원고지 và thẻ nhớ SM-2 trong AskCpl Offline Studio.",
        "Các bài hợp đồng thương mại 갑・을, bảo mật dữ liệu PIPA và báo cáo tài chính đối chiếu chuẩn mực K-IFRS và Thông tư 200 hiệu lực 2025–2026.",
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
