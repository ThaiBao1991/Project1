"""Generate and rigorously verify the 14-Course Unabridged Post-War Civilization Reboot Academy (~1,300+ Days).

Usage:
    python -X utf8 civilization_reboot_v6/generate_civilization_reboot_v6.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from civ_builder import build_and_verify_academy
from courses.c01_emergency_foraging import COURSE_SPEC as C01
from courses.c02_agriculture_orchard import COURSE_SPEC as C02
from courses.c03_barter_trust_joy import COURSE_SPEC as C03
from courses.c04_kilns_cement_optics_textiles import COURSE_SPEC as C04
from courses.c05_metallurgy_blades_bows import COURSE_SPEC as C05
from courses.c06_chemistry_rubber_photo_print import COURSE_SPEC as C06
from courses.c07_metrology_lathe_mill_grinder import COURSE_SPEC as C07
from courses.c08_power_steam_vacuum_3phase import COURSE_SPEC as C08
from courses.c09_refrigeration_hvac_washer import COURSE_SPEC as C09
from courses.c10_automobile_engineering import COURSE_SPEC as C10
from courses.c11_aerodynamics_aircraft_build import COURSE_SPEC as C11
from courses.c12_vacuum_tubes_crt_radio import COURSE_SPEC as C12
from courses.c13_silicon_9n_photolithography_cmos import COURSE_SPEC as C13
from courses.c14_sram_dram_cpu_os_capstone import COURSE_SPEC as C14

ACADEMY_META = {
    "academy_title": "Đại Học Viện Sinh Tồn Hậu Chiến & Tái Thiết Văn Minh Toàn Diện — Từ Đống Đổ Nát Đến Máy Công Cụ, Điện Lạnh, Xe Hơi, Máy Bay, Bán Dẫn & Chip CPU",
    "rationale": (
        "Bộ Bách Khoa Toàn Thư Thực Chiến 14 Khóa độc lập nối liền 100% mắt xích vật lý – hóa học – sinh học – kinh tế từ bàn tay trắng hậu chiến "
        "(lọc nước, tạo lửa, rau củ hoang dã, trồng trọt 3 tầng, vườn cây ăn quả, kinh doanh hàng đổi hàng, xây dựng uy tín & niềm vui cộng đồng) "
        "tiến thẳng qua lò nung 1.500°C, kính hiển vi quang học, luyện sắt thép, tôi phân vùng đất sét rèn dao/khí cụ lạnh lịch sử & cung nỏ cơ học, "
        "hóa chất công nghiệp, đo lường 0.001mm, tự chế Máy Tiện – Bào – Khoan – Phay – Mài, thủy điện 3 pha, bơm chân không sâu, tủ lạnh – điều hòa – máy giặt, "
        "chế tạo Ô tô (hộp số, vi sai, động cơ sinh học/điện), Máy bay cánh bằng, Đèn chân không – Máy hiện sóng CRT – Vô tuyến sóng ngắn, "
        "đến đỉnh cao Tinh chế Silic 9N, Quang khắc CMOS, Bộ nhớ SRAM/DRAM, Thiết kế Chip CPU 16-bit & Hệ điều hành tự thân."
    ),
    "latest_trends": [
        "Nông học tái sinh không hóa chất: Biochar Terra Preta, ủ nóng Compost 65°C, tưới ngầm bình gốm Olla tiết kiệm 70% nước & Vườn rừng 5 tầng tán",
        "Kinh tế & Xã hội hậu sụp đổ: Định giá hàng đổi hàng theo Calo + Giờ công, Thẻ tre đối chứng, Chữ Tín lý thuyết trò chơi & Văn hóa giữ lửa tinh thần",
        "Luyện kim & Cơ khí 'Máy Mẹ': Sắt xốp Bloomery -> Đồng dung gang–sắt Thiên Công Khai Vật -> Tôi phân vùng đất sét; Ba phiến đá phẳng Whitworth 0.001mm -> Panme -> Máy Tiện -> Máy Phay + Đầu Phân Độ",
        "Công nghiệp Đời sống & Giao thông: Chu trình lạnh hấp thụ củi & nén hơi môi chất tự nhiên (Tủ lạnh, Điều hòa 2 chiều, Máy giặt 800 rpm); Ô tô lái Ackermann – Hộp số – Bộ vi sai; Máy bay STOL thử nghiệm ống khí động",
        "Điện tử, Bán dẫn & Máy tính từ Cát: Bơm khuếch tán 10^-5 Torr -> Đèn Triode & CRT Oscilloscope -> Silic 9N Czochralski -> Quang khắc thu nhỏ CMOS -> 6T-SRAM, 1T1C-DRAM, CPU 16-bit Microcode & Hệ điều hành tự biên dịch",
    ],
    "hardware_or_legal_notes": [
        "100% nội dung tuân thủ nghiêm ngặt an toàn pháp lý & chính sách AI: tập trung vào khoa học–kỹ thuật dân sinh, nông cụ, khí cụ lạnh lịch sử & săn bắt tự vệ hợp pháp; tuyệt đối KHÔNG chứa chất nổ, vũ khí nóng hay tác nhân nguy hiểm bị cấm.",
        "Mọi bài thực hành nhiệt độ cao, rèn đúc, hóa chất, bình chịu áp lực, điện lưới và cơ khí quay tốc độ cao đều bắt buộc trang bị đầy đủ Bảo hộ Lao động (PPE), thông gió và kiểm định thử áp thủy lực an toàn.",
    ],
}

ALL_COURSES = [
    C01, C02, C03, C04, C05, C06, C07,
    C08, C09, C10, C11, C12, C13, C14,
]


def verify_markdown_integrity(md_path: Path, expected_days: int) -> dict[str, int | bool]:
    text = md_path.read_text(encoding="utf-8")
    day_nums = [int(m) for m in re.findall(r"(?m)^##\s+Day\s+(\d+)\s+—", text)]
    prompts = len(re.findall(r"(?m)^\*\*Prompt:\*\*", text))
    exercises = len(re.findall(r"(?m)^\*\*Bài tập:\*\*", text))
    tags = len(re.findall(r"(?m)^\*\*Tags:\*\*", text))
    vi_reqs = text.count("TIẾNG VIỆT")
    non_inter = text.count("TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác")
    mojibake = len(re.findall(r"(?:Ã[\x80-\xbf]|Ãƒ|â€[\x80-\xbf]|â€“|â€”|Â[\x80-\xbf])", text))
    continuous = day_nums == list(range(1, expected_days + 1))
    return {
        "days": len(day_nums),
        "expected": expected_days,
        "continuous": continuous,
        "prompts": prompts,
        "exercises": exercises,
        "tags": tags,
        "vi_reqs": vi_reqs,
        "non_interactive": non_inter,
        "mojibake": mojibake,
        "bytes": md_path.stat().st_size,
        "ok": (
            continuous
            and prompts == expected_days
            and exercises == expected_days
            and tags == expected_days
            and vi_reqs >= expected_days
            and non_inter >= expected_days
            and mojibake == 0
        ),
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    out_dir = HERE / "output"
    manifest = build_and_verify_academy(ACADEMY_META, ALL_COURSES, out_dir)

    print(f"=== {manifest['academy_title']} ===")
    print(
        f"Courses: {manifest['total_courses']} | Total Days: {manifest['total_days']} | "
        f"Cross-Course Dup Errors: {manifest['cross_course_duplicate_errors']}"
    )
    all_ok = manifest["cross_course_duplicate_errors"] == 0
    for c in manifest["courses"]:
        md_check = verify_markdown_integrity(out_dir / c["markdown_md"], c["total_days"])
        c_ok = bool(c["pass_gate"]) and bool(md_check["ok"])
        if not c_ok:
            all_ok = False
        print(
            f"  [{'PASS' if c_ok else 'FAIL'}] {c['course_id']:34s} | {c['total_days']:4d}d | "
            f"Health {c['health_score']:3d}/100 ({c['audit_errors']}E/{c['audit_warnings']}W) | "
            f"MD={md_check['days']}/{md_check['expected']} ok={md_check['ok']} mojibake={md_check['mojibake']} "
            f"size={md_check['bytes']/1024:.0f}KB"
        )
    if manifest.get("unified_course"):
        u = manifest["unified_course"]
        u_md = verify_markdown_integrity(out_dir / u["markdown_md"], u["total_days"])
        u_ok = bool(u["pass_gate"]) and bool(u_md["ok"])
        if not u_ok:
            all_ok = False
        print(
            f"  [{'PASS' if u_ok else 'FAIL'}] {u['course_id']:34s} | {u['total_days']:4d}d "
            f"({u['modules']} modules, {u['chapters']} ch) | "
            f"Health {u['health_score']:3d}/100 ({u['audit_errors']}E/{u['audit_warnings']}W) | "
            f"MD={u_md['days']}/{u_md['expected']} ok={u_md['ok']} mojibake={u_md['mojibake']} "
            f"size={u_md['bytes']/1024:.0f}KB"
        )

    if manifest["cross_course_duplicate_errors"]:
        print("\nCross-course duplicate errors:")
        for hit in manifest["cross_course_duplicates"][:15]:
            print(
                f"  - {hit['course_id']} Day {hit['day']} ('{hit['title']}') <-> "
                f"Day {hit['other_day']} ('{hit['other_title']}'): {hit['reasons']}"
            )

    dldata_dir = next((p for p in (HERE / "Dldata", HERE / "DlData") if p.is_dir()), HERE / "Dldata")
    if dldata_dir.is_dir() and manifest.get("unified_course"):
        root_dir = HERE.parent
        if str(root_dir) not in sys.path:
            sys.path.insert(0, str(root_dir))
        import json as _json
        from curriculum_schema import flatten_days, save_curriculum
        from offline_exporter import export_offline_studio

        unified_json = out_dir / manifest["unified_course"]["v6_json"]
        unified_cur = _json.loads(unified_json.read_text(encoding="utf-8"))
        days_dir = dldata_dir / "data" / "days"
        mismatches = 0
        if days_dir.is_dir():
            expected_by_day = {int(d["day"]): str(d.get("topic_id") or "") for d in flatten_days(unified_cur)}
            for jf in sorted(days_dir.glob("day_*.json")):
                try:
                    rec = _json.loads(jf.read_text(encoding="utf-8"))
                except Exception:
                    continue
                dnum = int(rec.get("day") or 0)
                rec_tid = str(rec.get("topic_id") or "")
                exp_tid = expected_by_day.get(dnum, "")
                if rec_tid and exp_tid and rec_tid != exp_tid:
                    mismatches += 1
        if mismatches > 0:
            all_ok = False
            print(f"  [FAIL] Dldata identity mismatch count={mismatches} — skipped overwriting curriculum.json!")
        else:
            save_curriculum(dldata_dir / "data" / "curriculum.json", unified_cur)
            studio_res = export_offline_studio(dldata_dir, curriculum=unified_cur)
            print(
                f"  [SYNC] Dldata Offline Studio synced -> {studio_res.get('total_days')} days "
                f"(generated={studio_res.get('generated_days', 0)}, identity_mismatches=0)"
            )

    print(f"\nOutput directory: {out_dir}")
    print(f"Overall Verification: {'ALL PASS' if all_ok else 'NEEDS FIX'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
