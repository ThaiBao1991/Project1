# Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2)

> **Mã khóa:** `cpp4_embedded_rtos_robotics` · **Tổng số ngày:** 64 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** cpp1_foundation_memory, cpp2_modern_stl_cpp26
> **Mục tiêu:** Đưa C++20/23 xuống vi điều khiển và robot tự hành với 0 byte Heap động: từ Linker Script & khởi động trần, thanh ghi MMIO kiểu tĩnh, ngắt ISR & DMA Ping-Pong, giao thức COBS/SPI/I2C/CAN-FD/Modbus, lưu trữ Flash chống mòn, FreeRTOS cấp phát tĩnh 100% theo kỷ luật MISRA C++, điều khiển PID + lọc Kalman, A/B OTA chịu mất điện, kiến trúc ROS 2 đến Capstone xe tự hành AeroRover.

> **Lưu ý môi trường / an toàn:** Thực hành trọn vẹn 100% trên máy tính cá nhân qua trình mô phỏng QEMU / Renode / POSIX RTOS / Bản sao số vật lý hoặc cắm bo mạch STM32 / ESP32 thật tùy chọn.

# Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus`

## Day 1 — Chuỗi Biên Dịch Chéo `ARM / RISC-V Cross-Toolchain` (`arm-none-eabi-g++`), Chế Độ `Freestanding (-ffreestanding -fno-exceptions -fno-rtti)` & Đo Dung Lượng `arm-none-eabi-size / Bloaty`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tắt hoàn toàn các tính năng ngầm gọi `malloc` để kiểm soát chính xác từng byte Flash và SRAM (chạy thử ngay trên trình mô phỏng `QEMU`)
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Giải Phẫu Kịch Bản Liên Kết `Linker Script (.ld)`: Định Vị Phân Vùng `.isr_vector, .text, .rodata` Trong `Flash` Và `.data, .bss, .noinit` Trong SRAM (AT> FLASH) (Hiểu cơ chế địa chỉ nạp `LMA` (nằm trong Flash khi tắt nguồn) khác với địa chỉ chạy `VMA` (nằm trong SRAM khi thực thi))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình `CMake Toolchain File` biên dịch chéo và báo cáo kích thước vùng nhớ `embedded_cmake_toolchain/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình `CMake Toolchain File` biên dịch chéo và báo cáo kích thước vùng nhớ `embedded_cmake_toolchain/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tắt hoàn toàn các tính năng ngầm gọi `malloc` để kiểm soát chính xác từng byte Flash và SRAM (c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuỗi Biên Dịch Chéo `ARM / RISC-V Cross-Toolchain` (`arm-none-eabi-g++`), Chế Độ `Freestanding (-ffreestanding -fno-exceptions -fno-rtti)` & Đo Dung Lượng `arm-none-eabi-size / Bloaty`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tắt hoàn toàn các tính năng ngầm gọi `malloc` để kiểm soát chính xác từng byte Flash và SRAM (chạy thử ngay trên trình mô phỏng `QEMU`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình `CMake Toolchain File` biên dịch chéo và báo cáo kích thước vùng nhớ `embedded_cmake_toolchain/`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình `CMake Toolchain File` biên dịch chéo và báo cáo kích thước vùng nhớ `embedded_cmake_toolchain/`

**Tags:** #cpp4_embedded_rtos_robotics #day1 #arm_cross_compilation #freestanding_no_rtti_eh

---

## Day 2 — Giải Phẫu Kịch Bản Liên Kết `Linker Script (.ld)`: Định Vị Phân Vùng `.isr_vector, .text, .rodata` Trong `Flash` Và `.data, .bss, .noinit` Trong SRAM (AT> FLASH)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cơ chế địa chỉ nạp `LMA` (nằm trong Flash khi tắt nguồn) khác với địa chỉ chạy `VMA` (nằm trong SRAM khi thực thi)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Chuỗi Biên Dịch Chéo `ARM / RISC-V Cross-Toolchain` (`arm-none-eabi-g++`), Chế Độ `Freestanding (-ffreestanding -fno-exceptions -fno-rtti)` & Đo Dung Lượng `arm-none-eabi-size / Bloaty`): Tắt hoàn toàn các tính năng ngầm gọi `malloc` để kiểm soát chính xác từng byte Flash và SRAM (chạy t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Tự Viết Mã Khởi Động Trần `Reset_Handler` Bằng C++ (`Copy .data`, `Zero .bss`, Gọi Mảng Hàm Tạo Toàn Cục `__libc_init_array` Trước Khi Vào main()) (Không còn coi quá trình khởi động vi điều khiển là hộp đen phép thuật của IDE hãng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tệp `cortex_m4_custom.ld` tự viết kèm bản đồ liên kết `.map` rõ ràng `custom_linker_script_lab/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tệp `cortex_m4_custom.ld` tự viết kèm bản đồ liên kết `.map` rõ ràng `custom_linker_script_lab/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cơ chế địa chỉ nạp `LMA` (nằm trong Flash khi tắt nguồn) khác với địa chỉ chạy `VMA` (nằm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Kịch Bản Liên Kết `Linker Script (.ld)`: Định Vị Phân Vùng `.isr_vector, .text, .rodata` Trong `Flash` Và `.data, .bss, .noinit` Trong SRAM (AT> FLASH)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cơ chế địa chỉ nạp `LMA` (nằm trong Flash khi tắt nguồn) khác với địa chỉ chạy `VMA` (nằm trong SRAM khi thực thi)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tệp `cortex_m4_custom.ld` tự viết kèm bản đồ liên kết `.map` rõ ràng `custom_linker_script_lab/`
- Sản phẩm đầu ra tự kiểm chứng: Tệp `cortex_m4_custom.ld` tự viết kèm bản đồ liên kết `.map` rõ ràng `custom_linker_script_lab/`

**Tags:** #cpp4_embedded_rtos_robotics #day2 #gnu_ld_linker_script #lma_vs_vma_sections

---

## Day 3 — Tự Viết Mã Khởi Động Trần `Reset_Handler` Bằng C++ (`Copy .data`, `Zero .bss`, Gọi Mảng Hàm Tạo Toàn Cục `__libc_init_array` Trước Khi Vào main())
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không còn coi quá trình khởi động vi điều khiển là hộp đen phép thuật của IDE hãng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Chuỗi Biên Dịch Chéo `ARM / RISC-V Cross-Toolchain` (`arm-none-eabi-g++`), Chế Độ `Freestanding (-ffreestanding -fno-exceptions -fno-rtti)` & Đo Dung Lượng `arm-none-eabi-size / Bloaty`): Tắt hoàn toàn các tính năng ngầm gọi `malloc` để kiểm soát chính xác từng byte Flash và SRAM (chạy t; Day 2 (Giải Phẫu Kịch Bản Liên Kết `Linker Script (.ld)`: Định Vị Phân Vùng `.isr_vector, .text, .rodata` Trong `Flash` Và `.data, .bss, .noinit` Trong SRAM (AT> FLASH)): Hiểu cơ chế địa chỉ nạp `LMA` (nằm trong Flash khi tắt nguồn) khác với địa chỉ chạy `VMA` (nằm trong
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Hiểu Đúng Từ Khóa `volatile` Trong `C++20/23` (Phục Vụ Thanh Ghi Phần Cứng `MMIO`, Cấm Gộp/Xóa Lệnh Đọc Ghi — Và Tại Sao `volatile ++` Bị Khai Tử Vì RMW Không Nguyên Tử!) (Tránh sai lầm chết người dùng `x |= MASK` trực tiếp trên thanh ghi `volatile` thay vì tách đọc–sửa–ghi rõ ràng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dự án khởi động trần chạy từ lệnh đầu tiên trên mô phỏng `QEMU Cortex-M` `baremetal_startup_cpp/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dự án khởi động trần chạy từ lệnh đầu tiên trên mô phỏng `QEMU Cortex-M` `baremetal_startup_cpp/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không còn coi quá trình khởi động vi điều khiển là hộp đen phép thuật của IDE hãng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Viết Mã Khởi Động Trần `Reset_Handler` Bằng C++ (`Copy .data`, `Zero .bss`, Gọi Mảng Hàm Tạo Toàn Cục `__libc_init_array` Trước Khi Vào main())
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không còn coi quá trình khởi động vi điều khiển là hộp đen phép thuật của IDE hãng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dự án khởi động trần chạy từ lệnh đầu tiên trên mô phỏng `QEMU Cortex-M` `baremetal_startup_cpp/`
- Sản phẩm đầu ra tự kiểm chứng: Dự án khởi động trần chạy từ lệnh đầu tiên trên mô phỏng `QEMU Cortex-M` `baremetal_startup_cpp/`

**Tags:** #cpp4_embedded_rtos_robotics #day3 #cortex_m_reset_handler #init_array_static_ctors

---

## Day 4 — Hiểu Đúng Từ Khóa `volatile` Trong `C++20/23` (Phục Vụ Thanh Ghi Phần Cứng `MMIO`, Cấm Gộp/Xóa Lệnh Đọc Ghi — Và Tại Sao `volatile ++` Bị Khai Tử Vì RMW Không Nguyên Tử!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tránh sai lầm chết người dùng `x |= MASK` trực tiếp trên thanh ghi `volatile` thay vì tách đọc–sửa–ghi rõ ràng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Chuỗi Biên Dịch Chéo `ARM / RISC-V Cross-Toolchain` (`arm-none-eabi-g++`), Chế Độ `Freestanding (-ffreestanding -fno-exceptions -fno-rtti)` & Đo Dung Lượng `arm-none-eabi-size / Bloaty`): Tắt hoàn toàn các tính năng ngầm gọi `malloc` để kiểm soát chính xác từng byte Flash và SRAM (chạy t; Day 2 (Giải Phẫu Kịch Bản Liên Kết `Linker Script (.ld)`: Định Vị Phân Vùng `.isr_vector, .text, .rodata` Trong `Flash` Và `.data, .bss, .noinit` Trong SRAM (AT> FLASH)): Hiểu cơ chế địa chỉ nạp `LMA` (nằm trong Flash khi tắt nguồn) khác với địa chỉ chạy `VMA` (nằm trong; Day 3 (Tự Viết Mã Khởi Động Trần `Reset_Handler` Bằng C++ (`Copy .data`, `Zero .bss`, Gọi Mảng Hàm Tạo Toàn Cục `__libc_init_array` Trước Khi Vào main())): Không còn coi quá trình khởi động vi điều khiển là hộp đen phép thuật của IDE hãng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Thiết Kế Thư Viện Thanh Ghi `MMIO` Kiểu Tĩnh 0 Chi Phí (`Register<Addr, AccessPolicy, BitFields...>`): Ghi Vào Thanh Ghi `ReadOnly` Báo Lỗi Ngay Lúc Biên Dịch! (Gộp nhiều phép cài đặt trường bit thành đúng 1 lệnh ghi thanh ghi 32-bit duy nhất nhanh ngang ngửa mặt nạ C thô nhưng kh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phòng thí nghiệm kiểm chứng mã máy `LDR / STR` sinh ra với thanh ghi ngoại vi `volatile_mmio_semantics.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phòng thí nghiệm kiểm chứng mã máy `LDR / STR` sinh ra với thanh ghi ngoại vi `volatile_mmio_semantics.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tránh sai lầm chết người dùng `x |= MASK` trực tiếp trên thanh ghi `volatile` thay vì tách đọc–
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hiểu Đúng Từ Khóa `volatile` Trong `C++20/23` (Phục Vụ Thanh Ghi Phần Cứng `MMIO`, Cấm Gộp/Xóa Lệnh Đọc Ghi — Và Tại Sao `volatile ++` Bị Khai Tử Vì RMW Không Nguyên Tử!)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh sai lầm chết người dùng `x |= MASK` trực tiếp trên thanh ghi `volatile` thay vì tách đọc–sửa–ghi rõ ràng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phòng thí nghiệm kiểm chứng mã máy `LDR / STR` sinh ra với thanh ghi ngoại vi `volatile_mmio_semantics.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Phòng thí nghiệm kiểm chứng mã máy `LDR / STR` sinh ra với thanh ghi ngoại vi `volatile_mmio_semantics.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day4 #cpp20_volatile_mmio #read_modify_write_hazard

---

## Day 5 — Thiết Kế Thư Viện Thanh Ghi `MMIO` Kiểu Tĩnh 0 Chi Phí (`Register<Addr, AccessPolicy, BitFields...>`): Ghi Vào Thanh Ghi `ReadOnly` Báo Lỗi Ngay Lúc Biên Dịch!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gộp nhiều phép cài đặt trường bit thành đúng 1 lệnh ghi thanh ghi 32-bit duy nhất nhanh ngang ngửa mặt nạ C thô nhưng không thể gõ nhầm bit!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Chuỗi Biên Dịch Chéo `ARM / RISC-V Cross-Toolchain` (`arm-none-eabi-g++`), Chế Độ `Freestanding (-ffreestanding -fno-exceptions -fno-rtti)` & Đo Dung Lượng `arm-none-eabi-size / Bloaty`): Tắt hoàn toàn các tính năng ngầm gọi `malloc` để kiểm soát chính xác từng byte Flash và SRAM (chạy t; Day 2 (Giải Phẫu Kịch Bản Liên Kết `Linker Script (.ld)`: Định Vị Phân Vùng `.isr_vector, .text, .rodata` Trong `Flash` Và `.data, .bss, .noinit` Trong SRAM (AT> FLASH)): Hiểu cơ chế địa chỉ nạp `LMA` (nằm trong Flash khi tắt nguồn) khác với địa chỉ chạy `VMA` (nằm trong; Day 3 (Tự Viết Mã Khởi Động Trần `Reset_Handler` Bằng C++ (`Copy .data`, `Zero .bss`, Gọi Mảng Hàm Tạo Toàn Cục `__libc_init_array` Trước Khi Vào main())): Không còn coi quá trình khởi động vi điều khiển là hộp đen phép thuật của IDE hãng; Day 4 (Hiểu Đúng Từ Khóa `volatile` Trong `C++20/23` (Phục Vụ Thanh Ghi Phần Cứng `MMIO`, Cấm Gộp/Xóa Lệnh Đọc Ghi — Và Tại Sao `volatile ++` Bị Khai Tử Vì RMW Không Nguyên Tử!)): Tránh sai lầm chết người dùng `x |= MASK` trực tiếp trên thanh ghi `volatile` thay vì tách đọc–sửa–g
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Kiểm Tra Sơ Đồ Chia Xung Nhịp (`Clock Tree PLL`) & Xung Đột Chân Cắm (`GPIO Pin Multiplexing`) Ngay Trong `consteval / static_assert` Lúc Biên Dịch! (Nếu cấu hình trùng chân UART và SPI hoặc vượt tần số bus tối đa `84MHz`, trình biên dịch chặn đứng ngay lập tức trước kh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện `TypeSafeMMIO` đóng gói thanh ghi `GPIO / Timer` sinh mã tối ưu `typesafe_mmio.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện `TypeSafeMMIO` đóng gói thanh ghi `GPIO / Timer` sinh mã tối ưu `typesafe_mmio.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gộp nhiều phép cài đặt trường bit thành đúng 1 lệnh ghi thanh ghi 32-bit duy nhất nhanh ngang n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Thư Viện Thanh Ghi `MMIO` Kiểu Tĩnh 0 Chi Phí (`Register<Addr, AccessPolicy, BitFields...>`): Ghi Vào Thanh Ghi `ReadOnly` Báo Lỗi Ngay Lúc Biên Dịch!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gộp nhiều phép cài đặt trường bit thành đúng 1 lệnh ghi thanh ghi 32-bit duy nhất nhanh ngang ngửa mặt nạ C thô nhưng không thể gõ nhầm bit!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện `TypeSafeMMIO` đóng gói thanh ghi `GPIO / Timer` sinh mã tối ưu `typesafe_mmio.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện `TypeSafeMMIO` đóng gói thanh ghi `GPIO / Timer` sinh mã tối ưu `typesafe_mmio.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day5 #compile_time_mmio_hal #bitfield_pack_single_write

---

## Day 6 — Kiểm Tra Sơ Đồ Chia Xung Nhịp (`Clock Tree PLL`) & Xung Đột Chân Cắm (`GPIO Pin Multiplexing`) Ngay Trong `consteval / static_assert` Lúc Biên Dịch!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu cấu hình trùng chân UART và SPI hoặc vượt tần số bus tối đa `84MHz`, trình biên dịch chặn đứng ngay lập tức trước khi nạp mạch
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Giải Phẫu Kịch Bản Liên Kết `Linker Script (.ld)`: Định Vị Phân Vùng `.isr_vector, .text, .rodata` Trong `Flash` Và `.data, .bss, .noinit` Trong SRAM (AT> FLASH)): Hiểu cơ chế địa chỉ nạp `LMA` (nằm trong Flash khi tắt nguồn) khác với địa chỉ chạy `VMA` (nằm trong; Day 3 (Tự Viết Mã Khởi Động Trần `Reset_Handler` Bằng C++ (`Copy .data`, `Zero .bss`, Gọi Mảng Hàm Tạo Toàn Cục `__libc_init_array` Trước Khi Vào main())): Không còn coi quá trình khởi động vi điều khiển là hộp đen phép thuật của IDE hãng; Day 4 (Hiểu Đúng Từ Khóa `volatile` Trong `C++20/23` (Phục Vụ Thanh Ghi Phần Cứng `MMIO`, Cấm Gộp/Xóa Lệnh Đọc Ghi — Và Tại Sao `volatile ++` Bị Khai Tử Vì RMW Không Nguyên Tử!)): Tránh sai lầm chết người dùng `x |= MASK` trực tiếp trên thanh ghi `volatile` thay vì tách đọc–sửa–g; Day 5 (Thiết Kế Thư Viện Thanh Ghi `MMIO` Kiểu Tĩnh 0 Chi Phí (`Register<Addr, AccessPolicy, BitFields...>`): Ghi Vào Thanh Ghi `ReadOnly` Báo Lỗi Ngay Lúc Biên Dịch!): Gộp nhiều phép cài đặt trường bit thành đúng 1 lệnh ghi thanh ghi 32-bit duy nhất nhanh ngang ngửa m
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Bảng Vector Ngắt `NVIC` Định Nghĩa Bằng Mảng `constexpr` Trong C++, Độ Ưu Tiên Ngắt Lồng Nhau & Quy Tắc Vàng 'Hàm Ngắt `ISR` Phải Cực Ngắn Không Chặn!' (Nối hàm thành viên tĩnh/cục bộ vào khe ngắt phần cứng sạch đẹp không dùng macro rối rắm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ cấu hình xung nhịp và chân vi điều khiển kiểm chứng lúc biên dịch `consteval_clock_pinmux.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ cấu hình xung nhịp và chân vi điều khiển kiểm chứng lúc biên dịch `consteval_clock_pinmux.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu cấu hình trùng chân UART và SPI hoặc vượt tần số bus tối đa `84MHz`, trình biên dịch chặn đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Tra Sơ Đồ Chia Xung Nhịp (`Clock Tree PLL`) & Xung Đột Chân Cắm (`GPIO Pin Multiplexing`) Ngay Trong `consteval / static_assert` Lúc Biên Dịch!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu cấu hình trùng chân UART và SPI hoặc vượt tần số bus tối đa `84MHz`, trình biên dịch chặn đứng ngay lập tức trước khi nạp mạch
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ cấu hình xung nhịp và chân vi điều khiển kiểm chứng lúc biên dịch `consteval_clock_pinmux.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ cấu hình xung nhịp và chân vi điều khiển kiểm chứng lúc biên dịch `consteval_clock_pinmux.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day6 #consteval_clock_tree #static_pin_conflict_check

---

## Day 7 — Bảng Vector Ngắt `NVIC` Định Nghĩa Bằng Mảng `constexpr` Trong C++, Độ Ưu Tiên Ngắt Lồng Nhau & Quy Tắc Vàng 'Hàm Ngắt `ISR` Phải Cực Ngắn Không Chặn!'
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nối hàm thành viên tĩnh/cục bộ vào khe ngắt phần cứng sạch đẹp không dùng macro rối rắm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Tự Viết Mã Khởi Động Trần `Reset_Handler` Bằng C++ (`Copy .data`, `Zero .bss`, Gọi Mảng Hàm Tạo Toàn Cục `__libc_init_array` Trước Khi Vào main())): Không còn coi quá trình khởi động vi điều khiển là hộp đen phép thuật của IDE hãng; Day 4 (Hiểu Đúng Từ Khóa `volatile` Trong `C++20/23` (Phục Vụ Thanh Ghi Phần Cứng `MMIO`, Cấm Gộp/Xóa Lệnh Đọc Ghi — Và Tại Sao `volatile ++` Bị Khai Tử Vì RMW Không Nguyên Tử!)): Tránh sai lầm chết người dùng `x |= MASK` trực tiếp trên thanh ghi `volatile` thay vì tách đọc–sửa–g; Day 5 (Thiết Kế Thư Viện Thanh Ghi `MMIO` Kiểu Tĩnh 0 Chi Phí (`Register<Addr, AccessPolicy, BitFields...>`): Ghi Vào Thanh Ghi `ReadOnly` Báo Lỗi Ngay Lúc Biên Dịch!): Gộp nhiều phép cài đặt trường bit thành đúng 1 lệnh ghi thanh ghi 32-bit duy nhất nhanh ngang ngửa m; Day 6 (Kiểm Tra Sơ Đồ Chia Xung Nhịp (`Clock Tree PLL`) & Xung Đột Chân Cắm (`GPIO Pin Multiplexing`) Ngay Trong `consteval / static_assert` Lúc Biên Dịch!): Nếu cấu hình trùng chân UART và SPI hoặc vượt tần số bus tối đa `84MHz`, trình biên dịch chặn đứng n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Bảo Vệ Dữ Liệu Chia Sẻ Giữa Vòng Lặp Chính Và Ngắt `ISR`: Lớp Khóa Ngắt Tạm Thời Chuẩn `RAII (IrqLockGuard Lưu & Khôi Phục PRIMASK)` + Hàng Đợi `SPSC` An Toàn Ngắt! (Nếu chỉ bật lại ngắt mù quáng `cpsie i` cuối hàm sẽ phá hỏng vùng găng bên ngoài đang khóa ngắt — bắt buộc lưu trạng thá)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung quản lý bảng ngắt kiểu tĩnh và bộ đếm thời gian `SysTick 1ms` `constexpr_isr_table.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung quản lý bảng ngắt kiểu tĩnh và bộ đếm thời gian `SysTick 1ms` `constexpr_isr_table.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nối hàm thành viên tĩnh/cục bộ vào khe ngắt phần cứng sạch đẹp không dùng macro rối rắm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bảng Vector Ngắt `NVIC` Định Nghĩa Bằng Mảng `constexpr` Trong C++, Độ Ưu Tiên Ngắt Lồng Nhau & Quy Tắc Vàng 'Hàm Ngắt `ISR` Phải Cực Ngắn Không Chặn!'
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nối hàm thành viên tĩnh/cục bộ vào khe ngắt phần cứng sạch đẹp không dùng macro rối rắm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung quản lý bảng ngắt kiểu tĩnh và bộ đếm thời gian `SysTick 1ms` `constexpr_isr_table.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung quản lý bảng ngắt kiểu tĩnh và bộ đếm thời gian `SysTick 1ms` `constexpr_isr_table.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day7 #nvic_constexpr_vectors #short_nonblocking_isr

---

## Day 8 — Bảo Vệ Dữ Liệu Chia Sẻ Giữa Vòng Lặp Chính Và Ngắt `ISR`: Lớp Khóa Ngắt Tạm Thời Chuẩn `RAII (IrqLockGuard Lưu & Khôi Phục PRIMASK)` + Hàng Đợi `SPSC` An Toàn Ngắt!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu chỉ bật lại ngắt mù quáng `cpsie i` cuối hàm sẽ phá hỏng vùng găng bên ngoài đang khóa ngắt — bắt buộc lưu trạng thái `PRIMASK` cũ!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Hiểu Đúng Từ Khóa `volatile` Trong `C++20/23` (Phục Vụ Thanh Ghi Phần Cứng `MMIO`, Cấm Gộp/Xóa Lệnh Đọc Ghi — Và Tại Sao `volatile ++` Bị Khai Tử Vì RMW Không Nguyên Tử!)): Tránh sai lầm chết người dùng `x |= MASK` trực tiếp trên thanh ghi `volatile` thay vì tách đọc–sửa–g; Day 5 (Thiết Kế Thư Viện Thanh Ghi `MMIO` Kiểu Tĩnh 0 Chi Phí (`Register<Addr, AccessPolicy, BitFields...>`): Ghi Vào Thanh Ghi `ReadOnly` Báo Lỗi Ngay Lúc Biên Dịch!): Gộp nhiều phép cài đặt trường bit thành đúng 1 lệnh ghi thanh ghi 32-bit duy nhất nhanh ngang ngửa m; Day 6 (Kiểm Tra Sơ Đồ Chia Xung Nhịp (`Clock Tree PLL`) & Xung Đột Chân Cắm (`GPIO Pin Multiplexing`) Ngay Trong `consteval / static_assert` Lúc Biên Dịch!): Nếu cấu hình trùng chân UART và SPI hoặc vượt tần số bus tối đa `84MHz`, trình biên dịch chặn đứng n; Day 7 (Bảng Vector Ngắt `NVIC` Định Nghĩa Bằng Mảng `constexpr` Trong C++, Độ Ưu Tiên Ngắt Lồng Nhau & Quy Tắc Vàng 'Hàm Ngắt `ISR` Phải Cực Ngắn Không Chặn!'): Nối hàm thành viên tĩnh/cục bộ vào khe ngắt phần cứng sạch đẹp không dùng macro rối rắm
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Truyền Dữ Liệu Trực Tiếp Bộ Nhớ `DMA (Direct Memory Access)` Chế Độ Vòng Đệm Kép (`Half-Transfer & Transfer-Complete Ping-Pong Buffer`) & Lưu Ý Đồng Bộ `D-Cache` Trên Cortex-M7! (Trong khi phần cứng DMA đang đổ dữ liệu nửa sau, CPU ung dung xử lý nửa đầu với 0% tải chờ từng byte)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp `CriticalSectionGuard` chuẩn RAII và kênh truyền `ISR -> Main Loop` `isr_safe_channel.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp `CriticalSectionGuard` chuẩn RAII và kênh truyền `ISR -> Main Loop` `isr_safe_channel.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu chỉ bật lại ngắt mù quáng `cpsie i` cuối hàm sẽ phá hỏng vùng găng bên ngoài đang khóa ngắt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bảo Vệ Dữ Liệu Chia Sẻ Giữa Vòng Lặp Chính Và Ngắt `ISR`: Lớp Khóa Ngắt Tạm Thời Chuẩn `RAII (IrqLockGuard Lưu & Khôi Phục PRIMASK)` + Hàng Đợi `SPSC` An Toàn Ngắt!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu chỉ bật lại ngắt mù quáng `cpsie i` cuối hàm sẽ phá hỏng vùng găng bên ngoài đang khóa ngắt — bắt buộc lưu trạng thái `PRIMASK` cũ!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp `CriticalSectionGuard` chuẩn RAII và kênh truyền `ISR -> Main Loop` `isr_safe_channel.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Lớp `CriticalSectionGuard` chuẩn RAII và kênh truyền `ISR -> Main Loop` `isr_safe_channel.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day8 #primask_raii_irq_lock #isr_to_main_spsc

---

## Day 9 — Truyền Dữ Liệu Trực Tiếp Bộ Nhớ `DMA (Direct Memory Access)` Chế Độ Vòng Đệm Kép (`Half-Transfer & Transfer-Complete Ping-Pong Buffer`) & Lưu Ý Đồng Bộ `D-Cache` Trên Cortex-M7!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trong khi phần cứng DMA đang đổ dữ liệu nửa sau, CPU ung dung xử lý nửa đầu với 0% tải chờ từng byte
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 5 (Thiết Kế Thư Viện Thanh Ghi `MMIO` Kiểu Tĩnh 0 Chi Phí (`Register<Addr, AccessPolicy, BitFields...>`): Ghi Vào Thanh Ghi `ReadOnly` Báo Lỗi Ngay Lúc Biên Dịch!): Gộp nhiều phép cài đặt trường bit thành đúng 1 lệnh ghi thanh ghi 32-bit duy nhất nhanh ngang ngửa m; Day 6 (Kiểm Tra Sơ Đồ Chia Xung Nhịp (`Clock Tree PLL`) & Xung Đột Chân Cắm (`GPIO Pin Multiplexing`) Ngay Trong `consteval / static_assert` Lúc Biên Dịch!): Nếu cấu hình trùng chân UART và SPI hoặc vượt tần số bus tối đa `84MHz`, trình biên dịch chặn đứng n; Day 7 (Bảng Vector Ngắt `NVIC` Định Nghĩa Bằng Mảng `constexpr` Trong C++, Độ Ưu Tiên Ngắt Lồng Nhau & Quy Tắc Vàng 'Hàm Ngắt `ISR` Phải Cực Ngắn Không Chặn!'): Nối hàm thành viên tĩnh/cục bộ vào khe ngắt phần cứng sạch đẹp không dùng macro rối rắm; Day 8 (Bảo Vệ Dữ Liệu Chia Sẻ Giữa Vòng Lặp Chính Và Ngắt `ISR`: Lớp Khóa Ngắt Tạm Thời Chuẩn `RAII (IrqLockGuard Lưu & Khôi Phục PRIMASK)` + Hàng Đợi `SPSC` An Toàn Ngắt!): Nếu chỉ bật lại ngắt mù quáng `cpsie i` cuối hàm sẽ phá hỏng vùng găng bên ngoài đang khóa ngắt — bắ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Ôn Tập Đầu Chương 1: Tổng Kiểm Tra `Linker Script`, Khởi Động Trần, `TypeSafeMMIO`, Khóa Ngắt `RAII` & Luồng `DMA Ping-Pong` (Chạy trọn vẹn firmware bare-metal trên trình mô phỏng với 0 byte cấp phát động và dung lượng Flash dưới 8KB)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình điều khiển thu nhận luồng mẫu ADC/UART liên tục bằng `DMA Ping-Pong` `dma_pingpong_driver.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình điều khiển thu nhận luồng mẫu ADC/UART liên tục bằng `DMA Ping-Pong` `dma_pingpong_driver.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trong khi phần cứng DMA đang đổ dữ liệu nửa sau, CPU ung dung xử lý nửa đầu với 0% tải chờ từng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truyền Dữ Liệu Trực Tiếp Bộ Nhớ `DMA (Direct Memory Access)` Chế Độ Vòng Đệm Kép (`Half-Transfer & Transfer-Complete Ping-Pong Buffer`) & Lưu Ý Đồng Bộ `D-Cache` Trên Cortex-M7!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trong khi phần cứng DMA đang đổ dữ liệu nửa sau, CPU ung dung xử lý nửa đầu với 0% tải chờ từng byte
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình điều khiển thu nhận luồng mẫu ADC/UART liên tục bằng `DMA Ping-Pong` `dma_pingpong_driver.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Trình điều khiển thu nhận luồng mẫu ADC/UART liên tục bằng `DMA Ping-Pong` `dma_pingpong_driver.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day9 #dma_double_buffering #dcache_clean_invalidate

---

## Day 10 — Ôn Tập Đầu Chương 1: Tổng Kiểm Tra `Linker Script`, Khởi Động Trần, `TypeSafeMMIO`, Khóa Ngắt `RAII` & Luồng `DMA Ping-Pong`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Cross-Compilation ARM/RISC-V, Chế độ Freestanding (-fno-exceptions -fno-rtti), Giải phẫu Linker Script (.ld Flash/SRAM), Reset_Handler, Thanh ghi MMIO kiểu tĩnh & volatile chuẩn C++20 | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chạy trọn vẹn firmware bare-metal trên trình mô phỏng với 0 byte cấp phát động và dung lượng Flash dưới 8KB
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 6 (Kiểm Tra Sơ Đồ Chia Xung Nhịp (`Clock Tree PLL`) & Xung Đột Chân Cắm (`GPIO Pin Multiplexing`) Ngay Trong `consteval / static_assert` Lúc Biên Dịch!): Nếu cấu hình trùng chân UART và SPI hoặc vượt tần số bus tối đa `84MHz`, trình biên dịch chặn đứng n; Day 7 (Bảng Vector Ngắt `NVIC` Định Nghĩa Bằng Mảng `constexpr` Trong C++, Độ Ưu Tiên Ngắt Lồng Nhau & Quy Tắc Vàng 'Hàm Ngắt `ISR` Phải Cực Ngắn Không Chặn!'): Nối hàm thành viên tĩnh/cục bộ vào khe ngắt phần cứng sạch đẹp không dùng macro rối rắm; Day 8 (Bảo Vệ Dữ Liệu Chia Sẻ Giữa Vòng Lặp Chính Và Ngắt `ISR`: Lớp Khóa Ngắt Tạm Thời Chuẩn `RAII (IrqLockGuard Lưu & Khôi Phục PRIMASK)` + Hàng Đợi `SPSC` An Toàn Ngắt!): Nếu chỉ bật lại ngắt mù quáng `cpsie i` cuối hàm sẽ phá hỏng vùng găng bên ngoài đang khóa ngắt — bắ; Day 9 (Truyền Dữ Liệu Trực Tiếp Bộ Nhớ `DMA (Direct Memory Access)` Chế Độ Vòng Đệm Kép (`Half-Transfer & Transfer-Complete Ping-Pong Buffer`) & Lưu Ý Đồng Bộ `D-Cache` Trên Cortex-M7!): Trong khi phần cứng DMA đang đổ dữ liệu nửa sau, CPU ung dung xử lý nửa đầu với 0% tải chờ từng byte
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dự án đồng hồ đo tần số và truyền số liệu không chặn trên mô phỏng `u01_baremetal_meter_sim/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dự án đồng hồ đo tần số và truyền số liệu không chặn trên mô phỏng `u01_baremetal_meter_sim/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chạy trọn vẹn firmware bare-metal trên trình mô phỏng với 0 byte cấp phát động và dung lượng Fl
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Đầu Chương 1: Tổng Kiểm Tra `Linker Script`, Khởi Động Trần, `TypeSafeMMIO`, Khóa Ngắt `RAII` & Luồng `DMA Ping-Pong`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy trọn vẹn firmware bare-metal trên trình mô phỏng với 0 byte cấp phát động và dung lượng Flash dưới 8KB
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dự án đồng hồ đo tần số và truyền số liệu không chặn trên mô phỏng `u01_baremetal_meter_sim/`
- Sản phẩm đầu ra tự kiểm chứng: Dự án đồng hồ đo tần số và truyền số liệu không chặn trên mô phỏng `u01_baremetal_meter_sim/`

**Tags:** #cpp4_embedded_rtos_robotics #day10 #review #linker_mmio_isr_dma #zero_heap_baremetal

---

## Day 11 — Giao Thức Đóng Khung Gói Tin Nhị Phân Đáng Tin Cậy Trên Đường Truyền `UART`: Mã Hóa Xóa Byte Đánh Dấu `COBS (Consistent Overhead Byte Stuffing)` + Kiểm Tổng `CRC-16`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Driver máy trạng thái không chặn cho UART, SPI, I2C (kèm Bus Recovery), Mạng ô tô/robot CAN Bus / CAN-FD, Modbus RTU/CRC16, Lưu trữ Flash Wear-Leveling & Tiết kiệm năng lượng | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không bao giờ bị lệch khung gói tin ngay cả khi dữ liệu nhị phân bên trong tình cờ chứa byte `0x00` trùng ký tự phân cách!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Thiết Kế Trình Điều Khiển `SPI` Tốc Độ Cao Không Chặn (Chế Độ `CPOL / CPHA 0..3`, Quản Lý Chân `Chip Select` Bằng `RAII`) Cho Cảm Biến Quán Tính IMU & Chip Nhớ NOR Flash (Sử dụng giao diện `Concepts SpiBus` để cùng một mã driver cảm biến chạy được cả trên phần cứng thật lẫn bộ giả lập kiểm )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện đóng khung và giải mã luồng `COBS + CRC16` máy trạng thái từng byte `cobs_crc16_framer.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện đóng khung và giải mã luồng `COBS + CRC16` máy trạng thái từng byte `cobs_crc16_framer.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không bao giờ bị lệch khung gói tin ngay cả khi dữ liệu nhị phân bên trong tình cờ chứa byte `0
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giao Thức Đóng Khung Gói Tin Nhị Phân Đáng Tin Cậy Trên Đường Truyền `UART`: Mã Hóa Xóa Byte Đánh Dấu `COBS (Consistent Overhead Byte Stuffing)` + Kiểm Tổng `CRC-16`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không bao giờ bị lệch khung gói tin ngay cả khi dữ liệu nhị phân bên trong tình cờ chứa byte `0x00` trùng ký tự phân cách!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện đóng khung và giải mã luồng `COBS + CRC16` máy trạng thái từng byte `cobs_crc16_framer.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện đóng khung và giải mã luồng `COBS + CRC16` máy trạng thái từng byte `cobs_crc16_framer.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day11 #cobs_packet_framing #crc16_ccitt_embedded

---

## Day 12 — Thiết Kế Trình Điều Khiển `SPI` Tốc Độ Cao Không Chặn (Chế Độ `CPOL / CPHA 0..3`, Quản Lý Chân `Chip Select` Bằng `RAII`) Cho Cảm Biến Quán Tính IMU & Chip Nhớ NOR Flash
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Driver máy trạng thái không chặn cho UART, SPI, I2C (kèm Bus Recovery), Mạng ô tô/robot CAN Bus / CAN-FD, Modbus RTU/CRC16, Lưu trữ Flash Wear-Leveling & Tiết kiệm năng lượng | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng giao diện `Concepts SpiBus` để cùng một mã driver cảm biến chạy được cả trên phần cứng thật lẫn bộ giả lập kiểm thử trên PC!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Giao Thức Đóng Khung Gói Tin Nhị Phân Đáng Tin Cậy Trên Đường Truyền `UART`: Mã Hóa Xóa Byte Đánh Dấu `COBS (Consistent Overhead Byte Stuffing)` + Kiểm Tổng `CRC-16`!): Không bao giờ bị lệch khung gói tin ngay cả khi dữ liệu nhị phân bên trong tình cờ chứa byte `0x00` 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Trình Điều Khiển `I2C` Chịu Lỗi Thực Chiến: Máy Trạng Thái Bất Đồng Bộ, Hết Hạn `Timeout` Không Bao Giờ Treo `while(1)` & Quy Trình Cứu Kẹt Đường Truyền `9 Xung SCL Bus Recovery`! (Trong công nghiệp, nhiễu điện rất hay làm chip tớ giữ chặt đường `SDA` ở mức thấp gây liệt toàn mạch nếu không có hàm ph)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Driver cảm biến `IMU 6-Trục` viết trên giao diện `SpiBus Concept` kèm bài test mô phỏng `spi_imu_driver.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Driver cảm biến `IMU 6-Trục` viết trên giao diện `SpiBus Concept` kèm bài test mô phỏng `spi_imu_driver.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng giao diện `Concepts SpiBus` để cùng một mã driver cảm biến chạy được cả trên phần cứng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Trình Điều Khiển `SPI` Tốc Độ Cao Không Chặn (Chế Độ `CPOL / CPHA 0..3`, Quản Lý Chân `Chip Select` Bằng `RAII`) Cho Cảm Biến Quán Tính IMU & Chip Nhớ NOR Flash
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng giao diện `Concepts SpiBus` để cùng một mã driver cảm biến chạy được cả trên phần cứng thật lẫn bộ giả lập kiểm thử trên PC!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Driver cảm biến `IMU 6-Trục` viết trên giao diện `SpiBus Concept` kèm bài test mô phỏng `spi_imu_driver.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Driver cảm biến `IMU 6-Trục` viết trên giao diện `SpiBus Concept` kèm bài test mô phỏng `spi_imu_driver.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day12 #spi_cpol_cpha_modes #concept_based_hal_mock

---

## Day 13 — Trình Điều Khiển `I2C` Chịu Lỗi Thực Chiến: Máy Trạng Thái Bất Đồng Bộ, Hết Hạn `Timeout` Không Bao Giờ Treo `while(1)` & Quy Trình Cứu Kẹt Đường Truyền `9 Xung SCL Bus Recovery`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Driver máy trạng thái không chặn cho UART, SPI, I2C (kèm Bus Recovery), Mạng ô tô/robot CAN Bus / CAN-FD, Modbus RTU/CRC16, Lưu trữ Flash Wear-Leveling & Tiết kiệm năng lượng | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trong công nghiệp, nhiễu điện rất hay làm chip tớ giữ chặt đường `SDA` ở mức thấp gây liệt toàn mạch nếu không có hàm phát 9 xung mở khóa!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Giao Thức Đóng Khung Gói Tin Nhị Phân Đáng Tin Cậy Trên Đường Truyền `UART`: Mã Hóa Xóa Byte Đánh Dấu `COBS (Consistent Overhead Byte Stuffing)` + Kiểm Tổng `CRC-16`!): Không bao giờ bị lệch khung gói tin ngay cả khi dữ liệu nhị phân bên trong tình cờ chứa byte `0x00` ; Day 12 (Thiết Kế Trình Điều Khiển `SPI` Tốc Độ Cao Không Chặn (Chế Độ `CPOL / CPHA 0..3`, Quản Lý Chân `Chip Select` Bằng `RAII`) Cho Cảm Biến Quán Tính IMU & Chip Nhớ NOR Flash): Sử dụng giao diện `Concepts SpiBus` để cùng một mã driver cảm biến chạy được cả trên phần cứng thật 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Mạng Truyền Thông Xương Sống Của Ô Tô & Robot Công Nghiệp — `CAN Bus 2.0B / CAN-FD`: Cơ Chế Phân Xử Độ Ưu Tiên Theo `ID` Không Xung Đột, Bộ Lọc Mặt Nạ Phần Cứng & `DBC Unpacking` (Hiểu vì sao thông điệp phanh khẩn cấp (`ID = 0x010`) luôn thắng quyền truyền trên dây mà không làm hỏng bit thông điệp ư)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Driver `I2C Master` chống treo vĩnh viễn tích hợp khôi phục kẹt bus tự động `resilient_i2c_master.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Driver `I2C Master` chống treo vĩnh viễn tích hợp khôi phục kẹt bus tự động `resilient_i2c_master.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trong công nghiệp, nhiễu điện rất hay làm chip tớ giữ chặt đường `SDA` ở mức thấp gây liệt toàn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Trình Điều Khiển `I2C` Chịu Lỗi Thực Chiến: Máy Trạng Thái Bất Đồng Bộ, Hết Hạn `Timeout` Không Bao Giờ Treo `while(1)` & Quy Trình Cứu Kẹt Đường Truyền `9 Xung SCL Bus Recovery`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trong công nghiệp, nhiễu điện rất hay làm chip tớ giữ chặt đường `SDA` ở mức thấp gây liệt toàn mạch nếu không có hàm phát 9 xung mở khóa!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Driver `I2C Master` chống treo vĩnh viễn tích hợp khôi phục kẹt bus tự động `resilient_i2c_master.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Driver `I2C Master` chống treo vĩnh viễn tích hợp khôi phục kẹt bus tự động `resilient_i2c_master.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day13 #i2c_9clock_bus_recovery #timeout_guarded_hal

---

## Day 14 — Mạng Truyền Thông Xương Sống Của Ô Tô & Robot Công Nghiệp — `CAN Bus 2.0B / CAN-FD`: Cơ Chế Phân Xử Độ Ưu Tiên Theo `ID` Không Xung Đột, Bộ Lọc Mặt Nạ Phần Cứng & `DBC Unpacking`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Driver máy trạng thái không chặn cho UART, SPI, I2C (kèm Bus Recovery), Mạng ô tô/robot CAN Bus / CAN-FD, Modbus RTU/CRC16, Lưu trữ Flash Wear-Leveling & Tiết kiệm năng lượng | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu vì sao thông điệp phanh khẩn cấp (`ID = 0x010`) luôn thắng quyền truyền trên dây mà không làm hỏng bit thông điệp ưu tiên thấp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Giao Thức Đóng Khung Gói Tin Nhị Phân Đáng Tin Cậy Trên Đường Truyền `UART`: Mã Hóa Xóa Byte Đánh Dấu `COBS (Consistent Overhead Byte Stuffing)` + Kiểm Tổng `CRC-16`!): Không bao giờ bị lệch khung gói tin ngay cả khi dữ liệu nhị phân bên trong tình cờ chứa byte `0x00` ; Day 12 (Thiết Kế Trình Điều Khiển `SPI` Tốc Độ Cao Không Chặn (Chế Độ `CPOL / CPHA 0..3`, Quản Lý Chân `Chip Select` Bằng `RAII`) Cho Cảm Biến Quán Tính IMU & Chip Nhớ NOR Flash): Sử dụng giao diện `Concepts SpiBus` để cùng một mã driver cảm biến chạy được cả trên phần cứng thật ; Day 13 (Trình Điều Khiển `I2C` Chịu Lỗi Thực Chiến: Máy Trạng Thái Bất Đồng Bộ, Hết Hạn `Timeout` Không Bao Giờ Treo `while(1)` & Quy Trình Cứu Kẹt Đường Truyền `9 Xung SCL Bus Recovery`!): Trong công nghiệp, nhiễu điện rất hay làm chip tớ giữ chặt đường `SDA` ở mức thấp gây liệt toàn mạch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Cài Đặt Ngăn Xếp Giao Thức Công Nghiệp `Modbus RTU / TCP` Nhẹ Không Cấp Phát Động: Bảng Thanh Ghi `Holding / Input Registers`, Kiểm Tra Khoảng Tĩnh Lặng `3.5 Ký Tự` & Mã Ngoại Lệ (Kết nối trực tiếp vi điều khiển C++ vào hệ thống giám sát nhà máy `PLC / SCADA` tiêu chuẩn quốc tế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun đóng gói/giải mã khung lệnh điều khiển động cơ `CAN / CAN-FD` mô phỏng trên `SocketCAN / Virtual Bus` `canfd_motor_protocol.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun đóng gói/giải mã khung lệnh điều khiển động cơ `CAN / CAN-FD` mô phỏng trên `SocketCAN / Virtual Bus` `canfd_motor_protocol.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu vì sao thông điệp phanh khẩn cấp (`ID = 0x010`) luôn thắng quyền truyền trên dây mà không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Mạng Truyền Thông Xương Sống Của Ô Tô & Robot Công Nghiệp — `CAN Bus 2.0B / CAN-FD`: Cơ Chế Phân Xử Độ Ưu Tiên Theo `ID` Không Xung Đột, Bộ Lọc Mặt Nạ Phần Cứng & `DBC Unpacking`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao thông điệp phanh khẩn cấp (`ID = 0x010`) luôn thắng quyền truyền trên dây mà không làm hỏng bit thông điệp ưu tiên thấp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun đóng gói/giải mã khung lệnh điều khiển động cơ `CAN / CAN-FD` mô phỏng trên `SocketCAN / Virtual Bus` `canfd_motor_protocol.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun đóng gói/giải mã khung lệnh điều khiển động cơ `CAN / CAN-FD` mô phỏng trên `SocketCAN / Virtual Bus` `canfd_motor_protocol.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day14 #can_bus_arbitration #canfd_socketcan_codec

---

## Day 15 — Cài Đặt Ngăn Xếp Giao Thức Công Nghiệp `Modbus RTU / TCP` Nhẹ Không Cấp Phát Động: Bảng Thanh Ghi `Holding / Input Registers`, Kiểm Tra Khoảng Tĩnh Lặng `3.5 Ký Tự` & Mã Ngoại Lệ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Driver máy trạng thái không chặn cho UART, SPI, I2C (kèm Bus Recovery), Mạng ô tô/robot CAN Bus / CAN-FD, Modbus RTU/CRC16, Lưu trữ Flash Wear-Leveling & Tiết kiệm năng lượng | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết nối trực tiếp vi điều khiển C++ vào hệ thống giám sát nhà máy `PLC / SCADA` tiêu chuẩn quốc tế
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Giao Thức Đóng Khung Gói Tin Nhị Phân Đáng Tin Cậy Trên Đường Truyền `UART`: Mã Hóa Xóa Byte Đánh Dấu `COBS (Consistent Overhead Byte Stuffing)` + Kiểm Tổng `CRC-16`!): Không bao giờ bị lệch khung gói tin ngay cả khi dữ liệu nhị phân bên trong tình cờ chứa byte `0x00` ; Day 12 (Thiết Kế Trình Điều Khiển `SPI` Tốc Độ Cao Không Chặn (Chế Độ `CPOL / CPHA 0..3`, Quản Lý Chân `Chip Select` Bằng `RAII`) Cho Cảm Biến Quán Tính IMU & Chip Nhớ NOR Flash): Sử dụng giao diện `Concepts SpiBus` để cùng một mã driver cảm biến chạy được cả trên phần cứng thật ; Day 13 (Trình Điều Khiển `I2C` Chịu Lỗi Thực Chiến: Máy Trạng Thái Bất Đồng Bộ, Hết Hạn `Timeout` Không Bao Giờ Treo `while(1)` & Quy Trình Cứu Kẹt Đường Truyền `9 Xung SCL Bus Recovery`!): Trong công nghiệp, nhiễu điện rất hay làm chip tớ giữ chặt đường `SDA` ở mức thấp gây liệt toàn mạch; Day 14 (Mạng Truyền Thông Xương Sống Của Ô Tô & Robot Công Nghiệp — `CAN Bus 2.0B / CAN-FD`: Cơ Chế Phân Xử Độ Ưu Tiên Theo `ID` Không Xung Đột, Bộ Lọc Mặt Nạ Phần Cứng & `DBC Unpacking`): Hiểu vì sao thông điệp phanh khẩn cấp (`ID = 0x010`) luôn thắng quyền truyền trên dây mà không làm h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Lưu Cấu Hình Bền Vững Trên Bộ Nhớ `Flash` Nội Bộ: Giới Hạn Chỉ Xóa Theo Khối Lớn (`Sector Erase`), Cấm Ghi Đè Bit `0 -> 1` & Thuật Toán Cân Bằng Hao Mòn `Log-Structured Wear Leveling`! (Nếu mỗi giây ghi đè cùng 1 địa chỉ Flash thì chip hỏng sau đúng 3 giờ; trải đều vòng tròn giúp bền suốt 15 năm!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện `EmbeddedModbusNode` 0-malloc hỗ trợ cả Master và Slave mô phỏng `modbus_rtu_node.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện `EmbeddedModbusNode` 0-malloc hỗ trợ cả Master và Slave mô phỏng `modbus_rtu_node.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết nối trực tiếp vi điều khiển C++ vào hệ thống giám sát nhà máy `PLC / SCADA` tiêu chuẩn quốc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cài Đặt Ngăn Xếp Giao Thức Công Nghiệp `Modbus RTU / TCP` Nhẹ Không Cấp Phát Động: Bảng Thanh Ghi `Holding / Input Registers`, Kiểm Tra Khoảng Tĩnh Lặng `3.5 Ký Tự` & Mã Ngoại Lệ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối trực tiếp vi điều khiển C++ vào hệ thống giám sát nhà máy `PLC / SCADA` tiêu chuẩn quốc tế
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện `EmbeddedModbusNode` 0-malloc hỗ trợ cả Master và Slave mô phỏng `modbus_rtu_node.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện `EmbeddedModbusNode` 0-malloc hỗ trợ cả Master và Slave mô phỏng `modbus_rtu_node.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day15 #modbus_rtu_register_map #industrial_plc_protocol

---

## Day 16 — Lưu Cấu Hình Bền Vững Trên Bộ Nhớ `Flash` Nội Bộ: Giới Hạn Chỉ Xóa Theo Khối Lớn (`Sector Erase`), Cấm Ghi Đè Bit `0 -> 1` & Thuật Toán Cân Bằng Hao Mòn `Log-Structured Wear Leveling`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Driver máy trạng thái không chặn cho UART, SPI, I2C (kèm Bus Recovery), Mạng ô tô/robot CAN Bus / CAN-FD, Modbus RTU/CRC16, Lưu trữ Flash Wear-Leveling & Tiết kiệm năng lượng | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu mỗi giây ghi đè cùng 1 địa chỉ Flash thì chip hỏng sau đúng 3 giờ; trải đều vòng tròn giúp bền suốt 15 năm!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Thiết Kế Trình Điều Khiển `SPI` Tốc Độ Cao Không Chặn (Chế Độ `CPOL / CPHA 0..3`, Quản Lý Chân `Chip Select` Bằng `RAII`) Cho Cảm Biến Quán Tính IMU & Chip Nhớ NOR Flash): Sử dụng giao diện `Concepts SpiBus` để cùng một mã driver cảm biến chạy được cả trên phần cứng thật ; Day 13 (Trình Điều Khiển `I2C` Chịu Lỗi Thực Chiến: Máy Trạng Thái Bất Đồng Bộ, Hết Hạn `Timeout` Không Bao Giờ Treo `while(1)` & Quy Trình Cứu Kẹt Đường Truyền `9 Xung SCL Bus Recovery`!): Trong công nghiệp, nhiễu điện rất hay làm chip tớ giữ chặt đường `SDA` ở mức thấp gây liệt toàn mạch; Day 14 (Mạng Truyền Thông Xương Sống Của Ô Tô & Robot Công Nghiệp — `CAN Bus 2.0B / CAN-FD`: Cơ Chế Phân Xử Độ Ưu Tiên Theo `ID` Không Xung Đột, Bộ Lọc Mặt Nạ Phần Cứng & `DBC Unpacking`): Hiểu vì sao thông điệp phanh khẩn cấp (`ID = 0x010`) luôn thắng quyền truyền trên dây mà không làm h; Day 15 (Cài Đặt Ngăn Xếp Giao Thức Công Nghiệp `Modbus RTU / TCP` Nhẹ Không Cấp Phát Động: Bảng Thanh Ghi `Holding / Input Registers`, Kiểm Tra Khoảng Tĩnh Lặng `3.5 Ký Tự` & Mã Ngoại Lệ): Kết nối trực tiếp vi điều khiển C++ vào hệ thống giám sát nhà máy `PLC / SCADA` tiêu chuẩn quốc tế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Thiết Kế Thiết Bị Pin Nhiều Năm (`Sleep / Stop / Standby Modes`, Giấc Ngủ Không Nhịp Đánh Thức Thừa `Tickless Idle`) & Kiến Trúc Hẹn Giờ Canh Gác Kép `Window Watchdog Timer` (Chỉ được phép cho ăn Watchdog khi TẤT CẢ các tác vụ quan trọng đều điểm danh khỏe mạnh trong chu kỳ (`Task Health Bitmas)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống lưu trữ tham số hiệu chuẩn chống mòn Flash và an toàn sập nguồn `flash_wear_kv.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống lưu trữ tham số hiệu chuẩn chống mòn Flash và an toàn sập nguồn `flash_wear_kv.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu mỗi giây ghi đè cùng 1 địa chỉ Flash thì chip hỏng sau đúng 3 giờ; trải đều vòng tròn giúp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lưu Cấu Hình Bền Vững Trên Bộ Nhớ `Flash` Nội Bộ: Giới Hạn Chỉ Xóa Theo Khối Lớn (`Sector Erase`), Cấm Ghi Đè Bit `0 -> 1` & Thuật Toán Cân Bằng Hao Mòn `Log-Structured Wear Leveling`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu mỗi giây ghi đè cùng 1 địa chỉ Flash thì chip hỏng sau đúng 3 giờ
- Bài 2: trải đều vòng tròn giúp bền suốt 15 năm!
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống lưu trữ tham số hiệu chuẩn chống mòn Flash và an toàn sập nguồn `flash_wear_kv.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day16 #flash_wear_leveling #append_only_nvram_kv

---

## Day 17 — Thiết Kế Thiết Bị Pin Nhiều Năm (`Sleep / Stop / Standby Modes`, Giấc Ngủ Không Nhịp Đánh Thức Thừa `Tickless Idle`) & Kiến Trúc Hẹn Giờ Canh Gác Kép `Window Watchdog Timer`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Driver máy trạng thái không chặn cho UART, SPI, I2C (kèm Bus Recovery), Mạng ô tô/robot CAN Bus / CAN-FD, Modbus RTU/CRC16, Lưu trữ Flash Wear-Leveling & Tiết kiệm năng lượng | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ được phép cho ăn Watchdog khi TẤT CẢ các tác vụ quan trọng đều điểm danh khỏe mạnh trong chu kỳ (`Task Health Bitmask`)!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Trình Điều Khiển `I2C` Chịu Lỗi Thực Chiến: Máy Trạng Thái Bất Đồng Bộ, Hết Hạn `Timeout` Không Bao Giờ Treo `while(1)` & Quy Trình Cứu Kẹt Đường Truyền `9 Xung SCL Bus Recovery`!): Trong công nghiệp, nhiễu điện rất hay làm chip tớ giữ chặt đường `SDA` ở mức thấp gây liệt toàn mạch; Day 14 (Mạng Truyền Thông Xương Sống Của Ô Tô & Robot Công Nghiệp — `CAN Bus 2.0B / CAN-FD`: Cơ Chế Phân Xử Độ Ưu Tiên Theo `ID` Không Xung Đột, Bộ Lọc Mặt Nạ Phần Cứng & `DBC Unpacking`): Hiểu vì sao thông điệp phanh khẩn cấp (`ID = 0x010`) luôn thắng quyền truyền trên dây mà không làm h; Day 15 (Cài Đặt Ngăn Xếp Giao Thức Công Nghiệp `Modbus RTU / TCP` Nhẹ Không Cấp Phát Động: Bảng Thanh Ghi `Holding / Input Registers`, Kiểm Tra Khoảng Tĩnh Lặng `3.5 Ký Tự` & Mã Ngoại Lệ): Kết nối trực tiếp vi điều khiển C++ vào hệ thống giám sát nhà máy `PLC / SCADA` tiêu chuẩn quốc tế; Day 16 (Lưu Cấu Hình Bền Vững Trên Bộ Nhớ `Flash` Nội Bộ: Giới Hạn Chỉ Xóa Theo Khối Lớn (`Sector Erase`), Cấm Ghi Đè Bit `0 -> 1` & Thuật Toán Cân Bằng Hao Mòn `Log-Structured Wear Leveling`!): Nếu mỗi giây ghi đè cùng 1 địa chỉ Flash thì chip hỏng sau đúng 3 giờ; trải đều vòng tròn giúp bền s
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Phòng Khám Lỗi Nhúng Khó Tái Hiện Nhất: Tràn Ngăn Xếp Ngầm Ghi Đè Vào `.bss`, Gọi `printf` Trong Ngắt, Đua Dữ Liệu Thanh Ghi 64-Bit Trên Chip 32-Bit & Kỹ Thuật Sơn `0xCAFEBABE` Đo Đỉnh Stack! (Đọc biến `uint64_t` trên vi điều khiển 32-bit tốn 2 lệnh `LDR` rời nhau — ngắt xen vào giữa sẽ tạo ra giá trị lai ghép m)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ giám sát sức khỏe đa tác vụ kết hợp Watchdog và quản lý chế độ ngủ sâu `watchdog_power_mgr.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ giám sát sức khỏe đa tác vụ kết hợp Watchdog và quản lý chế độ ngủ sâu `watchdog_power_mgr.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ được phép cho ăn Watchdog khi TẤT CẢ các tác vụ quan trọng đều điểm danh khỏe mạnh trong ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Thiết Bị Pin Nhiều Năm (`Sleep / Stop / Standby Modes`, Giấc Ngủ Không Nhịp Đánh Thức Thừa `Tickless Idle`) & Kiến Trúc Hẹn Giờ Canh Gác Kép `Window Watchdog Timer`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ được phép cho ăn Watchdog khi TẤT CẢ các tác vụ quan trọng đều điểm danh khỏe mạnh trong chu kỳ (`Task Health Bitmask`)!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ giám sát sức khỏe đa tác vụ kết hợp Watchdog và quản lý chế độ ngủ sâu `watchdog_power_mgr.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ giám sát sức khỏe đa tác vụ kết hợp Watchdog và quản lý chế độ ngủ sâu `watchdog_power_mgr.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day17 #window_watchdog_health #low_power_tickless_sleep

---

## Day 18 — Phòng Khám Lỗi Nhúng Khó Tái Hiện Nhất: Tràn Ngăn Xếp Ngầm Ghi Đè Vào `.bss`, Gọi `printf` Trong Ngắt, Đua Dữ Liệu Thanh Ghi 64-Bit Trên Chip 32-Bit & Kỹ Thuật Sơn `0xCAFEBABE` Đo Đỉnh Stack!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Driver máy trạng thái không chặn cho UART, SPI, I2C (kèm Bus Recovery), Mạng ô tô/robot CAN Bus / CAN-FD, Modbus RTU/CRC16, Lưu trữ Flash Wear-Leveling & Tiết kiệm năng lượng | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc biến `uint64_t` trên vi điều khiển 32-bit tốn 2 lệnh `LDR` rời nhau — ngắt xen vào giữa sẽ tạo ra giá trị lai ghép ma quái!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Mạng Truyền Thông Xương Sống Của Ô Tô & Robot Công Nghiệp — `CAN Bus 2.0B / CAN-FD`: Cơ Chế Phân Xử Độ Ưu Tiên Theo `ID` Không Xung Đột, Bộ Lọc Mặt Nạ Phần Cứng & `DBC Unpacking`): Hiểu vì sao thông điệp phanh khẩn cấp (`ID = 0x010`) luôn thắng quyền truyền trên dây mà không làm h; Day 15 (Cài Đặt Ngăn Xếp Giao Thức Công Nghiệp `Modbus RTU / TCP` Nhẹ Không Cấp Phát Động: Bảng Thanh Ghi `Holding / Input Registers`, Kiểm Tra Khoảng Tĩnh Lặng `3.5 Ký Tự` & Mã Ngoại Lệ): Kết nối trực tiếp vi điều khiển C++ vào hệ thống giám sát nhà máy `PLC / SCADA` tiêu chuẩn quốc tế; Day 16 (Lưu Cấu Hình Bền Vững Trên Bộ Nhớ `Flash` Nội Bộ: Giới Hạn Chỉ Xóa Theo Khối Lớn (`Sector Erase`), Cấm Ghi Đè Bit `0 -> 1` & Thuật Toán Cân Bằng Hao Mòn `Log-Structured Wear Leveling`!): Nếu mỗi giây ghi đè cùng 1 địa chỉ Flash thì chip hỏng sau đúng 3 giờ; trải đều vòng tròn giúp bền s; Day 17 (Thiết Kế Thiết Bị Pin Nhiều Năm (`Sleep / Stop / Standby Modes`, Giấc Ngủ Không Nhịp Đánh Thức Thừa `Tickless Idle`) & Kiến Trúc Hẹn Giờ Canh Gác Kép `Window Watchdog Timer`): Chỉ được phép cho ăn Watchdog khi TẤT CẢ các tác vụ quan trọng đều điểm danh khỏe mạnh trong chu kỳ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Ôn Tập Toàn Chương 1: Kết Hợp `TypeSafeMMIO`, `DMA`, Đóng Khung `COBS/CAN/Modbus`, Lưu Trữ `Flash Wear-Leveling` & Canh Gác Watchdog (Hoàn thiện nền tảng tầng phần cứng trừu tượng (HAL) chạy mượt trên cả trình mô phỏng PC lẫn vi điều khiển thật)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ sơn đo mức nước cao nhất ngăn xếp (`Stack Watermark`) và kiểm toán đọc 64-bit nguyên tử `embedded_hazard_clinic.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ sơn đo mức nước cao nhất ngăn xếp (`Stack Watermark`) và kiểm toán đọc 64-bit nguyên tử `embedded_hazard_clinic.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc biến `uint64_t` trên vi điều khiển 32-bit tốn 2 lệnh `LDR` rời nhau — ngắt xen vào giữa sẽ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Khám Lỗi Nhúng Khó Tái Hiện Nhất: Tràn Ngăn Xếp Ngầm Ghi Đè Vào `.bss`, Gọi `printf` Trong Ngắt, Đua Dữ Liệu Thanh Ghi 64-Bit Trên Chip 32-Bit & Kỹ Thuật Sơn `0xCAFEBABE` Đo Đỉnh Stack!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc biến `uint64_t` trên vi điều khiển 32-bit tốn 2 lệnh `LDR` rời nhau — ngắt xen vào giữa sẽ tạo ra giá trị lai ghép ma quái!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ sơn đo mức nước cao nhất ngăn xếp (`Stack Watermark`) và kiểm toán đọc 64-bit nguyên tử `embedded_hazard_clinic.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ sơn đo mức nước cao nhất ngăn xếp (`Stack Watermark`) và kiểm toán đọc 64-bit nguyên tử `embedded_hazard_clinic.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day18 #stack_painting_watermark #torn_64bit_read_32bit_mcu

---

## Day 19 — Ôn Tập Toàn Chương 1: Kết Hợp `TypeSafeMMIO`, `DMA`, Đóng Khung `COBS/CAN/Modbus`, Lưu Trữ `Flash Wear-Leveling` & Canh Gác Watchdog
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 1: C++ Nhúng Độc Lập (`Freestanding Bare-Metal`), `Linker Script`, Thanh Ghi `MMIO` Kiểu Tĩnh, Ngắt `ISR / DMA` & Giao Thức `UART / SPI / I2C / CAN / Modbus` | Unit: Driver máy trạng thái không chặn cho UART, SPI, I2C (kèm Bus Recovery), Mạng ô tô/robot CAN Bus / CAN-FD, Modbus RTU/CRC16, Lưu trữ Flash Wear-Leveling & Tiết kiệm năng lượng | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện nền tảng tầng phần cứng trừu tượng (HAL) chạy mượt trên cả trình mô phỏng PC lẫn vi điều khiển thật
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Cài Đặt Ngăn Xếp Giao Thức Công Nghiệp `Modbus RTU / TCP` Nhẹ Không Cấp Phát Động: Bảng Thanh Ghi `Holding / Input Registers`, Kiểm Tra Khoảng Tĩnh Lặng `3.5 Ký Tự` & Mã Ngoại Lệ): Kết nối trực tiếp vi điều khiển C++ vào hệ thống giám sát nhà máy `PLC / SCADA` tiêu chuẩn quốc tế; Day 16 (Lưu Cấu Hình Bền Vững Trên Bộ Nhớ `Flash` Nội Bộ: Giới Hạn Chỉ Xóa Theo Khối Lớn (`Sector Erase`), Cấm Ghi Đè Bit `0 -> 1` & Thuật Toán Cân Bằng Hao Mòn `Log-Structured Wear Leveling`!): Nếu mỗi giây ghi đè cùng 1 địa chỉ Flash thì chip hỏng sau đúng 3 giờ; trải đều vòng tròn giúp bền s; Day 17 (Thiết Kế Thiết Bị Pin Nhiều Năm (`Sleep / Stop / Standby Modes`, Giấc Ngủ Không Nhịp Đánh Thức Thừa `Tickless Idle`) & Kiến Trúc Hẹn Giờ Canh Gác Kép `Window Watchdog Timer`): Chỉ được phép cho ăn Watchdog khi TẤT CẢ các tác vụ quan trọng đều điểm danh khỏe mạnh trong chu kỳ ; Day 18 (Phòng Khám Lỗi Nhúng Khó Tái Hiện Nhất: Tràn Ngăn Xếp Ngầm Ghi Đè Vào `.bss`, Gọi `printf` Trong Ngắt, Đua Dữ Liệu Thanh Ghi 64-Bit Trên Chip 32-Bit & Kỹ Thuật Sơn `0xCAFEBABE` Đo Đỉnh Stack!): Đọc biến `uint64_t` trên vi điều khiển 32-bit tốn 2 lệnh `LDR` rời nhau — ngắt xen vào giữa sẽ tạo r
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung nền tảng `ZeroHeapHAL` kiểm thử tự động trên máy tính `ch01_zero_heap_hal_suite/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung nền tảng `ZeroHeapHAL` kiểm thử tự động trên máy tính `ch01_zero_heap_hal_suite/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện nền tảng tầng phần cứng trừu tượng (HAL) chạy mượt trên cả trình mô phỏng PC lẫn vi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Toàn Chương 1: Kết Hợp `TypeSafeMMIO`, `DMA`, Đóng Khung `COBS/CAN/Modbus`, Lưu Trữ `Flash Wear-Leveling` & Canh Gác Watchdog
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện nền tảng tầng phần cứng trừu tượng (HAL) chạy mượt trên cả trình mô phỏng PC lẫn vi điều khiển thật
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung nền tảng `ZeroHeapHAL` kiểm thử tự động trên máy tính `ch01_zero_heap_hal_suite/`
- Sản phẩm đầu ra tự kiểm chứng: Khung nền tảng `ZeroHeapHAL` kiểm thử tự động trên máy tính `ch01_zero_heap_hal_suite/`

**Tags:** #cpp4_embedded_rtos_robotics #day19 #review #can_modbus_cobs_hal #flash_watchdog_safety

---

# Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày)

## Day 20 — Lý Thuyết Lập Lịch Thời Gian Thực Cứng (`Hard Real-Time`): Thời Hạn `Deadline`, Độ Trễ Lệch Nhịp `Jitter`, Phân Tích Khả Lập Lịch Đơn Điệu Tần Số (`Rate Monotonic Scheduling — RMS`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Lập lịch thời gian thực cứng vs mềm, FreeRTOS cấp phát tĩnh 100% (xTaskCreateStatic), Đóng gói RAII, Chống đảo ngược ưu tiên (Priority Inheritance), Mẫu Active Object, MISRA C++:2023 & Thư viện ETL | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gán độ ưu tiên cao nhất cho tác vụ có chu kỳ ngắn nhất (`1kHz > 200Hz > 50Hz`) chứ không gán cảm tính!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Kiến Trúc `FreeRTOS` Cấp Phát Tĩnh Tuyệt Đối (`configSUPPORT_STATIC_ALLOCATION = 1`, `configSUPPORT_DYNAMIC_ALLOCATION = 0`) Bọc Trong Lớp Bản Mẫu `StaticTask<StackWords>` C++! (Biết chính xác ngay lúc biên dịch thiết bị tiêu thụ bao nhiêu byte RAM cho từng tác vụ mà không bao giờ sợ `pvPortMalloc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ tính toán tải CPU và kiểm chứng không trễ hạn cho tập tác vụ định kỳ `rms_schedulability_calc.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ tính toán tải CPU và kiểm chứng không trễ hạn cho tập tác vụ định kỳ `rms_schedulability_calc.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gán độ ưu tiên cao nhất cho tác vụ có chu kỳ ngắn nhất (`1kHz > 200Hz > 50Hz`) chứ không gán cả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lý Thuyết Lập Lịch Thời Gian Thực Cứng (`Hard Real-Time`): Thời Hạn `Deadline`, Độ Trễ Lệch Nhịp `Jitter`, Phân Tích Khả Lập Lịch Đơn Điệu Tần Số (`Rate Monotonic Scheduling — RMS`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gán độ ưu tiên cao nhất cho tác vụ có chu kỳ ngắn nhất (`1kHz > 200Hz > 50Hz`) chứ không gán cảm tính!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ tính toán tải CPU và kiểm chứng không trễ hạn cho tập tác vụ định kỳ `rms_schedulability_calc.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ tính toán tải CPU và kiểm chứng không trễ hạn cho tập tác vụ định kỳ `rms_schedulability_calc.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day20 #rate_monotonic_scheduling #hard_realtime_jitter

---

## Day 21 — Kiến Trúc `FreeRTOS` Cấp Phát Tĩnh Tuyệt Đối (`configSUPPORT_STATIC_ALLOCATION = 1`, `configSUPPORT_DYNAMIC_ALLOCATION = 0`) Bọc Trong Lớp Bản Mẫu `StaticTask<StackWords>` C++!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Lập lịch thời gian thực cứng vs mềm, FreeRTOS cấp phát tĩnh 100% (xTaskCreateStatic), Đóng gói RAII, Chống đảo ngược ưu tiên (Priority Inheritance), Mẫu Active Object, MISRA C++:2023 & Thư viện ETL | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biết chính xác ngay lúc biên dịch thiết bị tiêu thụ bao nhiêu byte RAM cho từng tác vụ mà không bao giờ sợ `pvPortMalloc` thất bại!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Lý Thuyết Lập Lịch Thời Gian Thực Cứng (`Hard Real-Time`): Thời Hạn `Deadline`, Độ Trễ Lệch Nhịp `Jitter`, Phân Tích Khả Lập Lịch Đơn Điệu Tần Số (`Rate Monotonic Scheduling — RMS`)!): Gán độ ưu tiên cao nhất cho tác vụ có chu kỳ ngắn nhất (`1kHz > 200Hz > 50Hz`) chứ không gán cảm tín
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Giao Tiếp Liên Tác Vụ Trong `RTOS`: Hàng Đợi Sao Chép Giá Trị Nhỏ, Thông Báo Trực Tiếp Nhẹ Gấp 2 Lần (`Task Notifications`) & `Mutex` Có Kế Thừa Độ Ưu Tiên (`Priority Inheritance`)! (Phân biệt rõ trong RTOS: `Binary Semaphore` dùng để báo hiệu từ Ngắt `ISR`, còn `Mutex` (có Priority Inheritance) dùng đ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung bọc `FreeRTOS C++` tĩnh chạy trực tiếp trên `FreeRTOS POSIX Simulator` `static_rtos_wrappers.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung bọc `FreeRTOS C++` tĩnh chạy trực tiếp trên `FreeRTOS POSIX Simulator` `static_rtos_wrappers.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biết chính xác ngay lúc biên dịch thiết bị tiêu thụ bao nhiêu byte RAM cho từng tác vụ mà không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc `FreeRTOS` Cấp Phát Tĩnh Tuyệt Đối (`configSUPPORT_STATIC_ALLOCATION = 1`, `configSUPPORT_DYNAMIC_ALLOCATION = 0`) Bọc Trong Lớp Bản Mẫu `StaticTask<StackWords>` C++!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biết chính xác ngay lúc biên dịch thiết bị tiêu thụ bao nhiêu byte RAM cho từng tác vụ mà không bao giờ sợ `pvPortMalloc` thất bại!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung bọc `FreeRTOS C++` tĩnh chạy trực tiếp trên `FreeRTOS POSIX Simulator` `static_rtos_wrappers.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung bọc `FreeRTOS C++` tĩnh chạy trực tiếp trên `FreeRTOS POSIX Simulator` `static_rtos_wrappers.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day21 #freertos_static_tasks #compile_time_rtos_ram

---

## Day 22 — Giao Tiếp Liên Tác Vụ Trong `RTOS`: Hàng Đợi Sao Chép Giá Trị Nhỏ, Thông Báo Trực Tiếp Nhẹ Gấp 2 Lần (`Task Notifications`) & `Mutex` Có Kế Thừa Độ Ưu Tiên (`Priority Inheritance`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Lập lịch thời gian thực cứng vs mềm, FreeRTOS cấp phát tĩnh 100% (xTaskCreateStatic), Đóng gói RAII, Chống đảo ngược ưu tiên (Priority Inheritance), Mẫu Active Object, MISRA C++:2023 & Thư viện ETL | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt rõ trong RTOS: `Binary Semaphore` dùng để báo hiệu từ Ngắt `ISR`, còn `Mutex` (có Priority Inheritance) dùng để khóa tài nguyên chung!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Lý Thuyết Lập Lịch Thời Gian Thực Cứng (`Hard Real-Time`): Thời Hạn `Deadline`, Độ Trễ Lệch Nhịp `Jitter`, Phân Tích Khả Lập Lịch Đơn Điệu Tần Số (`Rate Monotonic Scheduling — RMS`)!): Gán độ ưu tiên cao nhất cho tác vụ có chu kỳ ngắn nhất (`1kHz > 200Hz > 50Hz`) chứ không gán cảm tín; Day 21 (Kiến Trúc `FreeRTOS` Cấp Phát Tĩnh Tuyệt Đối (`configSUPPORT_STATIC_ALLOCATION = 1`, `configSUPPORT_DYNAMIC_ALLOCATION = 0`) Bọc Trong Lớp Bản Mẫu `StaticTask<StackWords>` C++!): Biết chính xác ngay lúc biên dịch thiết bị tiêu thụ bao nhiêu byte RAM cho từng tác vụ mà không bao 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Mẫu Kiến Trúc Vàng Cho Hệ Thống Nhúng Lớn — `Active Object (Actor Model)`: Mỗi Ngoại Vi/Phân Hệ Sở Hữu Riêng 1 Tác Vụ + 1 Hàng Đợi Sự Kiện, Xóa Bỏ 95% Khóa `Mutex` Chéo! (Các tác vụ chỉ giao tiếp bằng thông điệp bất đồng bộ định kiểu `std::variant` nên không bao giờ khóa chết lẫn nhau!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực nghiệm tái hiện và hóa giải đảo ngược độ ưu tiên bằng `RTOS Mutex` `rtos_priority_inheritance.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực nghiệm tái hiện và hóa giải đảo ngược độ ưu tiên bằng `RTOS Mutex` `rtos_priority_inheritance.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt rõ trong RTOS: `Binary Semaphore` dùng để báo hiệu từ Ngắt `ISR`, còn `Mutex` (có Pri
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giao Tiếp Liên Tác Vụ Trong `RTOS`: Hàng Đợi Sao Chép Giá Trị Nhỏ, Thông Báo Trực Tiếp Nhẹ Gấp 2 Lần (`Task Notifications`) & `Mutex` Có Kế Thừa Độ Ưu Tiên (`Priority Inheritance`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt rõ trong RTOS: `Binary Semaphore` dùng để báo hiệu từ Ngắt `ISR`, còn `Mutex` (có Priority Inheritance) dùng để khóa tài nguyên chung!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực nghiệm tái hiện và hóa giải đảo ngược độ ưu tiên bằng `RTOS Mutex` `rtos_priority_inheritance.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực nghiệm tái hiện và hóa giải đảo ngược độ ưu tiên bằng `RTOS Mutex` `rtos_priority_inheritance.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day22 #rtos_task_notifications #mutex_priority_inheritance

---

## Day 23 — Mẫu Kiến Trúc Vàng Cho Hệ Thống Nhúng Lớn — `Active Object (Actor Model)`: Mỗi Ngoại Vi/Phân Hệ Sở Hữu Riêng 1 Tác Vụ + 1 Hàng Đợi Sự Kiện, Xóa Bỏ 95% Khóa `Mutex` Chéo!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Lập lịch thời gian thực cứng vs mềm, FreeRTOS cấp phát tĩnh 100% (xTaskCreateStatic), Đóng gói RAII, Chống đảo ngược ưu tiên (Priority Inheritance), Mẫu Active Object, MISRA C++:2023 & Thư viện ETL | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Các tác vụ chỉ giao tiếp bằng thông điệp bất đồng bộ định kiểu `std::variant` nên không bao giờ khóa chết lẫn nhau!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Lý Thuyết Lập Lịch Thời Gian Thực Cứng (`Hard Real-Time`): Thời Hạn `Deadline`, Độ Trễ Lệch Nhịp `Jitter`, Phân Tích Khả Lập Lịch Đơn Điệu Tần Số (`Rate Monotonic Scheduling — RMS`)!): Gán độ ưu tiên cao nhất cho tác vụ có chu kỳ ngắn nhất (`1kHz > 200Hz > 50Hz`) chứ không gán cảm tín; Day 21 (Kiến Trúc `FreeRTOS` Cấp Phát Tĩnh Tuyệt Đối (`configSUPPORT_STATIC_ALLOCATION = 1`, `configSUPPORT_DYNAMIC_ALLOCATION = 0`) Bọc Trong Lớp Bản Mẫu `StaticTask<StackWords>` C++!): Biết chính xác ngay lúc biên dịch thiết bị tiêu thụ bao nhiêu byte RAM cho từng tác vụ mà không bao ; Day 22 (Giao Tiếp Liên Tác Vụ Trong `RTOS`: Hàng Đợi Sao Chép Giá Trị Nhỏ, Thông Báo Trực Tiếp Nhẹ Gấp 2 Lần (`Task Notifications`) & `Mutex` Có Kế Thừa Độ Ưu Tiên (`Priority Inheritance`)!): Phân biệt rõ trong RTOS: `Binary Semaphore` dùng để báo hiệu từ Ngắt `ISR`, còn `Mutex` (có Priority
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Quy Chuẩn Mã An Toàn Sinh Mạng `MISRA C++:2023 / AUTOSAR` (Ô Tô, Hàng Không, Thiết Bị Y Tế) & Vùng Chứa Dung Lượng Tĩnh Kiểu `ETL (FixedVector, FixedMap, FixedString)` (Cấu hình bộ quy tắc `clang-tidy` tự động chặn đệ quy, cấp phát động sau khởi tạo, ép kiểu C và biến chưa khởi tạo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung `ActiveObject<EventVariant>` kết hợp máy trạng thái phân cấp `HSM` `active_object_framework.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung `ActiveObject<EventVariant>` kết hợp máy trạng thái phân cấp `HSM` `active_object_framework.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Các tác vụ chỉ giao tiếp bằng thông điệp bất đồng bộ định kiểu `std::variant` nên không bao giờ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Mẫu Kiến Trúc Vàng Cho Hệ Thống Nhúng Lớn — `Active Object (Actor Model)`: Mỗi Ngoại Vi/Phân Hệ Sở Hữu Riêng 1 Tác Vụ + 1 Hàng Đợi Sự Kiện, Xóa Bỏ 95% Khóa `Mutex` Chéo!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Các tác vụ chỉ giao tiếp bằng thông điệp bất đồng bộ định kiểu `std::variant` nên không bao giờ khóa chết lẫn nhau!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung `ActiveObject<EventVariant>` kết hợp máy trạng thái phân cấp `HSM` `active_object_framework.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung `ActiveObject<EventVariant>` kết hợp máy trạng thái phân cấp `HSM` `active_object_framework.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day23 #active_object_embedded #hierarchical_state_machine

---

## Day 24 — Quy Chuẩn Mã An Toàn Sinh Mạng `MISRA C++:2023 / AUTOSAR` (Ô Tô, Hàng Không, Thiết Bị Y Tế) & Vùng Chứa Dung Lượng Tĩnh Kiểu `ETL (FixedVector, FixedMap, FixedString)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Lập lịch thời gian thực cứng vs mềm, FreeRTOS cấp phát tĩnh 100% (xTaskCreateStatic), Đóng gói RAII, Chống đảo ngược ưu tiên (Priority Inheritance), Mẫu Active Object, MISRA C++:2023 & Thư viện ETL | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình bộ quy tắc `clang-tidy` tự động chặn đệ quy, cấp phát động sau khởi tạo, ép kiểu C và biến chưa khởi tạo
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Lý Thuyết Lập Lịch Thời Gian Thực Cứng (`Hard Real-Time`): Thời Hạn `Deadline`, Độ Trễ Lệch Nhịp `Jitter`, Phân Tích Khả Lập Lịch Đơn Điệu Tần Số (`Rate Monotonic Scheduling — RMS`)!): Gán độ ưu tiên cao nhất cho tác vụ có chu kỳ ngắn nhất (`1kHz > 200Hz > 50Hz`) chứ không gán cảm tín; Day 21 (Kiến Trúc `FreeRTOS` Cấp Phát Tĩnh Tuyệt Đối (`configSUPPORT_STATIC_ALLOCATION = 1`, `configSUPPORT_DYNAMIC_ALLOCATION = 0`) Bọc Trong Lớp Bản Mẫu `StaticTask<StackWords>` C++!): Biết chính xác ngay lúc biên dịch thiết bị tiêu thụ bao nhiêu byte RAM cho từng tác vụ mà không bao ; Day 22 (Giao Tiếp Liên Tác Vụ Trong `RTOS`: Hàng Đợi Sao Chép Giá Trị Nhỏ, Thông Báo Trực Tiếp Nhẹ Gấp 2 Lần (`Task Notifications`) & `Mutex` Có Kế Thừa Độ Ưu Tiên (`Priority Inheritance`)!): Phân biệt rõ trong RTOS: `Binary Semaphore` dùng để báo hiệu từ Ngắt `ISR`, còn `Mutex` (có Priority; Day 23 (Mẫu Kiến Trúc Vàng Cho Hệ Thống Nhúng Lớn — `Active Object (Actor Model)`: Mỗi Ngoại Vi/Phân Hệ Sở Hữu Riêng 1 Tác Vụ + 1 Hàng Đợi Sự Kiện, Xóa Bỏ 95% Khóa `Mutex` Chéo!): Các tác vụ chỉ giao tiếp bằng thông điệp bất đồng bộ định kiểu `std::variant` nên không bao giờ khóa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Xử Lý Tín Hiệu Số Thời Gian Thực Bằng Toán Dấu Phẩy Tĩnh `Q15 / Q31 Fixed-Point` & Bộ Lọc Thông Thấp `IIR Butterworth / Moving Average` Cho Vi Điều Khiển Không Có `FPU`! (Khử nhiễu rung cơ khí cao tần trên tín hiệu cảm biến dòng điện và gia tốc chỉ trong vài chục chu kỳ CPU)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện vùng chứa dung lượng cố định tuân thủ kỷ luật `MISRA C++` `misra_fixed_containers.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện vùng chứa dung lượng cố định tuân thủ kỷ luật `MISRA C++` `misra_fixed_containers.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình bộ quy tắc `clang-tidy` tự động chặn đệ quy, cấp phát động sau khởi tạo, ép kiểu C và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Chuẩn Mã An Toàn Sinh Mạng `MISRA C++:2023 / AUTOSAR` (Ô Tô, Hàng Không, Thiết Bị Y Tế) & Vùng Chứa Dung Lượng Tĩnh Kiểu `ETL (FixedVector, FixedMap, FixedString)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình bộ quy tắc `clang-tidy` tự động chặn đệ quy, cấp phát động sau khởi tạo, ép kiểu C và biến chưa khởi tạo
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện vùng chứa dung lượng cố định tuân thủ kỷ luật `MISRA C++` `misra_fixed_containers.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện vùng chứa dung lượng cố định tuân thủ kỷ luật `MISRA C++` `misra_fixed_containers.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day24 #misra_cpp_2023_rules #embedded_template_library

---

## Day 25 — Xử Lý Tín Hiệu Số Thời Gian Thực Bằng Toán Dấu Phẩy Tĩnh `Q15 / Q31 Fixed-Point` & Bộ Lọc Thông Thấp `IIR Butterworth / Moving Average` Cho Vi Điều Khiển Không Có `FPU`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Lập lịch thời gian thực cứng vs mềm, FreeRTOS cấp phát tĩnh 100% (xTaskCreateStatic), Đóng gói RAII, Chống đảo ngược ưu tiên (Priority Inheritance), Mẫu Active Object, MISRA C++:2023 & Thư viện ETL | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khử nhiễu rung cơ khí cao tần trên tín hiệu cảm biến dòng điện và gia tốc chỉ trong vài chục chu kỳ CPU
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Kiến Trúc `FreeRTOS` Cấp Phát Tĩnh Tuyệt Đối (`configSUPPORT_STATIC_ALLOCATION = 1`, `configSUPPORT_DYNAMIC_ALLOCATION = 0`) Bọc Trong Lớp Bản Mẫu `StaticTask<StackWords>` C++!): Biết chính xác ngay lúc biên dịch thiết bị tiêu thụ bao nhiêu byte RAM cho từng tác vụ mà không bao ; Day 22 (Giao Tiếp Liên Tác Vụ Trong `RTOS`: Hàng Đợi Sao Chép Giá Trị Nhỏ, Thông Báo Trực Tiếp Nhẹ Gấp 2 Lần (`Task Notifications`) & `Mutex` Có Kế Thừa Độ Ưu Tiên (`Priority Inheritance`)!): Phân biệt rõ trong RTOS: `Binary Semaphore` dùng để báo hiệu từ Ngắt `ISR`, còn `Mutex` (có Priority; Day 23 (Mẫu Kiến Trúc Vàng Cho Hệ Thống Nhúng Lớn — `Active Object (Actor Model)`: Mỗi Ngoại Vi/Phân Hệ Sở Hữu Riêng 1 Tác Vụ + 1 Hàng Đợi Sự Kiện, Xóa Bỏ 95% Khóa `Mutex` Chéo!): Các tác vụ chỉ giao tiếp bằng thông điệp bất đồng bộ định kiểu `std::variant` nên không bao giờ khóa; Day 24 (Quy Chuẩn Mã An Toàn Sinh Mạng `MISRA C++:2023 / AUTOSAR` (Ô Tô, Hàng Không, Thiết Bị Y Tế) & Vùng Chứa Dung Lượng Tĩnh Kiểu `ETL (FixedVector, FixedMap, FixedString)`): Cấu hình bộ quy tắc `clang-tidy` tự động chặn đệ quy, cấp phát động sau khởi tạo, ép kiểu C và biến 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Cài Đặt Bộ Điều Khiển `PID` Công Nghiệp Chuẩn Mực: Chống Bão Hòa Khâu Tích Phân (`Clamping Anti-Windup`), Đạo Hàm Trên Biến Đo (Chống Giật `Derivative Kick`), Chuyển Chế Độ Mượt `Bumpless` & Cascade PID! (Không viết công thức sách giáo khoa ngây thơ làm vọt lố động cơ khi mục tiêu nhảy bậc!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện số dấu phẩy tĩnh có bão hòa (`Saturating Fixed-Point`) và bộ lọc số `IIR` `fixed_point_dsp_iir.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện số dấu phẩy tĩnh có bão hòa (`Saturating Fixed-Point`) và bộ lọc số `IIR` `fixed_point_dsp_iir.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khử nhiễu rung cơ khí cao tần trên tín hiệu cảm biến dòng điện và gia tốc chỉ trong vài chục ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Tín Hiệu Số Thời Gian Thực Bằng Toán Dấu Phẩy Tĩnh `Q15 / Q31 Fixed-Point` & Bộ Lọc Thông Thấp `IIR Butterworth / Moving Average` Cho Vi Điều Khiển Không Có `FPU`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khử nhiễu rung cơ khí cao tần trên tín hiệu cảm biến dòng điện và gia tốc chỉ trong vài chục chu kỳ CPU
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện số dấu phẩy tĩnh có bão hòa (`Saturating Fixed-Point`) và bộ lọc số `IIR` `fixed_point_dsp_iir.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện số dấu phẩy tĩnh có bão hòa (`Saturating Fixed-Point`) và bộ lọc số `IIR` `fixed_point_dsp_iir.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day25 #saturating_fixed_point_q31 #biquad_iir_digital_filter

---

## Day 26 — Cài Đặt Bộ Điều Khiển `PID` Công Nghiệp Chuẩn Mực: Chống Bão Hòa Khâu Tích Phân (`Clamping Anti-Windup`), Đạo Hàm Trên Biến Đo (Chống Giật `Derivative Kick`), Chuyển Chế Độ Mượt `Bumpless` & Cascade PID!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Lập lịch thời gian thực cứng vs mềm, FreeRTOS cấp phát tĩnh 100% (xTaskCreateStatic), Đóng gói RAII, Chống đảo ngược ưu tiên (Priority Inheritance), Mẫu Active Object, MISRA C++:2023 & Thư viện ETL | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không viết công thức sách giáo khoa ngây thơ làm vọt lố động cơ khi mục tiêu nhảy bậc!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Giao Tiếp Liên Tác Vụ Trong `RTOS`: Hàng Đợi Sao Chép Giá Trị Nhỏ, Thông Báo Trực Tiếp Nhẹ Gấp 2 Lần (`Task Notifications`) & `Mutex` Có Kế Thừa Độ Ưu Tiên (`Priority Inheritance`)!): Phân biệt rõ trong RTOS: `Binary Semaphore` dùng để báo hiệu từ Ngắt `ISR`, còn `Mutex` (có Priority; Day 23 (Mẫu Kiến Trúc Vàng Cho Hệ Thống Nhúng Lớn — `Active Object (Actor Model)`: Mỗi Ngoại Vi/Phân Hệ Sở Hữu Riêng 1 Tác Vụ + 1 Hàng Đợi Sự Kiện, Xóa Bỏ 95% Khóa `Mutex` Chéo!): Các tác vụ chỉ giao tiếp bằng thông điệp bất đồng bộ định kiểu `std::variant` nên không bao giờ khóa; Day 24 (Quy Chuẩn Mã An Toàn Sinh Mạng `MISRA C++:2023 / AUTOSAR` (Ô Tô, Hàng Không, Thiết Bị Y Tế) & Vùng Chứa Dung Lượng Tĩnh Kiểu `ETL (FixedVector, FixedMap, FixedString)`): Cấu hình bộ quy tắc `clang-tidy` tự động chặn đệ quy, cấp phát động sau khởi tạo, ép kiểu C và biến ; Day 25 (Xử Lý Tín Hiệu Số Thời Gian Thực Bằng Toán Dấu Phẩy Tĩnh `Q15 / Q31 Fixed-Point` & Bộ Lọc Thông Thấp `IIR Butterworth / Moving Average` Cho Vi Điều Khiển Không Có `FPU`!): Khử nhiễu rung cơ khí cao tần trên tín hiệu cảm biến dòng điện và gia tốc chỉ trong vài chục chu kỳ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Hợp Nhất Đa Cảm Biến Quán Tính (`Sensor Fusion`): Bộ Lọc Bù (`Complementary Filter`) & Bộ Lọc `Extended Kalman Filter (EKF)` Ước Lượng Góc Nghiêng / Vận Tốc Từ `Gyroscope + Accelerometer + GPS`! (Loại bỏ cả nhiễu rung ngắn hạn của gia tốc kế lẫn độ trôi tích lũy dài hạn (`Drift`) của con quay hồi chuyển bằng đại số)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện `IndustrialPID` kèm mô phỏng vật lý động cơ DC có tải nhiễu xuất đồ thị đáp ứng `industrial_pid_sim.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện `IndustrialPID` kèm mô phỏng vật lý động cơ DC có tải nhiễu xuất đồ thị đáp ứng `industrial_pid_sim.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không viết công thức sách giáo khoa ngây thơ làm vọt lố động cơ khi mục tiêu nhảy bậc!
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cài Đặt Bộ Điều Khiển `PID` Công Nghiệp Chuẩn Mực: Chống Bão Hòa Khâu Tích Phân (`Clamping Anti-Windup`), Đạo Hàm Trên Biến Đo (Chống Giật `Derivative Kick`), Chuyển Chế Độ Mượt `Bumpless` & Cascade PID!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không viết công thức sách giáo khoa ngây thơ làm vọt lố động cơ khi mục tiêu nhảy bậc!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện `IndustrialPID` kèm mô phỏng vật lý động cơ DC có tải nhiễu xuất đồ thị đáp ứng `industrial_pid_sim.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện `IndustrialPID` kèm mô phỏng vật lý động cơ DC có tải nhiễu xuất đồ thị đáp ứng `industrial_pid_sim.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day26 #pid_anti_windup_clamping #derivative_on_measurement

---

## Day 27 — Hợp Nhất Đa Cảm Biến Quán Tính (`Sensor Fusion`): Bộ Lọc Bù (`Complementary Filter`) & Bộ Lọc `Extended Kalman Filter (EKF)` Ước Lượng Góc Nghiêng / Vận Tốc Từ `Gyroscope + Accelerometer + GPS`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Lập lịch thời gian thực cứng vs mềm, FreeRTOS cấp phát tĩnh 100% (xTaskCreateStatic), Đóng gói RAII, Chống đảo ngược ưu tiên (Priority Inheritance), Mẫu Active Object, MISRA C++:2023 & Thư viện ETL | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Loại bỏ cả nhiễu rung ngắn hạn của gia tốc kế lẫn độ trôi tích lũy dài hạn (`Drift`) của con quay hồi chuyển bằng đại số ma trận kích thước tĩnh!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Mẫu Kiến Trúc Vàng Cho Hệ Thống Nhúng Lớn — `Active Object (Actor Model)`: Mỗi Ngoại Vi/Phân Hệ Sở Hữu Riêng 1 Tác Vụ + 1 Hàng Đợi Sự Kiện, Xóa Bỏ 95% Khóa `Mutex` Chéo!): Các tác vụ chỉ giao tiếp bằng thông điệp bất đồng bộ định kiểu `std::variant` nên không bao giờ khóa; Day 24 (Quy Chuẩn Mã An Toàn Sinh Mạng `MISRA C++:2023 / AUTOSAR` (Ô Tô, Hàng Không, Thiết Bị Y Tế) & Vùng Chứa Dung Lượng Tĩnh Kiểu `ETL (FixedVector, FixedMap, FixedString)`): Cấu hình bộ quy tắc `clang-tidy` tự động chặn đệ quy, cấp phát động sau khởi tạo, ép kiểu C và biến ; Day 25 (Xử Lý Tín Hiệu Số Thời Gian Thực Bằng Toán Dấu Phẩy Tĩnh `Q15 / Q31 Fixed-Point` & Bộ Lọc Thông Thấp `IIR Butterworth / Moving Average` Cho Vi Điều Khiển Không Có `FPU`!): Khử nhiễu rung cơ khí cao tần trên tín hiệu cảm biến dòng điện và gia tốc chỉ trong vài chục chu kỳ ; Day 26 (Cài Đặt Bộ Điều Khiển `PID` Công Nghiệp Chuẩn Mực: Chống Bão Hòa Khâu Tích Phân (`Clamping Anti-Windup`), Đạo Hàm Trên Biến Đo (Chống Giật `Derivative Kick`), Chuyển Chế Độ Mượt `Bumpless` & Cascade PID!): Không viết công thức sách giáo khoa ngây thơ làm vọt lố động cơ khi mục tiêu nhảy bậc!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Ôn Tập Đầu Chương 2: Kiểm Tra Phối Hợp `FreeRTOS Tĩnh`, Mẫu `Active Object`, Vùng Chứa `MISRA`, Bộ Lọc `Kalman` & Điều Khiển Cascade PID (Chứng minh chu kỳ điều khiển `1kHz` giữ độ lệch nhịp dưới 10 micro-giây trong môi trường mô phỏng đa tác vụ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ ước lượng tư thế `Kalman1D / AttitudeEKF` dùng ma trận tĩnh không cấp phát `attitude_kalman_filter.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ ước lượng tư thế `Kalman1D / AttitudeEKF` dùng ma trận tĩnh không cấp phát `attitude_kalman_filter.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Loại bỏ cả nhiễu rung ngắn hạn của gia tốc kế lẫn độ trôi tích lũy dài hạn (`Drift`) của con qu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hợp Nhất Đa Cảm Biến Quán Tính (`Sensor Fusion`): Bộ Lọc Bù (`Complementary Filter`) & Bộ Lọc `Extended Kalman Filter (EKF)` Ước Lượng Góc Nghiêng / Vận Tốc Từ `Gyroscope + Accelerometer + GPS`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ cả nhiễu rung ngắn hạn của gia tốc kế lẫn độ trôi tích lũy dài hạn (`Drift`) của con quay hồi chuyển bằng đại số ma trận kích thước tĩnh!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ ước lượng tư thế `Kalman1D / AttitudeEKF` dùng ma trận tĩnh không cấp phát `attitude_kalman_filter.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ ước lượng tư thế `Kalman1D / AttitudeEKF` dùng ma trận tĩnh không cấp phát `attitude_kalman_filter.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day27 #kalman_filter_embedded #imu_gyro_drift_fusion

---

## Day 28 — Ôn Tập Đầu Chương 2: Kiểm Tra Phối Hợp `FreeRTOS Tĩnh`, Mẫu `Active Object`, Vùng Chứa `MISRA`, Bộ Lọc `Kalman` & Điều Khiển Cascade PID
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Lập lịch thời gian thực cứng vs mềm, FreeRTOS cấp phát tĩnh 100% (xTaskCreateStatic), Đóng gói RAII, Chống đảo ngược ưu tiên (Priority Inheritance), Mẫu Active Object, MISRA C++:2023 & Thư viện ETL | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh chu kỳ điều khiển `1kHz` giữ độ lệch nhịp dưới 10 micro-giây trong môi trường mô phỏng đa tác vụ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Quy Chuẩn Mã An Toàn Sinh Mạng `MISRA C++:2023 / AUTOSAR` (Ô Tô, Hàng Không, Thiết Bị Y Tế) & Vùng Chứa Dung Lượng Tĩnh Kiểu `ETL (FixedVector, FixedMap, FixedString)`): Cấu hình bộ quy tắc `clang-tidy` tự động chặn đệ quy, cấp phát động sau khởi tạo, ép kiểu C và biến ; Day 25 (Xử Lý Tín Hiệu Số Thời Gian Thực Bằng Toán Dấu Phẩy Tĩnh `Q15 / Q31 Fixed-Point` & Bộ Lọc Thông Thấp `IIR Butterworth / Moving Average` Cho Vi Điều Khiển Không Có `FPU`!): Khử nhiễu rung cơ khí cao tần trên tín hiệu cảm biến dòng điện và gia tốc chỉ trong vài chục chu kỳ ; Day 26 (Cài Đặt Bộ Điều Khiển `PID` Công Nghiệp Chuẩn Mực: Chống Bão Hòa Khâu Tích Phân (`Clamping Anti-Windup`), Đạo Hàm Trên Biến Đo (Chống Giật `Derivative Kick`), Chuyển Chế Độ Mượt `Bumpless` & Cascade PID!): Không viết công thức sách giáo khoa ngây thơ làm vọt lố động cơ khi mục tiêu nhảy bậc!; Day 27 (Hợp Nhất Đa Cảm Biến Quán Tính (`Sensor Fusion`): Bộ Lọc Bù (`Complementary Filter`) & Bộ Lọc `Extended Kalman Filter (EKF)` Ước Lượng Góc Nghiêng / Vận Tốc Từ `Gyroscope + Accelerometer + GPS`!): Loại bỏ cả nhiễu rung ngắn hạn của gia tốc kế lẫn độ trôi tích lũy dài hạn (`Drift`) của con quay hồ
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bàn thử nghiệm cân bằng con lắc ngược mô phỏng thời gian thực `u03_inverted_pendulum_rtos/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bàn thử nghiệm cân bằng con lắc ngược mô phỏng thời gian thực `u03_inverted_pendulum_rtos/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh chu kỳ điều khiển `1kHz` giữ độ lệch nhịp dưới 10 micro-giây trong môi trường mô phỏ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Đầu Chương 2: Kiểm Tra Phối Hợp `FreeRTOS Tĩnh`, Mẫu `Active Object`, Vùng Chứa `MISRA`, Bộ Lọc `Kalman` & Điều Khiển Cascade PID
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh chu kỳ điều khiển `1kHz` giữ độ lệch nhịp dưới 10 micro-giây trong môi trường mô phỏng đa tác vụ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bàn thử nghiệm cân bằng con lắc ngược mô phỏng thời gian thực `u03_inverted_pendulum_rtos/`
- Sản phẩm đầu ra tự kiểm chứng: Bàn thử nghiệm cân bằng con lắc ngược mô phỏng thời gian thực `u03_inverted_pendulum_rtos/`

**Tags:** #cpp4_embedded_rtos_robotics #day28 #review #static_rtos_active_object #kalman_pid_realtime

---

## Day 29 — Thiết Kế `Dual-Bank A/B OTA Bootloader` Chịu Lỗi Rút Điện Giữa Chừng: Tiêu Đề Ảnh Firmware (`Magic, Version, Size, SHA-256`), Cờ Thử Nghiệm `Pending_Verify` & Tự Quay Lui Về Bản Cũ Nếu Treo!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quy tắc bất khả xâm phạm của thiết bị IoT/Xe điện: Dù rớt mạng hay sập nguồn ở bất kỳ mili-giây nào khi đang cập nhật, thiết bị vẫn luôn khởi động sống dậy!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Tối Ưu Hóa Cập Nhật Qua Mạng Băng Thông Hẹp (`NB-IoT / LoRa / CAN`): Bản Vá Sai Khác Nhị Phân (`Binary Delta Patch`) & Khái Niệm Khởi Động Bảo Mật Xác Thực Chữ Ký Bất Đối Xứng `Ed25519` (Chỉ truyền 8KB phần mã thay đổi thay vì truyền lại toàn bộ 512KB firmware và chặn đứng nạp firmware giả mạo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình trình nạp khởi động 2 ngân hàng nhớ và công cụ đóng gói ảnh cập nhật `ab_ota_bootloader/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình trình nạp khởi động 2 ngân hàng nhớ và công cụ đóng gói ảnh cập nhật `ab_ota_bootloader/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quy tắc bất khả xâm phạm của thiết bị IoT/Xe điện: Dù rớt mạng hay sập nguồn ở bất kỳ mili-giây
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế `Dual-Bank A/B OTA Bootloader` Chịu Lỗi Rút Điện Giữa Chừng: Tiêu Đề Ảnh Firmware (`Magic, Version, Size, SHA-256`), Cờ Thử Nghiệm `Pending_Verify` & Tự Quay Lui Về Bản Cũ Nếu Treo!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy tắc bất khả xâm phạm của thiết bị IoT/Xe điện: Dù rớt mạng hay sập nguồn ở bất kỳ mili-giây nào khi đang cập nhật, thiết bị vẫn luôn khởi động sống dậy!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình trình nạp khởi động 2 ngân hàng nhớ và công cụ đóng gói ảnh cập nhật `ab_ota_bootloader/`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình trình nạp khởi động 2 ngân hàng nhớ và công cụ đóng gói ảnh cập nhật `ab_ota_bootloader/`

**Tags:** #cpp4_embedded_rtos_robotics #day29 #dual_bank_ota_rollback #sha256_firmware_header

---

## Day 30 — Tối Ưu Hóa Cập Nhật Qua Mạng Băng Thông Hẹp (`NB-IoT / LoRa / CAN`): Bản Vá Sai Khác Nhị Phân (`Binary Delta Patch`) & Khái Niệm Khởi Động Bảo Mật Xác Thực Chữ Ký Bất Đối Xứng `Ed25519`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ truyền 8KB phần mã thay đổi thay vì truyền lại toàn bộ 512KB firmware và chặn đứng nạp firmware giả mạo
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Thiết Kế `Dual-Bank A/B OTA Bootloader` Chịu Lỗi Rút Điện Giữa Chừng: Tiêu Đề Ảnh Firmware (`Magic, Version, Size, SHA-256`), Cờ Thử Nghiệm `Pending_Verify` & Tự Quay Lui Về Bản Cũ Nếu Treo!): Quy tắc bất khả xâm phạm của thiết bị IoT/Xe điện: Dù rớt mạng hay sập nguồn ở bất kỳ mili-giây nào 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Hệ Thống Hộp Đen Ghi Nhận Sự Cố & Đo Xa Nhị Phân (`Compact Binary Telemetry & Post-Mortem Crash Dump`): Ghi Ngầm Ngữ Cảnh Thanh Ghi Khi Xảy Ra `HardFault` Vào Vùng RAM `.noinit` Sống Qua Khởi Động Lại! (Khi thiết bị ngoài thực địa tự khởi động lại do lỗi hiếm gặp, ngay lần bật lên tiếp theo nó gửi về chính xác địa chỉ dòn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ tạo/áp bản vá nhị phân luồng nhỏ tốn dưới 4KB RAM `tiny_delta_patcher.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ tạo/áp bản vá nhị phân luồng nhỏ tốn dưới 4KB RAM `tiny_delta_patcher.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ truyền 8KB phần mã thay đổi thay vì truyền lại toàn bộ 512KB firmware và chặn đứng nạp firm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tối Ưu Hóa Cập Nhật Qua Mạng Băng Thông Hẹp (`NB-IoT / LoRa / CAN`): Bản Vá Sai Khác Nhị Phân (`Binary Delta Patch`) & Khái Niệm Khởi Động Bảo Mật Xác Thực Chữ Ký Bất Đối Xứng `Ed25519`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ truyền 8KB phần mã thay đổi thay vì truyền lại toàn bộ 512KB firmware và chặn đứng nạp firmware giả mạo
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ tạo/áp bản vá nhị phân luồng nhỏ tốn dưới 4KB RAM `tiny_delta_patcher.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ tạo/áp bản vá nhị phân luồng nhỏ tốn dưới 4KB RAM `tiny_delta_patcher.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day30 #binary_delta_ota_update #ed25519_secure_boot_verify

---

## Day 31 — Hệ Thống Hộp Đen Ghi Nhận Sự Cố & Đo Xa Nhị Phân (`Compact Binary Telemetry & Post-Mortem Crash Dump`): Ghi Ngầm Ngữ Cảnh Thanh Ghi Khi Xảy Ra `HardFault` Vào Vùng RAM `.noinit` Sống Qua Khởi Động Lại!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi thiết bị ngoài thực địa tự khởi động lại do lỗi hiếm gặp, ngay lần bật lên tiếp theo nó gửi về chính xác địa chỉ dòng code `PC / LR` gây lỗi!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Thiết Kế `Dual-Bank A/B OTA Bootloader` Chịu Lỗi Rút Điện Giữa Chừng: Tiêu Đề Ảnh Firmware (`Magic, Version, Size, SHA-256`), Cờ Thử Nghiệm `Pending_Verify` & Tự Quay Lui Về Bản Cũ Nếu Treo!): Quy tắc bất khả xâm phạm của thiết bị IoT/Xe điện: Dù rớt mạng hay sập nguồn ở bất kỳ mili-giây nào ; Day 30 (Tối Ưu Hóa Cập Nhật Qua Mạng Băng Thông Hẹp (`NB-IoT / LoRa / CAN`): Bản Vá Sai Khác Nhị Phân (`Binary Delta Patch`) & Khái Niệm Khởi Động Bảo Mật Xác Thực Chữ Ký Bất Đối Xứng `Ed25519`): Chỉ truyền 8KB phần mã thay đổi thay vì truyền lại toàn bộ 512KB firmware và chặn đứng nạp firmware 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Kiến Trúc Phần Mềm Robot Tự Hành Chuẩn Công Nghiệp `ROS 2 (C++ rclcpp)` & Mạng Phân Tán `DDS`: `Nodes, Topics, Services, Actions` & Cấu Hình Chất Lượng Dịch Vụ `QoS (SensorData Best-Effort vs Reliable)`! (Hiểu vì sao luồng ảnh Camera/LiDAR phải đặt `Best-Effort KeepLast(1)` tránh trễ dồn cục, còn lệnh Dừng khẩn cấp bắt buộc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun bắt ngữ cảnh lỗi vào vùng `.noinit` và nhật ký nhị phân nén `blackbox_crash_recorder.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun bắt ngữ cảnh lỗi vào vùng `.noinit` và nhật ký nhị phân nén `blackbox_crash_recorder.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi thiết bị ngoài thực địa tự khởi động lại do lỗi hiếm gặp, ngay lần bật lên tiếp theo nó gửi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Thống Hộp Đen Ghi Nhận Sự Cố & Đo Xa Nhị Phân (`Compact Binary Telemetry & Post-Mortem Crash Dump`): Ghi Ngầm Ngữ Cảnh Thanh Ghi Khi Xảy Ra `HardFault` Vào Vùng RAM `.noinit` Sống Qua Khởi Động Lại!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi thiết bị ngoài thực địa tự khởi động lại do lỗi hiếm gặp, ngay lần bật lên tiếp theo nó gửi về chính xác địa chỉ dòng code `PC / LR` gây lỗi!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun bắt ngữ cảnh lỗi vào vùng `.noinit` và nhật ký nhị phân nén `blackbox_crash_recorder.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun bắt ngữ cảnh lỗi vào vùng `.noinit` và nhật ký nhị phân nén `blackbox_crash_recorder.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day31 #noinit_ram_crash_dump #compact_binary_telemetry

---

## Day 32 — Kiến Trúc Phần Mềm Robot Tự Hành Chuẩn Công Nghiệp `ROS 2 (C++ rclcpp)` & Mạng Phân Tán `DDS`: `Nodes, Topics, Services, Actions` & Cấu Hình Chất Lượng Dịch Vụ `QoS (SensorData Best-Effort vs Reliable)`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu vì sao luồng ảnh Camera/LiDAR phải đặt `Best-Effort KeepLast(1)` tránh trễ dồn cục, còn lệnh Dừng khẩn cấp bắt buộc `Reliable`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Thiết Kế `Dual-Bank A/B OTA Bootloader` Chịu Lỗi Rút Điện Giữa Chừng: Tiêu Đề Ảnh Firmware (`Magic, Version, Size, SHA-256`), Cờ Thử Nghiệm `Pending_Verify` & Tự Quay Lui Về Bản Cũ Nếu Treo!): Quy tắc bất khả xâm phạm của thiết bị IoT/Xe điện: Dù rớt mạng hay sập nguồn ở bất kỳ mili-giây nào ; Day 30 (Tối Ưu Hóa Cập Nhật Qua Mạng Băng Thông Hẹp (`NB-IoT / LoRa / CAN`): Bản Vá Sai Khác Nhị Phân (`Binary Delta Patch`) & Khái Niệm Khởi Động Bảo Mật Xác Thực Chữ Ký Bất Đối Xứng `Ed25519`): Chỉ truyền 8KB phần mã thay đổi thay vì truyền lại toàn bộ 512KB firmware và chặn đứng nạp firmware ; Day 31 (Hệ Thống Hộp Đen Ghi Nhận Sự Cố & Đo Xa Nhị Phân (`Compact Binary Telemetry & Post-Mortem Crash Dump`): Ghi Ngầm Ngữ Cảnh Thanh Ghi Khi Xảy Ra `HardFault` Vào Vùng RAM `.noinit` Sống Qua Khởi Động Lại!): Khi thiết bị ngoài thực địa tự khởi động lại do lỗi hiếm gặp, ngay lần bật lên tiếp theo nó gửi về c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Quản Lý Vòng Đời Tất Định Cho Robot An Toàn Với `ROS 2 Managed Lifecycle Nodes` (`Unconfigured → Inactive → Active → Finalized`) & Truyền Thông Điệp Không Sao Chép `Loaned Messages (Iceoryx Shared Memory)`! (Truyền đám mây điểm `3D LiDAR PointCloud` hàng MB giữa các Node trong vài micro-giây không tốn 1 lần chép RAM)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung mô phỏng mẫu kiến trúc `Pub/Sub + QoS` kiểu `ROS 2 rclcpp` chạy độc lập `ros2_style_node_bus.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung mô phỏng mẫu kiến trúc `Pub/Sub + QoS` kiểu `ROS 2 rclcpp` chạy độc lập `ros2_style_node_bus.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu vì sao luồng ảnh Camera/LiDAR phải đặt `Best-Effort KeepLast(1)` tránh trễ dồn cục, còn lệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Phần Mềm Robot Tự Hành Chuẩn Công Nghiệp `ROS 2 (C++ rclcpp)` & Mạng Phân Tán `DDS`: `Nodes, Topics, Services, Actions` & Cấu Hình Chất Lượng Dịch Vụ `QoS (SensorData Best-Effort vs Reliable)`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao luồng ảnh Camera/LiDAR phải đặt `Best-Effort KeepLast(1)` tránh trễ dồn cục, còn lệnh Dừng khẩn cấp bắt buộc `Reliable`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung mô phỏng mẫu kiến trúc `Pub/Sub + QoS` kiểu `ROS 2 rclcpp` chạy độc lập `ros2_style_node_bus.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung mô phỏng mẫu kiến trúc `Pub/Sub + QoS` kiểu `ROS 2 rclcpp` chạy độc lập `ros2_style_node_bus.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day32 #ros2_rclcpp_dds_qos #sensor_vs_command_qos

---

## Day 33 — Quản Lý Vòng Đời Tất Định Cho Robot An Toàn Với `ROS 2 Managed Lifecycle Nodes` (`Unconfigured → Inactive → Active → Finalized`) & Truyền Thông Điệp Không Sao Chép `Loaned Messages (Iceoryx Shared Memory)`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Truyền đám mây điểm `3D LiDAR PointCloud` hàng MB giữa các Node trong vài micro-giây không tốn 1 lần chép RAM
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Thiết Kế `Dual-Bank A/B OTA Bootloader` Chịu Lỗi Rút Điện Giữa Chừng: Tiêu Đề Ảnh Firmware (`Magic, Version, Size, SHA-256`), Cờ Thử Nghiệm `Pending_Verify` & Tự Quay Lui Về Bản Cũ Nếu Treo!): Quy tắc bất khả xâm phạm của thiết bị IoT/Xe điện: Dù rớt mạng hay sập nguồn ở bất kỳ mili-giây nào ; Day 30 (Tối Ưu Hóa Cập Nhật Qua Mạng Băng Thông Hẹp (`NB-IoT / LoRa / CAN`): Bản Vá Sai Khác Nhị Phân (`Binary Delta Patch`) & Khái Niệm Khởi Động Bảo Mật Xác Thực Chữ Ký Bất Đối Xứng `Ed25519`): Chỉ truyền 8KB phần mã thay đổi thay vì truyền lại toàn bộ 512KB firmware và chặn đứng nạp firmware ; Day 31 (Hệ Thống Hộp Đen Ghi Nhận Sự Cố & Đo Xa Nhị Phân (`Compact Binary Telemetry & Post-Mortem Crash Dump`): Ghi Ngầm Ngữ Cảnh Thanh Ghi Khi Xảy Ra `HardFault` Vào Vùng RAM `.noinit` Sống Qua Khởi Động Lại!): Khi thiết bị ngoài thực địa tự khởi động lại do lỗi hiếm gặp, ngay lần bật lên tiếp theo nó gửi về c; Day 32 (Kiến Trúc Phần Mềm Robot Tự Hành Chuẩn Công Nghiệp `ROS 2 (C++ rclcpp)` & Mạng Phân Tán `DDS`: `Nodes, Topics, Services, Actions` & Cấu Hình Chất Lượng Dịch Vụ `QoS (SensorData Best-Effort vs Reliable)`!): Hiểu vì sao luồng ảnh Camera/LiDAR phải đặt `Best-Effort KeepLast(1)` tránh trễ dồn cục, còn lệnh Dừ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Cây Hệ Quy Chiếu Không Gian Robot `TF2 Transform Tree` (`map → odom → base_link → camera_link`), Động Học Thuận/Ngược Xe Vi Sai (`Differential Drive Kinematics`) & Quỹ Đạo Mượt `Trapezoidal Velocity Profile`! (Giới hạn gia tốc và độ giật (`Jerk/Accel Limiting`) để cơ khí robot tăng giảm tốc êm ái không trượt bánh hay gãy hộp số)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thiết kế `LifecycleNode` quản lý trạng thái kích hoạt phần cứng robot an toàn `managed_lifecycle_node.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thiết kế `LifecycleNode` quản lý trạng thái kích hoạt phần cứng robot an toàn `managed_lifecycle_node.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Truyền đám mây điểm `3D LiDAR PointCloud` hàng MB giữa các Node trong vài micro-giây không tốn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Vòng Đời Tất Định Cho Robot An Toàn Với `ROS 2 Managed Lifecycle Nodes` (`Unconfigured → Inactive → Active → Finalized`) & Truyền Thông Điệp Không Sao Chép `Loaned Messages (Iceoryx Shared Memory)`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền đám mây điểm `3D LiDAR PointCloud` hàng MB giữa các Node trong vài micro-giây không tốn 1 lần chép RAM
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thiết kế `LifecycleNode` quản lý trạng thái kích hoạt phần cứng robot an toàn `managed_lifecycle_node.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thiết kế `LifecycleNode` quản lý trạng thái kích hoạt phần cứng robot an toàn `managed_lifecycle_node.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day33 #ros2_lifecycle_node_fsm #zero_copy_loaned_msg

---

## Day 34 — Cây Hệ Quy Chiếu Không Gian Robot `TF2 Transform Tree` (`map → odom → base_link → camera_link`), Động Học Thuận/Ngược Xe Vi Sai (`Differential Drive Kinematics`) & Quỹ Đạo Mượt `Trapezoidal Velocity Profile`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giới hạn gia tốc và độ giật (`Jerk/Accel Limiting`) để cơ khí robot tăng giảm tốc êm ái không trượt bánh hay gãy hộp số
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 30 (Tối Ưu Hóa Cập Nhật Qua Mạng Băng Thông Hẹp (`NB-IoT / LoRa / CAN`): Bản Vá Sai Khác Nhị Phân (`Binary Delta Patch`) & Khái Niệm Khởi Động Bảo Mật Xác Thực Chữ Ký Bất Đối Xứng `Ed25519`): Chỉ truyền 8KB phần mã thay đổi thay vì truyền lại toàn bộ 512KB firmware và chặn đứng nạp firmware ; Day 31 (Hệ Thống Hộp Đen Ghi Nhận Sự Cố & Đo Xa Nhị Phân (`Compact Binary Telemetry & Post-Mortem Crash Dump`): Ghi Ngầm Ngữ Cảnh Thanh Ghi Khi Xảy Ra `HardFault` Vào Vùng RAM `.noinit` Sống Qua Khởi Động Lại!): Khi thiết bị ngoài thực địa tự khởi động lại do lỗi hiếm gặp, ngay lần bật lên tiếp theo nó gửi về c; Day 32 (Kiến Trúc Phần Mềm Robot Tự Hành Chuẩn Công Nghiệp `ROS 2 (C++ rclcpp)` & Mạng Phân Tán `DDS`: `Nodes, Topics, Services, Actions` & Cấu Hình Chất Lượng Dịch Vụ `QoS (SensorData Best-Effort vs Reliable)`!): Hiểu vì sao luồng ảnh Camera/LiDAR phải đặt `Best-Effort KeepLast(1)` tránh trễ dồn cục, còn lệnh Dừ; Day 33 (Quản Lý Vòng Đời Tất Định Cho Robot An Toàn Với `ROS 2 Managed Lifecycle Nodes` (`Unconfigured → Inactive → Active → Finalized`) & Truyền Thông Điệp Không Sao Chép `Loaned Messages (Iceoryx Shared Memory)`!): Truyền đám mây điểm `3D LiDAR PointCloud` hàng MB giữa các Node trong vài micro-giây không tốn 1 lần
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Thuật Toán Tìm Đường Tránh Vật Cản Trên Lưới Chiếm Dụng `2D Occupancy Grid A*` (Dùng Vùng Chứa Tĩnh!) & Bộ Bám Quỹ Đạo Hình Học `Pure Pursuit Controller` Cho Xe Tự Hành `AMR` Nhà Máy! (Cài đặt toàn bộ thuật toán dẫn đường robot kho vận hoàn toàn bằng C++ tất định 0 cấp phát Heap trong vòng lặp điều khiển)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện động học xe tự hành và bộ tạo quỹ đạo vận tốc hình thang `diff_drive_trajectory.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện động học xe tự hành và bộ tạo quỹ đạo vận tốc hình thang `diff_drive_trajectory.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giới hạn gia tốc và độ giật (`Jerk/Accel Limiting`) để cơ khí robot tăng giảm tốc êm ái không t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cây Hệ Quy Chiếu Không Gian Robot `TF2 Transform Tree` (`map → odom → base_link → camera_link`), Động Học Thuận/Ngược Xe Vi Sai (`Differential Drive Kinematics`) & Quỹ Đạo Mượt `Trapezoidal Velocity Profile`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giới hạn gia tốc và độ giật (`Jerk/Accel Limiting`) để cơ khí robot tăng giảm tốc êm ái không trượt bánh hay gãy hộp số
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện động học xe tự hành và bộ tạo quỹ đạo vận tốc hình thang `diff_drive_trajectory.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện động học xe tự hành và bộ tạo quỹ đạo vận tốc hình thang `diff_drive_trajectory.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day34 #tf2_transform_tree_robot #trapezoidal_motion_profile

---

## Day 35 — Thuật Toán Tìm Đường Tránh Vật Cản Trên Lưới Chiếm Dụng `2D Occupancy Grid A*` (Dùng Vùng Chứa Tĩnh!) & Bộ Bám Quỹ Đạo Hình Học `Pure Pursuit Controller` Cho Xe Tự Hành `AMR` Nhà Máy!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cài đặt toàn bộ thuật toán dẫn đường robot kho vận hoàn toàn bằng C++ tất định 0 cấp phát Heap trong vòng lặp điều khiển
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Hệ Thống Hộp Đen Ghi Nhận Sự Cố & Đo Xa Nhị Phân (`Compact Binary Telemetry & Post-Mortem Crash Dump`): Ghi Ngầm Ngữ Cảnh Thanh Ghi Khi Xảy Ra `HardFault` Vào Vùng RAM `.noinit` Sống Qua Khởi Động Lại!): Khi thiết bị ngoài thực địa tự khởi động lại do lỗi hiếm gặp, ngay lần bật lên tiếp theo nó gửi về c; Day 32 (Kiến Trúc Phần Mềm Robot Tự Hành Chuẩn Công Nghiệp `ROS 2 (C++ rclcpp)` & Mạng Phân Tán `DDS`: `Nodes, Topics, Services, Actions` & Cấu Hình Chất Lượng Dịch Vụ `QoS (SensorData Best-Effort vs Reliable)`!): Hiểu vì sao luồng ảnh Camera/LiDAR phải đặt `Best-Effort KeepLast(1)` tránh trễ dồn cục, còn lệnh Dừ; Day 33 (Quản Lý Vòng Đời Tất Định Cho Robot An Toàn Với `ROS 2 Managed Lifecycle Nodes` (`Unconfigured → Inactive → Active → Finalized`) & Truyền Thông Điệp Không Sao Chép `Loaned Messages (Iceoryx Shared Memory)`!): Truyền đám mây điểm `3D LiDAR PointCloud` hàng MB giữa các Node trong vài micro-giây không tốn 1 lần; Day 34 (Cây Hệ Quy Chiếu Không Gian Robot `TF2 Transform Tree` (`map → odom → base_link → camera_link`), Động Học Thuận/Ngược Xe Vi Sai (`Differential Drive Kinematics`) & Quỹ Đạo Mượt `Trapezoidal Velocity Profile`!): Giới hạn gia tốc và độ giật (`Jerk/Accel Limiting`) để cơ khí robot tăng giảm tốc êm ái không trượt 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Kiến Trúc Giám Sát An Toàn Độc Lập Cho Robot & Máy Công Nghiệp: Phát Hiện Mất Nhịp Tim Cảm Biến (`Heartbeat Timeout`), Vùng Giảm Tốc/Dừng Khẩn Cấp `LiDAR Safety Zone` & Kênh Dừng Kép! (Tách riêng hoàn toàn mô-đun Kiểm tra An toàn khỏi mô-đun Dẫn đường thông minh để lỗi thuật toán AI không bao giờ đâm vào)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun lập kế hoạch đường đi `StaticAStar` và bộ điều khiển bám vệt `PurePursuit` `amr_navigation_core.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun lập kế hoạch đường đi `StaticAStar` và bộ điều khiển bám vệt `PurePursuit` `amr_navigation_core.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cài đặt toàn bộ thuật toán dẫn đường robot kho vận hoàn toàn bằng C++ tất định 0 cấp phát Heap
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuật Toán Tìm Đường Tránh Vật Cản Trên Lưới Chiếm Dụng `2D Occupancy Grid A*` (Dùng Vùng Chứa Tĩnh!) & Bộ Bám Quỹ Đạo Hình Học `Pure Pursuit Controller` Cho Xe Tự Hành `AMR` Nhà Máy!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài đặt toàn bộ thuật toán dẫn đường robot kho vận hoàn toàn bằng C++ tất định 0 cấp phát Heap trong vòng lặp điều khiển
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun lập kế hoạch đường đi `StaticAStar` và bộ điều khiển bám vệt `PurePursuit` `amr_navigation_core.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun lập kế hoạch đường đi `StaticAStar` và bộ điều khiển bám vệt `PurePursuit` `amr_navigation_core.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day35 #occupancy_grid_astar #pure_pursuit_controller

---

## Day 36 — Kiến Trúc Giám Sát An Toàn Độc Lập Cho Robot & Máy Công Nghiệp: Phát Hiện Mất Nhịp Tim Cảm Biến (`Heartbeat Timeout`), Vùng Giảm Tốc/Dừng Khẩn Cấp `LiDAR Safety Zone` & Kênh Dừng Kép!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách riêng hoàn toàn mô-đun Kiểm tra An toàn khỏi mô-đun Dẫn đường thông minh để lỗi thuật toán AI không bao giờ đâm vào chướng ngại vật!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Kiến Trúc Phần Mềm Robot Tự Hành Chuẩn Công Nghiệp `ROS 2 (C++ rclcpp)` & Mạng Phân Tán `DDS`: `Nodes, Topics, Services, Actions` & Cấu Hình Chất Lượng Dịch Vụ `QoS (SensorData Best-Effort vs Reliable)`!): Hiểu vì sao luồng ảnh Camera/LiDAR phải đặt `Best-Effort KeepLast(1)` tránh trễ dồn cục, còn lệnh Dừ; Day 33 (Quản Lý Vòng Đời Tất Định Cho Robot An Toàn Với `ROS 2 Managed Lifecycle Nodes` (`Unconfigured → Inactive → Active → Finalized`) & Truyền Thông Điệp Không Sao Chép `Loaned Messages (Iceoryx Shared Memory)`!): Truyền đám mây điểm `3D LiDAR PointCloud` hàng MB giữa các Node trong vài micro-giây không tốn 1 lần; Day 34 (Cây Hệ Quy Chiếu Không Gian Robot `TF2 Transform Tree` (`map → odom → base_link → camera_link`), Động Học Thuận/Ngược Xe Vi Sai (`Differential Drive Kinematics`) & Quỹ Đạo Mượt `Trapezoidal Velocity Profile`!): Giới hạn gia tốc và độ giật (`Jerk/Accel Limiting`) để cơ khí robot tăng giảm tốc êm ái không trượt ; Day 35 (Thuật Toán Tìm Đường Tránh Vật Cản Trên Lưới Chiếm Dụng `2D Occupancy Grid A*` (Dùng Vùng Chứa Tĩnh!) & Bộ Bám Quỹ Đạo Hình Học `Pure Pursuit Controller` Cho Xe Tự Hành `AMR` Nhà Máy!): Cài đặt toàn bộ thuật toán dẫn đường robot kho vận hoàn toàn bằng C++ tất định 0 cấp phát Heap trong
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Kiểm Thử Phần Mềm Trong Vòng Lặp (`SIL — Software-in-the-Loop`) & Phần Cứng Trong Vòng Lặp (`HIL`): Dựng Mô Hình Vật Lý Động Cơ + Cảm Biến Có Nhiễu Gauss Để Chạy Hàng Nghìn Ca Test Tự Động Trên CI! (Tìm ra 99% lỗi điều khiển ngay trên máy chủ kiểm thử tự động trước khi đem ra thử nghiệm cơ khí ngoài đời)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ giám sát vùng an toàn độc lập `SafetySupervisor` luôn giữ quyền phủ quyết lệnh động cơ `safety_supervisor_gate.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ giám sát vùng an toàn độc lập `SafetySupervisor` luôn giữ quyền phủ quyết lệnh động cơ `safety_supervisor_gate.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách riêng hoàn toàn mô-đun Kiểm tra An toàn khỏi mô-đun Dẫn đường thông minh để lỗi thuật toán
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Giám Sát An Toàn Độc Lập Cho Robot & Máy Công Nghiệp: Phát Hiện Mất Nhịp Tim Cảm Biến (`Heartbeat Timeout`), Vùng Giảm Tốc/Dừng Khẩn Cấp `LiDAR Safety Zone` & Kênh Dừng Kép!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách riêng hoàn toàn mô-đun Kiểm tra An toàn khỏi mô-đun Dẫn đường thông minh để lỗi thuật toán AI không bao giờ đâm vào chướng ngại vật!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ giám sát vùng an toàn độc lập `SafetySupervisor` luôn giữ quyền phủ quyết lệnh động cơ `safety_supervisor_gate.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ giám sát vùng an toàn độc lập `SafetySupervisor` luôn giữ quyền phủ quyết lệnh động cơ `safety_supervisor_gate.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day36 #autonomous_safety_zones #heartbeat_estop_monitor

---

## Day 37 — Kiểm Thử Phần Mềm Trong Vòng Lặp (`SIL — Software-in-the-Loop`) & Phần Cứng Trong Vòng Lặp (`HIL`): Dựng Mô Hình Vật Lý Động Cơ + Cảm Biến Có Nhiễu Gauss Để Chạy Hàng Nghìn Ca Test Tự Động Trên CI!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tìm ra 99% lỗi điều khiển ngay trên máy chủ kiểm thử tự động trước khi đem ra thử nghiệm cơ khí ngoài đời
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Quản Lý Vòng Đời Tất Định Cho Robot An Toàn Với `ROS 2 Managed Lifecycle Nodes` (`Unconfigured → Inactive → Active → Finalized`) & Truyền Thông Điệp Không Sao Chép `Loaned Messages (Iceoryx Shared Memory)`!): Truyền đám mây điểm `3D LiDAR PointCloud` hàng MB giữa các Node trong vài micro-giây không tốn 1 lần; Day 34 (Cây Hệ Quy Chiếu Không Gian Robot `TF2 Transform Tree` (`map → odom → base_link → camera_link`), Động Học Thuận/Ngược Xe Vi Sai (`Differential Drive Kinematics`) & Quỹ Đạo Mượt `Trapezoidal Velocity Profile`!): Giới hạn gia tốc và độ giật (`Jerk/Accel Limiting`) để cơ khí robot tăng giảm tốc êm ái không trượt ; Day 35 (Thuật Toán Tìm Đường Tránh Vật Cản Trên Lưới Chiếm Dụng `2D Occupancy Grid A*` (Dùng Vùng Chứa Tĩnh!) & Bộ Bám Quỹ Đạo Hình Học `Pure Pursuit Controller` Cho Xe Tự Hành `AMR` Nhà Máy!): Cài đặt toàn bộ thuật toán dẫn đường robot kho vận hoàn toàn bằng C++ tất định 0 cấp phát Heap trong; Day 36 (Kiến Trúc Giám Sát An Toàn Độc Lập Cho Robot & Máy Công Nghiệp: Phát Hiện Mất Nhịp Tim Cảm Biến (`Heartbeat Timeout`), Vùng Giảm Tốc/Dừng Khẩn Cấp `LiDAR Safety Zone` & Kênh Dừng Kép!): Tách riêng hoàn toàn mô-đun Kiểm tra An toàn khỏi mô-đun Dẫn đường thông minh để lỗi thuật toán AI k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Kỹ Nghệ Tiêm Lỗi Chủ Động (`Fault Injection Testing`): Giả Lập Đứt Dây Encoder, Đóng Băng Giá Trị Cảm Biến (`Stuck-at Fault`), Nhiễu Đột Biến (`Spike`), Rớt Gói CAN 20% & Quá Dòng Động Cơ! (Một bộ điều khiển tốt không được phép vọt ga tối đa khi dây phản hồi tốc độ Encoder bị tuột ra!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung mô phỏng vật lý `PlantSimulator` kết nối hai chiều với bộ điều khiển nhúng `sil_physics_plant.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung mô phỏng vật lý `PlantSimulator` kết nối hai chiều với bộ điều khiển nhúng `sil_physics_plant.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tìm ra 99% lỗi điều khiển ngay trên máy chủ kiểm thử tự động trước khi đem ra thử nghiệm cơ khí
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Phần Mềm Trong Vòng Lặp (`SIL — Software-in-the-Loop`) & Phần Cứng Trong Vòng Lặp (`HIL`): Dựng Mô Hình Vật Lý Động Cơ + Cảm Biến Có Nhiễu Gauss Để Chạy Hàng Nghìn Ca Test Tự Động Trên CI!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tìm ra 99% lỗi điều khiển ngay trên máy chủ kiểm thử tự động trước khi đem ra thử nghiệm cơ khí ngoài đời
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung mô phỏng vật lý `PlantSimulator` kết nối hai chiều với bộ điều khiển nhúng `sil_physics_plant.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung mô phỏng vật lý `PlantSimulator` kết nối hai chiều với bộ điều khiển nhúng `sil_physics_plant.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day37 #software_in_the_loop_sil #hil_automated_ci_testing

---

## Day 38 — Kỹ Nghệ Tiêm Lỗi Chủ Động (`Fault Injection Testing`): Giả Lập Đứt Dây Encoder, Đóng Băng Giá Trị Cảm Biến (`Stuck-at Fault`), Nhiễu Đột Biến (`Spike`), Rớt Gói CAN 20% & Quá Dòng Động Cơ!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Một bộ điều khiển tốt không được phép vọt ga tối đa khi dây phản hồi tốc độ Encoder bị tuột ra!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Cây Hệ Quy Chiếu Không Gian Robot `TF2 Transform Tree` (`map → odom → base_link → camera_link`), Động Học Thuận/Ngược Xe Vi Sai (`Differential Drive Kinematics`) & Quỹ Đạo Mượt `Trapezoidal Velocity Profile`!): Giới hạn gia tốc và độ giật (`Jerk/Accel Limiting`) để cơ khí robot tăng giảm tốc êm ái không trượt ; Day 35 (Thuật Toán Tìm Đường Tránh Vật Cản Trên Lưới Chiếm Dụng `2D Occupancy Grid A*` (Dùng Vùng Chứa Tĩnh!) & Bộ Bám Quỹ Đạo Hình Học `Pure Pursuit Controller` Cho Xe Tự Hành `AMR` Nhà Máy!): Cài đặt toàn bộ thuật toán dẫn đường robot kho vận hoàn toàn bằng C++ tất định 0 cấp phát Heap trong; Day 36 (Kiến Trúc Giám Sát An Toàn Độc Lập Cho Robot & Máy Công Nghiệp: Phát Hiện Mất Nhịp Tim Cảm Biến (`Heartbeat Timeout`), Vùng Giảm Tốc/Dừng Khẩn Cấp `LiDAR Safety Zone` & Kênh Dừng Kép!): Tách riêng hoàn toàn mô-đun Kiểm tra An toàn khỏi mô-đun Dẫn đường thông minh để lỗi thuật toán AI k; Day 37 (Kiểm Thử Phần Mềm Trong Vòng Lặp (`SIL — Software-in-the-Loop`) & Phần Cứng Trong Vòng Lặp (`HIL`): Dựng Mô Hình Vật Lý Động Cơ + Cảm Biến Có Nhiễu Gauss Để Chạy Hàng Nghìn Ca Test Tự Động Trên CI!): Tìm ra 99% lỗi điều khiển ngay trên máy chủ kiểm thử tự động trước khi đem ra thử nghiệm cơ khí ngoà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Phân Tích Thời Gian Thực Thi Trường Hợp Xấu Nhất (`WCET — Worst-Case Execution Time`) & Tối Ưu Hóa Dung Lượng Nhị Phân (`-Os`, `LTO Link-Time Optimization`, `--gc-sections` Cắt Hàm Thừa) (Đảm bảo vòng lặp điều khiển không chỉ nhanh trung bình mà trong trường hợp xấu nhất cũng không bao giờ vượt quá ngân sác)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ tiêm lỗi phần cứng tự động xác minh phản ứng chuyển về trạng thái an toàn `fault_injection_harness.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ tiêm lỗi phần cứng tự động xác minh phản ứng chuyển về trạng thái an toàn `fault_injection_harness.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Một bộ điều khiển tốt không được phép vọt ga tối đa khi dây phản hồi tốc độ Encoder bị tuột ra!
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Nghệ Tiêm Lỗi Chủ Động (`Fault Injection Testing`): Giả Lập Đứt Dây Encoder, Đóng Băng Giá Trị Cảm Biến (`Stuck-at Fault`), Nhiễu Đột Biến (`Spike`), Rớt Gói CAN 20% & Quá Dòng Động Cơ!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Một bộ điều khiển tốt không được phép vọt ga tối đa khi dây phản hồi tốc độ Encoder bị tuột ra!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ tiêm lỗi phần cứng tự động xác minh phản ứng chuyển về trạng thái an toàn `fault_injection_harness.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ tiêm lỗi phần cứng tự động xác minh phản ứng chuyển về trạng thái an toàn `fault_injection_harness.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day38 #sensor_stuck_fault_detect #emi_glitch_resilience

---

## Day 39 — Phân Tích Thời Gian Thực Thi Trường Hợp Xấu Nhất (`WCET — Worst-Case Execution Time`) & Tối Ưu Hóa Dung Lượng Nhị Phân (`-Os`, `LTO Link-Time Optimization`, `--gc-sections` Cắt Hàm Thừa)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo vòng lặp điều khiển không chỉ nhanh trung bình mà trong trường hợp xấu nhất cũng không bao giờ vượt quá ngân sách chu kỳ!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Thuật Toán Tìm Đường Tránh Vật Cản Trên Lưới Chiếm Dụng `2D Occupancy Grid A*` (Dùng Vùng Chứa Tĩnh!) & Bộ Bám Quỹ Đạo Hình Học `Pure Pursuit Controller` Cho Xe Tự Hành `AMR` Nhà Máy!): Cài đặt toàn bộ thuật toán dẫn đường robot kho vận hoàn toàn bằng C++ tất định 0 cấp phát Heap trong; Day 36 (Kiến Trúc Giám Sát An Toàn Độc Lập Cho Robot & Máy Công Nghiệp: Phát Hiện Mất Nhịp Tim Cảm Biến (`Heartbeat Timeout`), Vùng Giảm Tốc/Dừng Khẩn Cấp `LiDAR Safety Zone` & Kênh Dừng Kép!): Tách riêng hoàn toàn mô-đun Kiểm tra An toàn khỏi mô-đun Dẫn đường thông minh để lỗi thuật toán AI k; Day 37 (Kiểm Thử Phần Mềm Trong Vòng Lặp (`SIL — Software-in-the-Loop`) & Phần Cứng Trong Vòng Lặp (`HIL`): Dựng Mô Hình Vật Lý Động Cơ + Cảm Biến Có Nhiễu Gauss Để Chạy Hàng Nghìn Ca Test Tự Động Trên CI!): Tìm ra 99% lỗi điều khiển ngay trên máy chủ kiểm thử tự động trước khi đem ra thử nghiệm cơ khí ngoà; Day 38 (Kỹ Nghệ Tiêm Lỗi Chủ Động (`Fault Injection Testing`): Giả Lập Đứt Dây Encoder, Đóng Băng Giá Trị Cảm Biến (`Stuck-at Fault`), Nhiễu Đột Biến (`Spike`), Rớt Gói CAN 20% & Quá Dòng Động Cơ!): Một bộ điều khiển tốt không được phép vọt ga tối đa khi dây phản hồi tốc độ Encoder bị tuột ra!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Phát Lại Hộp Đen Thực Địa Trên Máy Trạm Kỹ Sư (`Field Log Replay`): Đút Lại Luồng Dữ Liệu Cảm Biến Lúc Robot Gặp Sự Cố Để Tái Hiện Chính Xác Từng Bước Chuyển Trạng Thái Trên `GDB`! (Rút ngắn thời gian điều tra lỗi hiện trường từ 2 tuần xuống còn 15 phút)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình kiểm toán `WCET` và cắt gọt kích thước tệp nhị phân nhúng tối ưu `wcet_binary_budget_lab/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình kiểm toán `WCET` và cắt gọt kích thước tệp nhị phân nhúng tối ưu `wcet_binary_budget_lab/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo vòng lặp điều khiển không chỉ nhanh trung bình mà trong trường hợp xấu nhất cũng không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tích Thời Gian Thực Thi Trường Hợp Xấu Nhất (`WCET — Worst-Case Execution Time`) & Tối Ưu Hóa Dung Lượng Nhị Phân (`-Os`, `LTO Link-Time Optimization`, `--gc-sections` Cắt Hàm Thừa)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo vòng lặp điều khiển không chỉ nhanh trung bình mà trong trường hợp xấu nhất cũng không bao giờ vượt quá ngân sách chu kỳ!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình kiểm toán `WCET` và cắt gọt kích thước tệp nhị phân nhúng tối ưu `wcet_binary_budget_lab/`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình kiểm toán `WCET` và cắt gọt kích thước tệp nhị phân nhúng tối ưu `wcet_binary_budget_lab/`

**Tags:** #cpp4_embedded_rtos_robotics #day39 #worst_case_execution_time #lto_gc_sections_embedded

---

## Day 40 — Phát Lại Hộp Đen Thực Địa Trên Máy Trạm Kỹ Sư (`Field Log Replay`): Đút Lại Luồng Dữ Liệu Cảm Biến Lúc Robot Gặp Sự Cố Để Tái Hiện Chính Xác Từng Bước Chuyển Trạng Thái Trên `GDB`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rút ngắn thời gian điều tra lỗi hiện trường từ 2 tuần xuống còn 15 phút
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Kiến Trúc Giám Sát An Toàn Độc Lập Cho Robot & Máy Công Nghiệp: Phát Hiện Mất Nhịp Tim Cảm Biến (`Heartbeat Timeout`), Vùng Giảm Tốc/Dừng Khẩn Cấp `LiDAR Safety Zone` & Kênh Dừng Kép!): Tách riêng hoàn toàn mô-đun Kiểm tra An toàn khỏi mô-đun Dẫn đường thông minh để lỗi thuật toán AI k; Day 37 (Kiểm Thử Phần Mềm Trong Vòng Lặp (`SIL — Software-in-the-Loop`) & Phần Cứng Trong Vòng Lặp (`HIL`): Dựng Mô Hình Vật Lý Động Cơ + Cảm Biến Có Nhiễu Gauss Để Chạy Hàng Nghìn Ca Test Tự Động Trên CI!): Tìm ra 99% lỗi điều khiển ngay trên máy chủ kiểm thử tự động trước khi đem ra thử nghiệm cơ khí ngoà; Day 38 (Kỹ Nghệ Tiêm Lỗi Chủ Động (`Fault Injection Testing`): Giả Lập Đứt Dây Encoder, Đóng Băng Giá Trị Cảm Biến (`Stuck-at Fault`), Nhiễu Đột Biến (`Spike`), Rớt Gói CAN 20% & Quá Dòng Động Cơ!): Một bộ điều khiển tốt không được phép vọt ga tối đa khi dây phản hồi tốc độ Encoder bị tuột ra!; Day 39 (Phân Tích Thời Gian Thực Thi Trường Hợp Xấu Nhất (`WCET — Worst-Case Execution Time`) & Tối Ưu Hóa Dung Lượng Nhị Phân (`-Os`, `LTO Link-Time Optimization`, `--gc-sections` Cắt Hàm Thừa)): Đảm bảo vòng lặp điều khiển không chỉ nhanh trung bình mà trong trường hợp xấu nhất cũng không bao g
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Xây Dựng Cổng Lệnh Chẩn Đoán Trực Tiếp Trên Vi Điều Khiển (`Zero-Alloc Embedded Diagnostic Shell` Qua UART/USB): Xem Mức Nước Ngăn Xếp, Tải CPU Từng Task & Tinh Chỉnh Hệ Số `PID` Nóng! (Không dùng `scanf / strtok` không an toàn; xử lý từng ký tự với lịch sử lệnh nhỏ gọn cố định)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ phát lại nhật ký hộp đen nhị phân đồng bộ bước thời gian `blackbox_sim_replayer.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ phát lại nhật ký hộp đen nhị phân đồng bộ bước thời gian `blackbox_sim_replayer.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rút ngắn thời gian điều tra lỗi hiện trường từ 2 tuần xuống còn 15 phút
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phát Lại Hộp Đen Thực Địa Trên Máy Trạm Kỹ Sư (`Field Log Replay`): Đút Lại Luồng Dữ Liệu Cảm Biến Lúc Robot Gặp Sự Cố Để Tái Hiện Chính Xác Từng Bước Chuyển Trạng Thái Trên `GDB`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rút ngắn thời gian điều tra lỗi hiện trường từ 2 tuần xuống còn 15 phút
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ phát lại nhật ký hộp đen nhị phân đồng bộ bước thời gian `blackbox_sim_replayer.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ phát lại nhật ký hộp đen nhị phân đồng bộ bước thời gian `blackbox_sim_replayer.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day40 #field_telemetry_replay #deterministic_bug_repro

---

## Day 41 — Xây Dựng Cổng Lệnh Chẩn Đoán Trực Tiếp Trên Vi Điều Khiển (`Zero-Alloc Embedded Diagnostic Shell` Qua UART/USB): Xem Mức Nước Ngăn Xếp, Tải CPU Từng Task & Tinh Chỉnh Hệ Số `PID` Nóng!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không dùng `scanf / strtok` không an toàn; xử lý từng ký tự với lịch sử lệnh nhỏ gọn cố định
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Kiểm Thử Phần Mềm Trong Vòng Lặp (`SIL — Software-in-the-Loop`) & Phần Cứng Trong Vòng Lặp (`HIL`): Dựng Mô Hình Vật Lý Động Cơ + Cảm Biến Có Nhiễu Gauss Để Chạy Hàng Nghìn Ca Test Tự Động Trên CI!): Tìm ra 99% lỗi điều khiển ngay trên máy chủ kiểm thử tự động trước khi đem ra thử nghiệm cơ khí ngoà; Day 38 (Kỹ Nghệ Tiêm Lỗi Chủ Động (`Fault Injection Testing`): Giả Lập Đứt Dây Encoder, Đóng Băng Giá Trị Cảm Biến (`Stuck-at Fault`), Nhiễu Đột Biến (`Spike`), Rớt Gói CAN 20% & Quá Dòng Động Cơ!): Một bộ điều khiển tốt không được phép vọt ga tối đa khi dây phản hồi tốc độ Encoder bị tuột ra!; Day 39 (Phân Tích Thời Gian Thực Thi Trường Hợp Xấu Nhất (`WCET — Worst-Case Execution Time`) & Tối Ưu Hóa Dung Lượng Nhị Phân (`-Os`, `LTO Link-Time Optimization`, `--gc-sections` Cắt Hàm Thừa)): Đảm bảo vòng lặp điều khiển không chỉ nhanh trung bình mà trong trường hợp xấu nhất cũng không bao g; Day 40 (Phát Lại Hộp Đen Thực Địa Trên Máy Trạm Kỹ Sư (`Field Log Replay`): Đút Lại Luồng Dữ Liệu Cảm Biến Lúc Robot Gặp Sự Cố Để Tái Hiện Chính Xác Từng Bước Chuyển Trạng Thái Trên `GDB`!): Rút ngắn thời gian điều tra lỗi hiện trường từ 2 tuần xuống còn 15 phút
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Giao Thức Cầu Nối Giữa Vi Điều Khiển Thời Gian Thực (`STM32/ESP32 Điều Khiển Động Cơ 1kHz`) Và Máy Tính Nhúng Thượng Tầng (`Raspberry Pi / Jetson Chạy ROS 2` Qua `UART-DMA / SPI / CAN`) (Kiến trúc phân tầng kinh điển của mọi robot công nghiệp, drone và xe tự hành hiện đại: Linux lo AI/Bản đồ, MCU lo Thời g)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình vỏ lệnh chẩn đoán nhúng không cấp phát động `embedded_diag_shell.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình vỏ lệnh chẩn đoán nhúng không cấp phát động `embedded_diag_shell.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không dùng `scanf / strtok` không an toàn; xử lý từng ký tự với lịch sử lệnh nhỏ gọn cố định
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Cổng Lệnh Chẩn Đoán Trực Tiếp Trên Vi Điều Khiển (`Zero-Alloc Embedded Diagnostic Shell` Qua UART/USB): Xem Mức Nước Ngăn Xếp, Tải CPU Từng Task & Tinh Chỉnh Hệ Số `PID` Nóng!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không dùng `scanf / strtok` không an toàn
- Bài 2: xử lý từng ký tự với lịch sử lệnh nhỏ gọn cố định
- Sản phẩm đầu ra tự kiểm chứng: Trình vỏ lệnh chẩn đoán nhúng không cấp phát động `embedded_diag_shell.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day41 #zero_alloc_embedded_cli #live_pid_tuning_shell

---

## Day 42 — Giao Thức Cầu Nối Giữa Vi Điều Khiển Thời Gian Thực (`STM32/ESP32 Điều Khiển Động Cơ 1kHz`) Và Máy Tính Nhúng Thượng Tầng (`Raspberry Pi / Jetson Chạy ROS 2` Qua `UART-DMA / SPI / CAN`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiến trúc phân tầng kinh điển của mọi robot công nghiệp, drone và xe tự hành hiện đại: Linux lo AI/Bản đồ, MCU lo Thời gian thực & An toàn!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Kỹ Nghệ Tiêm Lỗi Chủ Động (`Fault Injection Testing`): Giả Lập Đứt Dây Encoder, Đóng Băng Giá Trị Cảm Biến (`Stuck-at Fault`), Nhiễu Đột Biến (`Spike`), Rớt Gói CAN 20% & Quá Dòng Động Cơ!): Một bộ điều khiển tốt không được phép vọt ga tối đa khi dây phản hồi tốc độ Encoder bị tuột ra!; Day 39 (Phân Tích Thời Gian Thực Thi Trường Hợp Xấu Nhất (`WCET — Worst-Case Execution Time`) & Tối Ưu Hóa Dung Lượng Nhị Phân (`-Os`, `LTO Link-Time Optimization`, `--gc-sections` Cắt Hàm Thừa)): Đảm bảo vòng lặp điều khiển không chỉ nhanh trung bình mà trong trường hợp xấu nhất cũng không bao g; Day 40 (Phát Lại Hộp Đen Thực Địa Trên Máy Trạm Kỹ Sư (`Field Log Replay`): Đút Lại Luồng Dữ Liệu Cảm Biến Lúc Robot Gặp Sự Cố Để Tái Hiện Chính Xác Từng Bước Chuyển Trạng Thái Trên `GDB`!): Rút ngắn thời gian điều tra lỗi hiện trường từ 2 tuần xuống còn 15 phút; Day 41 (Xây Dựng Cổng Lệnh Chẩn Đoán Trực Tiếp Trên Vi Điều Khiển (`Zero-Alloc Embedded Diagnostic Shell` Qua UART/USB): Xem Mức Nước Ngăn Xếp, Tải CPU Từng Task & Tinh Chỉnh Hệ Số `PID` Nóng!): Không dùng `scanf / strtok` không an toàn; xử lý từng ký tự với lịch sử lệnh nhỏ gọn cố định
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Nguyên Lý Điều Khiển Động Cơ Không Chổi Than Chính Xác Cao (`PWM Bổ Sung Có Khoảng Chết Dead-Time Chống Chập Cầu H` & Khái Niệm Điều Khiển Hướng Từ Trường `FOC — Clarke/Park Transform`) (Hiểu vì sao thiếu vài trăm nano-giây `Dead-Time` giữa transistor trên và dưới sẽ gây đoản mạch cháy nổ mạch công suất (t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Giao thức cầu nối đồng bộ thời gian hai chiều `CompanionLink (COBS + CRC16 + Heartbeat)` `mcu_companion_bridge.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Giao thức cầu nối đồng bộ thời gian hai chiều `CompanionLink (COBS + CRC16 + Heartbeat)` `mcu_companion_bridge.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiến trúc phân tầng kinh điển của mọi robot công nghiệp, drone và xe tự hành hiện đại: Linux lo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giao Thức Cầu Nối Giữa Vi Điều Khiển Thời Gian Thực (`STM32/ESP32 Điều Khiển Động Cơ 1kHz`) Và Máy Tính Nhúng Thượng Tầng (`Raspberry Pi / Jetson Chạy ROS 2` Qua `UART-DMA / SPI / CAN`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiến trúc phân tầng kinh điển của mọi robot công nghiệp, drone và xe tự hành hiện đại: Linux lo AI/Bản đồ, MCU lo Thời gian thực & An toàn!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Giao thức cầu nối đồng bộ thời gian hai chiều `CompanionLink (COBS + CRC16 + Heartbeat)` `mcu_companion_bridge.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Giao thức cầu nối đồng bộ thời gian hai chiều `CompanionLink (COBS + CRC16 + Heartbeat)` `mcu_companion_bridge.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day42 #mcu_companion_pc_link #split_realtime_architecture

---

## Day 43 — Nguyên Lý Điều Khiển Động Cơ Không Chổi Than Chính Xác Cao (`PWM Bổ Sung Có Khoảng Chết Dead-Time Chống Chập Cầu H` & Khái Niệm Điều Khiển Hướng Từ Trường `FOC — Clarke/Park Transform`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu vì sao thiếu vài trăm nano-giây `Dead-Time` giữa transistor trên và dưới sẽ gây đoản mạch cháy nổ mạch công suất (thực hành qua mô phỏng số an toàn)!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Phân Tích Thời Gian Thực Thi Trường Hợp Xấu Nhất (`WCET — Worst-Case Execution Time`) & Tối Ưu Hóa Dung Lượng Nhị Phân (`-Os`, `LTO Link-Time Optimization`, `--gc-sections` Cắt Hàm Thừa)): Đảm bảo vòng lặp điều khiển không chỉ nhanh trung bình mà trong trường hợp xấu nhất cũng không bao g; Day 40 (Phát Lại Hộp Đen Thực Địa Trên Máy Trạm Kỹ Sư (`Field Log Replay`): Đút Lại Luồng Dữ Liệu Cảm Biến Lúc Robot Gặp Sự Cố Để Tái Hiện Chính Xác Từng Bước Chuyển Trạng Thái Trên `GDB`!): Rút ngắn thời gian điều tra lỗi hiện trường từ 2 tuần xuống còn 15 phút; Day 41 (Xây Dựng Cổng Lệnh Chẩn Đoán Trực Tiếp Trên Vi Điều Khiển (`Zero-Alloc Embedded Diagnostic Shell` Qua UART/USB): Xem Mức Nước Ngăn Xếp, Tải CPU Từng Task & Tinh Chỉnh Hệ Số `PID` Nóng!): Không dùng `scanf / strtok` không an toàn; xử lý từng ký tự với lịch sử lệnh nhỏ gọn cố định; Day 42 (Giao Thức Cầu Nối Giữa Vi Điều Khiển Thời Gian Thực (`STM32/ESP32 Điều Khiển Động Cơ 1kHz`) Và Máy Tính Nhúng Thượng Tầng (`Raspberry Pi / Jetson Chạy ROS 2` Qua `UART-DMA / SPI / CAN`)): Kiến trúc phân tầng kinh điển của mọi robot công nghiệp, drone và xe tự hành hiện đại: Linux lo AI/B
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Thuật Toán Quản Lý Pin Thông Minh Cơ Bản (`BMS Logic`: Đếm Điện Lượng `Coulomb Counting`, Bảo Vệ Quá Áp/Thấp Áp/Quá Nhiệt Từng Cell & Cân Bằng Cell) (Ngăn chặn xả kiệt làm hỏng vĩnh viễn pin Lithium hoặc quá nhiệt trong hệ thống di động tự hành)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình tính toán biến đổi `Clarke–Park` và phát xung `SVPWM` có kiểm tra khoảng chết an toàn `foc_svpwm_math_sim.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình tính toán biến đổi `Clarke–Park` và phát xung `SVPWM` có kiểm tra khoảng chết an toàn `foc_svpwm_math_sim.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu vì sao thiếu vài trăm nano-giây `Dead-Time` giữa transistor trên và dưới sẽ gây đoản mạch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nguyên Lý Điều Khiển Động Cơ Không Chổi Than Chính Xác Cao (`PWM Bổ Sung Có Khoảng Chết Dead-Time Chống Chập Cầu H` & Khái Niệm Điều Khiển Hướng Từ Trường `FOC — Clarke/Park Transform`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao thiếu vài trăm nano-giây `Dead-Time` giữa transistor trên và dưới sẽ gây đoản mạch cháy nổ mạch công suất (thực hành qua mô phỏng số an toàn)!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình tính toán biến đổi `Clarke–Park` và phát xung `SVPWM` có kiểm tra khoảng chết an toàn `foc_svpwm_math_sim.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình tính toán biến đổi `Clarke–Park` và phát xung `SVPWM` có kiểm tra khoảng chết an toàn `foc_svpwm_math_sim.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day43 #hbridge_deadtime_safety #foc_clarke_park_svpwm

---

## Day 44 — Thuật Toán Quản Lý Pin Thông Minh Cơ Bản (`BMS Logic`: Đếm Điện Lượng `Coulomb Counting`, Bảo Vệ Quá Áp/Thấp Áp/Quá Nhiệt Từng Cell & Cân Bằng Cell)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngăn chặn xả kiệt làm hỏng vĩnh viễn pin Lithium hoặc quá nhiệt trong hệ thống di động tự hành
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Phát Lại Hộp Đen Thực Địa Trên Máy Trạm Kỹ Sư (`Field Log Replay`): Đút Lại Luồng Dữ Liệu Cảm Biến Lúc Robot Gặp Sự Cố Để Tái Hiện Chính Xác Từng Bước Chuyển Trạng Thái Trên `GDB`!): Rút ngắn thời gian điều tra lỗi hiện trường từ 2 tuần xuống còn 15 phút; Day 41 (Xây Dựng Cổng Lệnh Chẩn Đoán Trực Tiếp Trên Vi Điều Khiển (`Zero-Alloc Embedded Diagnostic Shell` Qua UART/USB): Xem Mức Nước Ngăn Xếp, Tải CPU Từng Task & Tinh Chỉnh Hệ Số `PID` Nóng!): Không dùng `scanf / strtok` không an toàn; xử lý từng ký tự với lịch sử lệnh nhỏ gọn cố định; Day 42 (Giao Thức Cầu Nối Giữa Vi Điều Khiển Thời Gian Thực (`STM32/ESP32 Điều Khiển Động Cơ 1kHz`) Và Máy Tính Nhúng Thượng Tầng (`Raspberry Pi / Jetson Chạy ROS 2` Qua `UART-DMA / SPI / CAN`)): Kiến trúc phân tầng kinh điển của mọi robot công nghiệp, drone và xe tự hành hiện đại: Linux lo AI/B; Day 43 (Nguyên Lý Điều Khiển Động Cơ Không Chổi Than Chính Xác Cao (`PWM Bổ Sung Có Khoảng Chết Dead-Time Chống Chập Cầu H` & Khái Niệm Điều Khiển Hướng Từ Trường `FOC — Clarke/Park Transform`)): Hiểu vì sao thiếu vài trăm nano-giây `Dead-Time` giữa transistor trên và dưới sẽ gây đoản mạch cháy 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Quy Trình Tự Kiểm Tra Khi Khởi Động (`POST — Power-On Self-Test`: Kiểm Tra RAM, CRC Flash, Giao Tiếp Cảm Biến) & Hiệu Chuẩn Điểm Không Nhà Máy (`Factory Calibration`) Trước Khi Cho Phép Chạy! (Robot chỉ chuyển sang trạng thái `Armed` khi 100% bài kiểm tra phần cứng đầu ngày báo xanh!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Máy trạng thái giám sát và bảo vệ gói pin đa cell trên mô phỏng `bms_safety_fsm.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Máy trạng thái giám sát và bảo vệ gói pin đa cell trên mô phỏng `bms_safety_fsm.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngăn chặn xả kiệt làm hỏng vĩnh viễn pin Lithium hoặc quá nhiệt trong hệ thống di động tự hành
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuật Toán Quản Lý Pin Thông Minh Cơ Bản (`BMS Logic`: Đếm Điện Lượng `Coulomb Counting`, Bảo Vệ Quá Áp/Thấp Áp/Quá Nhiệt Từng Cell & Cân Bằng Cell)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn chặn xả kiệt làm hỏng vĩnh viễn pin Lithium hoặc quá nhiệt trong hệ thống di động tự hành
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Máy trạng thái giám sát và bảo vệ gói pin đa cell trên mô phỏng `bms_safety_fsm.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Máy trạng thái giám sát và bảo vệ gói pin đa cell trên mô phỏng `bms_safety_fsm.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day44 #bms_coulomb_counting #cell_overtemp_protection

---

## Day 45 — Quy Trình Tự Kiểm Tra Khi Khởi Động (`POST — Power-On Self-Test`: Kiểm Tra RAM, CRC Flash, Giao Tiếp Cảm Biến) & Hiệu Chuẩn Điểm Không Nhà Máy (`Factory Calibration`) Trước Khi Cho Phép Chạy!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Robot chỉ chuyển sang trạng thái `Armed` khi 100% bài kiểm tra phần cứng đầu ngày báo xanh!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Xây Dựng Cổng Lệnh Chẩn Đoán Trực Tiếp Trên Vi Điều Khiển (`Zero-Alloc Embedded Diagnostic Shell` Qua UART/USB): Xem Mức Nước Ngăn Xếp, Tải CPU Từng Task & Tinh Chỉnh Hệ Số `PID` Nóng!): Không dùng `scanf / strtok` không an toàn; xử lý từng ký tự với lịch sử lệnh nhỏ gọn cố định; Day 42 (Giao Thức Cầu Nối Giữa Vi Điều Khiển Thời Gian Thực (`STM32/ESP32 Điều Khiển Động Cơ 1kHz`) Và Máy Tính Nhúng Thượng Tầng (`Raspberry Pi / Jetson Chạy ROS 2` Qua `UART-DMA / SPI / CAN`)): Kiến trúc phân tầng kinh điển của mọi robot công nghiệp, drone và xe tự hành hiện đại: Linux lo AI/B; Day 43 (Nguyên Lý Điều Khiển Động Cơ Không Chổi Than Chính Xác Cao (`PWM Bổ Sung Có Khoảng Chết Dead-Time Chống Chập Cầu H` & Khái Niệm Điều Khiển Hướng Từ Trường `FOC — Clarke/Park Transform`)): Hiểu vì sao thiếu vài trăm nano-giây `Dead-Time` giữa transistor trên và dưới sẽ gây đoản mạch cháy ; Day 44 (Thuật Toán Quản Lý Pin Thông Minh Cơ Bản (`BMS Logic`: Đếm Điện Lượng `Coulomb Counting`, Bảo Vệ Quá Áp/Thấp Áp/Quá Nhiệt Từng Cell & Cân Bằng Cell)): Ngăn chặn xả kiệt làm hỏng vĩnh viễn pin Lithium hoặc quá nhiệt trong hệ thống di động tự hành
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Phòng Khám Thiết Kế Firmware Công Nghiệp: Rà Soát 15 Quy Tắc Sống Còn Trước Khi Đóng Băng Mã Nguồn Giao Hàng (`Zero Dynamic Alloc, Bounded Loops, ISR Safety, Watchdog, Brown-out`) (Tập hợp kinh nghiệm xương máu từ các dự án nhúng công nghiệp và tự động hóa thực tế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tự kiểm tra khởi động `POST` và nạp hệ số hiệu chuẩn có kiểm tra `CRC` `post_self_test.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tự kiểm tra khởi động `POST` và nạp hệ số hiệu chuẩn có kiểm tra `CRC` `post_self_test.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Robot chỉ chuyển sang trạng thái `Armed` khi 100% bài kiểm tra phần cứng đầu ngày báo xanh!
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Trình Tự Kiểm Tra Khi Khởi Động (`POST — Power-On Self-Test`: Kiểm Tra RAM, CRC Flash, Giao Tiếp Cảm Biến) & Hiệu Chuẩn Điểm Không Nhà Máy (`Factory Calibration`) Trước Khi Cho Phép Chạy!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Robot chỉ chuyển sang trạng thái `Armed` khi 100% bài kiểm tra phần cứng đầu ngày báo xanh!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tự kiểm tra khởi động `POST` và nạp hệ số hiệu chuẩn có kiểm tra `CRC` `post_self_test.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tự kiểm tra khởi động `POST` và nạp hệ số hiệu chuẩn có kiểm tra `CRC` `post_self_test.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day45 #power_on_self_test_post #sensor_zero_calibration

---

## Day 46 — Phòng Khám Thiết Kế Firmware Công Nghiệp: Rà Soát 15 Quy Tắc Sống Còn Trước Khi Đóng Băng Mã Nguồn Giao Hàng (`Zero Dynamic Alloc, Bounded Loops, ISR Safety, Watchdog, Brown-out`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tập hợp kinh nghiệm xương máu từ các dự án nhúng công nghiệp và tự động hóa thực tế
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Giao Thức Cầu Nối Giữa Vi Điều Khiển Thời Gian Thực (`STM32/ESP32 Điều Khiển Động Cơ 1kHz`) Và Máy Tính Nhúng Thượng Tầng (`Raspberry Pi / Jetson Chạy ROS 2` Qua `UART-DMA / SPI / CAN`)): Kiến trúc phân tầng kinh điển của mọi robot công nghiệp, drone và xe tự hành hiện đại: Linux lo AI/B; Day 43 (Nguyên Lý Điều Khiển Động Cơ Không Chổi Than Chính Xác Cao (`PWM Bổ Sung Có Khoảng Chết Dead-Time Chống Chập Cầu H` & Khái Niệm Điều Khiển Hướng Từ Trường `FOC — Clarke/Park Transform`)): Hiểu vì sao thiếu vài trăm nano-giây `Dead-Time` giữa transistor trên và dưới sẽ gây đoản mạch cháy ; Day 44 (Thuật Toán Quản Lý Pin Thông Minh Cơ Bản (`BMS Logic`: Đếm Điện Lượng `Coulomb Counting`, Bảo Vệ Quá Áp/Thấp Áp/Quá Nhiệt Từng Cell & Cân Bằng Cell)): Ngăn chặn xả kiệt làm hỏng vĩnh viễn pin Lithium hoặc quá nhiệt trong hệ thống di động tự hành; Day 45 (Quy Trình Tự Kiểm Tra Khi Khởi Động (`POST — Power-On Self-Test`: Kiểm Tra RAM, CRC Flash, Giao Tiếp Cảm Biến) & Hiệu Chuẩn Điểm Không Nhà Máy (`Factory Calibration`) Trước Khi Cho Phép Chạy!): Robot chỉ chuyển sang trạng thái `Armed` khi 100% bài kiểm tra phần cứng đầu ngày báo xanh!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Lắp Ráp Bàn Thử Nghiệm Bản Sao Số (`Digital Twin Testbed`) Mô Phỏng Môi Trường Nhà Kho 2D Có Vật Cản Cho Xe Tự Hành `AeroRover AMR` (Chuẩn bị môi trường kiểm chứng trực quan xuất quỹ đạo chuyển động ra tệp SVG/CSV để quan sát từng mili-giây điều khiển)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm toán tự động quét mã nguồn firmware phát hiện hàm bị cấm (`malloc, new, printf, atoi`) `firmware_policy_scanner.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm toán tự động quét mã nguồn firmware phát hiện hàm bị cấm (`malloc, new, printf, atoi`) `firmware_policy_scanner.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tập hợp kinh nghiệm xương máu từ các dự án nhúng công nghiệp và tự động hóa thực tế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Khám Thiết Kế Firmware Công Nghiệp: Rà Soát 15 Quy Tắc Sống Còn Trước Khi Đóng Băng Mã Nguồn Giao Hàng (`Zero Dynamic Alloc, Bounded Loops, ISR Safety, Watchdog, Brown-out`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tập hợp kinh nghiệm xương máu từ các dự án nhúng công nghiệp và tự động hóa thực tế
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm toán tự động quét mã nguồn firmware phát hiện hàm bị cấm (`malloc, new, printf, atoi`) `firmware_policy_scanner.py`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm toán tự động quét mã nguồn firmware phát hiện hàm bị cấm (`malloc, new, printf, atoi`) `firmware_policy_scanner.py`

**Tags:** #cpp4_embedded_rtos_robotics #day46 #bounded_loop_execution #banned_functions_audit

---

## Day 47 — Lắp Ráp Bàn Thử Nghiệm Bản Sao Số (`Digital Twin Testbed`) Mô Phỏng Môi Trường Nhà Kho 2D Có Vật Cản Cho Xe Tự Hành `AeroRover AMR`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuẩn bị môi trường kiểm chứng trực quan xuất quỹ đạo chuyển động ra tệp SVG/CSV để quan sát từng mili-giây điều khiển
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 43 (Nguyên Lý Điều Khiển Động Cơ Không Chổi Than Chính Xác Cao (`PWM Bổ Sung Có Khoảng Chết Dead-Time Chống Chập Cầu H` & Khái Niệm Điều Khiển Hướng Từ Trường `FOC — Clarke/Park Transform`)): Hiểu vì sao thiếu vài trăm nano-giây `Dead-Time` giữa transistor trên và dưới sẽ gây đoản mạch cháy ; Day 44 (Thuật Toán Quản Lý Pin Thông Minh Cơ Bản (`BMS Logic`: Đếm Điện Lượng `Coulomb Counting`, Bảo Vệ Quá Áp/Thấp Áp/Quá Nhiệt Từng Cell & Cân Bằng Cell)): Ngăn chặn xả kiệt làm hỏng vĩnh viễn pin Lithium hoặc quá nhiệt trong hệ thống di động tự hành; Day 45 (Quy Trình Tự Kiểm Tra Khi Khởi Động (`POST — Power-On Self-Test`: Kiểm Tra RAM, CRC Flash, Giao Tiếp Cảm Biến) & Hiệu Chuẩn Điểm Không Nhà Máy (`Factory Calibration`) Trước Khi Cho Phép Chạy!): Robot chỉ chuyển sang trạng thái `Armed` khi 100% bài kiểm tra phần cứng đầu ngày báo xanh!; Day 46 (Phòng Khám Thiết Kế Firmware Công Nghiệp: Rà Soát 15 Quy Tắc Sống Còn Trước Khi Đóng Băng Mã Nguồn Giao Hàng (`Zero Dynamic Alloc, Bounded Loops, ISR Safety, Watchdog, Brown-out`)): Tập hợp kinh nghiệm xương máu từ các dự án nhúng công nghiệp và tự động hóa thực tế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt `FreeRTOS Tĩnh`, `Active Object`, `MISRA`, `Kalman + Cascade PID`, A/B OTA, ROS 2 Bridge & Giám Sát An Toàn (Sẵn sàng xây dựng trọn vẹn Hệ thống Điều khiển & Dẫn đường Robot Kho vận Tự hành `AeroRover AMR` trong 16 ngày thực chiế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Môi trường mô phỏng vật lý và bản đồ nhà kho cho dự án tốt nghiệp `aerorover_digital_twin/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Môi trường mô phỏng vật lý và bản đồ nhà kho cho dự án tốt nghiệp `aerorover_digital_twin/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuẩn bị môi trường kiểm chứng trực quan xuất quỹ đạo chuyển động ra tệp SVG/CSV để quan sát từ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lắp Ráp Bàn Thử Nghiệm Bản Sao Số (`Digital Twin Testbed`) Mô Phỏng Môi Trường Nhà Kho 2D Có Vật Cản Cho Xe Tự Hành `AeroRover AMR`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuẩn bị môi trường kiểm chứng trực quan xuất quỹ đạo chuyển động ra tệp SVG/CSV để quan sát từng mili-giây điều khiển
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Môi trường mô phỏng vật lý và bản đồ nhà kho cho dự án tốt nghiệp `aerorover_digital_twin/`
- Sản phẩm đầu ra tự kiểm chứng: Môi trường mô phỏng vật lý và bản đồ nhà kho cho dự án tốt nghiệp `aerorover_digital_twin/`

**Tags:** #cpp4_embedded_rtos_robotics #day47 #digital_twin_warehouse #svg_trajectory_plotter

---

## Day 48 — Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt `FreeRTOS Tĩnh`, `Active Object`, `MISRA`, `Kalman + Cascade PID`, A/B OTA, ROS 2 Bridge & Giám Sát An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sẵn sàng xây dựng trọn vẹn Hệ thống Điều khiển & Dẫn đường Robot Kho vận Tự hành `AeroRover AMR` trong 16 ngày thực chiến & Capstone
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 44 (Thuật Toán Quản Lý Pin Thông Minh Cơ Bản (`BMS Logic`: Đếm Điện Lượng `Coulomb Counting`, Bảo Vệ Quá Áp/Thấp Áp/Quá Nhiệt Từng Cell & Cân Bằng Cell)): Ngăn chặn xả kiệt làm hỏng vĩnh viễn pin Lithium hoặc quá nhiệt trong hệ thống di động tự hành; Day 45 (Quy Trình Tự Kiểm Tra Khi Khởi Động (`POST — Power-On Self-Test`: Kiểm Tra RAM, CRC Flash, Giao Tiếp Cảm Biến) & Hiệu Chuẩn Điểm Không Nhà Máy (`Factory Calibration`) Trước Khi Cho Phép Chạy!): Robot chỉ chuyển sang trạng thái `Armed` khi 100% bài kiểm tra phần cứng đầu ngày báo xanh!; Day 46 (Phòng Khám Thiết Kế Firmware Công Nghiệp: Rà Soát 15 Quy Tắc Sống Còn Trước Khi Đóng Băng Mã Nguồn Giao Hàng (`Zero Dynamic Alloc, Bounded Loops, ISR Safety, Watchdog, Brown-out`)): Tập hợp kinh nghiệm xương máu từ các dự án nhúng công nghiệp và tự động hóa thực tế; Day 47 (Lắp Ráp Bàn Thử Nghiệm Bản Sao Số (`Digital Twin Testbed`) Mô Phỏng Môi Trường Nhà Kho 2D Có Vật Cản Cho Xe Tự Hành `AeroRover AMR`): Chuẩn bị môi trường kiểm chứng trực quan xuất quỹ đạo chuyển động ra tệp SVG/CSV để quan sát từng mi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Thực Chiến Tích Hợp Nhúng (1/6): Hoàn Thiện Tầng `HAL` Mô Phỏng Thanh Ghi `MMIO`, `DMA` & Đường Truyền `CAN-FD` Giữa Bộ Điều Khiển Trung Tâm Và 2 Bộ Điều Khiển Bánh Xe (Kiểm thử truyền nhận 100.000 khung CAN không rớt gói và phát hiện ngay khi mất kết nối 1 bánh xe)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tài liệu kiến trúc hệ thống phần cứng–phần mềm `AeroRover` `aerorover_system_spec.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tài liệu kiến trúc hệ thống phần cứng–phần mềm `AeroRover` `aerorover_system_spec.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sẵn sàng xây dựng trọn vẹn Hệ thống Điều khiển & Dẫn đường Robot Kho vận Tự hành `AeroRover AMR
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt `FreeRTOS Tĩnh`, `Active Object`, `MISRA`, `Kalman + Cascade PID`, A/B OTA, ROS 2 Bridge & Giám Sát An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sẵn sàng xây dựng trọn vẹn Hệ thống Điều khiển & Dẫn đường Robot Kho vận Tự hành `AeroRover AMR` trong 16 ngày thực chiến & Capstone
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tài liệu kiến trúc hệ thống phần cứng–phần mềm `AeroRover` `aerorover_system_spec.md`
- Sản phẩm đầu ra tự kiểm chứng: Tài liệu kiến trúc hệ thống phần cứng–phần mềm `AeroRover` `aerorover_system_spec.md`

**Tags:** #cpp4_embedded_rtos_robotics #day48 #review #rtos_misra_kalman_ota #autonomous_rover_ready

---

## Day 49 — Thực Chiến Tích Hợp Nhúng (1/6): Hoàn Thiện Tầng `HAL` Mô Phỏng Thanh Ghi `MMIO`, `DMA` & Đường Truyền `CAN-FD` Giữa Bộ Điều Khiển Trung Tâm Và 2 Bộ Điều Khiển Bánh Xe
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm thử truyền nhận 100.000 khung CAN không rớt gói và phát hiện ngay khi mất kết nối 1 bánh xe
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 45 (Quy Trình Tự Kiểm Tra Khi Khởi Động (`POST — Power-On Self-Test`: Kiểm Tra RAM, CRC Flash, Giao Tiếp Cảm Biến) & Hiệu Chuẩn Điểm Không Nhà Máy (`Factory Calibration`) Trước Khi Cho Phép Chạy!): Robot chỉ chuyển sang trạng thái `Armed` khi 100% bài kiểm tra phần cứng đầu ngày báo xanh!; Day 46 (Phòng Khám Thiết Kế Firmware Công Nghiệp: Rà Soát 15 Quy Tắc Sống Còn Trước Khi Đóng Băng Mã Nguồn Giao Hàng (`Zero Dynamic Alloc, Bounded Loops, ISR Safety, Watchdog, Brown-out`)): Tập hợp kinh nghiệm xương máu từ các dự án nhúng công nghiệp và tự động hóa thực tế; Day 47 (Lắp Ráp Bàn Thử Nghiệm Bản Sao Số (`Digital Twin Testbed`) Mô Phỏng Môi Trường Nhà Kho 2D Có Vật Cản Cho Xe Tự Hành `AeroRover AMR`): Chuẩn bị môi trường kiểm chứng trực quan xuất quỹ đạo chuyển động ra tệp SVG/CSV để quan sát từng mi; Day 48 (Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt `FreeRTOS Tĩnh`, `Active Object`, `MISRA`, `Kalman + Cascade PID`, A/B OTA, ROS 2 Bridge & Giám Sát An Toàn): Sẵn sàng xây dựng trọn vẹn Hệ thống Điều khiển & Dẫn đường Robot Kho vận Tự hành `AeroRover AMR` tro
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Thực Chiến Tích Hợp Nhúng (2/6): Hợp Nhất Xung Quay Bánh Xe (`Wheel Odometry`) Với Con Quay `IMU` Bằng Bộ Lọc `Kalman` Để Định Vị Chính Xác Ngay Cả Khi Bánh Xe Trượt Nhẹ! (So sánh quỹ đạo ước lượng Kalman bám sát quỹ đạo thật hơn hẳn tích phân xung bánh xe đơn thuần)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói mô phỏng mạng nội bộ robot `CAN-FD` đa nút `aerorover/bus/can_network_sim.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói mô phỏng mạng nội bộ robot `CAN-FD` đa nút `aerorover/bus/can_network_sim.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm thử truyền nhận 100.000 khung CAN không rớt gói và phát hiện ngay khi mất kết nối 1 bánh x
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Tích Hợp Nhúng (1/6): Hoàn Thiện Tầng `HAL` Mô Phỏng Thanh Ghi `MMIO`, `DMA` & Đường Truyền `CAN-FD` Giữa Bộ Điều Khiển Trung Tâm Và 2 Bộ Điều Khiển Bánh Xe
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm thử truyền nhận 100.000 khung CAN không rớt gói và phát hiện ngay khi mất kết nối 1 bánh xe
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói mô phỏng mạng nội bộ robot `CAN-FD` đa nút `aerorover/bus/can_network_sim.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Gói mô phỏng mạng nội bộ robot `CAN-FD` đa nút `aerorover/bus/can_network_sim.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day49 #canfd_wheel_node_bus #hal_loopback_verification

---

## Day 50 — Thực Chiến Tích Hợp Nhúng (2/6): Hợp Nhất Xung Quay Bánh Xe (`Wheel Odometry`) Với Con Quay `IMU` Bằng Bộ Lọc `Kalman` Để Định Vị Chính Xác Ngay Cả Khi Bánh Xe Trượt Nhẹ!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** So sánh quỹ đạo ước lượng Kalman bám sát quỹ đạo thật hơn hẳn tích phân xung bánh xe đơn thuần
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Phòng Khám Thiết Kế Firmware Công Nghiệp: Rà Soát 15 Quy Tắc Sống Còn Trước Khi Đóng Băng Mã Nguồn Giao Hàng (`Zero Dynamic Alloc, Bounded Loops, ISR Safety, Watchdog, Brown-out`)): Tập hợp kinh nghiệm xương máu từ các dự án nhúng công nghiệp và tự động hóa thực tế; Day 47 (Lắp Ráp Bàn Thử Nghiệm Bản Sao Số (`Digital Twin Testbed`) Mô Phỏng Môi Trường Nhà Kho 2D Có Vật Cản Cho Xe Tự Hành `AeroRover AMR`): Chuẩn bị môi trường kiểm chứng trực quan xuất quỹ đạo chuyển động ra tệp SVG/CSV để quan sát từng mi; Day 48 (Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt `FreeRTOS Tĩnh`, `Active Object`, `MISRA`, `Kalman + Cascade PID`, A/B OTA, ROS 2 Bridge & Giám Sát An Toàn): Sẵn sàng xây dựng trọn vẹn Hệ thống Điều khiển & Dẫn đường Robot Kho vận Tự hành `AeroRover AMR` tro; Day 49 (Thực Chiến Tích Hợp Nhúng (1/6): Hoàn Thiện Tầng `HAL` Mô Phỏng Thanh Ghi `MMIO`, `DMA` & Đường Truyền `CAN-FD` Giữa Bộ Điều Khiển Trung Tâm Và 2 Bộ Điều Khiển Bánh Xe): Kiểm thử truyền nhận 100.000 khung CAN không rớt gói và phát hiện ngay khi mất kết nối 1 bánh xe
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Thực Chiến Tích Hợp Nhúng (3/6): Cài Đặt Cặp Bộ Điều Khiển `PID` Vận Tốc Góc Cho Bánh Trái – Bánh Phải Chu Kỳ `1kHz` Kèm Giới Hạn Gia Tốc Mượt & Chống Bão Hòa! (Đảm bảo xe chạy thẳng tắp không lệch hướng dù tải trọng hàng hóa trên lưng thay đổi từ 0kg lên 100kg!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun định vị hợp nhất `Odometry + IMU EKF` 0 cấp phát động `aerorover/estimation/pose_ekf.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun định vị hợp nhất `Odometry + IMU EKF` 0 cấp phát động `aerorover/estimation/pose_ekf.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: So sánh quỹ đạo ước lượng Kalman bám sát quỹ đạo thật hơn hẳn tích phân xung bánh xe đơn thuần
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Tích Hợp Nhúng (2/6): Hợp Nhất Xung Quay Bánh Xe (`Wheel Odometry`) Với Con Quay `IMU` Bằng Bộ Lọc `Kalman` Để Định Vị Chính Xác Ngay Cả Khi Bánh Xe Trượt Nhẹ!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh quỹ đạo ước lượng Kalman bám sát quỹ đạo thật hơn hẳn tích phân xung bánh xe đơn thuần
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun định vị hợp nhất `Odometry + IMU EKF` 0 cấp phát động `aerorover/estimation/pose_ekf.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun định vị hợp nhất `Odometry + IMU EKF` 0 cấp phát động `aerorover/estimation/pose_ekf.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day50 #wheel_imu_ekf_odometry #slip_resistant_pose

---

## Day 51 — Thực Chiến Tích Hợp Nhúng (3/6): Cài Đặt Cặp Bộ Điều Khiển `PID` Vận Tốc Góc Cho Bánh Trái – Bánh Phải Chu Kỳ `1kHz` Kèm Giới Hạn Gia Tốc Mượt & Chống Bão Hòa!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo xe chạy thẳng tắp không lệch hướng dù tải trọng hàng hóa trên lưng thay đổi từ 0kg lên 100kg!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 47 (Lắp Ráp Bàn Thử Nghiệm Bản Sao Số (`Digital Twin Testbed`) Mô Phỏng Môi Trường Nhà Kho 2D Có Vật Cản Cho Xe Tự Hành `AeroRover AMR`): Chuẩn bị môi trường kiểm chứng trực quan xuất quỹ đạo chuyển động ra tệp SVG/CSV để quan sát từng mi; Day 48 (Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt `FreeRTOS Tĩnh`, `Active Object`, `MISRA`, `Kalman + Cascade PID`, A/B OTA, ROS 2 Bridge & Giám Sát An Toàn): Sẵn sàng xây dựng trọn vẹn Hệ thống Điều khiển & Dẫn đường Robot Kho vận Tự hành `AeroRover AMR` tro; Day 49 (Thực Chiến Tích Hợp Nhúng (1/6): Hoàn Thiện Tầng `HAL` Mô Phỏng Thanh Ghi `MMIO`, `DMA` & Đường Truyền `CAN-FD` Giữa Bộ Điều Khiển Trung Tâm Và 2 Bộ Điều Khiển Bánh Xe): Kiểm thử truyền nhận 100.000 khung CAN không rớt gói và phát hiện ngay khi mất kết nối 1 bánh xe; Day 50 (Thực Chiến Tích Hợp Nhúng (2/6): Hợp Nhất Xung Quay Bánh Xe (`Wheel Odometry`) Với Con Quay `IMU` Bằng Bộ Lọc `Kalman` Để Định Vị Chính Xác Ngay Cả Khi Bánh Xe Trượt Nhẹ!): So sánh quỹ đạo ước lượng Kalman bám sát quỹ đạo thật hơn hẳn tích phân xung bánh xe đơn thuần
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Thực Chiến Tích Hợp Nhúng (4/6): Cài Đặt Quét Vùng Bảo Vệ Laser `2D LiDAR Safety Zones` (Vùng Cảnh Báo Giảm Tốc 1.5m & Vùng Dừng Cứng Khẩn Cấp 0.4m Trong Dưới `5ms`!) (An toàn con người trong nhà máy là ưu tiên số 1 vượt trên mọi lệnh di chuyển)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ điều khiển động lực học hai bánh vi sai ổn định tải `aerorover/control/wheel_pid_loop.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ điều khiển động lực học hai bánh vi sai ổn định tải `aerorover/control/wheel_pid_loop.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo xe chạy thẳng tắp không lệch hướng dù tải trọng hàng hóa trên lưng thay đổi từ 0kg lên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Tích Hợp Nhúng (3/6): Cài Đặt Cặp Bộ Điều Khiển `PID` Vận Tốc Góc Cho Bánh Trái – Bánh Phải Chu Kỳ `1kHz` Kèm Giới Hạn Gia Tốc Mượt & Chống Bão Hòa!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo xe chạy thẳng tắp không lệch hướng dù tải trọng hàng hóa trên lưng thay đổi từ 0kg lên 100kg!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ điều khiển động lực học hai bánh vi sai ổn định tải `aerorover/control/wheel_pid_loop.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ điều khiển động lực học hai bánh vi sai ổn định tải `aerorover/control/wheel_pid_loop.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day51 #differential_wheel_pid #load_disturbance_reject

---

## Day 52 — Thực Chiến Tích Hợp Nhúng (4/6): Cài Đặt Quét Vùng Bảo Vệ Laser `2D LiDAR Safety Zones` (Vùng Cảnh Báo Giảm Tốc 1.5m & Vùng Dừng Cứng Khẩn Cấp 0.4m Trong Dưới `5ms`!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** An toàn con người trong nhà máy là ưu tiên số 1 vượt trên mọi lệnh di chuyển
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 48 (Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt `FreeRTOS Tĩnh`, `Active Object`, `MISRA`, `Kalman + Cascade PID`, A/B OTA, ROS 2 Bridge & Giám Sát An Toàn): Sẵn sàng xây dựng trọn vẹn Hệ thống Điều khiển & Dẫn đường Robot Kho vận Tự hành `AeroRover AMR` tro; Day 49 (Thực Chiến Tích Hợp Nhúng (1/6): Hoàn Thiện Tầng `HAL` Mô Phỏng Thanh Ghi `MMIO`, `DMA` & Đường Truyền `CAN-FD` Giữa Bộ Điều Khiển Trung Tâm Và 2 Bộ Điều Khiển Bánh Xe): Kiểm thử truyền nhận 100.000 khung CAN không rớt gói và phát hiện ngay khi mất kết nối 1 bánh xe; Day 50 (Thực Chiến Tích Hợp Nhúng (2/6): Hợp Nhất Xung Quay Bánh Xe (`Wheel Odometry`) Với Con Quay `IMU` Bằng Bộ Lọc `Kalman` Để Định Vị Chính Xác Ngay Cả Khi Bánh Xe Trượt Nhẹ!): So sánh quỹ đạo ước lượng Kalman bám sát quỹ đạo thật hơn hẳn tích phân xung bánh xe đơn thuần; Day 51 (Thực Chiến Tích Hợp Nhúng (3/6): Cài Đặt Cặp Bộ Điều Khiển `PID` Vận Tốc Góc Cho Bánh Trái – Bánh Phải Chu Kỳ `1kHz` Kèm Giới Hạn Gia Tốc Mượt & Chống Bão Hòa!): Đảm bảo xe chạy thẳng tắp không lệch hướng dù tải trọng hàng hóa trên lưng thay đổi từ 0kg lên 100kg
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Thực Chiến Tích Hợp Nhúng (5/6): Xây Dựng Nút Thượng Tầng Kiểu `ROS 2 Lifecycle Node` Nhận Nhiệm Vụ Giao Hàng, Tìm Đường `A*` Và Gửi Quỹ Đạo Xuống MCU Qua `COBS Link` (Kiểm soát nhịp nhàng chuyển trạng thái khởi động, hoạt động, tạm dừng và khẩn cấp giữa hai tầng tính toán)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun quét vùng bảo vệ hình thang động theo vận tốc xe `aerorover/safety/lidar_guard.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun quét vùng bảo vệ hình thang động theo vận tốc xe `aerorover/safety/lidar_guard.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: An toàn con người trong nhà máy là ưu tiên số 1 vượt trên mọi lệnh di chuyển
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Tích Hợp Nhúng (4/6): Cài Đặt Quét Vùng Bảo Vệ Laser `2D LiDAR Safety Zones` (Vùng Cảnh Báo Giảm Tốc 1.5m & Vùng Dừng Cứng Khẩn Cấp 0.4m Trong Dưới `5ms`!)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: An toàn con người trong nhà máy là ưu tiên số 1 vượt trên mọi lệnh di chuyển
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun quét vùng bảo vệ hình thang động theo vận tốc xe `aerorover/safety/lidar_guard.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun quét vùng bảo vệ hình thang động theo vận tốc xe `aerorover/safety/lidar_guard.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day52 #dynamic_lidar_safety_zone #5ms_emergency_braking

---

## Day 53 — Thực Chiến Tích Hợp Nhúng (5/6): Xây Dựng Nút Thượng Tầng Kiểu `ROS 2 Lifecycle Node` Nhận Nhiệm Vụ Giao Hàng, Tìm Đường `A*` Và Gửi Quỹ Đạo Xuống MCU Qua `COBS Link`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm soát nhịp nhàng chuyển trạng thái khởi động, hoạt động, tạm dừng và khẩn cấp giữa hai tầng tính toán
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 49 (Thực Chiến Tích Hợp Nhúng (1/6): Hoàn Thiện Tầng `HAL` Mô Phỏng Thanh Ghi `MMIO`, `DMA` & Đường Truyền `CAN-FD` Giữa Bộ Điều Khiển Trung Tâm Và 2 Bộ Điều Khiển Bánh Xe): Kiểm thử truyền nhận 100.000 khung CAN không rớt gói và phát hiện ngay khi mất kết nối 1 bánh xe; Day 50 (Thực Chiến Tích Hợp Nhúng (2/6): Hợp Nhất Xung Quay Bánh Xe (`Wheel Odometry`) Với Con Quay `IMU` Bằng Bộ Lọc `Kalman` Để Định Vị Chính Xác Ngay Cả Khi Bánh Xe Trượt Nhẹ!): So sánh quỹ đạo ước lượng Kalman bám sát quỹ đạo thật hơn hẳn tích phân xung bánh xe đơn thuần; Day 51 (Thực Chiến Tích Hợp Nhúng (3/6): Cài Đặt Cặp Bộ Điều Khiển `PID` Vận Tốc Góc Cho Bánh Trái – Bánh Phải Chu Kỳ `1kHz` Kèm Giới Hạn Gia Tốc Mượt & Chống Bão Hòa!): Đảm bảo xe chạy thẳng tắp không lệch hướng dù tải trọng hàng hóa trên lưng thay đổi từ 0kg lên 100kg; Day 52 (Thực Chiến Tích Hợp Nhúng (4/6): Cài Đặt Quét Vùng Bảo Vệ Laser `2D LiDAR Safety Zones` (Vùng Cảnh Báo Giảm Tốc 1.5m & Vùng Dừng Cứng Khẩn Cấp 0.4m Trong Dưới `5ms`!)): An toàn con người trong nhà máy là ưu tiên số 1 vượt trên mọi lệnh di chuyển
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Thực Chiến Tích Hợp Nhúng (6/6): Kiểm Tra Khớp Nối Giao Diện Toàn Hệ Thống & Thiết Lập Ngân Sách Bộ Nhớ Tĩnh (`SRAM <= 64KB`, `0 Byte Heap`) Trước 10 Ngày Capstone (Xác nhận mọi mô-đun con biên dịch sạch với cờ cảnh báo khắt khe nhất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ lập kế hoạch nhiệm vụ thượng tầng `aerorover/nav/mission_lifecycle_node.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ lập kế hoạch nhiệm vụ thượng tầng `aerorover/nav/mission_lifecycle_node.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm soát nhịp nhàng chuyển trạng thái khởi động, hoạt động, tạm dừng và khẩn cấp giữa hai tầng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Tích Hợp Nhúng (5/6): Xây Dựng Nút Thượng Tầng Kiểu `ROS 2 Lifecycle Node` Nhận Nhiệm Vụ Giao Hàng, Tìm Đường `A*` Và Gửi Quỹ Đạo Xuống MCU Qua `COBS Link`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm soát nhịp nhàng chuyển trạng thái khởi động, hoạt động, tạm dừng và khẩn cấp giữa hai tầng tính toán
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ lập kế hoạch nhiệm vụ thượng tầng `aerorover/nav/mission_lifecycle_node.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ lập kế hoạch nhiệm vụ thượng tầng `aerorover/nav/mission_lifecycle_node.hpp`

**Tags:** #cpp4_embedded_rtos_robotics #day53 #mission_planner_lifecycle #astar_to_mcu_trajectory

---

## Day 54 — Thực Chiến Tích Hợp Nhúng (6/6): Kiểm Tra Khớp Nối Giao Diện Toàn Hệ Thống & Thiết Lập Ngân Sách Bộ Nhớ Tĩnh (`SRAM <= 64KB`, `0 Byte Heap`) Trước 10 Ngày Capstone
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác nhận mọi mô-đun con biên dịch sạch với cờ cảnh báo khắt khe nhất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 50 (Thực Chiến Tích Hợp Nhúng (2/6): Hợp Nhất Xung Quay Bánh Xe (`Wheel Odometry`) Với Con Quay `IMU` Bằng Bộ Lọc `Kalman` Để Định Vị Chính Xác Ngay Cả Khi Bánh Xe Trượt Nhẹ!): So sánh quỹ đạo ước lượng Kalman bám sát quỹ đạo thật hơn hẳn tích phân xung bánh xe đơn thuần; Day 51 (Thực Chiến Tích Hợp Nhúng (3/6): Cài Đặt Cặp Bộ Điều Khiển `PID` Vận Tốc Góc Cho Bánh Trái – Bánh Phải Chu Kỳ `1kHz` Kèm Giới Hạn Gia Tốc Mượt & Chống Bão Hòa!): Đảm bảo xe chạy thẳng tắp không lệch hướng dù tải trọng hàng hóa trên lưng thay đổi từ 0kg lên 100kg; Day 52 (Thực Chiến Tích Hợp Nhúng (4/6): Cài Đặt Quét Vùng Bảo Vệ Laser `2D LiDAR Safety Zones` (Vùng Cảnh Báo Giảm Tốc 1.5m & Vùng Dừng Cứng Khẩn Cấp 0.4m Trong Dưới `5ms`!)): An toàn con người trong nhà máy là ưu tiên số 1 vượt trên mọi lệnh di chuyển; Day 53 (Thực Chiến Tích Hợp Nhúng (5/6): Xây Dựng Nút Thượng Tầng Kiểu `ROS 2 Lifecycle Node` Nhận Nhiệm Vụ Giao Hàng, Tìm Đường `A*` Và Gửi Quỹ Đạo Xuống MCU Qua `COBS Link`): Kiểm soát nhịp nhàng chuyển trạng thái khởi động, hoạt động, tạm dừng và khẩn cấp giữa hai tầng tính
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Capstone Khóa 4 (Ngày 1/10): Khởi Động Hệ Thống `AeroRover` — Tự Kiểm Tra Đầu Ngày `POST`, Khởi Tạo 5 Tác Vụ `FreeRTOS` Cấp Phát Tĩnh `100%` & Bộ Canh Gác Window Watchdog (Phân định rõ chu kỳ: `1kHz` Đọc cảm biến/PID, `200Hz` Định vị EKF, `50Hz` Bám đường Pure Pursuit, `20Hz` Liên lạc Thượng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng phân bổ ngân sách RAM/Flash và thời hạn chu kỳ các tác vụ `AeroRover`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng phân bổ ngân sách RAM/Flash và thời hạn chu kỳ các tác vụ `AeroRover`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác nhận mọi mô-đun con biên dịch sạch với cờ cảnh báo khắt khe nhất
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Tích Hợp Nhúng (6/6): Kiểm Tra Khớp Nối Giao Diện Toàn Hệ Thống & Thiết Lập Ngân Sách Bộ Nhớ Tĩnh (`SRAM <= 64KB`, `0 Byte Heap`) Trước 10 Ngày Capstone
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác nhận mọi mô-đun con biên dịch sạch với cờ cảnh báo khắt khe nhất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng phân bổ ngân sách RAM/Flash và thời hạn chu kỳ các tác vụ `AeroRover`
- Sản phẩm đầu ra tự kiểm chứng: Bảng phân bổ ngân sách RAM/Flash và thời hạn chu kỳ các tác vụ `AeroRover`

**Tags:** #cpp4_embedded_rtos_robotics #day54 #review #static_ram_budget_lock #aerorover_capstone_gate

---

## Day 55 — Capstone Khóa 4 (Ngày 1/10): Khởi Động Hệ Thống `AeroRover` — Tự Kiểm Tra Đầu Ngày `POST`, Khởi Tạo 5 Tác Vụ `FreeRTOS` Cấp Phát Tĩnh `100%` & Bộ Canh Gác Window Watchdog
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân định rõ chu kỳ: `1kHz` Đọc cảm biến/PID, `200Hz` Định vị EKF, `50Hz` Bám đường Pure Pursuit, `20Hz` Liên lạc Thượng tầng, `5Hz` Hộp đen
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 51 (Thực Chiến Tích Hợp Nhúng (3/6): Cài Đặt Cặp Bộ Điều Khiển `PID` Vận Tốc Góc Cho Bánh Trái – Bánh Phải Chu Kỳ `1kHz` Kèm Giới Hạn Gia Tốc Mượt & Chống Bão Hòa!): Đảm bảo xe chạy thẳng tắp không lệch hướng dù tải trọng hàng hóa trên lưng thay đổi từ 0kg lên 100kg; Day 52 (Thực Chiến Tích Hợp Nhúng (4/6): Cài Đặt Quét Vùng Bảo Vệ Laser `2D LiDAR Safety Zones` (Vùng Cảnh Báo Giảm Tốc 1.5m & Vùng Dừng Cứng Khẩn Cấp 0.4m Trong Dưới `5ms`!)): An toàn con người trong nhà máy là ưu tiên số 1 vượt trên mọi lệnh di chuyển; Day 53 (Thực Chiến Tích Hợp Nhúng (5/6): Xây Dựng Nút Thượng Tầng Kiểu `ROS 2 Lifecycle Node` Nhận Nhiệm Vụ Giao Hàng, Tìm Đường `A*` Và Gửi Quỹ Đạo Xuống MCU Qua `COBS Link`): Kiểm soát nhịp nhàng chuyển trạng thái khởi động, hoạt động, tạm dừng và khẩn cấp giữa hai tầng tính; Day 54 (Thực Chiến Tích Hợp Nhúng (6/6): Kiểm Tra Khớp Nối Giao Diện Toàn Hệ Thống & Thiết Lập Ngân Sách Bộ Nhớ Tĩnh (`SRAM <= 64KB`, `0 Byte Heap`) Trước 10 Ngày Capstone): Xác nhận mọi mô-đun con biên dịch sạch với cờ cảnh báo khắt khe nhất
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Capstone Khóa 4 (Ngày 2/10): Kết Nối Khép Kín Vòng Điều Khiển `Sensor DMA → EKF Pose → Pure Pursuit → Trapezoidal Limiter → Dual-Wheel PID` (Đo đạc độ lệch nhịp vòng lặp chính luôn dưới 20 micro-giây và sai số bám quỹ đạo dưới 1.5cm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Nhân điều phối đa tác vụ thời gian thực cứng `aerorover/firmware/rtos_scheduler.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Nhân điều phối đa tác vụ thời gian thực cứng `aerorover/firmware/rtos_scheduler.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân định rõ chu kỳ: `1kHz` Đọc cảm biến/PID, `200Hz` Định vị EKF, `50Hz` Bám đường Pure Pursui
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 1/10): Khởi Động Hệ Thống `AeroRover` — Tự Kiểm Tra Đầu Ngày `POST`, Khởi Tạo 5 Tác Vụ `FreeRTOS` Cấp Phát Tĩnh `100%` & Bộ Canh Gác Window Watchdog
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân định rõ chu kỳ: `1kHz` Đọc cảm biến/PID, `200Hz` Định vị EKF, `50Hz` Bám đường Pure Pursuit, `20Hz` Liên lạc Thượng tầng, `5Hz` Hộp đen
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Nhân điều phối đa tác vụ thời gian thực cứng `aerorover/firmware/rtos_scheduler.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Nhân điều phối đa tác vụ thời gian thực cứng `aerorover/firmware/rtos_scheduler.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day55 #capstone #aerorover_static_rtos

---

## Day 56 — Capstone Khóa 4 (Ngày 2/10): Kết Nối Khép Kín Vòng Điều Khiển `Sensor DMA → EKF Pose → Pure Pursuit → Trapezoidal Limiter → Dual-Wheel PID`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đo đạc độ lệch nhịp vòng lặp chính luôn dưới 20 micro-giây và sai số bám quỹ đạo dưới 1.5cm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 52 (Thực Chiến Tích Hợp Nhúng (4/6): Cài Đặt Quét Vùng Bảo Vệ Laser `2D LiDAR Safety Zones` (Vùng Cảnh Báo Giảm Tốc 1.5m & Vùng Dừng Cứng Khẩn Cấp 0.4m Trong Dưới `5ms`!)): An toàn con người trong nhà máy là ưu tiên số 1 vượt trên mọi lệnh di chuyển; Day 53 (Thực Chiến Tích Hợp Nhúng (5/6): Xây Dựng Nút Thượng Tầng Kiểu `ROS 2 Lifecycle Node` Nhận Nhiệm Vụ Giao Hàng, Tìm Đường `A*` Và Gửi Quỹ Đạo Xuống MCU Qua `COBS Link`): Kiểm soát nhịp nhàng chuyển trạng thái khởi động, hoạt động, tạm dừng và khẩn cấp giữa hai tầng tính; Day 54 (Thực Chiến Tích Hợp Nhúng (6/6): Kiểm Tra Khớp Nối Giao Diện Toàn Hệ Thống & Thiết Lập Ngân Sách Bộ Nhớ Tĩnh (`SRAM <= 64KB`, `0 Byte Heap`) Trước 10 Ngày Capstone): Xác nhận mọi mô-đun con biên dịch sạch với cờ cảnh báo khắt khe nhất; Day 55 (Capstone Khóa 4 (Ngày 1/10): Khởi Động Hệ Thống `AeroRover` — Tự Kiểm Tra Đầu Ngày `POST`, Khởi Tạo 5 Tác Vụ `FreeRTOS` Cấp Phát Tĩnh `100%` & Bộ Canh Gác Window Watchdog): Phân định rõ chu kỳ: `1kHz` Đọc cảm biến/PID, `200Hz` Định vị EKF, `50Hz` Bám đường Pure Pursuit, `2
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Capstone Khóa 4 (Ngày 3/10): Chạy Thử Nghiệm Nhiệm Vụ Giao Hàng Đa Điểm Tự Động Trong Bản Sao Số Nhà Kho Có Chướng Ngại Vật Tĩnh Và Người Đi Bộ Xuất Hiện Bất Ngờ! (Xe tự động tìm đường vòng qua kệ hàng và phanh êm dừng hẳn khi người đi cắt ngang vùng LiDAR rồi tiếp tục hành trình)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ngăn xếp điều khiển chuyển động khép kín `aerorover/firmware/motion_stack.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ngăn xếp điều khiển chuyển động khép kín `aerorover/firmware/motion_stack.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đo đạc độ lệch nhịp vòng lặp chính luôn dưới 20 micro-giây và sai số bám quỹ đạo dưới 1.5cm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 2/10): Kết Nối Khép Kín Vòng Điều Khiển `Sensor DMA → EKF Pose → Pure Pursuit → Trapezoidal Limiter → Dual-Wheel PID`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo đạc độ lệch nhịp vòng lặp chính luôn dưới 20 micro-giây và sai số bám quỹ đạo dưới 1.5cm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ngăn xếp điều khiển chuyển động khép kín `aerorover/firmware/motion_stack.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Ngăn xếp điều khiển chuyển động khép kín `aerorover/firmware/motion_stack.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day56 #capstone #closed_loop_motion_stack

---

## Day 57 — Capstone Khóa 4 (Ngày 3/10): Chạy Thử Nghiệm Nhiệm Vụ Giao Hàng Đa Điểm Tự Động Trong Bản Sao Số Nhà Kho Có Chướng Ngại Vật Tĩnh Và Người Đi Bộ Xuất Hiện Bất Ngờ!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xe tự động tìm đường vòng qua kệ hàng và phanh êm dừng hẳn khi người đi cắt ngang vùng LiDAR rồi tiếp tục hành trình
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 53 (Thực Chiến Tích Hợp Nhúng (5/6): Xây Dựng Nút Thượng Tầng Kiểu `ROS 2 Lifecycle Node` Nhận Nhiệm Vụ Giao Hàng, Tìm Đường `A*` Và Gửi Quỹ Đạo Xuống MCU Qua `COBS Link`): Kiểm soát nhịp nhàng chuyển trạng thái khởi động, hoạt động, tạm dừng và khẩn cấp giữa hai tầng tính; Day 54 (Thực Chiến Tích Hợp Nhúng (6/6): Kiểm Tra Khớp Nối Giao Diện Toàn Hệ Thống & Thiết Lập Ngân Sách Bộ Nhớ Tĩnh (`SRAM <= 64KB`, `0 Byte Heap`) Trước 10 Ngày Capstone): Xác nhận mọi mô-đun con biên dịch sạch với cờ cảnh báo khắt khe nhất; Day 55 (Capstone Khóa 4 (Ngày 1/10): Khởi Động Hệ Thống `AeroRover` — Tự Kiểm Tra Đầu Ngày `POST`, Khởi Tạo 5 Tác Vụ `FreeRTOS` Cấp Phát Tĩnh `100%` & Bộ Canh Gác Window Watchdog): Phân định rõ chu kỳ: `1kHz` Đọc cảm biến/PID, `200Hz` Định vị EKF, `50Hz` Bám đường Pure Pursuit, `2; Day 56 (Capstone Khóa 4 (Ngày 2/10): Kết Nối Khép Kín Vòng Điều Khiển `Sensor DMA → EKF Pose → Pure Pursuit → Trapezoidal Limiter → Dual-Wheel PID`): Đo đạc độ lệch nhịp vòng lặp chính luôn dưới 20 micro-giây và sai số bám quỹ đạo dưới 1.5cm
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Capstone Khóa 4 (Ngày 4/10): Tích Hợp Nạp Cập Nhật Firmware Từ Xa `Dual-Bank A/B OTA` Có Kiểm Chứng `SHA-256` & Giả Lập Mất Điện Giữa Lúc Đang Ghi Flash 67%! (Xác nhận bộ nạp khởi động phát hiện bản mới chưa hoàn tất, giữ nguyên bản cũ chạy ổn định và cho phép tải lại sau đó)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản vận hành tự hành nhà kho xuất bản đồ đường chạy trực quan `SVG` `aerorover/sim/warehouse_run.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản vận hành tự hành nhà kho xuất bản đồ đường chạy trực quan `SVG` `aerorover/sim/warehouse_run.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xe tự động tìm đường vòng qua kệ hàng và phanh êm dừng hẳn khi người đi cắt ngang vùng LiDAR rồ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 3/10): Chạy Thử Nghiệm Nhiệm Vụ Giao Hàng Đa Điểm Tự Động Trong Bản Sao Số Nhà Kho Có Chướng Ngại Vật Tĩnh Và Người Đi Bộ Xuất Hiện Bất Ngờ!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xe tự động tìm đường vòng qua kệ hàng và phanh êm dừng hẳn khi người đi cắt ngang vùng LiDAR rồi tiếp tục hành trình
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản vận hành tự hành nhà kho xuất bản đồ đường chạy trực quan `SVG` `aerorover/sim/warehouse_run.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản vận hành tự hành nhà kho xuất bản đồ đường chạy trực quan `SVG` `aerorover/sim/warehouse_run.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day57 #capstone #autonomous_warehouse_sim

---

## Day 58 — Capstone Khóa 4 (Ngày 4/10): Tích Hợp Nạp Cập Nhật Firmware Từ Xa `Dual-Bank A/B OTA` Có Kiểm Chứng `SHA-256` & Giả Lập Mất Điện Giữa Lúc Đang Ghi Flash 67%!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác nhận bộ nạp khởi động phát hiện bản mới chưa hoàn tất, giữ nguyên bản cũ chạy ổn định và cho phép tải lại sau đó
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 54 (Thực Chiến Tích Hợp Nhúng (6/6): Kiểm Tra Khớp Nối Giao Diện Toàn Hệ Thống & Thiết Lập Ngân Sách Bộ Nhớ Tĩnh (`SRAM <= 64KB`, `0 Byte Heap`) Trước 10 Ngày Capstone): Xác nhận mọi mô-đun con biên dịch sạch với cờ cảnh báo khắt khe nhất; Day 55 (Capstone Khóa 4 (Ngày 1/10): Khởi Động Hệ Thống `AeroRover` — Tự Kiểm Tra Đầu Ngày `POST`, Khởi Tạo 5 Tác Vụ `FreeRTOS` Cấp Phát Tĩnh `100%` & Bộ Canh Gác Window Watchdog): Phân định rõ chu kỳ: `1kHz` Đọc cảm biến/PID, `200Hz` Định vị EKF, `50Hz` Bám đường Pure Pursuit, `2; Day 56 (Capstone Khóa 4 (Ngày 2/10): Kết Nối Khép Kín Vòng Điều Khiển `Sensor DMA → EKF Pose → Pure Pursuit → Trapezoidal Limiter → Dual-Wheel PID`): Đo đạc độ lệch nhịp vòng lặp chính luôn dưới 20 micro-giây và sai số bám quỹ đạo dưới 1.5cm; Day 57 (Capstone Khóa 4 (Ngày 3/10): Chạy Thử Nghiệm Nhiệm Vụ Giao Hàng Đa Điểm Tự Động Trong Bản Sao Số Nhà Kho Có Chướng Ngại Vật Tĩnh Và Người Đi Bộ Xuất Hiện Bất Ngờ!): Xe tự động tìm đường vòng qua kệ hàng và phanh êm dừng hẳn khi người đi cắt ngang vùng LiDAR rồi tiế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Capstone Khóa 4 (Ngày 5/10): Tích Hợp Hộp Đen Ghi Sự Kiện Nén, Lưu Tham Số Hiệu Chuẩn `Wear-Leveling Flash` & Cổng Lệnh Chẩn Đoán Trực Tiếp `Diagnostic Shell` (Cho phép kỹ sư bảo trì kết nối cáp đọc ngay lịch sử lỗi, mức nước ngăn xếp từng tác vụ và tinh chỉnh thông số an toàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ cập nhật `A/B OTA` chịu lỗi sập nguồn trong `aerorover/bootloader/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ cập nhật `A/B OTA` chịu lỗi sập nguồn trong `aerorover/bootloader/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác nhận bộ nạp khởi động phát hiện bản mới chưa hoàn tất, giữ nguyên bản cũ chạy ổn định và ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 4/10): Tích Hợp Nạp Cập Nhật Firmware Từ Xa `Dual-Bank A/B OTA` Có Kiểm Chứng `SHA-256` & Giả Lập Mất Điện Giữa Lúc Đang Ghi Flash 67%!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác nhận bộ nạp khởi động phát hiện bản mới chưa hoàn tất, giữ nguyên bản cũ chạy ổn định và cho phép tải lại sau đó
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ cập nhật `A/B OTA` chịu lỗi sập nguồn trong `aerorover/bootloader/`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ cập nhật `A/B OTA` chịu lỗi sập nguồn trong `aerorover/bootloader/`

**Tags:** #cpp4_embedded_rtos_robotics #day58 #capstone #powerfail_safe_ota_test

---

## Day 59 — Capstone Khóa 4 (Ngày 5/10): Tích Hợp Hộp Đen Ghi Sự Kiện Nén, Lưu Tham Số Hiệu Chuẩn `Wear-Leveling Flash` & Cổng Lệnh Chẩn Đoán Trực Tiếp `Diagnostic Shell`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép kỹ sư bảo trì kết nối cáp đọc ngay lịch sử lỗi, mức nước ngăn xếp từng tác vụ và tinh chỉnh thông số an toàn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 55 (Capstone Khóa 4 (Ngày 1/10): Khởi Động Hệ Thống `AeroRover` — Tự Kiểm Tra Đầu Ngày `POST`, Khởi Tạo 5 Tác Vụ `FreeRTOS` Cấp Phát Tĩnh `100%` & Bộ Canh Gác Window Watchdog): Phân định rõ chu kỳ: `1kHz` Đọc cảm biến/PID, `200Hz` Định vị EKF, `50Hz` Bám đường Pure Pursuit, `2; Day 56 (Capstone Khóa 4 (Ngày 2/10): Kết Nối Khép Kín Vòng Điều Khiển `Sensor DMA → EKF Pose → Pure Pursuit → Trapezoidal Limiter → Dual-Wheel PID`): Đo đạc độ lệch nhịp vòng lặp chính luôn dưới 20 micro-giây và sai số bám quỹ đạo dưới 1.5cm; Day 57 (Capstone Khóa 4 (Ngày 3/10): Chạy Thử Nghiệm Nhiệm Vụ Giao Hàng Đa Điểm Tự Động Trong Bản Sao Số Nhà Kho Có Chướng Ngại Vật Tĩnh Và Người Đi Bộ Xuất Hiện Bất Ngờ!): Xe tự động tìm đường vòng qua kệ hàng và phanh êm dừng hẳn khi người đi cắt ngang vùng LiDAR rồi tiế; Day 58 (Capstone Khóa 4 (Ngày 4/10): Tích Hợp Nạp Cập Nhật Firmware Từ Xa `Dual-Bank A/B OTA` Có Kiểm Chứng `SHA-256` & Giả Lập Mất Điện Giữa Lúc Đang Ghi Flash 67%!): Xác nhận bộ nạp khởi động phát hiện bản mới chưa hoàn tất, giữ nguyên bản cũ chạy ổn định và cho phé
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Capstone Khóa 4 (Ngày 6/10): Chiến Dịch Kiểm Thử Tiêm Lỗi Tự Động 50 Kịch Bản Khắc Nghiệt (Tuột Encoder, Treo IMU, Đứt Dây CAN, Kẹt Bánh Xe, Quá Nhiệt Pin BMS)! (100% kịch bản lỗi phần cứng đều được `SafetySupervisor` phát hiện trong `< 10ms` và đưa xe về trạng thái phanh an toàn!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ hộp đen và vỏ lệnh bảo trì `aerorover/diagnostics/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ hộp đen và vỏ lệnh bảo trì `aerorover/diagnostics/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép kỹ sư bảo trì kết nối cáp đọc ngay lịch sử lỗi, mức nước ngăn xếp từng tác vụ và tinh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 5/10): Tích Hợp Hộp Đen Ghi Sự Kiện Nén, Lưu Tham Số Hiệu Chuẩn `Wear-Leveling Flash` & Cổng Lệnh Chẩn Đoán Trực Tiếp `Diagnostic Shell`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép kỹ sư bảo trì kết nối cáp đọc ngay lịch sử lỗi, mức nước ngăn xếp từng tác vụ và tinh chỉnh thông số an toàn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ hộp đen và vỏ lệnh bảo trì `aerorover/diagnostics/`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ hộp đen và vỏ lệnh bảo trì `aerorover/diagnostics/`

**Tags:** #cpp4_embedded_rtos_robotics #day59 #capstone #blackbox_and_diag_shell

---

## Day 60 — Capstone Khóa 4 (Ngày 6/10): Chiến Dịch Kiểm Thử Tiêm Lỗi Tự Động 50 Kịch Bản Khắc Nghiệt (Tuột Encoder, Treo IMU, Đứt Dây CAN, Kẹt Bánh Xe, Quá Nhiệt Pin BMS)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** 100% kịch bản lỗi phần cứng đều được `SafetySupervisor` phát hiện trong `< 10ms` và đưa xe về trạng thái phanh an toàn!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 56 (Capstone Khóa 4 (Ngày 2/10): Kết Nối Khép Kín Vòng Điều Khiển `Sensor DMA → EKF Pose → Pure Pursuit → Trapezoidal Limiter → Dual-Wheel PID`): Đo đạc độ lệch nhịp vòng lặp chính luôn dưới 20 micro-giây và sai số bám quỹ đạo dưới 1.5cm; Day 57 (Capstone Khóa 4 (Ngày 3/10): Chạy Thử Nghiệm Nhiệm Vụ Giao Hàng Đa Điểm Tự Động Trong Bản Sao Số Nhà Kho Có Chướng Ngại Vật Tĩnh Và Người Đi Bộ Xuất Hiện Bất Ngờ!): Xe tự động tìm đường vòng qua kệ hàng và phanh êm dừng hẳn khi người đi cắt ngang vùng LiDAR rồi tiế; Day 58 (Capstone Khóa 4 (Ngày 4/10): Tích Hợp Nạp Cập Nhật Firmware Từ Xa `Dual-Bank A/B OTA` Có Kiểm Chứng `SHA-256` & Giả Lập Mất Điện Giữa Lúc Đang Ghi Flash 67%!): Xác nhận bộ nạp khởi động phát hiện bản mới chưa hoàn tất, giữ nguyên bản cũ chạy ổn định và cho phé; Day 59 (Capstone Khóa 4 (Ngày 5/10): Tích Hợp Hộp Đen Ghi Sự Kiện Nén, Lưu Tham Số Hiệu Chuẩn `Wear-Leveling Flash` & Cổng Lệnh Chẩn Đoán Trực Tiếp `Diagnostic Shell`): Cho phép kỹ sư bảo trì kết nối cáp đọc ngay lịch sử lỗi, mức nước ngăn xếp từng tác vụ và tinh chỉnh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Capstone Khóa 4 (Ngày 7/10): Kiểm Toán Tĩnh Toàn Bộ Mã Nguồn Theo Kỷ Luật `MISRA C++` (`clang-tidy`, Kiểm Tra Bảng Ký Hiệu ELF Xác Nhận `0` Tham Chiếu Tới `malloc / free / __cxa_throw`!) (Bằng chứng toán học từ tệp nhị phân biên dịch chứng minh hệ thống miễn nhiễm hoàn toàn với phân mảnh bộ nhớ động)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tiêm lỗi phần cứng tự động `aerorover/tests/hil_fault_campaign.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tiêm lỗi phần cứng tự động `aerorover/tests/hil_fault_campaign.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: 100% kịch bản lỗi phần cứng đều được `SafetySupervisor` phát hiện trong `< 10ms` và đưa xe về t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 6/10): Chiến Dịch Kiểm Thử Tiêm Lỗi Tự Động 50 Kịch Bản Khắc Nghiệt (Tuột Encoder, Treo IMU, Đứt Dây CAN, Kẹt Bánh Xe, Quá Nhiệt Pin BMS)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: 100% kịch bản lỗi phần cứng đều được `SafetySupervisor` phát hiện trong `< 10ms` và đưa xe về trạng thái phanh an toàn!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tiêm lỗi phần cứng tự động `aerorover/tests/hil_fault_campaign.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tiêm lỗi phần cứng tự động `aerorover/tests/hil_fault_campaign.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day60 #capstone #fifty_fault_hil_suite

---

## Day 61 — Capstone Khóa 4 (Ngày 7/10): Kiểm Toán Tĩnh Toàn Bộ Mã Nguồn Theo Kỷ Luật `MISRA C++` (`clang-tidy`, Kiểm Tra Bảng Ký Hiệu ELF Xác Nhận `0` Tham Chiếu Tới `malloc / free / __cxa_throw`!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bằng chứng toán học từ tệp nhị phân biên dịch chứng minh hệ thống miễn nhiễm hoàn toàn với phân mảnh bộ nhớ động
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 57 (Capstone Khóa 4 (Ngày 3/10): Chạy Thử Nghiệm Nhiệm Vụ Giao Hàng Đa Điểm Tự Động Trong Bản Sao Số Nhà Kho Có Chướng Ngại Vật Tĩnh Và Người Đi Bộ Xuất Hiện Bất Ngờ!): Xe tự động tìm đường vòng qua kệ hàng và phanh êm dừng hẳn khi người đi cắt ngang vùng LiDAR rồi tiế; Day 58 (Capstone Khóa 4 (Ngày 4/10): Tích Hợp Nạp Cập Nhật Firmware Từ Xa `Dual-Bank A/B OTA` Có Kiểm Chứng `SHA-256` & Giả Lập Mất Điện Giữa Lúc Đang Ghi Flash 67%!): Xác nhận bộ nạp khởi động phát hiện bản mới chưa hoàn tất, giữ nguyên bản cũ chạy ổn định và cho phé; Day 59 (Capstone Khóa 4 (Ngày 5/10): Tích Hợp Hộp Đen Ghi Sự Kiện Nén, Lưu Tham Số Hiệu Chuẩn `Wear-Leveling Flash` & Cổng Lệnh Chẩn Đoán Trực Tiếp `Diagnostic Shell`): Cho phép kỹ sư bảo trì kết nối cáp đọc ngay lịch sử lỗi, mức nước ngăn xếp từng tác vụ và tinh chỉnh; Day 60 (Capstone Khóa 4 (Ngày 6/10): Chiến Dịch Kiểm Thử Tiêm Lỗi Tự Động 50 Kịch Bản Khắc Nghiệt (Tuột Encoder, Treo IMU, Đứt Dây CAN, Kẹt Bánh Xe, Quá Nhiệt Pin BMS)!): 100% kịch bản lỗi phần cứng đều được `SafetySupervisor` phát hiện trong `< 10ms` và đưa xe về trạng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Capstone Khóa 4 (Ngày 8/10): Đo Kiểm Mức Nước Cao Nhất Ngăn Xếp (`Stack Watermark < 70%`) & Phân Vị Độ Trễ Lệch Nhịp `Jitter` Qua 1 Triệu Chu Kỳ Điều Khiển Liên Tục (Chứng minh dư địa an toàn rộng rãi về cả RAM, Flash lẫn CPU cho hoạt động công nghiệp dài ngày)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo kiểm toán ký hiệu nhị phân và phân tích mã tĩnh sạch lỗi
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo kiểm toán ký hiệu nhị phân và phân tích mã tĩnh sạch lỗi; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bằng chứng toán học từ tệp nhị phân biên dịch chứng minh hệ thống miễn nhiễm hoàn toàn với phân
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 7/10): Kiểm Toán Tĩnh Toàn Bộ Mã Nguồn Theo Kỷ Luật `MISRA C++` (`clang-tidy`, Kiểm Tra Bảng Ký Hiệu ELF Xác Nhận `0` Tham Chiếu Tới `malloc / free / __cxa_throw`!)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bằng chứng toán học từ tệp nhị phân biên dịch chứng minh hệ thống miễn nhiễm hoàn toàn với phân mảnh bộ nhớ động
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo kiểm toán ký hiệu nhị phân và phân tích mã tĩnh sạch lỗi
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo kiểm toán ký hiệu nhị phân và phân tích mã tĩnh sạch lỗi

**Tags:** #cpp4_embedded_rtos_robotics #day61 #capstone #zero_malloc_elf_verified

---

## Day 62 — Capstone Khóa 4 (Ngày 8/10): Đo Kiểm Mức Nước Cao Nhất Ngăn Xếp (`Stack Watermark < 70%`) & Phân Vị Độ Trễ Lệch Nhịp `Jitter` Qua 1 Triệu Chu Kỳ Điều Khiển Liên Tục
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh dư địa an toàn rộng rãi về cả RAM, Flash lẫn CPU cho hoạt động công nghiệp dài ngày
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 58 (Capstone Khóa 4 (Ngày 4/10): Tích Hợp Nạp Cập Nhật Firmware Từ Xa `Dual-Bank A/B OTA` Có Kiểm Chứng `SHA-256` & Giả Lập Mất Điện Giữa Lúc Đang Ghi Flash 67%!): Xác nhận bộ nạp khởi động phát hiện bản mới chưa hoàn tất, giữ nguyên bản cũ chạy ổn định và cho phé; Day 59 (Capstone Khóa 4 (Ngày 5/10): Tích Hợp Hộp Đen Ghi Sự Kiện Nén, Lưu Tham Số Hiệu Chuẩn `Wear-Leveling Flash` & Cổng Lệnh Chẩn Đoán Trực Tiếp `Diagnostic Shell`): Cho phép kỹ sư bảo trì kết nối cáp đọc ngay lịch sử lỗi, mức nước ngăn xếp từng tác vụ và tinh chỉnh; Day 60 (Capstone Khóa 4 (Ngày 6/10): Chiến Dịch Kiểm Thử Tiêm Lỗi Tự Động 50 Kịch Bản Khắc Nghiệt (Tuột Encoder, Treo IMU, Đứt Dây CAN, Kẹt Bánh Xe, Quá Nhiệt Pin BMS)!): 100% kịch bản lỗi phần cứng đều được `SafetySupervisor` phát hiện trong `< 10ms` và đưa xe về trạng ; Day 61 (Capstone Khóa 4 (Ngày 7/10): Kiểm Toán Tĩnh Toàn Bộ Mã Nguồn Theo Kỷ Luật `MISRA C++` (`clang-tidy`, Kiểm Tra Bảng Ký Hiệu ELF Xác Nhận `0` Tham Chiếu Tới `malloc / free / __cxa_throw`!)): Bằng chứng toán học từ tệp nhị phân biên dịch chứng minh hệ thống miễn nhiễm hoàn toàn với phân mảnh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Capstone Khóa 4 (Ngày 9/10): Công Cụ Đọc Giải Mã Tệp Hộp Đen Thực Địa & Vẽ Đồ Thị Đối Chiếu Đáp Ứng `PID / Kalman / Quỹ Đạo` Phục Vụ Nghiệm Thu Kỹ Thuật (Biến dữ liệu nhị phân thu từ robot thành bộ biểu đồ chẩn đoán trực quan sắc nét)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo đo lường tài nguyên thời gian thực `aerorover_realtime_metrics.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo đo lường tài nguyên thời gian thực `aerorover_realtime_metrics.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh dư địa an toàn rộng rãi về cả RAM, Flash lẫn CPU cho hoạt động công nghiệp dài ngày
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 8/10): Đo Kiểm Mức Nước Cao Nhất Ngăn Xếp (`Stack Watermark < 70%`) & Phân Vị Độ Trễ Lệch Nhịp `Jitter` Qua 1 Triệu Chu Kỳ Điều Khiển Liên Tục
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh dư địa an toàn rộng rãi về cả RAM, Flash lẫn CPU cho hoạt động công nghiệp dài ngày
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo đo lường tài nguyên thời gian thực `aerorover_realtime_metrics.md`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo đo lường tài nguyên thời gian thực `aerorover_realtime_metrics.md`

**Tags:** #cpp4_embedded_rtos_robotics #day62 #capstone #stack_watermark_wcet_doc

---

## Day 63 — Capstone Khóa 4 (Ngày 9/10): Công Cụ Đọc Giải Mã Tệp Hộp Đen Thực Địa & Vẽ Đồ Thị Đối Chiếu Đáp Ứng `PID / Kalman / Quỹ Đạo` Phục Vụ Nghiệm Thu Kỹ Thuật
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biến dữ liệu nhị phân thu từ robot thành bộ biểu đồ chẩn đoán trực quan sắc nét
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 59 (Capstone Khóa 4 (Ngày 5/10): Tích Hợp Hộp Đen Ghi Sự Kiện Nén, Lưu Tham Số Hiệu Chuẩn `Wear-Leveling Flash` & Cổng Lệnh Chẩn Đoán Trực Tiếp `Diagnostic Shell`): Cho phép kỹ sư bảo trì kết nối cáp đọc ngay lịch sử lỗi, mức nước ngăn xếp từng tác vụ và tinh chỉnh; Day 60 (Capstone Khóa 4 (Ngày 6/10): Chiến Dịch Kiểm Thử Tiêm Lỗi Tự Động 50 Kịch Bản Khắc Nghiệt (Tuột Encoder, Treo IMU, Đứt Dây CAN, Kẹt Bánh Xe, Quá Nhiệt Pin BMS)!): 100% kịch bản lỗi phần cứng đều được `SafetySupervisor` phát hiện trong `< 10ms` và đưa xe về trạng ; Day 61 (Capstone Khóa 4 (Ngày 7/10): Kiểm Toán Tĩnh Toàn Bộ Mã Nguồn Theo Kỷ Luật `MISRA C++` (`clang-tidy`, Kiểm Tra Bảng Ký Hiệu ELF Xác Nhận `0` Tham Chiếu Tới `malloc / free / __cxa_throw`!)): Bằng chứng toán học từ tệp nhị phân biên dịch chứng minh hệ thống miễn nhiễm hoàn toàn với phân mảnh; Day 62 (Capstone Khóa 4 (Ngày 8/10): Đo Kiểm Mức Nước Cao Nhất Ngăn Xếp (`Stack Watermark < 70%`) & Phân Vị Độ Trễ Lệch Nhịp `Jitter` Qua 1 Triệu Chu Kỳ Điều Khiển Liên Tục): Chứng minh dư địa an toàn rộng rãi về cả RAM, Flash lẫn CPU cho hoạt động công nghiệp dài ngày
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Capstone Khóa 4 (Ngày 10/10): Đóng Gói Bàn Giao Hệ Thống `AeroRover Autonomous Controller v1.0` & Nghiệm Thu Tốt Nghiệp Khóa 4 — Tiến Vào Đồ Họa 3D, Game Engine & Qt 6 Khóa 5 (Hoàn thiện năng lực kỹ sư C++ nhúng, điều khiển tự động và robot công nghiệp chuẩn quốc tế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ công cụ phân tích hộp đen và trực quan hóa điều khiển `aerorover/tools/telemetry_inspector.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ công cụ phân tích hộp đen và trực quan hóa điều khiển `aerorover/tools/telemetry_inspector.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biến dữ liệu nhị phân thu từ robot thành bộ biểu đồ chẩn đoán trực quan sắc nét
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 9/10): Công Cụ Đọc Giải Mã Tệp Hộp Đen Thực Địa & Vẽ Đồ Thị Đối Chiếu Đáp Ứng `PID / Kalman / Quỹ Đạo` Phục Vụ Nghiệm Thu Kỹ Thuật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến dữ liệu nhị phân thu từ robot thành bộ biểu đồ chẩn đoán trực quan sắc nét
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ công cụ phân tích hộp đen và trực quan hóa điều khiển `aerorover/tools/telemetry_inspector.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ công cụ phân tích hộp đen và trực quan hóa điều khiển `aerorover/tools/telemetry_inspector.cpp`

**Tags:** #cpp4_embedded_rtos_robotics #day63 #capstone #telemetry_plot_inspector

---

## Day 64 — Capstone Khóa 4 (Ngày 10/10): Đóng Gói Bàn Giao Hệ Thống `AeroRover Autonomous Controller v1.0` & Nghiệm Thu Tốt Nghiệp Khóa 4 — Tiến Vào Đồ Họa 3D, Game Engine & Qt 6 Khóa 5
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Lập Trình Nhúng Bare-Metal C++, Thanh Ghi MMIO/DMA, FreeRTOS, MISRA C++ & Điều Khiển Robot Tự Hành (ROS 2) | Chương: Chương 2: Hệ Điều Hành Thời Gian Thực `FreeRTOS / Zephyr`, Chuẩn An Toàn `MISRA C++:2023`, Điều Khiển `PID / Kalman`, `OTA Bootloader`, `ROS 2` & Capstone (45 ngày) | Unit: Dual-Bank A/B OTA Bootloader an toàn mất điện, Chữ ký số firmware, Hệ sinh thái Robot hiện đại ROS 2 C++ (rclcpp Lifecycle Nodes, Zero-Copy Loaned Messages), Kiểm thử HIL/SIL & Capstone AeroRover (36 ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện năng lực kỹ sư C++ nhúng, điều khiển tự động và robot công nghiệp chuẩn quốc tế
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 60 (Capstone Khóa 4 (Ngày 6/10): Chiến Dịch Kiểm Thử Tiêm Lỗi Tự Động 50 Kịch Bản Khắc Nghiệt (Tuột Encoder, Treo IMU, Đứt Dây CAN, Kẹt Bánh Xe, Quá Nhiệt Pin BMS)!): 100% kịch bản lỗi phần cứng đều được `SafetySupervisor` phát hiện trong `< 10ms` và đưa xe về trạng ; Day 61 (Capstone Khóa 4 (Ngày 7/10): Kiểm Toán Tĩnh Toàn Bộ Mã Nguồn Theo Kỷ Luật `MISRA C++` (`clang-tidy`, Kiểm Tra Bảng Ký Hiệu ELF Xác Nhận `0` Tham Chiếu Tới `malloc / free / __cxa_throw`!)): Bằng chứng toán học từ tệp nhị phân biên dịch chứng minh hệ thống miễn nhiễm hoàn toàn với phân mảnh; Day 62 (Capstone Khóa 4 (Ngày 8/10): Đo Kiểm Mức Nước Cao Nhất Ngăn Xếp (`Stack Watermark < 70%`) & Phân Vị Độ Trễ Lệch Nhịp `Jitter` Qua 1 Triệu Chu Kỳ Điều Khiển Liên Tục): Chứng minh dư địa an toàn rộng rãi về cả RAM, Flash lẫn CPU cho hoạt động công nghiệp dài ngày; Day 63 (Capstone Khóa 4 (Ngày 9/10): Công Cụ Đọc Giải Mã Tệp Hộp Đen Thực Địa & Vẽ Đồ Thị Đối Chiếu Đáp Ứng `PID / Kalman / Quỹ Đạo` Phục Vụ Nghiệm Thu Kỹ Thuật): Biến dữ liệu nhị phân thu từ robot thành bộ biểu đồ chẩn đoán trực quan sắc nét
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ấn bản phát hành hoàn chỉnh `AeroRover v1.0` kèm hồ sơ an toàn thời gian thực
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ấn bản phát hành hoàn chỉnh `AeroRover v1.0` kèm hồ sơ an toàn thời gian thực; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện năng lực kỹ sư C++ nhúng, điều khiển tự động và robot công nghiệp chuẩn quốc tế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 10/10): Đóng Gói Bàn Giao Hệ Thống `AeroRover Autonomous Controller v1.0` & Nghiệm Thu Tốt Nghiệp Khóa 4 — Tiến Vào Đồ Họa 3D, Game Engine & Qt 6 Khóa 5
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện năng lực kỹ sư C++ nhúng, điều khiển tự động và robot công nghiệp chuẩn quốc tế
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ấn bản phát hành hoàn chỉnh `AeroRover v1.0` kèm hồ sơ an toàn thời gian thực
- Sản phẩm đầu ra tự kiểm chứng: Ấn bản phát hành hoàn chỉnh `AeroRover v1.0` kèm hồ sơ an toàn thời gian thực

**Tags:** #cpp4_embedded_rtos_robotics #day64 #capstone #cpp4_aerorover_signoff

---
