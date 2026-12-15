"""Generate and verify Academy 15: Học Viện Đại Bách Khoa Toàn Thư Câu Chuyện Đông – Tây & Nghệ Thuật Giao Tiếp Uyên Bác.

Usage:
    python -B -X utf8 thuvien_giaotrinh_v6/academies/a12_world_storytelling_v6/generate_a12_world_storytelling_v6.py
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
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.literary_curator import curate_literary_courses
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c01_chunqiu_zhanguo_shiji import COURSE_SPEC as C01_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c02_eastern_sages_parables import COURSE_SPEC as C02_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c03_filial_piety_shishuo import COURSE_SPEC as C03_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c04_han_tang_song_three_kingdoms import COURSE_SPEC as C04_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c05_vietnam_history_luminaries import COURSE_SPEC as C05_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c06_western_philosophers_maxims import COURSE_SPEC as C06_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c07_greco_roman_allusions import COURSE_SPEC as C07_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c08_eureka_scientists import COURSE_SPEC as C08_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c09_global_mythology import COURSE_SPEC as C09_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c10_world_fairytales_folklore import COURSE_SPEC as C10_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c11_intellectual_wit_satire import COURSE_SPEC as C11_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c12_fables_legends_cultural_biblical import COURSE_SPEC as C12_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c13_artists_merchants_paradoxes import COURSE_SPEC as C13_SPEC
from thuvien_giaotrinh_v6.academies.a12_world_storytelling_v6.courses.c14_eloquent_storytelling_capstone import COURSE_SPEC as C14_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a12_world_storytelling_v6",
    "unified_prefix": "world_storytelling",
    "academy_title": "Học Viện Đại Bách Khoa Toàn Thư Câu Chuyện Đông – Tây & Nghệ Thuật Giao Tiếp Uyên Bác",
    "domain": "Đại Bách Khoa Toàn Thư Câu Chuyện Đông – Tây: Điển Tích, Giai Thoại, Thần Thoại, Cổ Tích, Ngụ Ngôn, Triết Học & Nghệ Thuật Giao Tiếp Hùng Biện",
    "archetype": "research_humanities_lang",
    "pedagogy_mode": "literary_anthology",
    "init_dldata": True,
    "preserve_existing_dldata": True,
    "book_output_subdir": "dldata_book",
    "legacy_sources": [
        "Kho tàng điển tích, giai thoại, thần thoại, cổ tích, ngụ ngôn & hùng biện Đông–Tây (Bản Sách Văn Học V2 — 14 quyển tinh tuyển)",
    ],
    "rationale": (
        "Xây dựng Học Viện V6 Đại Bách Khoa Toàn Thư Câu Chuyện Đông – Tây phiên bản Sách Văn Học & Bàn Trà Học Giả (V2, 14 quyển tinh tuyển), "
        "loại bỏ hoàn toàn khung ôn thi/Capstone/Input→Output kỹ thuật để mỗi trang là một câu chuyện kể sống động kèm lời bình sâu sắc, "
        "câu chữ bất hủ Đông–Tây và cách gieo ý tinh tế khi trò chuyện: từ Xuân Thu–Chiến Quốc & Sử Ký (*Kê minh cẩu đạo*, *Nhị đào sát tam sĩ*, "
        "*Khuất Nguyên & Ngư Phủ*), Hiền triết Bách gia (không trùng `a07`), *Nhị Thập Tứ Hiếu* & *Thế Thuyết Tân Ngữ*, "
        "Hán–Đường–Tống–Minh–Tam Quốc, Sử Việt & Danh nhân Việt Nam, Triết gia Phương Tây (*Ba cái sàng Socrates*, *Descartes*), "
        "Điển tích Hy–La, Khoảnh khắc Eureka nhà bác học, Thần thoại Toàn cầu, Cổ tích–Dân gian bản gốc, Tiếu lâm–Châm biếm trí tuệ, "
        "Ngụ ngôn–Truyền thuyết–Điển tích Kinh Thánh, Văn nghệ sĩ–Kinh thương–Nghịch lý tư duy đến Nghệ thuật Dẫn Chuyện & Lời Bạt Toàn Bộ."
    ),
    "latest_trends": [
        "Văn phong Sách Văn Học & Bàn Trà Học Giả (`literary_anthology`): 65% truyện kể sống động có đối thoại + 35% lời bình nhân văn, câu chữ bất hủ & cách gieo ý giao tiếp",
        "Khung học thuật Văn hóa – Lịch sử – Văn học dân gian kèm neo cốt truyện chuẩn (`plot_anchors`) bảo đảm kể đúng nguyên tác không bịa sai tình tiết",
        "Offline Studio Book Mode tự động (giấy Ngà Sepia / Sáng / Đêm, font Serif khổ sách in) cho trải nghiệm đọc thư thái",
    ],
    "hardware_or_legal_notes": [
        "Toàn bộ bài học được đóng khung học thuật Văn hóa – Lịch sử – Văn học so sánh – Triết học nhân văn; phân tích bi kịch hay xung đột cổ đại như tư liệu lịch sử và bài học ứng xử, tuyệt đối không cổ súy tự hại, bạo lực hay cực đoan.",
        "Văn phong thanh lịch, châm biếm trí tuệ, tránh thô tục và kiểm chứng dị bản/ngữ cảnh nguồn trước khi vận dụng vào giao tiếp thực tế.",
    ],
}

ALL_COURSES: list[dict[str, Any]] = [
    C01_SPEC,
    C02_SPEC,
    C03_SPEC,
    C04_SPEC,
    C05_SPEC,
    C06_SPEC,
    C07_SPEC,
    C08_SPEC,
    C09_SPEC,
    C10_SPEC,
    C11_SPEC,
    C12_SPEC,
    C13_SPEC,
    C14_SPEC,
]


def build_academy(output_dir: str | Path | None = None) -> dict[str, Any]:
    out = Path(output_dir) if output_dir is not None else (HERE / "output")
    curated = curate_literary_courses(ALL_COURSES)
    return build_and_verify_academy(ACADEMY_META, curated, out)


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
