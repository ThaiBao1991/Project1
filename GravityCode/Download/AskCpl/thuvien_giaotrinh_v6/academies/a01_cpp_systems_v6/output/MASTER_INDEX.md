# 🏛️ Học Viện C++20/23/26 & Lập Trình Hệ Thống Toàn Diện

> **Nhóm ngành:** `software_it` · **Tổng số phần:** 6 phần · **Tổng thời lượng:** 396 ngày (~1 giờ/ngày) · **Trùng lặp xuyên phần:** 0 lỗi đỏ

## ⭐ Bản Gộp 1 Thư Mục & 1 `index.html` Duy Nhất (Khuyên dùng)

- **File nạp vào AskCpl:** `cpp_complete_396d.v6.json` (hoặc `cpp_complete_396d.md`)
- **Quy mô:** **396 ngày liên tục** · **12 Chương** · **6 Phần** · Audit: **✅ 100/100 (0E/0W)**
- **Lợi ích:** Chứa toàn bộ khóa học trong **duy nhất 1 thư mục** và mở **1 trang `index.html`** có sẵn **bộ lọc theo 8 Phần + thu gọn Chương + tìm kiếm/Flashcard/Glossary xuyên suốt**.

**Triết lý tổ chức:** Chuyển đổi và nâng cấp toàn diện lộ trình `roadmap_cpp test.md` (3.350 ngày không dấu lặp `Phan 1/25..25/25`) thành Học viện Kỹ nghệ C++ hiện đại 6 Khóa học liên thông tiếng Việt có dấu chuẩn xác 100%, 0% trùng lặp: từ bản đồ bộ nhớ Stack/Heap, `RAII` & `ASan/GDB`, tiến lên `C++20/23/26` (`Concepts`, `std::pmr`, `Ranges`, `Coroutines`, `Modules`, `std::expected`, `std::mdspan`), lập trình hệ thống `Lock-Free` + `SIMD` + khớp lệnh `HFT`, vi điều khiển `Bare-Metal / FreeRTOS / MISRA`, đồ họa `Vulkan / ECS / Unreal / Qt 6`, đến mạng `Boost.Asio`, `libFuzzer`, `Clang AST / LLVM JIT` và Đại Đồ Án `ChronosDB`.

**Công nghệ / Chuẩn mực mới nhất 2025–2026 đã tích hợp:**
- C++20/23/26 Standards: Concepts, Ranges/Views, Stackless Coroutines, Modules, std::expected, std::mdspan, std::print, Deducing this & P2300 std::execution
- Zero-Overhead & Low-Latency Engineering: std::pmr Monotonic Arenas, Lock-Free SPSC/MPMC RingBuffers, SoA Cache Locality & AVX2/NEON SIMD
- Safety-Critical & Embedded Firmware: Freestanding C++, Type-Safe MMIO Templates, Static FreeRTOS, MISRA C++:2023 & Dual-Bank OTA
- Modern Tooling & Verification: CMake Presets, vcpkg/Conan 2, ASan/TSan/UBSan, Coverage-Guided LLVM libFuzzer, Google Benchmark, Clang AST & LLVM ORC JIT

**Lưu ý phần cứng / an toàn / pháp lý:**
- ⚠️ Thực hành mượt trên máy tính cá nhân thông thường (RAM 8–16GB) với GCC 14+, Clang 18+ hoặc MSVC 2022+.
- ⚠️ Phần Lập trình nhúng hỗ trợ chạy hoàn toàn trên bộ mô phỏng QEMU / Renode / POSIX RTOS hoặc nạp lên mạch STM32 / ESP32 thật tùy chọn.

## Danh sách các Phần / Khóa học thành phần

| # | Mã Phần | Tên Phần / Khóa học | Tiên quyết | Số ngày | Dải Day (Bản gộp) | Sức khỏe Audit | File lẻ |
|---|---|---|---|---:|---|---|---|
| 1 | `cpp1_foundation_memory` | **Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống** | Không (từ số 0) | 68 | Day 1–68 | ✅ 100/100 (0E/0W) | `cpp1_foundation_memory.v6.json` · `cpp1_foundation_memory.toc.md` · `cpp1_foundation_memory.md` |
| 2 | `cpp2_modern_stl_cpp26` | **Khóa 2: Templates, Concepts, Siêu Lập Trình Biên Dịch, STL PMR, Ranges, Coroutines, Modules & Tinh Hoa C++20/23/26** | cpp1_foundation_memory | 68 | Day 69–136 | ✅ 100/100 (0E/0W) | `cpp2_modern_stl_cpp26.v6.json` · `cpp2_modern_stl_cpp26.toc.md` · `cpp2_modern_stl_cpp26.md` |
| 3 | `cpp3_systems_concurrency_hft` | **Khóa 3: Lập Trình Hệ Điều Hành, C++ Memory Model, Lock-Free, Thiết Kế Cache/SIMD & Động Cơ Khớp Lệnh HFT Độ Trễ Thấp** | cpp1_foundation_memory, cpp2_modern_stl_cpp26 | 66 | Day 137–202 | ✅ 100/100 (0E/0W) | `cpp3_systems_concurrency_hft.v6.json` · `cpp3_systems_concurrency_hft.toc.md` · `cpp3_systems_concurrency_hft.md` |
| 4 | `cpp4_embedded_rtos_robotics` | **Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2)** | cpp1_foundation_memory, cpp2_modern_stl_cpp26 | 64 | Day 203–266 | ✅ 100/100 (0E/0W) | `cpp4_embedded_rtos_robotics.v6.json` · `cpp4_embedded_rtos_robotics.toc.md` · `cpp4_embedded_rtos_robotics.md` |
| 5 | `cpp5_graphics_game_qt6` | **Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6** | cpp1_foundation_memory, cpp2_modern_stl_cpp26 | 64 | Day 267–330 | ✅ 100/100 (0E/0W) | `cpp5_graphics_game_qt6.v6.json` · `cpp5_graphics_game_qt6.toc.md` · `cpp5_graphics_game_qt6.md` |
| 6 | `cpp6_network_tooling_llvm_capstone` | **Khóa 6: Mạng Bất Đồng Bộ Asio/io_uring/gRPC, CMake/vcpkg/Conan 2, Fuzzing, Trình Biên Dịch Clang/LLVM & Đại Đồ Án ChronosDB** | cpp2_modern_stl_cpp26, cpp3_systems_concurrency_hft | 66 | Day 331–396 | ✅ 100/100 (0E/0W) | `cpp6_network_tooling_llvm_capstone.v6.json` · `cpp6_network_tooling_llvm_capstone.toc.md` · `cpp6_network_tooling_llvm_capstone.md` |

## Hướng dẫn học & Tải bài bằng AskCpl V6 (0-API Web Gemini / Grok)

1. **Cách gọn nhất (1 thư mục duy nhất):** Mở `AskCpl.py` → tab **`▶️ Tải Roadmap (Auto AI)`** → chọn file bản gộp `*.v6.json` → chọn **1 thư mục xuất duy nhất** (vd `DlData`) → chạy từ Day 1 (hoặc gõ `Từ Day: 121` nếu muốn nhảy thẳng sang Phần 2 AI/LLM). Tất cả sẽ gom vào chung 1 `index.html` có sẵn bộ lọc 8 Phần & thu gọn Chương!
2. **Cách tách lẻ từng khóa:** Nếu muốn xuất riêng từng phần, chọn file lẻ `k1_...v6.json`..`k8_...v6.json` và gán mỗi khóa 1 thư mục riêng.
