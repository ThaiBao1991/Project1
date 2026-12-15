"""Generate and verify Academy 07: Học Viện Chánh Niệm Khoa Học, Tâm Lý Nhận Thức & Nghiên Cứu Cổ Học Phương Đông.

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a07_contemplative_eastern_v6/generate_a07_contemplative_eastern_v6.py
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
from thuvien_giaotrinh_v6.academies.a07_contemplative_eastern_v6.courses.c1_mbsr_neuroscience_mindfulness import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a07_contemplative_eastern_v6.courses.c2_yoga_patanjali_comparative_meditation import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a07_contemplative_eastern_v6.courses.c3_ericksonian_psychology_mentalism import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a07_contemplative_eastern_v6.courses.c4_daoist_philosophy_classical_texts import COURSE_SPEC as C4_SPEC
from thuvien_giaotrinh_v6.academies.a07_contemplative_eastern_v6.courses.c5_iching_bazi_ziwei_symbolic_systems import COURSE_SPEC as C5_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a07_contemplative_eastern_v6",
    "unified_prefix": "contemplative",
    "academy_title": "Học Viện Chánh Niệm Khoa Học, Tâm Lý Nhận Thức & Nghiên Cứu Cổ Học Phương Đông",
    "domain": "Contemplative Neuroscience (MBSR/MBCT/ACT), Yoga Sutras & Comparative Meditation, Cognitive Psychology & Memory Palace, Daoist Philosophy & Zhouyi Binary Semiotics",
    "archetype": "research_humanities_lang",
    "legacy_sources": [
        "roadmap_thien_thoimien_mentalism_daogiao_yoga_phatgiao.md (990d không dấu)",
        "roadmap_mysticism_365.md (365d)",
        "roadmap_noidan_luyenthan.md (141d)",
    ],
    "rationale": (
        "Hợp nhất và chuẩn hóa học thuật toàn diện 3 lộ trình cũ (`thien_thoimien_...` 990 ngày không dấu lặp 15×, `mysticism_365` và `noidan_luyenthan`) "
        "thành Học viện Nghiên cứu Liên ngành Đông–Tây 5 Khóa học tiếng Việt chuẩn mực, 100% khoa học nhận thức – văn bản học – lịch sử tư tưởng (0% mê tín, 0% từ chối chính sách AI): "
        "từ Thần kinh học sự chú ý & `MBSR/ACT`, sang `Yoga Sutras Patanjali` + sinh lý thở `Pranayama/NSDR` & Thiền học đối chiếu (`Tứ Niệm Xứ, Trúc Lâm, Stoicism`), "
        "Tâm lý học `Kahneman`, ngôn ngữ `Erickson`, `Cung điện trí nhớ` & giải mã `Cold Reading/Barnum`, Triết học `Lão–Trang` + điều khiển học `Ngũ Hành` & ký hiệu học `Needham/Jung`, "
        "đến Toán nhị phân `Leibniz` của `64 quẻ Chu Dịch` và Thiên văn Hoàng đạo `24 Tiết khí`."
    ),
    "latest_trends": [
        "Khoa học thần kinh chiêm nghiệm (Contemplative Neuroscience): Mạng lưới mặc định DMN, trương lực phế vị, Interoception, ACT Defusion & NSDR phục hồi não",
        "Tâm lý học nhận thức & Siêu trí nhớ: Thiên kiến Hệ thống 1/2 Kahneman, cung điện trí nhớ 100 trạm Loci + PAO, kỹ thuật Feynman & lá chắn chống Cold Reading",
        "Văn bản học khảo cổ & Điều khiển học Đông Á: Đạo Đức Kinh bản Quách Điếm, Vô vi = Flow, đồ thị phản hồi âm Ngũ Hành & công trình lịch sử khoa học Needham/Jung",
        "Nhân văn số & Ký hiệu học Chu Dịch: Siêu lập phương 6-bit Hamming của 64 quẻ (Leibniz 1703), thiên văn lịch pháp 24 Tiết khí & tư duy quản trị rủi ro không định mệnh",
    ],
    "hardware_or_legal_notes": [
        "Toàn bộ nội dung được đóng khung nghiêm ngặt dưới góc độ nghiên cứu triết học, lịch sử văn hóa, tâm lý học nhận thức và rèn luyện chú ý thế tục lành mạnh.",
        "Không thay thế chẩn đoán/trị liệu tâm thần y khoa, không tập nín ép hơi cực đoan và bác bỏ hoàn toàn mọi hình thức bói toán định mệnh hay thao túng trục lợi.",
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
        print(f"  [{'PASS' if c_ok else 'FAIL'}] {c['course_id']:44s} | {c['total_days']:3d}d | Health {c['health_score']}/100 ({c['audit_errors']}E/{c['audit_warnings']}W/{c['audit_infos']}I) | L1+L2={p.get('beginner_l1_l2_pct')}% HandsOn={p.get('hands_on_pct')}%")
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
    print(f"  [{'PASS' if u_ok else 'FAIL'}] {u['course_id']:44s} | {u['total_days']:3d}d | Health {u['health_score']}/100 ({u['audit_errors']}E/{u['audit_warnings']}W/{u['audit_infos']}I) | L1+L2={up.get('beginner_l1_l2_pct')}% HandsOn={up.get('hands_on_pct')}%")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
