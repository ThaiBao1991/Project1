"""Generate and verify Academy 01: Học Viện C++20/23/26 & Lập Trình Hệ Thống Toàn Diện.

Usage:
    python -X utf8 thuvien_giaotrinh_v6/academies/a01_cpp_systems_v6/generate_a01_cpp_systems_v6.py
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
from thuvien_giaotrinh_v6.academies.a01_cpp_systems_v6.courses.c1_foundation_memory import COURSE_SPEC as C1_SPEC
from thuvien_giaotrinh_v6.academies.a01_cpp_systems_v6.courses.c2_modern_stl_cpp26 import COURSE_SPEC as C2_SPEC
from thuvien_giaotrinh_v6.academies.a01_cpp_systems_v6.courses.c3_systems_concurrency_hft import COURSE_SPEC as C3_SPEC
from thuvien_giaotrinh_v6.academies.a01_cpp_systems_v6.courses.c4_embedded_rtos_robotics import COURSE_SPEC as C4_SPEC
from thuvien_giaotrinh_v6.academies.a01_cpp_systems_v6.courses.c5_graphics_game_qt6 import COURSE_SPEC as C5_SPEC
from thuvien_giaotrinh_v6.academies.a01_cpp_systems_v6.courses.c6_network_tooling_llvm_capstone import COURSE_SPEC as C6_SPEC

ACADEMY_META: dict[str, Any] = {
    "academy_slug": "a01_cpp_systems_v6",
    "unified_prefix": "cpp",
    "academy_title": "Học Viện C++20/23/26 & Lập Trình Hệ Thống Toàn Diện",
    "domain": "Modern C++20/23/26, Memory & RAII, Lock-Free Concurrency, SIMD/HFT, Embedded Bare-Metal/FreeRTOS, Vulkan/ECS/Qt6, Asio/LLVM & Distributed Systems",
    "archetype": "software_it",
    "legacy_sources": ["roadmap_cpp test.md (3350d)"],
    "rationale": (
        "Chuyển đổi và nâng cấp toàn diện lộ trình `roadmap_cpp test.md` (3.350 ngày không dấu lặp `Phan 1/25..25/25`) thành Học viện Kỹ nghệ C++ hiện đại "
        "6 Khóa học liên thông tiếng Việt có dấu chuẩn xác 100%, 0% trùng lặp: từ bản đồ bộ nhớ Stack/Heap, `RAII` & `ASan/GDB`, tiến lên `C++20/23/26` "
        "(`Concepts`, `std::pmr`, `Ranges`, `Coroutines`, `Modules`, `std::expected`, `std::mdspan`), lập trình hệ thống `Lock-Free` + `SIMD` + khớp lệnh `HFT`, "
        "vi điều khiển `Bare-Metal / FreeRTOS / MISRA`, đồ họa `Vulkan / ECS / Unreal / Qt 6`, đến mạng `Boost.Asio`, `libFuzzer`, `Clang AST / LLVM JIT` và Đại Đồ Án `ChronosDB`."
    ),
    "latest_trends": [
        "C++20/23/26 Standards: Concepts, Ranges/Views, Stackless Coroutines, Modules, std::expected, std::mdspan, std::print, Deducing this & P2300 std::execution",
        "Zero-Overhead & Low-Latency Engineering: std::pmr Monotonic Arenas, Lock-Free SPSC/MPMC RingBuffers, SoA Cache Locality & AVX2/NEON SIMD",
        "Safety-Critical & Embedded Firmware: Freestanding C++, Type-Safe MMIO Templates, Static FreeRTOS, MISRA C++:2023 & Dual-Bank OTA",
        "Modern Tooling & Verification: CMake Presets, vcpkg/Conan 2, ASan/TSan/UBSan, Coverage-Guided LLVM libFuzzer, Google Benchmark, Clang AST & LLVM ORC JIT",
    ],
    "hardware_or_legal_notes": [
        "Thực hành mượt trên máy tính cá nhân thông thường (RAM 8–16GB) với GCC 14+, Clang 18+ hoặc MSVC 2022+.",
        "Phần Lập trình nhúng hỗ trợ chạy hoàn toàn trên bộ mô phỏng QEMU / Renode / POSIX RTOS hoặc nạp lên mạch STM32 / ESP32 thật tùy chọn.",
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
