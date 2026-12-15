"""Generate and verify Academy 06: Học Viện Thiết Kế & Chế Tạo Đồ Chơi Trí Tuệ, Cơ Khí Automata & STEM Điện Tử (0–25 Tuổi).

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a06_stem_toy_maker_v6/generate_a06_stem_toy_maker_v6.py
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
from thuvien_giaotrinh_v6.academies.a06_stem_toy_maker_v6.courses.c1_safety_materials_early_0_3 import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a06_stem_toy_maker_v6.courses.c2_montessori_logic_puzzles_3_6 import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a06_stem_toy_maker_v6.courses.c3_automata_physics_optics_6_10 import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a06_stem_toy_maker_v6.courses.c4_cad_3dprint_electronics_10_14 import COURSE_SPEC as C4_SPEC
from thuvien_giaotrinh_v6.academies.a06_stem_toy_maker_v6.courses.c5_robotics_boardgame_design_14_25 import COURSE_SPEC as C5_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a06_stem_toy_maker_v6",
    "unified_prefix": "stem_toys",
    "academy_title": "Học Viện Thiết Kế & Chế Tạo Đồ Chơi Trí Tuệ, Cơ Khí Automata & STEM Điện Tử (0–25 Tuổi)",
    "domain": "Child-Safe Toy Engineering, Montessori Sensory & Math Aids, Mechanical Automata, Physics/Hydraulics/Optics STEM, Parametric 3D CAD, ESP32 Robotics & Boardgame Design",
    "archetype": "engineering_diy",
    "legacy_sources": ["roadmap_Tao_do_choi_0-25_tuoi.md (365d)"],
    "rationale": (
        "Nâng cấp và khử sạch toàn bộ lỗi chồng lấn độ tuổi, lỗi lặp lại 6 lần cùng một bài xe phản lực/tay thủy lực và trích dẫn PDF ảo của `roadmap_Tao_do_choi_0-25_tuoi.md` "
        "thành Học viện Chế tác Đồ chơi & STEM 5 Khóa học phân tách ranh giới độ tuổi chuẩn mực (`0-3`, `3-6`, `6-10`, `10-14`, `14-25` tuổi): từ quy tắc chống hóc `31.7mm` & học cụ Montessori "
        "không độc, tiến lên toán trực quan & đường đua bi mô-đun, nghệ thuật cơ khí `Automata` & vật lý thủy lực/quang học, thiết kế `CAD 3D` tham số & robot `ESP32` không dây, "
        "đến toán cân bằng `Boardgame` chiến thuật, điêu khắc động học để bàn và Đại Đồ Án `Phygital Boardgame`."
    ),
    "latest_trends": [
        "Kiểm soát rủi ro cơ–điện–hóa thực nghiệm: Ống đo chống hóc 31.7mm, cọc vòng gập đàn hồi, nam châm bọc âm vĩnh viễn, cấm pin cúc áo & sáp ong thực phẩm",
        "Cơ khí chính xác & Điêu khắc động Automata: Biên dạng cam Dwell/Snail, 4 khâu Grashof, chân bước Theo Jansen, hộp số hành tinh, Geneva & cơ cấu đàn hồi nguyên khối",
        "Kỹ nghệ Maker số hóa lai đa vật liệu: CAD 3D tham số (in 3D PLA hoặc cắt gỗ Balsa/Plywood thay thế), dung sai ngàm Snap-Fit, firmware FSM không chặn & ESP-NOW",
        "Game Theory & Phygital Tabletop: Toán xác suất siêu bội Deck-Building, bàn cờ gấp 4 phẳng gáy vải, đối thủ đơn Automa & Tháp quản trò NFC không màn hình",
    ],
    "hardware_or_legal_notes": [
        "Tách biệt rõ người gia công (người lớn/thanh thiếu niên đeo đầy đủ kính bảo hộ, khẩu trang PPE) và độ tuổi người chơi; trẻ nhỏ luôn cần người lớn kiểm tra đồ chơi & giám sát trực tiếp.",
        "Đồ chơi tự làm tại nhà chỉ đối chiếu các ngưỡng kích thước tham khảo an toàn cơ học, KHÔNG thay thế chứng nhận kiểm định phòng thí nghiệm độc lập thương mại.",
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
