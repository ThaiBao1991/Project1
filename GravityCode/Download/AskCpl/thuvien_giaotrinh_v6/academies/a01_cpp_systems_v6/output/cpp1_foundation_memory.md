# Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống

> **Mã khóa:** `cpp1_foundation_memory` · **Tổng số ngày:** 68 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** Không (bắt đầu từ con số 0)
> **Mục tiêu:** Đi từ con số 0 làm chủ bản chất phần cứng, 4 pha biên dịch CMake/ELF, con trỏ & căn lề bộ nhớ, gỡ lỗi GDB + ASan/UBSan, nguyên lý sống còn RAII, Rule of Zero/Five, Move Semantics, Smart Pointers, std::variant và tự tay cài đặt 10 cấu trúc dữ liệu cấp hệ thống khép lại bằng động cơ lưu trữ bền vững MiniKV.

> **Lưu ý môi trường / an toàn:** Chạy mượt trên mọi máy tính cá nhân Windows/Linux/macOS cài đặt GCC 13+, Clang 17+ hoặc MSVC 2022+.

# Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan`

## Day 1 — Kiến Trúc Máy Tính Cho Lập Trình Viên C++: Chu Trình Nạp–Giải Mã–Thực Thi Lệnh CPU, Thanh Ghi, Thứ Tự Byte `Little-Endian vs Big-Endian` & Không Gian Địa Chỉ 64-Bit
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu vì sao C++ cho phép chạm trực tiếp vào biểu diễn byte phần cứng mà không qua máy ảo trung gian
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Giải Phẫu 4 Giai Đoạn Biên Dịch C++ (`g++ -E -S -c`): Từ Tiền Xử Lý `.ii`, Mã Hợp Ngữ `Assembly .s`, Tệp Đối Tượng `.o` Đến Thực Thi ELF / PE (Đọc bảng ký hiệu bằng `nm / objdump` và giải mã tên hàm đã bị biến đổi `Name Mangling (c++filt)`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chương trình kiểm tra Endianness và kích thước căn lề kiểu cơ sở `hw_arch_probe.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chương trình kiểm tra Endianness và kích thước căn lề kiểu cơ sở `hw_arch_probe.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu vì sao C++ cho phép chạm trực tiếp vào biểu diễn byte phần cứng mà không qua máy ảo trung
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Máy Tính Cho Lập Trình Viên C++: Chu Trình Nạp–Giải Mã–Thực Thi Lệnh CPU, Thanh Ghi, Thứ Tự Byte `Little-Endian vs Big-Endian` & Không Gian Địa Chỉ 64-Bit
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao C++ cho phép chạm trực tiếp vào biểu diễn byte phần cứng mà không qua máy ảo trung gian
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chương trình kiểm tra Endianness và kích thước căn lề kiểu cơ sở `hw_arch_probe.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Chương trình kiểm tra Endianness và kích thước căn lề kiểu cơ sở `hw_arch_probe.cpp`

**Tags:** #cpp1_foundation_memory #day1 #von_neumann_registers #little_endian_memory

---

## Day 2 — Giải Phẫu 4 Giai Đoạn Biên Dịch C++ (`g++ -E -S -c`): Từ Tiền Xử Lý `.ii`, Mã Hợp Ngữ `Assembly .s`, Tệp Đối Tượng `.o` Đến Thực Thi ELF / PE
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc bảng ký hiệu bằng `nm / objdump` và giải mã tên hàm đã bị biến đổi `Name Mangling (c++filt)`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc Máy Tính Cho Lập Trình Viên C++: Chu Trình Nạp–Giải Mã–Thực Thi Lệnh CPU, Thanh Ghi, Thứ Tự Byte `Little-Endian vs Big-Endian` & Không Gian Địa Chỉ 64-Bit): Hiểu vì sao C++ cho phép chạm trực tiếp vào biểu diễn byte phần cứng mà không qua máy ảo trung gian
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Thư Viện Liên Kết Tĩnh (`.a / .lib`) Đối Chiếu Thư Viện Liên Kết Động (`.so / .dll`), Quy Tắc Định Nghĩa Duy Nhất (`ODR`) & Lỗi `Undefined Reference` (Tách dự án đa tệp `.hpp / .cpp` sạch sẽ không bao giờ định nghĩa trùng hàm trong tệp tiêu đề)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản khảo sát 4 pha biên dịch và giải mã ký hiệu `lab01_compiler_stages/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản khảo sát 4 pha biên dịch và giải mã ký hiệu `lab01_compiler_stages/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc bảng ký hiệu bằng `nm / objdump` và giải mã tên hàm đã bị biến đổi `Name Mangling (c++filt)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu 4 Giai Đoạn Biên Dịch C++ (`g++ -E -S -c`): Từ Tiền Xử Lý `.ii`, Mã Hợp Ngữ `Assembly .s`, Tệp Đối Tượng `.o` Đến Thực Thi ELF / PE
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc bảng ký hiệu bằng `nm / objdump` và giải mã tên hàm đã bị biến đổi `Name Mangling (c++filt)`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản khảo sát 4 pha biên dịch và giải mã ký hiệu `lab01_compiler_stages/`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản khảo sát 4 pha biên dịch và giải mã ký hiệu `lab01_compiler_stages/`

**Tags:** #cpp1_foundation_memory #day2 #cpp_compilation_pipeline #elf_name_mangling

---

## Day 3 — Thư Viện Liên Kết Tĩnh (`.a / .lib`) Đối Chiếu Thư Viện Liên Kết Động (`.so / .dll`), Quy Tắc Định Nghĩa Duy Nhất (`ODR`) & Lỗi `Undefined Reference`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách dự án đa tệp `.hpp / .cpp` sạch sẽ không bao giờ định nghĩa trùng hàm trong tệp tiêu đề
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc Máy Tính Cho Lập Trình Viên C++: Chu Trình Nạp–Giải Mã–Thực Thi Lệnh CPU, Thanh Ghi, Thứ Tự Byte `Little-Endian vs Big-Endian` & Không Gian Địa Chỉ 64-Bit): Hiểu vì sao C++ cho phép chạm trực tiếp vào biểu diễn byte phần cứng mà không qua máy ảo trung gian; Day 2 (Giải Phẫu 4 Giai Đoạn Biên Dịch C++ (`g++ -E -S -c`): Từ Tiền Xử Lý `.ii`, Mã Hợp Ngữ `Assembly .s`, Tệp Đối Tượng `.o` Đến Thực Thi ELF / PE): Đọc bảng ký hiệu bằng `nm / objdump` và giải mã tên hàm đã bị biến đổi `Name Mangling (c++filt)`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Khởi Tạo Dự Án Chuẩn Công Nghiệp Với `Modern CMake (target_compile_features cxx_std_23)`, `CMakePresets.json` & Trình Dựng Siêu Tốc `Ninja` (Cấu hình tách biệt cấu hình `Debug` (bật Sanitizers) và `Release` (`-O3`) chạy đồng nhất trên Windows/Linux/macOS)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dự án mẫu đóng gói thư viện tĩnh và động đa tệp `multi_tu_linkage_lab/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dự án mẫu đóng gói thư viện tĩnh và động đa tệp `multi_tu_linkage_lab/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách dự án đa tệp `.hpp / .cpp` sạch sẽ không bao giờ định nghĩa trùng hàm trong tệp tiêu đề
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thư Viện Liên Kết Tĩnh (`.a / .lib`) Đối Chiếu Thư Viện Liên Kết Động (`.so / .dll`), Quy Tắc Định Nghĩa Duy Nhất (`ODR`) & Lỗi `Undefined Reference`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách dự án đa tệp `.hpp / .cpp` sạch sẽ không bao giờ định nghĩa trùng hàm trong tệp tiêu đề
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dự án mẫu đóng gói thư viện tĩnh và động đa tệp `multi_tu_linkage_lab/`
- Sản phẩm đầu ra tự kiểm chứng: Dự án mẫu đóng gói thư viện tĩnh và động đa tệp `multi_tu_linkage_lab/`

**Tags:** #cpp1_foundation_memory #day3 #static_shared_libraries #one_definition_rule

---

## Day 4 — Khởi Tạo Dự Án Chuẩn Công Nghiệp Với `Modern CMake (target_compile_features cxx_std_23)`, `CMakePresets.json` & Trình Dựng Siêu Tốc `Ninja`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình tách biệt cấu hình `Debug` (bật Sanitizers) và `Release` (`-O3`) chạy đồng nhất trên Windows/Linux/macOS
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc Máy Tính Cho Lập Trình Viên C++: Chu Trình Nạp–Giải Mã–Thực Thi Lệnh CPU, Thanh Ghi, Thứ Tự Byte `Little-Endian vs Big-Endian` & Không Gian Địa Chỉ 64-Bit): Hiểu vì sao C++ cho phép chạm trực tiếp vào biểu diễn byte phần cứng mà không qua máy ảo trung gian; Day 2 (Giải Phẫu 4 Giai Đoạn Biên Dịch C++ (`g++ -E -S -c`): Từ Tiền Xử Lý `.ii`, Mã Hợp Ngữ `Assembly .s`, Tệp Đối Tượng `.o` Đến Thực Thi ELF / PE): Đọc bảng ký hiệu bằng `nm / objdump` và giải mã tên hàm đã bị biến đổi `Name Mangling (c++filt)`; Day 3 (Thư Viện Liên Kết Tĩnh (`.a / .lib`) Đối Chiếu Thư Viện Liên Kết Động (`.so / .dll`), Quy Tắc Định Nghĩa Duy Nhất (`ODR`) & Lỗi `Undefined Reference`): Tách dự án đa tệp `.hpp / .cpp` sạch sẽ không bao giờ định nghĩa trùng hàm trong tệp tiêu đề
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Hệ Thống Số Nguyên Cố Định Độ Rộng (`<cstdint>`: `int32_t, uint64_t, size_t, ptrdiff_t`), Biểu Diễn Bù Hai & Hiểm Họa Tràn Số Có Dấu (`Signed Overflow UB`) (Chứng minh trình biên dịch có quyền xóa bỏ nhánh kiểm tra `if (x + 1 < x)` do giả định số có dấu không bao giờ tràn!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung dự án chuẩn `cpp23_cmake_starter/` tích hợp sẵn `CMakePresets.json`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung dự án chuẩn `cpp23_cmake_starter/` tích hợp sẵn `CMakePresets.json`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình tách biệt cấu hình `Debug` (bật Sanitizers) và `Release` (`-O3`) chạy đồng nhất trên W
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khởi Tạo Dự Án Chuẩn Công Nghiệp Với `Modern CMake (target_compile_features cxx_std_23)`, `CMakePresets.json` & Trình Dựng Siêu Tốc `Ninja`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình tách biệt cấu hình `Debug` (bật Sanitizers) và `Release` (`-O3`) chạy đồng nhất trên Windows/Linux/macOS
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung dự án chuẩn `cpp23_cmake_starter/` tích hợp sẵn `CMakePresets.json`
- Sản phẩm đầu ra tự kiểm chứng: Khung dự án chuẩn `cpp23_cmake_starter/` tích hợp sẵn `CMakePresets.json`

**Tags:** #cpp1_foundation_memory #day4 #modern_cmake_targets #cmake_presets_ninja

---

## Day 5 — Hệ Thống Số Nguyên Cố Định Độ Rộng (`<cstdint>`: `int32_t, uint64_t, size_t, ptrdiff_t`), Biểu Diễn Bù Hai & Hiểm Họa Tràn Số Có Dấu (`Signed Overflow UB`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: pitfalls_debug (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh trình biên dịch có quyền xóa bỏ nhánh kiểm tra `if (x + 1 < x)` do giả định số có dấu không bao giờ tràn!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc Máy Tính Cho Lập Trình Viên C++: Chu Trình Nạp–Giải Mã–Thực Thi Lệnh CPU, Thanh Ghi, Thứ Tự Byte `Little-Endian vs Big-Endian` & Không Gian Địa Chỉ 64-Bit): Hiểu vì sao C++ cho phép chạm trực tiếp vào biểu diễn byte phần cứng mà không qua máy ảo trung gian; Day 2 (Giải Phẫu 4 Giai Đoạn Biên Dịch C++ (`g++ -E -S -c`): Từ Tiền Xử Lý `.ii`, Mã Hợp Ngữ `Assembly .s`, Tệp Đối Tượng `.o` Đến Thực Thi ELF / PE): Đọc bảng ký hiệu bằng `nm / objdump` và giải mã tên hàm đã bị biến đổi `Name Mangling (c++filt)`; Day 3 (Thư Viện Liên Kết Tĩnh (`.a / .lib`) Đối Chiếu Thư Viện Liên Kết Động (`.so / .dll`), Quy Tắc Định Nghĩa Duy Nhất (`ODR`) & Lỗi `Undefined Reference`): Tách dự án đa tệp `.hpp / .cpp` sạch sẽ không bao giờ định nghĩa trùng hàm trong tệp tiêu đề; Day 4 (Khởi Tạo Dự Án Chuẩn Công Nghiệp Với `Modern CMake (target_compile_features cxx_std_23)`, `CMakePresets.json` & Trình Dựng Siêu Tốc `Ninja`): Cấu hình tách biệt cấu hình `Debug` (bật Sanitizers) và `Release` (`-O3`) chạy đồng nhất trên Window
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Khởi Tạo Đồng Nhất Bằng Ngoặc Nhọn `Brace Initialization {}`, Từ Khóa `auto` Có Kiểm Soát & Chặn Đứng Bẫy Thu Hẹp Kiểu Ngầm Định (`Narrowing`) (Khử lỗi kinh điển so sánh `int i = -1` với `size_t n = 5` khiến `-1 > 5` do ép kiểu sang không dấu!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ soi bit nhị phân bù hai và cộng kiểm tra tràn an toàn `safe_integer_math.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ soi bit nhị phân bù hai và cộng kiểm tra tràn an toàn `safe_integer_math.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh trình biên dịch có quyền xóa bỏ nhánh kiểm tra `if (x + 1 < x)` do giả định số có dấ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Thống Số Nguyên Cố Định Độ Rộng (`<cstdint>`: `int32_t, uint64_t, size_t, ptrdiff_t`), Biểu Diễn Bù Hai & Hiểm Họa Tràn Số Có Dấu (`Signed Overflow UB`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh trình biên dịch có quyền xóa bỏ nhánh kiểm tra `if (x + 1 < x)` do giả định số có dấu không bao giờ tràn!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ soi bit nhị phân bù hai và cộng kiểm tra tràn an toàn `safe_integer_math.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ soi bit nhị phân bù hai và cộng kiểm tra tràn an toàn `safe_integer_math.cpp`

**Tags:** #cpp1_foundation_memory #day5 #cstdint_twos_complement #signed_overflow_ub

---

## Day 6 — Khởi Tạo Đồng Nhất Bằng Ngoặc Nhọn `Brace Initialization {}`, Từ Khóa `auto` Có Kiểm Soát & Chặn Đứng Bẫy Thu Hẹp Kiểu Ngầm Định (`Narrowing`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: pitfalls_debug (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khử lỗi kinh điển so sánh `int i = -1` với `size_t n = 5` khiến `-1 > 5` do ép kiểu sang không dấu!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Giải Phẫu 4 Giai Đoạn Biên Dịch C++ (`g++ -E -S -c`): Từ Tiền Xử Lý `.ii`, Mã Hợp Ngữ `Assembly .s`, Tệp Đối Tượng `.o` Đến Thực Thi ELF / PE): Đọc bảng ký hiệu bằng `nm / objdump` và giải mã tên hàm đã bị biến đổi `Name Mangling (c++filt)`; Day 3 (Thư Viện Liên Kết Tĩnh (`.a / .lib`) Đối Chiếu Thư Viện Liên Kết Động (`.so / .dll`), Quy Tắc Định Nghĩa Duy Nhất (`ODR`) & Lỗi `Undefined Reference`): Tách dự án đa tệp `.hpp / .cpp` sạch sẽ không bao giờ định nghĩa trùng hàm trong tệp tiêu đề; Day 4 (Khởi Tạo Dự Án Chuẩn Công Nghiệp Với `Modern CMake (target_compile_features cxx_std_23)`, `CMakePresets.json` & Trình Dựng Siêu Tốc `Ninja`): Cấu hình tách biệt cấu hình `Debug` (bật Sanitizers) và `Release` (`-O3`) chạy đồng nhất trên Window; Day 5 (Hệ Thống Số Nguyên Cố Định Độ Rộng (`<cstdint>`: `int32_t, uint64_t, size_t, ptrdiff_t`), Biểu Diễn Bù Hai & Hiểm Họa Tràn Số Có Dấu (`Signed Overflow UB`)): Chứng minh trình biên dịch có quyền xóa bỏ nhánh kiểm tra `if (x + 1 < x)` do giả định số có dấu khô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Giải Phẫu Số Thực Dấu Phẩy Động `IEEE-754` (`float, double`: Bit Dấu, Số Mũ, Định Trị), Sai Số Tích Lũy `0.1 + 0.2 != 0.3`, `Inf / NaN` & So Sánh Epsilon (Khi nào tuyệt đối không dùng `double` để tính tiền tệ tài chính và cách viết hàm `almost_equal` chuẩn xác)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực hành phát hiện và sửa 12 lỗi ép kiểu ngầm định nguy hiểm `fix_narrowing_traps.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực hành phát hiện và sửa 12 lỗi ép kiểu ngầm định nguy hiểm `fix_narrowing_traps.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khử lỗi kinh điển so sánh `int i = -1` với `size_t n = 5` khiến `-1 > 5` do ép kiểu sang không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khởi Tạo Đồng Nhất Bằng Ngoặc Nhọn `Brace Initialization {}`, Từ Khóa `auto` Có Kiểm Soát & Chặn Đứng Bẫy Thu Hẹp Kiểu Ngầm Định (`Narrowing`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khử lỗi kinh điển so sánh `int i = -1` với `size_t n = 5` khiến `-1 > 5` do ép kiểu sang không dấu!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực hành phát hiện và sửa 12 lỗi ép kiểu ngầm định nguy hiểm `fix_narrowing_traps.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực hành phát hiện và sửa 12 lỗi ép kiểu ngầm định nguy hiểm `fix_narrowing_traps.cpp`

**Tags:** #cpp1_foundation_memory #day6 #uniform_brace_init #signed_unsigned_mismatch

---

## Day 7 — Giải Phẫu Số Thực Dấu Phẩy Động `IEEE-754` (`float, double`: Bit Dấu, Số Mũ, Định Trị), Sai Số Tích Lũy `0.1 + 0.2 != 0.3`, `Inf / NaN` & So Sánh Epsilon
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi nào tuyệt đối không dùng `double` để tính tiền tệ tài chính và cách viết hàm `almost_equal` chuẩn xác
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Thư Viện Liên Kết Tĩnh (`.a / .lib`) Đối Chiếu Thư Viện Liên Kết Động (`.so / .dll`), Quy Tắc Định Nghĩa Duy Nhất (`ODR`) & Lỗi `Undefined Reference`): Tách dự án đa tệp `.hpp / .cpp` sạch sẽ không bao giờ định nghĩa trùng hàm trong tệp tiêu đề; Day 4 (Khởi Tạo Dự Án Chuẩn Công Nghiệp Với `Modern CMake (target_compile_features cxx_std_23)`, `CMakePresets.json` & Trình Dựng Siêu Tốc `Ninja`): Cấu hình tách biệt cấu hình `Debug` (bật Sanitizers) và `Release` (`-O3`) chạy đồng nhất trên Window; Day 5 (Hệ Thống Số Nguyên Cố Định Độ Rộng (`<cstdint>`: `int32_t, uint64_t, size_t, ptrdiff_t`), Biểu Diễn Bù Hai & Hiểm Họa Tràn Số Có Dấu (`Signed Overflow UB`)): Chứng minh trình biên dịch có quyền xóa bỏ nhánh kiểm tra `if (x + 1 < x)` do giả định số có dấu khô; Day 6 (Khởi Tạo Đồng Nhất Bằng Ngoặc Nhọn `Brace Initialization {}`, Từ Khóa `auto` Có Kiểm Soát & Chặn Đứng Bẫy Thu Hẹp Kiểu Ngầm Định (`Narrowing`)): Khử lỗi kinh điển so sánh `int i = -1` với `size_t n = 5` khiến `-1 > 5` do ép kiểu sang không dấu!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Toán Tử Thao Tác Bit (`&, |, ^, ~, <<, >>`) & Thư Viện Chuẩn `<bit>` (`std::popcount, std::countl_zero, std::has_single_bit, std::rotl`) Cho Thanh Ghi & Giao Thức (Đóng gói và giải nén gói tin tiêu đề mạng 32-bit bằng mặt nạ bit tốc độ 1 chu kỳ CPU)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun giải mã bit IEEE-754 dùng `std::bit_cast` và so sánh số thực `float_inspector.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun giải mã bit IEEE-754 dùng `std::bit_cast` và so sánh số thực `float_inspector.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi nào tuyệt đối không dùng `double` để tính tiền tệ tài chính và cách viết hàm `almost_equal`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Số Thực Dấu Phẩy Động `IEEE-754` (`float, double`: Bit Dấu, Số Mũ, Định Trị), Sai Số Tích Lũy `0.1 + 0.2 != 0.3`, `Inf / NaN` & So Sánh Epsilon
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi nào tuyệt đối không dùng `double` để tính tiền tệ tài chính và cách viết hàm `almost_equal` chuẩn xác
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun giải mã bit IEEE-754 dùng `std::bit_cast` và so sánh số thực `float_inspector.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun giải mã bit IEEE-754 dùng `std::bit_cast` và so sánh số thực `float_inspector.cpp`

**Tags:** #cpp1_foundation_memory #day7 #ieee754_float_layout #epsilon_float_compare

---

## Day 8 — Toán Tử Thao Tác Bit (`&, |, ^, ~, <<, >>`) & Thư Viện Chuẩn `<bit>` (`std::popcount, std::countl_zero, std::has_single_bit, std::rotl`) Cho Thanh Ghi & Giao Thức
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đóng gói và giải nén gói tin tiêu đề mạng 32-bit bằng mặt nạ bit tốc độ 1 chu kỳ CPU
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Khởi Tạo Dự Án Chuẩn Công Nghiệp Với `Modern CMake (target_compile_features cxx_std_23)`, `CMakePresets.json` & Trình Dựng Siêu Tốc `Ninja`): Cấu hình tách biệt cấu hình `Debug` (bật Sanitizers) và `Release` (`-O3`) chạy đồng nhất trên Window; Day 5 (Hệ Thống Số Nguyên Cố Định Độ Rộng (`<cstdint>`: `int32_t, uint64_t, size_t, ptrdiff_t`), Biểu Diễn Bù Hai & Hiểm Họa Tràn Số Có Dấu (`Signed Overflow UB`)): Chứng minh trình biên dịch có quyền xóa bỏ nhánh kiểm tra `if (x + 1 < x)` do giả định số có dấu khô; Day 6 (Khởi Tạo Đồng Nhất Bằng Ngoặc Nhọn `Brace Initialization {}`, Từ Khóa `auto` Có Kiểm Soát & Chặn Đứng Bẫy Thu Hẹp Kiểu Ngầm Định (`Narrowing`)): Khử lỗi kinh điển so sánh `int i = -1` với `size_t n = 5` khiến `-1 > 5` do ép kiểu sang không dấu!; Day 7 (Giải Phẫu Số Thực Dấu Phẩy Động `IEEE-754` (`float, double`: Bit Dấu, Số Mũ, Định Trị), Sai Số Tích Lũy `0.1 + 0.2 != 0.3`, `Inf / NaN` & So Sánh Epsilon): Khi nào tuyệt đối không dùng `double` để tính tiền tệ tài chính và cách viết hàm `almost_equal` chuẩ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Cấu Trúc Điều Khiển Hiện Đại (`if / switch` Có Khởi Tạo Biến Cục Bộ, Thuộc Tính `[[nodiscard]], [[fallthrough]]`) & Kiểu Liệt Kê An Toàn `enum class` (Gắn `[[nodiscard]]` vào hàm trả mã lỗi để không ai được phép phớt lờ kết quả trả về)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ mã hóa/giải mã khung dữ liệu cảm biến nhị phân `bit_packet_codec.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ mã hóa/giải mã khung dữ liệu cảm biến nhị phân `bit_packet_codec.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đóng gói và giải nén gói tin tiêu đề mạng 32-bit bằng mặt nạ bit tốc độ 1 chu kỳ CPU
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Toán Tử Thao Tác Bit (`&, |, ^, ~, <<, >>`) & Thư Viện Chuẩn `<bit>` (`std::popcount, std::countl_zero, std::has_single_bit, std::rotl`) Cho Thanh Ghi & Giao Thức
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói và giải nén gói tin tiêu đề mạng 32-bit bằng mặt nạ bit tốc độ 1 chu kỳ CPU
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ mã hóa/giải mã khung dữ liệu cảm biến nhị phân `bit_packet_codec.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ mã hóa/giải mã khung dữ liệu cảm biến nhị phân `bit_packet_codec.cpp`

**Tags:** #cpp1_foundation_memory #day8 #bitwise_mask_packing #cpp20_std_bit_header

---

## Day 9 — Cấu Trúc Điều Khiển Hiện Đại (`if / switch` Có Khởi Tạo Biến Cục Bộ, Thuộc Tính `[[nodiscard]], [[fallthrough]]`) & Kiểu Liệt Kê An Toàn `enum class`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gắn `[[nodiscard]]` vào hàm trả mã lỗi để không ai được phép phớt lờ kết quả trả về
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 5 (Hệ Thống Số Nguyên Cố Định Độ Rộng (`<cstdint>`: `int32_t, uint64_t, size_t, ptrdiff_t`), Biểu Diễn Bù Hai & Hiểm Họa Tràn Số Có Dấu (`Signed Overflow UB`)): Chứng minh trình biên dịch có quyền xóa bỏ nhánh kiểm tra `if (x + 1 < x)` do giả định số có dấu khô; Day 6 (Khởi Tạo Đồng Nhất Bằng Ngoặc Nhọn `Brace Initialization {}`, Từ Khóa `auto` Có Kiểm Soát & Chặn Đứng Bẫy Thu Hẹp Kiểu Ngầm Định (`Narrowing`)): Khử lỗi kinh điển so sánh `int i = -1` với `size_t n = 5` khiến `-1 > 5` do ép kiểu sang không dấu!; Day 7 (Giải Phẫu Số Thực Dấu Phẩy Động `IEEE-754` (`float, double`: Bit Dấu, Số Mũ, Định Trị), Sai Số Tích Lũy `0.1 + 0.2 != 0.3`, `Inf / NaN` & So Sánh Epsilon): Khi nào tuyệt đối không dùng `double` để tính tiền tệ tài chính và cách viết hàm `almost_equal` chuẩ; Day 8 (Toán Tử Thao Tác Bit (`&, |, ^, ~, <<, >>`) & Thư Viện Chuẩn `<bit>` (`std::popcount, std::countl_zero, std::has_single_bit, std::rotl`) Cho Thanh Ghi & Giao Thức): Đóng gói và giải nén gói tin tiêu đề mạng 32-bit bằng mặt nạ bit tốc độ 1 chu kỳ CPU
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Thiết Kế Hàm C++: Nạp Chồng Hàm (`Function Overloading`), Cấm Ép Kiểu Bằng `= delete`, Đệ Quy Đuôi & Hàm Tính Ngay Lúc Biên Dịch `constexpr` (Tạo bảng tra `CRC32` gồm 256 phần tử ngay trong lúc biên dịch không tốn 1 nano-giây khởi tạo lúc chạy)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Máy trạng thái phân tích luồng lệnh điều khiển dùng `enum class` `command_fsm.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Máy trạng thái phân tích luồng lệnh điều khiển dùng `enum class` `command_fsm.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gắn `[[nodiscard]]` vào hàm trả mã lỗi để không ai được phép phớt lờ kết quả trả về
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Trúc Điều Khiển Hiện Đại (`if / switch` Có Khởi Tạo Biến Cục Bộ, Thuộc Tính `[[nodiscard]], [[fallthrough]]`) & Kiểu Liệt Kê An Toàn `enum class`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn `[[nodiscard]]` vào hàm trả mã lỗi để không ai được phép phớt lờ kết quả trả về
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Máy trạng thái phân tích luồng lệnh điều khiển dùng `enum class` `command_fsm.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Máy trạng thái phân tích luồng lệnh điều khiển dùng `enum class` `command_fsm.cpp`

**Tags:** #cpp1_foundation_memory #day9 #scoped_enum_class #nodiscard_if_init

---

## Day 10 — Thiết Kế Hàm C++: Nạp Chồng Hàm (`Function Overloading`), Cấm Ép Kiểu Bằng `= delete`, Đệ Quy Đuôi & Hàm Tính Ngay Lúc Biên Dịch `constexpr`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo bảng tra `CRC32` gồm 256 phần tử ngay trong lúc biên dịch không tốn 1 nano-giây khởi tạo lúc chạy
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 6 (Khởi Tạo Đồng Nhất Bằng Ngoặc Nhọn `Brace Initialization {}`, Từ Khóa `auto` Có Kiểm Soát & Chặn Đứng Bẫy Thu Hẹp Kiểu Ngầm Định (`Narrowing`)): Khử lỗi kinh điển so sánh `int i = -1` với `size_t n = 5` khiến `-1 > 5` do ép kiểu sang không dấu!; Day 7 (Giải Phẫu Số Thực Dấu Phẩy Động `IEEE-754` (`float, double`: Bit Dấu, Số Mũ, Định Trị), Sai Số Tích Lũy `0.1 + 0.2 != 0.3`, `Inf / NaN` & So Sánh Epsilon): Khi nào tuyệt đối không dùng `double` để tính tiền tệ tài chính và cách viết hàm `almost_equal` chuẩ; Day 8 (Toán Tử Thao Tác Bit (`&, |, ^, ~, <<, >>`) & Thư Viện Chuẩn `<bit>` (`std::popcount, std::countl_zero, std::has_single_bit, std::rotl`) Cho Thanh Ghi & Giao Thức): Đóng gói và giải nén gói tin tiêu đề mạng 32-bit bằng mặt nạ bit tốc độ 1 chu kỳ CPU; Day 9 (Cấu Trúc Điều Khiển Hiện Đại (`if / switch` Có Khởi Tạo Biến Cục Bộ, Thuộc Tính `[[nodiscard]], [[fallthrough]]`) & Kiểu Liệt Kê An Toàn `enum class`): Gắn `[[nodiscard]]` vào hàm trả mã lỗi để không ai được phép phớt lờ kết quả trả về
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Ôn Tập Nửa Đầu Chương 1: Chuỗi Biên Dịch `CMake`, Kiểu Số Học Bit, Khởi Tạo `{}` & Hàm `constexpr` Sạch Cảnh Báo (Tự kiểm tra toàn bộ quy trình dựng và kiểm thử chương trình C++23 dòng lệnh đầu tiên)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện tính kiểm tổng `CRC32` lúc biên dịch `constexpr_crc32.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện tính kiểm tổng `CRC32` lúc biên dịch `constexpr_crc32.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo bảng tra `CRC32` gồm 256 phần tử ngay trong lúc biên dịch không tốn 1 nano-giây khởi tạo lú
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Hàm C++: Nạp Chồng Hàm (`Function Overloading`), Cấm Ép Kiểu Bằng `= delete`, Đệ Quy Đuôi & Hàm Tính Ngay Lúc Biên Dịch `constexpr`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo bảng tra `CRC32` gồm 256 phần tử ngay trong lúc biên dịch không tốn 1 nano-giây khởi tạo lúc chạy
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện tính kiểm tổng `CRC32` lúc biên dịch `constexpr_crc32.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện tính kiểm tổng `CRC32` lúc biên dịch `constexpr_crc32.hpp`

**Tags:** #cpp1_foundation_memory #day10 #constexpr_functions #deleted_overloads_cpp

---

## Day 11 — Ôn Tập Nửa Đầu Chương 1: Chuỗi Biên Dịch `CMake`, Kiểu Số Học Bit, Khởi Tạo `{}` & Hàm `constexpr` Sạch Cảnh Báo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển | Loại bài: review (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự kiểm tra toàn bộ quy trình dựng và kiểm thử chương trình C++23 dòng lệnh đầu tiên
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Giải Phẫu Số Thực Dấu Phẩy Động `IEEE-754` (`float, double`: Bit Dấu, Số Mũ, Định Trị), Sai Số Tích Lũy `0.1 + 0.2 != 0.3`, `Inf / NaN` & So Sánh Epsilon): Khi nào tuyệt đối không dùng `double` để tính tiền tệ tài chính và cách viết hàm `almost_equal` chuẩ; Day 8 (Toán Tử Thao Tác Bit (`&, |, ^, ~, <<, >>`) & Thư Viện Chuẩn `<bit>` (`std::popcount, std::countl_zero, std::has_single_bit, std::rotl`) Cho Thanh Ghi & Giao Thức): Đóng gói và giải nén gói tin tiêu đề mạng 32-bit bằng mặt nạ bit tốc độ 1 chu kỳ CPU; Day 9 (Cấu Trúc Điều Khiển Hiện Đại (`if / switch` Có Khởi Tạo Biến Cục Bộ, Thuộc Tính `[[nodiscard]], [[fallthrough]]`) & Kiểu Liệt Kê An Toàn `enum class`): Gắn `[[nodiscard]]` vào hàm trả mã lỗi để không ai được phép phớt lờ kết quả trả về; Day 10 (Thiết Kế Hàm C++: Nạp Chồng Hàm (`Function Overloading`), Cấm Ép Kiểu Bằng `= delete`, Đệ Quy Đuôi & Hàm Tính Ngay Lúc Biên Dịch `constexpr`): Tạo bảng tra `CRC32` gồm 256 phần tử ngay trong lúc biên dịch không tốn 1 nano-giây khởi tạo lúc chạ
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tiện ích dòng lệnh chuyển đổi hệ cơ số và kiểm tra bit `u01_bit_converter_cli/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tiện ích dòng lệnh chuyển đổi hệ cơ số và kiểm tra bit `u01_bit_converter_cli/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự kiểm tra toàn bộ quy trình dựng và kiểm thử chương trình C++23 dòng lệnh đầu tiên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Nửa Đầu Chương 1: Chuỗi Biên Dịch `CMake`, Kiểu Số Học Bit, Khởi Tạo `{}` & Hàm `constexpr` Sạch Cảnh Báo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự kiểm tra toàn bộ quy trình dựng và kiểm thử chương trình C++23 dòng lệnh đầu tiên
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tiện ích dòng lệnh chuyển đổi hệ cơ số và kiểm tra bit `u01_bit_converter_cli/`
- Sản phẩm đầu ra tự kiểm chứng: Tiện ích dòng lệnh chuyển đổi hệ cơ số và kiểm tra bit `u01_bit_converter_cli/`

**Tags:** #cpp1_foundation_memory #day11 #review #cmake_cstdint_bitwise #constexpr_clean_code

---

## Day 12 — Bản Đồ Bộ Nhớ Tiến Trình (`Text, ROData, Data, BSS, Stack Frame, Heap`) & Quan Sát Thanh Ghi Ngăn Xếp `RSP / RBP` Khi Gọi Đệ Quy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** In địa chỉ thực tế của từng loại biến và đo chi phí tràn ngăn xếp `Stack Overflow` khi đệ quy quá sâu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Căn Lề Bộ Nhớ Phần Cứng (`alignof, alignas`) & Hiện Tượng Đệm Byte Trống Trong `struct` (`Struct Padding`): Giảm 30–50% RAM Chỉ Bằng Sắp Lại Thứ Tự Trường! (Đặt các trường `8-byte` trước, `4-byte` giữa, `1-byte` cuối giúp cấu trúc dữ liệu gọn khít đường nhớ đệm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chương trình lập bản đồ phân vùng địa chỉ bộ nhớ tiến trình `memory_segments_map.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chương trình lập bản đồ phân vùng địa chỉ bộ nhớ tiến trình `memory_segments_map.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: In địa chỉ thực tế của từng loại biến và đo chi phí tràn ngăn xếp `Stack Overflow` khi đệ quy q
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bản Đồ Bộ Nhớ Tiến Trình (`Text, ROData, Data, BSS, Stack Frame, Heap`) & Quan Sát Thanh Ghi Ngăn Xếp `RSP / RBP` Khi Gọi Đệ Quy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: In địa chỉ thực tế của từng loại biến và đo chi phí tràn ngăn xếp `Stack Overflow` khi đệ quy quá sâu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chương trình lập bản đồ phân vùng địa chỉ bộ nhớ tiến trình `memory_segments_map.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Chương trình lập bản đồ phân vùng địa chỉ bộ nhớ tiến trình `memory_segments_map.cpp`

**Tags:** #cpp1_foundation_memory #day12 #stack_vs_heap_segments #stack_frame_anatomy

---

## Day 13 — Căn Lề Bộ Nhớ Phần Cứng (`alignof, alignas`) & Hiện Tượng Đệm Byte Trống Trong `struct` (`Struct Padding`): Giảm 30–50% RAM Chỉ Bằng Sắp Lại Thứ Tự Trường!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đặt các trường `8-byte` trước, `4-byte` giữa, `1-byte` cuối giúp cấu trúc dữ liệu gọn khít đường nhớ đệm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Bản Đồ Bộ Nhớ Tiến Trình (`Text, ROData, Data, BSS, Stack Frame, Heap`) & Quan Sát Thanh Ghi Ngăn Xếp `RSP / RBP` Khi Gọi Đệ Quy): In địa chỉ thực tế của từng loại biến và đo chi phí tràn ngăn xếp `Stack Overflow` khi đệ quy quá sâ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Giải Phẫu Con Trỏ (`T*`), Toán Số Học Địa Chỉ, `nullptr` & Quy Luật Bất Di Bất Dịch `Const-Correctness` (`const T*` vs T* const vs const T* const) (Đọc ngược từ phải sang trái để không bao giờ nhầm 'con trỏ trỏ tới hằng' với 'con trỏ hằng')
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ phân tích độ lệch `offsetof` và tối ưu kích thước cấu trúc `struct_padding_lab.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ phân tích độ lệch `offsetof` và tối ưu kích thước cấu trúc `struct_padding_lab.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đặt các trường `8-byte` trước, `4-byte` giữa, `1-byte` cuối giúp cấu trúc dữ liệu gọn khít đườn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Căn Lề Bộ Nhớ Phần Cứng (`alignof, alignas`) & Hiện Tượng Đệm Byte Trống Trong `struct` (`Struct Padding`): Giảm 30–50% RAM Chỉ Bằng Sắp Lại Thứ Tự Trường!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặt các trường `8-byte` trước, `4-byte` giữa, `1-byte` cuối giúp cấu trúc dữ liệu gọn khít đường nhớ đệm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ phân tích độ lệch `offsetof` và tối ưu kích thước cấu trúc `struct_padding_lab.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ phân tích độ lệch `offsetof` và tối ưu kích thước cấu trúc `struct_padding_lab.cpp`

**Tags:** #cpp1_foundation_memory #day13 #memory_alignment_padding #struct_field_ordering

---

## Day 14 — Giải Phẫu Con Trỏ (`T*`), Toán Số Học Địa Chỉ, `nullptr` & Quy Luật Bất Di Bất Dịch `Const-Correctness` (`const T*` vs T* const vs const T* const)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc ngược từ phải sang trái để không bao giờ nhầm 'con trỏ trỏ tới hằng' với 'con trỏ hằng'
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Bản Đồ Bộ Nhớ Tiến Trình (`Text, ROData, Data, BSS, Stack Frame, Heap`) & Quan Sát Thanh Ghi Ngăn Xếp `RSP / RBP` Khi Gọi Đệ Quy): In địa chỉ thực tế của từng loại biến và đo chi phí tràn ngăn xếp `Stack Overflow` khi đệ quy quá sâ; Day 13 (Căn Lề Bộ Nhớ Phần Cứng (`alignof, alignas`) & Hiện Tượng Đệm Byte Trống Trong `struct` (`Struct Padding`): Giảm 30–50% RAM Chỉ Bằng Sắp Lại Thứ Tự Trường!): Đặt các trường `8-byte` trước, `4-byte` giữa, `1-byte` cuối giúp cấu trúc dữ liệu gọn khít đường nhớ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Tham Chiếu (`T&`, `const T&`): Khi Nào Truyền Tham Chiếu Hằng Và Khi Nào Truyền Giá Trị Trực Tiếp Rẻ Hơn Truyền Tham Chiếu (Kiểu Nhỏ `<= 16 Byte`: `int, double, span, string_view`)! (Truyền `const int&` tốn thêm một tầng giải tham chiếu con trỏ gián tiếp chậm hơn truyền `int` trong thanh ghi CPU!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun duyệt vùng đệm ảnh xám 2D phẳng qua con trỏ an toàn `grayscale_buffer_ptr.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun duyệt vùng đệm ảnh xám 2D phẳng qua con trỏ an toàn `grayscale_buffer_ptr.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc ngược từ phải sang trái để không bao giờ nhầm 'con trỏ trỏ tới hằng' với 'con trỏ hằng'
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Con Trỏ (`T*`), Toán Số Học Địa Chỉ, `nullptr` & Quy Luật Bất Di Bất Dịch `Const-Correctness` (`const T*` vs T* const vs const T* const)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc ngược từ phải sang trái để không bao giờ nhầm 'con trỏ trỏ tới hằng' với 'con trỏ hằng'
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun duyệt vùng đệm ảnh xám 2D phẳng qua con trỏ an toàn `grayscale_buffer_ptr.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun duyệt vùng đệm ảnh xám 2D phẳng qua con trỏ an toàn `grayscale_buffer_ptr.cpp`

**Tags:** #cpp1_foundation_memory #day14 #pointers_nullptr_cpp #const_correctness_rules

---

## Day 15 — Tham Chiếu (`T&`, `const T&`): Khi Nào Truyền Tham Chiếu Hằng Và Khi Nào Truyền Giá Trị Trực Tiếp Rẻ Hơn Truyền Tham Chiếu (Kiểu Nhỏ `<= 16 Byte`: `int, double, span, string_view`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Truyền `const int&` tốn thêm một tầng giải tham chiếu con trỏ gián tiếp chậm hơn truyền `int` trong thanh ghi CPU!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Bản Đồ Bộ Nhớ Tiến Trình (`Text, ROData, Data, BSS, Stack Frame, Heap`) & Quan Sát Thanh Ghi Ngăn Xếp `RSP / RBP` Khi Gọi Đệ Quy): In địa chỉ thực tế của từng loại biến và đo chi phí tràn ngăn xếp `Stack Overflow` khi đệ quy quá sâ; Day 13 (Căn Lề Bộ Nhớ Phần Cứng (`alignof, alignas`) & Hiện Tượng Đệm Byte Trống Trong `struct` (`Struct Padding`): Giảm 30–50% RAM Chỉ Bằng Sắp Lại Thứ Tự Trường!): Đặt các trường `8-byte` trước, `4-byte` giữa, `1-byte` cuối giúp cấu trúc dữ liệu gọn khít đường nhớ; Day 14 (Giải Phẫu Con Trỏ (`T*`), Toán Số Học Địa Chỉ, `nullptr` & Quy Luật Bất Di Bất Dịch `Const-Correctness` (`const T*` vs T* const vs const T* const)): Đọc ngược từ phải sang trái để không bao giờ nhầm 'con trỏ trỏ tới hằng' với 'con trỏ hằng'
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Mảng Tĩnh `std::array<T, N>` (Trên Stack) & Mảng Động Liên Tục `std::vector<T>` (Trên Heap): Cơ Chế Nhân Đôi `capacity()`, `reserve()` & Vô Hiệu Hóa Con Trỏ Khi Cấp Phát Lại! (Giữ phần tử đã lấy tham chiếu từ `vector` rồi gọi tiếp `push_back()` là một trong những lỗi `Use-After-Free` phổ biến nh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài đo thực nghiệm quy ước gọi hàm `ABI` giữa giá trị nhỏ và tham chiếu lớn `pass_convention_bench.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài đo thực nghiệm quy ước gọi hàm `ABI` giữa giá trị nhỏ và tham chiếu lớn `pass_convention_bench.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Truyền `const int&` tốn thêm một tầng giải tham chiếu con trỏ gián tiếp chậm hơn truyền `int` t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tham Chiếu (`T&`, `const T&`): Khi Nào Truyền Tham Chiếu Hằng Và Khi Nào Truyền Giá Trị Trực Tiếp Rẻ Hơn Truyền Tham Chiếu (Kiểu Nhỏ `<= 16 Byte`: `int, double, span, string_view`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền `const int&` tốn thêm một tầng giải tham chiếu con trỏ gián tiếp chậm hơn truyền `int` trong thanh ghi CPU!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài đo thực nghiệm quy ước gọi hàm `ABI` giữa giá trị nhỏ và tham chiếu lớn `pass_convention_bench.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bài đo thực nghiệm quy ước gọi hàm `ABI` giữa giá trị nhỏ và tham chiếu lớn `pass_convention_bench.cpp`

**Tags:** #cpp1_foundation_memory #day15 #lvalue_const_reference #register_passing_abi

---

## Day 16 — Mảng Tĩnh `std::array<T, N>` (Trên Stack) & Mảng Động Liên Tục `std::vector<T>` (Trên Heap): Cơ Chế Nhân Đôi `capacity()`, `reserve()` & Vô Hiệu Hóa Con Trỏ Khi Cấp Phát Lại!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ phần tử đã lấy tham chiếu từ `vector` rồi gọi tiếp `push_back()` là một trong những lỗi `Use-After-Free` phổ biến nhất!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Bản Đồ Bộ Nhớ Tiến Trình (`Text, ROData, Data, BSS, Stack Frame, Heap`) & Quan Sát Thanh Ghi Ngăn Xếp `RSP / RBP` Khi Gọi Đệ Quy): In địa chỉ thực tế của từng loại biến và đo chi phí tràn ngăn xếp `Stack Overflow` khi đệ quy quá sâ; Day 13 (Căn Lề Bộ Nhớ Phần Cứng (`alignof, alignas`) & Hiện Tượng Đệm Byte Trống Trong `struct` (`Struct Padding`): Giảm 30–50% RAM Chỉ Bằng Sắp Lại Thứ Tự Trường!): Đặt các trường `8-byte` trước, `4-byte` giữa, `1-byte` cuối giúp cấu trúc dữ liệu gọn khít đường nhớ; Day 14 (Giải Phẫu Con Trỏ (`T*`), Toán Số Học Địa Chỉ, `nullptr` & Quy Luật Bất Di Bất Dịch `Const-Correctness` (`const T*` vs T* const vs const T* const)): Đọc ngược từ phải sang trái để không bao giờ nhầm 'con trỏ trỏ tới hằng' với 'con trỏ hằng'; Day 15 (Tham Chiếu (`T&`, `const T&`): Khi Nào Truyền Tham Chiếu Hằng Và Khi Nào Truyền Giá Trị Trực Tiếp Rẻ Hơn Truyền Tham Chiếu (Kiểu Nhỏ `<= 16 Byte`: `int, double, span, string_view`)!): Truyền `const int&` tốn thêm một tầng giải tham chiếu con trỏ gián tiếp chậm hơn truyền `int` trong 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Xóa Sổ Mảng C Thô Bị Mất Kích Thước (`Array Decay`) Bằng `C++20 std::span<T>`: Một Hàm Duy Nhất Nhận Được Cả `C-Array`, `std::array` Lẫn std::vector Mà Không Sao Chép! (Sử dụng `subspan()`, `first()`, `last()` và `as_bytes()` an toàn, sạch sẽ với chi phí bằng đúng 1 cặp `(ptr, len)`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phòng thực hành tối ưu `reserve/emplace_back` và bắt lỗi vô hiệu hóa bộ lặp `vector_invalidation_lab.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phòng thực hành tối ưu `reserve/emplace_back` và bắt lỗi vô hiệu hóa bộ lặp `vector_invalidation_lab.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ phần tử đã lấy tham chiếu từ `vector` rồi gọi tiếp `push_back()` là một trong những lỗi `Us
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Mảng Tĩnh `std::array<T, N>` (Trên Stack) & Mảng Động Liên Tục `std::vector<T>` (Trên Heap): Cơ Chế Nhân Đôi `capacity()`, `reserve()` & Vô Hiệu Hóa Con Trỏ Khi Cấp Phát Lại!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ phần tử đã lấy tham chiếu từ `vector` rồi gọi tiếp `push_back()` là một trong những lỗi `Use-After-Free` phổ biến nhất!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phòng thực hành tối ưu `reserve/emplace_back` và bắt lỗi vô hiệu hóa bộ lặp `vector_invalidation_lab.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Phòng thực hành tối ưu `reserve/emplace_back` và bắt lỗi vô hiệu hóa bộ lặp `vector_invalidation_lab.cpp`

**Tags:** #cpp1_foundation_memory #day16 #std_vector_reallocation #iterator_invalidation

---

## Day 17 — Xóa Sổ Mảng C Thô Bị Mất Kích Thước (`Array Decay`) Bằng `C++20 std::span<T>`: Một Hàm Duy Nhất Nhận Được Cả `C-Array`, `std::array` Lẫn std::vector Mà Không Sao Chép!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng `subspan()`, `first()`, `last()` và `as_bytes()` an toàn, sạch sẽ với chi phí bằng đúng 1 cặp `(ptr, len)`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Căn Lề Bộ Nhớ Phần Cứng (`alignof, alignas`) & Hiện Tượng Đệm Byte Trống Trong `struct` (`Struct Padding`): Giảm 30–50% RAM Chỉ Bằng Sắp Lại Thứ Tự Trường!): Đặt các trường `8-byte` trước, `4-byte` giữa, `1-byte` cuối giúp cấu trúc dữ liệu gọn khít đường nhớ; Day 14 (Giải Phẫu Con Trỏ (`T*`), Toán Số Học Địa Chỉ, `nullptr` & Quy Luật Bất Di Bất Dịch `Const-Correctness` (`const T*` vs T* const vs const T* const)): Đọc ngược từ phải sang trái để không bao giờ nhầm 'con trỏ trỏ tới hằng' với 'con trỏ hằng'; Day 15 (Tham Chiếu (`T&`, `const T&`): Khi Nào Truyền Tham Chiếu Hằng Và Khi Nào Truyền Giá Trị Trực Tiếp Rẻ Hơn Truyền Tham Chiếu (Kiểu Nhỏ `<= 16 Byte`: `int, double, span, string_view`)!): Truyền `const int&` tốn thêm một tầng giải tham chiếu con trỏ gián tiếp chậm hơn truyền `int` trong ; Day 16 (Mảng Tĩnh `std::array<T, N>` (Trên Stack) & Mảng Động Liên Tục `std::vector<T>` (Trên Heap): Cơ Chế Nhân Đôi `capacity()`, `reserve()` & Vô Hiệu Hóa Con Trỏ Khi Cấp Phát Lại!): Giữ phần tử đã lấy tham chiếu từ `vector` rồi gọi tiếp `push_back()` là một trong những lỗi `Use-Aft
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Chuỗi `std::string`, Cơ Chế Tối Ưu Chuỗi Ngắn (`SSO`) & Tách Từ Tốc Độ Ánh Sáng 0 Lần Cấp Phát Heap Với `std::string_view` (Phân tích tệp log 100MB nhanh gấp 12 lần nhờ cắt lát góc nhìn `string_view` thay vì tạo hàng triệu chuỗi con `substr()`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện xử lý tín hiệu cửa sổ trượt tổng quát dùng `std::span` `span_signal_window.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện xử lý tín hiệu cửa sổ trượt tổng quát dùng `std::span` `span_signal_window.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng `subspan()`, `first()`, `last()` và `as_bytes()` an toàn, sạch sẽ với chi phí bằng đúng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xóa Sổ Mảng C Thô Bị Mất Kích Thước (`Array Decay`) Bằng `C++20 std::span<T>`: Một Hàm Duy Nhất Nhận Được Cả `C-Array`, `std::array` Lẫn std::vector Mà Không Sao Chép!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng `subspan()`, `first()`, `last()` và `as_bytes()` an toàn, sạch sẽ với chi phí bằng đúng 1 cặp `(ptr, len)`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện xử lý tín hiệu cửa sổ trượt tổng quát dùng `std::span` `span_signal_window.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện xử lý tín hiệu cửa sổ trượt tổng quát dùng `std::span` `span_signal_window.hpp`

**Tags:** #cpp1_foundation_memory #day17 #cpp20_std_span #array_decay_prevention

---

## Day 18 — Chuỗi `std::string`, Cơ Chế Tối Ưu Chuỗi Ngắn (`SSO`) & Tách Từ Tốc Độ Ánh Sáng 0 Lần Cấp Phát Heap Với `std::string_view`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân tích tệp log 100MB nhanh gấp 12 lần nhờ cắt lát góc nhìn `string_view` thay vì tạo hàng triệu chuỗi con `substr()`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Giải Phẫu Con Trỏ (`T*`), Toán Số Học Địa Chỉ, `nullptr` & Quy Luật Bất Di Bất Dịch `Const-Correctness` (`const T*` vs T* const vs const T* const)): Đọc ngược từ phải sang trái để không bao giờ nhầm 'con trỏ trỏ tới hằng' với 'con trỏ hằng'; Day 15 (Tham Chiếu (`T&`, `const T&`): Khi Nào Truyền Tham Chiếu Hằng Và Khi Nào Truyền Giá Trị Trực Tiếp Rẻ Hơn Truyền Tham Chiếu (Kiểu Nhỏ `<= 16 Byte`: `int, double, span, string_view`)!): Truyền `const int&` tốn thêm một tầng giải tham chiếu con trỏ gián tiếp chậm hơn truyền `int` trong ; Day 16 (Mảng Tĩnh `std::array<T, N>` (Trên Stack) & Mảng Động Liên Tục `std::vector<T>` (Trên Heap): Cơ Chế Nhân Đôi `capacity()`, `reserve()` & Vô Hiệu Hóa Con Trỏ Khi Cấp Phát Lại!): Giữ phần tử đã lấy tham chiếu từ `vector` rồi gọi tiếp `push_back()` là một trong những lỗi `Use-Aft; Day 17 (Xóa Sổ Mảng C Thô Bị Mất Kích Thước (`Array Decay`) Bằng `C++20 std::span<T>`: Một Hàm Duy Nhất Nhận Được Cả `C-Array`, `std::array` Lẫn std::vector Mà Không Sao Chép!): Sử dụng `subspan()`, `first()`, `last()` và `as_bytes()` an toàn, sạch sẽ với chi phí bằng đúng 1 cặ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Làm Chủ Trình Gỡ Lỗi Hệ Thống `GDB / LLDB`: Đặt Điểm Dừng Có Điều Kiện, Canh Ô Nhớ Bị Ghi Đè (`Hardware Watchpoint`), Đọc `backtrace` & Kiểm Tra Thanh Ghi/RAM (Dùng lệnh `watch` tìm ra ngay thủ phạm ghi đè biến cờ nằm cách đó hàng nghìn dòng mã)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ phân tích tệp cấu hình và CSV không cấp phát bộ nhớ `zero_alloc_tokenizer.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ phân tích tệp cấu hình và CSV không cấp phát bộ nhớ `zero_alloc_tokenizer.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân tích tệp log 100MB nhanh gấp 12 lần nhờ cắt lát góc nhìn `string_view` thay vì tạo hàng tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuỗi `std::string`, Cơ Chế Tối Ưu Chuỗi Ngắn (`SSO`) & Tách Từ Tốc Độ Ánh Sáng 0 Lần Cấp Phát Heap Với `std::string_view`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích tệp log 100MB nhanh gấp 12 lần nhờ cắt lát góc nhìn `string_view` thay vì tạo hàng triệu chuỗi con `substr()`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ phân tích tệp cấu hình và CSV không cấp phát bộ nhớ `zero_alloc_tokenizer.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ phân tích tệp cấu hình và CSV không cấp phát bộ nhớ `zero_alloc_tokenizer.cpp`

**Tags:** #cpp1_foundation_memory #day18 #std_string_view_slices #zero_copy_string_parse

---

## Day 19 — Làm Chủ Trình Gỡ Lỗi Hệ Thống `GDB / LLDB`: Đặt Điểm Dừng Có Điều Kiện, Canh Ô Nhớ Bị Ghi Đè (`Hardware Watchpoint`), Đọc `backtrace` & Kiểm Tra Thanh Ghi/RAM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng lệnh `watch` tìm ra ngay thủ phạm ghi đè biến cờ nằm cách đó hàng nghìn dòng mã
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Tham Chiếu (`T&`, `const T&`): Khi Nào Truyền Tham Chiếu Hằng Và Khi Nào Truyền Giá Trị Trực Tiếp Rẻ Hơn Truyền Tham Chiếu (Kiểu Nhỏ `<= 16 Byte`: `int, double, span, string_view`)!): Truyền `const int&` tốn thêm một tầng giải tham chiếu con trỏ gián tiếp chậm hơn truyền `int` trong ; Day 16 (Mảng Tĩnh `std::array<T, N>` (Trên Stack) & Mảng Động Liên Tục `std::vector<T>` (Trên Heap): Cơ Chế Nhân Đôi `capacity()`, `reserve()` & Vô Hiệu Hóa Con Trỏ Khi Cấp Phát Lại!): Giữ phần tử đã lấy tham chiếu từ `vector` rồi gọi tiếp `push_back()` là một trong những lỗi `Use-Aft; Day 17 (Xóa Sổ Mảng C Thô Bị Mất Kích Thước (`Array Decay`) Bằng `C++20 std::span<T>`: Một Hàm Duy Nhất Nhận Được Cả `C-Array`, `std::array` Lẫn std::vector Mà Không Sao Chép!): Sử dụng `subspan()`, `first()`, `last()` và `as_bytes()` an toàn, sạch sẽ với chi phí bằng đúng 1 cặ; Day 18 (Chuỗi `std::string`, Cơ Chế Tối Ưu Chuỗi Ngắn (`SSO`) & Tách Từ Tốc Độ Ánh Sáng 0 Lần Cấp Phát Heap Với `std::string_view`): Phân tích tệp log 100MB nhanh gấp 12 lần nhờ cắt lát góc nhìn `string_view` thay vì tạo hàng triệu c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Lá Chắn Thép Bắt Lỗi Bộ Nhớ Tự Động: `AddressSanitizer (ASan)`, `LeakSanitizer` & `UndefinedBehaviorSanitizer (UBSan)` (`-fsanitize=address,undefined`) (Bắt tận tay lỗi đọc tràn mảng 1 byte (`Off-by-one`), dùng vùng nhớ đã giải phóng (`Use-After-Free`) và dịch bit quá giới)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phòng thực hành truy vết 5 ca sập chương trình thực tế với `GDB/LLDB` `gdb_detective_lab/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phòng thực hành truy vết 5 ca sập chương trình thực tế với `GDB/LLDB` `gdb_detective_lab/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng lệnh `watch` tìm ra ngay thủ phạm ghi đè biến cờ nằm cách đó hàng nghìn dòng mã
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Làm Chủ Trình Gỡ Lỗi Hệ Thống `GDB / LLDB`: Đặt Điểm Dừng Có Điều Kiện, Canh Ô Nhớ Bị Ghi Đè (`Hardware Watchpoint`), Đọc `backtrace` & Kiểm Tra Thanh Ghi/RAM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng lệnh `watch` tìm ra ngay thủ phạm ghi đè biến cờ nằm cách đó hàng nghìn dòng mã
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phòng thực hành truy vết 5 ca sập chương trình thực tế với `GDB/LLDB` `gdb_detective_lab/`
- Sản phẩm đầu ra tự kiểm chứng: Phòng thực hành truy vết 5 ca sập chương trình thực tế với `GDB/LLDB` `gdb_detective_lab/`

**Tags:** #cpp1_foundation_memory #day19 #gdb_watchpoint_backtrace #core_dump_inspection

---

## Day 20 — Lá Chắn Thép Bắt Lỗi Bộ Nhớ Tự Động: `AddressSanitizer (ASan)`, `LeakSanitizer` & `UndefinedBehaviorSanitizer (UBSan)` (`-fsanitize=address,undefined`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bắt tận tay lỗi đọc tràn mảng 1 byte (`Off-by-one`), dùng vùng nhớ đã giải phóng (`Use-After-Free`) và dịch bit quá giới hạn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 16 (Mảng Tĩnh `std::array<T, N>` (Trên Stack) & Mảng Động Liên Tục `std::vector<T>` (Trên Heap): Cơ Chế Nhân Đôi `capacity()`, `reserve()` & Vô Hiệu Hóa Con Trỏ Khi Cấp Phát Lại!): Giữ phần tử đã lấy tham chiếu từ `vector` rồi gọi tiếp `push_back()` là một trong những lỗi `Use-Aft; Day 17 (Xóa Sổ Mảng C Thô Bị Mất Kích Thước (`Array Decay`) Bằng `C++20 std::span<T>`: Một Hàm Duy Nhất Nhận Được Cả `C-Array`, `std::array` Lẫn std::vector Mà Không Sao Chép!): Sử dụng `subspan()`, `first()`, `last()` và `as_bytes()` an toàn, sạch sẽ với chi phí bằng đúng 1 cặ; Day 18 (Chuỗi `std::string`, Cơ Chế Tối Ưu Chuỗi Ngắn (`SSO`) & Tách Từ Tốc Độ Ánh Sáng 0 Lần Cấp Phát Heap Với `std::string_view`): Phân tích tệp log 100MB nhanh gấp 12 lần nhờ cắt lát góc nhìn `string_view` thay vì tạo hàng triệu c; Day 19 (Làm Chủ Trình Gỡ Lỗi Hệ Thống `GDB / LLDB`: Đặt Điểm Dừng Có Điều Kiện, Canh Ô Nhớ Bị Ghi Đè (`Hardware Watchpoint`), Đọc `backtrace` & Kiểm Tra Thanh Ghi/RAM): Dùng lệnh `watch` tìm ra ngay thủ phạm ghi đè biến cờ nằm cách đó hàng nghìn dòng mã
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Gỡ Bẫy Vòng Đời Đối Tượng Tạm (`Temporary Lifetime`): Tại Sao `std::string_view sv = get_name() + "_v1";` Trỏ Thẳng Vào Vùng Nhớ Chết Ngay Cuối Dấu Chấm Phẩy! (Nắm quy tắc vàng: `span` và `string_view` chỉ là ống nhòm không sở hữu dữ liệu — tuyệt đối không trả về góc nhìn tới biế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động vạch trần và vá 8 lỗi bộ nhớ kinh điển `sanitizers_crime_scene/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động vạch trần và vá 8 lỗi bộ nhớ kinh điển `sanitizers_crime_scene/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bắt tận tay lỗi đọc tràn mảng 1 byte (`Off-by-one`), dùng vùng nhớ đã giải phóng (`Use-After-Fr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lá Chắn Thép Bắt Lỗi Bộ Nhớ Tự Động: `AddressSanitizer (ASan)`, `LeakSanitizer` & `UndefinedBehaviorSanitizer (UBSan)` (`-fsanitize=address,undefined`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bắt tận tay lỗi đọc tràn mảng 1 byte (`Off-by-one`), dùng vùng nhớ đã giải phóng (`Use-After-Free`) và dịch bit quá giới hạn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động vạch trần và vá 8 lỗi bộ nhớ kinh điển `sanitizers_crime_scene/`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động vạch trần và vá 8 lỗi bộ nhớ kinh điển `sanitizers_crime_scene/`

**Tags:** #cpp1_foundation_memory #day20 #address_sanitizer_asan #ubsan_undefined_behavior

---

## Day 21 — Gỡ Bẫy Vòng Đời Đối Tượng Tạm (`Temporary Lifetime`): Tại Sao `std::string_view sv = get_name() + "_v1";` Trỏ Thẳng Vào Vùng Nhớ Chết Ngay Cuối Dấu Chấm Phẩy!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm quy tắc vàng: `span` và `string_view` chỉ là ống nhòm không sở hữu dữ liệu — tuyệt đối không trả về góc nhìn tới biến cục bộ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 17 (Xóa Sổ Mảng C Thô Bị Mất Kích Thước (`Array Decay`) Bằng `C++20 std::span<T>`: Một Hàm Duy Nhất Nhận Được Cả `C-Array`, `std::array` Lẫn std::vector Mà Không Sao Chép!): Sử dụng `subspan()`, `first()`, `last()` và `as_bytes()` an toàn, sạch sẽ với chi phí bằng đúng 1 cặ; Day 18 (Chuỗi `std::string`, Cơ Chế Tối Ưu Chuỗi Ngắn (`SSO`) & Tách Từ Tốc Độ Ánh Sáng 0 Lần Cấp Phát Heap Với `std::string_view`): Phân tích tệp log 100MB nhanh gấp 12 lần nhờ cắt lát góc nhìn `string_view` thay vì tạo hàng triệu c; Day 19 (Làm Chủ Trình Gỡ Lỗi Hệ Thống `GDB / LLDB`: Đặt Điểm Dừng Có Điều Kiện, Canh Ô Nhớ Bị Ghi Đè (`Hardware Watchpoint`), Đọc `backtrace` & Kiểm Tra Thanh Ghi/RAM): Dùng lệnh `watch` tìm ra ngay thủ phạm ghi đè biến cờ nằm cách đó hàng nghìn dòng mã; Day 20 (Lá Chắn Thép Bắt Lỗi Bộ Nhớ Tự Động: `AddressSanitizer (ASan)`, `LeakSanitizer` & `UndefinedBehaviorSanitizer (UBSan)` (`-fsanitize=address,undefined`)): Bắt tận tay lỗi đọc tràn mảng 1 byte (`Off-by-one`), dùng vùng nhớ đã giải phóng (`Use-After-Free`) 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Chuỗi Biên Dịch, Bản Đồ Bộ Nhớ, `Const-Correctness`, `span/string_view` & Kiểm Chứng Sạch Dưới `ASan + UBSan` (Đảm bảo thói quen luôn biên dịch kèm Sanitizers trong suốt quá trình phát triển phần mềm C++)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài tập săn lỗi tham chiếu treo với cờ `-Wdangling` và `ASan` `dangling_view_clinic.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài tập săn lỗi tham chiếu treo với cờ `-Wdangling` và `ASan` `dangling_view_clinic.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm quy tắc vàng: `span` và `string_view` chỉ là ống nhòm không sở hữu dữ liệu — tuyệt đối khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Vòng Đời Đối Tượng Tạm (`Temporary Lifetime`): Tại Sao `std::string_view sv = get_name() + "_v1";` Trỏ Thẳng Vào Vùng Nhớ Chết Ngay Cuối Dấu Chấm Phẩy!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm quy tắc vàng: `span` và `string_view` chỉ là ống nhòm không sở hữu dữ liệu — tuyệt đối không trả về góc nhìn tới biến cục bộ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài tập săn lỗi tham chiếu treo với cờ `-Wdangling` và `ASan` `dangling_view_clinic.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bài tập săn lỗi tham chiếu treo với cờ `-Wdangling` và `ASan` `dangling_view_clinic.cpp`

**Tags:** #cpp1_foundation_memory #day21 #dangling_string_view #temporary_object_lifetime

---

## Day 22 — Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Chuỗi Biên Dịch, Bản Đồ Bộ Nhớ, `Const-Correctness`, `span/string_view` & Kiểm Chứng Sạch Dưới `ASan + UBSan`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` | Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo thói quen luôn biên dịch kèm Sanitizers trong suốt quá trình phát triển phần mềm C++
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Chuỗi `std::string`, Cơ Chế Tối Ưu Chuỗi Ngắn (`SSO`) & Tách Từ Tốc Độ Ánh Sáng 0 Lần Cấp Phát Heap Với `std::string_view`): Phân tích tệp log 100MB nhanh gấp 12 lần nhờ cắt lát góc nhìn `string_view` thay vì tạo hàng triệu c; Day 19 (Làm Chủ Trình Gỡ Lỗi Hệ Thống `GDB / LLDB`: Đặt Điểm Dừng Có Điều Kiện, Canh Ô Nhớ Bị Ghi Đè (`Hardware Watchpoint`), Đọc `backtrace` & Kiểm Tra Thanh Ghi/RAM): Dùng lệnh `watch` tìm ra ngay thủ phạm ghi đè biến cờ nằm cách đó hàng nghìn dòng mã; Day 20 (Lá Chắn Thép Bắt Lỗi Bộ Nhớ Tự Động: `AddressSanitizer (ASan)`, `LeakSanitizer` & `UndefinedBehaviorSanitizer (UBSan)` (`-fsanitize=address,undefined`)): Bắt tận tay lỗi đọc tràn mảng 1 byte (`Off-by-one`), dùng vùng nhớ đã giải phóng (`Use-After-Free`) ; Day 21 (Gỡ Bẫy Vòng Đời Đối Tượng Tạm (`Temporary Lifetime`): Tại Sao `std::string_view sv = get_name() + "_v1";` Trỏ Thẳng Vào Vùng Nhớ Chết Ngay Cuối Dấu Chấm Phẩy!): Nắm quy tắc vàng: `span` và `string_view` chỉ là ống nhòm không sở hữu dữ liệu — tuyệt đối không trả
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ phân tích gói tin nhị phân `PCAP` rút gọn không sao chép `ch01_pcap_frame_inspector/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ phân tích gói tin nhị phân `PCAP` rút gọn không sao chép `ch01_pcap_frame_inspector/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo thói quen luôn biên dịch kèm Sanitizers trong suốt quá trình phát triển phần mềm C++
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Chuỗi Biên Dịch, Bản Đồ Bộ Nhớ, `Const-Correctness`, `span/string_view` & Kiểm Chứng Sạch Dưới `ASan + UBSan`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo thói quen luôn biên dịch kèm Sanitizers trong suốt quá trình phát triển phần mềm C++
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ phân tích gói tin nhị phân `PCAP` rút gọn không sao chép `ch01_pcap_frame_inspector/`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ phân tích gói tin nhị phân `PCAP` rút gọn không sao chép `ch01_pcap_frame_inspector/`

**Tags:** #cpp1_foundation_memory #day22 #review #memory_pointers_span #asan_ubsan_verified

---

# Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày)

## Day 23 — Thiết Kế Lớp Có Bất Biến Chặt Chẽ (`Class Invariants`), Danh Sách Khởi Tạo Thành Viên (`Member Initializer List`) & Từ Khóa `explicit` Chặn Ép Kiểu Ngầm Nguy Hiểm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khởi tạo trực tiếp trong danh sách khởi tạo thay vì gán lại trong thân hàm tạo gây tốn 2 lần khởi tạo vô ích
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Triết Lý Cốt Tử Của C++ — `RAII (Resource Acquisition Is Initialization)`: Bọc Tệp Hệ Điều Hành, Khóa Mạng, Bộ Đệm C Để Tự Động Giải Phóng 100% Kể Cả Khi Có Lỗi! (Viết lớp `UniqueFile` và `ScopeExit` đảm bảo không cần một dòng `fclose / free` thủ công nào ở giữa hàm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp kiểu mạnh `StrongId / BoundedPercentage` ngăn truyền nhầm tham số `strong_value_types.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp kiểu mạnh `StrongId / BoundedPercentage` ngăn truyền nhầm tham số `strong_value_types.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khởi tạo trực tiếp trong danh sách khởi tạo thay vì gán lại trong thân hàm tạo gây tốn 2 lần kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Lớp Có Bất Biến Chặt Chẽ (`Class Invariants`), Danh Sách Khởi Tạo Thành Viên (`Member Initializer List`) & Từ Khóa `explicit` Chặn Ép Kiểu Ngầm Nguy Hiểm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi tạo trực tiếp trong danh sách khởi tạo thay vì gán lại trong thân hàm tạo gây tốn 2 lần khởi tạo vô ích
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp kiểu mạnh `StrongId / BoundedPercentage` ngăn truyền nhầm tham số `strong_value_types.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Lớp kiểu mạnh `StrongId / BoundedPercentage` ngăn truyền nhầm tham số `strong_value_types.hpp`

**Tags:** #cpp1_foundation_memory #day23 #member_initializer_list #explicit_constructor_cpp

---

## Day 24 — Triết Lý Cốt Tử Của C++ — `RAII (Resource Acquisition Is Initialization)`: Bọc Tệp Hệ Điều Hành, Khóa Mạng, Bộ Đệm C Để Tự Động Giải Phóng 100% Kể Cả Khi Có Lỗi!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết lớp `UniqueFile` và `ScopeExit` đảm bảo không cần một dòng `fclose / free` thủ công nào ở giữa hàm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Thiết Kế Lớp Có Bất Biến Chặt Chẽ (`Class Invariants`), Danh Sách Khởi Tạo Thành Viên (`Member Initializer List`) & Từ Khóa `explicit` Chặn Ép Kiểu Ngầm Nguy Hiểm): Khởi tạo trực tiếp trong danh sách khởi tạo thay vì gán lại trong thân hàm tạo gây tốn 2 lần khởi tạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Bản Chất Các Nhóm Giá Trị (`lvalue`, `prvalue`, `xvalue`), Tham Chiếu Giá Trị Phải (`T&&`) & Cơ Chế 'Đánh Cắp Con Trỏ Nội Bộ' Của Move Constructor (std::move) (Hiểu rõ bản thân `std::move(x)` KHÔNG di chuyển byte nào mà chỉ ép kiểu sang `xvalue` cho phép hàm tạo di chuyển rút ruộ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện quản lý tài nguyên hệ thống và đo thời gian khối lệnh chuẩn `RAII` `raii_guards.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện quản lý tài nguyên hệ thống và đo thời gian khối lệnh chuẩn `RAII` `raii_guards.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết lớp `UniqueFile` và `ScopeExit` đảm bảo không cần một dòng `fclose / free` thủ công nào ở
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Triết Lý Cốt Tử Của C++ — `RAII (Resource Acquisition Is Initialization)`: Bọc Tệp Hệ Điều Hành, Khóa Mạng, Bộ Đệm C Để Tự Động Giải Phóng 100% Kể Cả Khi Có Lỗi!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết lớp `UniqueFile` và `ScopeExit` đảm bảo không cần một dòng `fclose / free` thủ công nào ở giữa hàm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện quản lý tài nguyên hệ thống và đo thời gian khối lệnh chuẩn `RAII` `raii_guards.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện quản lý tài nguyên hệ thống và đo thời gian khối lệnh chuẩn `RAII` `raii_guards.hpp`

**Tags:** #cpp1_foundation_memory #day24 #raii_resource_management #deterministic_destructor

---

## Day 25 — Bản Chất Các Nhóm Giá Trị (`lvalue`, `prvalue`, `xvalue`), Tham Chiếu Giá Trị Phải (`T&&`) & Cơ Chế 'Đánh Cắp Con Trỏ Nội Bộ' Của Move Constructor (std::move)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu rõ bản thân `std::move(x)` KHÔNG di chuyển byte nào mà chỉ ép kiểu sang `xvalue` cho phép hàm tạo di chuyển rút ruột con trỏ!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Thiết Kế Lớp Có Bất Biến Chặt Chẽ (`Class Invariants`), Danh Sách Khởi Tạo Thành Viên (`Member Initializer List`) & Từ Khóa `explicit` Chặn Ép Kiểu Ngầm Nguy Hiểm): Khởi tạo trực tiếp trong danh sách khởi tạo thay vì gán lại trong thân hàm tạo gây tốn 2 lần khởi tạ; Day 24 (Triết Lý Cốt Tử Của C++ — `RAII (Resource Acquisition Is Initialization)`: Bọc Tệp Hệ Điều Hành, Khóa Mạng, Bộ Đệm C Để Tự Động Giải Phóng 100% Kể Cả Khi Có Lỗi!): Viết lớp `UniqueFile` và `ScopeExit` đảm bảo không cần một dòng `fclose / free` thủ công nào ở giữa 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Thực Hành `Rule of Five` Qua Tự Viết Lớp Chuỗi `MiniString` Có Tối Ưu Chuỗi Ngắn `SSO (23 Byte Lưu Ngay Trên Stack Không Gọi new)` & Hoán Đổi `Copy-and-Swap` (Tự tay cài đặt đủ Hàm hủy, Sao chép, Gán sao chép, Di chuyển, Gán di chuyển an toàn tự gán `a = a`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình theo dõi chi tiết từng lần Sao chép vs Di chuyển đối tượng trên màn hình `lifetime_noisy_tracer.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình theo dõi chi tiết từng lần Sao chép vs Di chuyển đối tượng trên màn hình `lifetime_noisy_tracer.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu rõ bản thân `std::move(x)` KHÔNG di chuyển byte nào mà chỉ ép kiểu sang `xvalue` cho phép
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bản Chất Các Nhóm Giá Trị (`lvalue`, `prvalue`, `xvalue`), Tham Chiếu Giá Trị Phải (`T&&`) & Cơ Chế 'Đánh Cắp Con Trỏ Nội Bộ' Của Move Constructor (std::move)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu rõ bản thân `std::move(x)` KHÔNG di chuyển byte nào mà chỉ ép kiểu sang `xvalue` cho phép hàm tạo di chuyển rút ruột con trỏ!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình theo dõi chi tiết từng lần Sao chép vs Di chuyển đối tượng trên màn hình `lifetime_noisy_tracer.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Trình theo dõi chi tiết từng lần Sao chép vs Di chuyển đối tượng trên màn hình `lifetime_noisy_tracer.hpp`

**Tags:** #cpp1_foundation_memory #day25 #lvalue_rvalue_xvalue #move_semantics_stealing

---

## Day 26 — Thực Hành `Rule of Five` Qua Tự Viết Lớp Chuỗi `MiniString` Có Tối Ưu Chuỗi Ngắn `SSO (23 Byte Lưu Ngay Trên Stack Không Gọi new)` & Hoán Đổi `Copy-and-Swap`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự tay cài đặt đủ Hàm hủy, Sao chép, Gán sao chép, Di chuyển, Gán di chuyển an toàn tự gán `a = a`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Thiết Kế Lớp Có Bất Biến Chặt Chẽ (`Class Invariants`), Danh Sách Khởi Tạo Thành Viên (`Member Initializer List`) & Từ Khóa `explicit` Chặn Ép Kiểu Ngầm Nguy Hiểm): Khởi tạo trực tiếp trong danh sách khởi tạo thay vì gán lại trong thân hàm tạo gây tốn 2 lần khởi tạ; Day 24 (Triết Lý Cốt Tử Của C++ — `RAII (Resource Acquisition Is Initialization)`: Bọc Tệp Hệ Điều Hành, Khóa Mạng, Bộ Đệm C Để Tự Động Giải Phóng 100% Kể Cả Khi Có Lỗi!): Viết lớp `UniqueFile` và `ScopeExit` đảm bảo không cần một dòng `fclose / free` thủ công nào ở giữa ; Day 25 (Bản Chất Các Nhóm Giá Trị (`lvalue`, `prvalue`, `xvalue`), Tham Chiếu Giá Trị Phải (`T&&`) & Cơ Chế 'Đánh Cắp Con Trỏ Nội Bộ' Của Move Constructor (std::move)): Hiểu rõ bản thân `std::move(x)` KHÔNG di chuyển byte nào mà chỉ ép kiểu sang `xvalue` cho phép hàm t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Tại Sao 95% Lớp Ứng Dụng Phải Tuân Thủ `Rule of Zero` & Hậu Quả Hiệu Năng Nặng Nề Nếu Quên Ghi `noexcept` Ở Hàm Di Chuyển Khi Dùng Với `std::vector`! (Chứng minh `std::vector` sẽ lùi về sao chép chậm chạp toàn bộ mảng nếu Move Constructor không cam kết `noexcept`!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp `MiniString` tích hợp `SSO` vượt qua 40 ca kiểm thử dưới `ASan` `mini_string_sso.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp `MiniString` tích hợp `SSO` vượt qua 40 ca kiểm thử dưới `ASan` `mini_string_sso.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự tay cài đặt đủ Hàm hủy, Sao chép, Gán sao chép, Di chuyển, Gán di chuyển an toàn tự gán `a =
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành `Rule of Five` Qua Tự Viết Lớp Chuỗi `MiniString` Có Tối Ưu Chuỗi Ngắn `SSO (23 Byte Lưu Ngay Trên Stack Không Gọi new)` & Hoán Đổi `Copy-and-Swap`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự tay cài đặt đủ Hàm hủy, Sao chép, Gán sao chép, Di chuyển, Gán di chuyển an toàn tự gán `a = a`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp `MiniString` tích hợp `SSO` vượt qua 40 ca kiểm thử dưới `ASan` `mini_string_sso.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Lớp `MiniString` tích hợp `SSO` vượt qua 40 ca kiểm thử dưới `ASan` `mini_string_sso.hpp`

**Tags:** #cpp1_foundation_memory #day26 #rule_of_five_cpp #small_string_optimization

---

## Day 27 — Tại Sao 95% Lớp Ứng Dụng Phải Tuân Thủ `Rule of Zero` & Hậu Quả Hiệu Năng Nặng Nề Nếu Quên Ghi `noexcept` Ở Hàm Di Chuyển Khi Dùng Với `std::vector`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh `std::vector` sẽ lùi về sao chép chậm chạp toàn bộ mảng nếu Move Constructor không cam kết `noexcept`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Thiết Kế Lớp Có Bất Biến Chặt Chẽ (`Class Invariants`), Danh Sách Khởi Tạo Thành Viên (`Member Initializer List`) & Từ Khóa `explicit` Chặn Ép Kiểu Ngầm Nguy Hiểm): Khởi tạo trực tiếp trong danh sách khởi tạo thay vì gán lại trong thân hàm tạo gây tốn 2 lần khởi tạ; Day 24 (Triết Lý Cốt Tử Của C++ — `RAII (Resource Acquisition Is Initialization)`: Bọc Tệp Hệ Điều Hành, Khóa Mạng, Bộ Đệm C Để Tự Động Giải Phóng 100% Kể Cả Khi Có Lỗi!): Viết lớp `UniqueFile` và `ScopeExit` đảm bảo không cần một dòng `fclose / free` thủ công nào ở giữa ; Day 25 (Bản Chất Các Nhóm Giá Trị (`lvalue`, `prvalue`, `xvalue`), Tham Chiếu Giá Trị Phải (`T&&`) & Cơ Chế 'Đánh Cắp Con Trỏ Nội Bộ' Của Move Constructor (std::move)): Hiểu rõ bản thân `std::move(x)` KHÔNG di chuyển byte nào mà chỉ ép kiểu sang `xvalue` cho phép hàm t; Day 26 (Thực Hành `Rule of Five` Qua Tự Viết Lớp Chuỗi `MiniString` Có Tối Ưu Chuỗi Ngắn `SSO (23 Byte Lưu Ngay Trên Stack Không Gọi new)` & Hoán Đổi `Copy-and-Swap`): Tự tay cài đặt đủ Hàm hủy, Sao chép, Gán sao chép, Di chuyển, Gán di chuyển an toàn tự gán `a = a`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Tối Ưu Hóa Lược Bỏ Sao Chép Bắt Buộc Từ C++17 (`Guaranteed Copy Elision / RVO` & `NRVO`): Tại Sao Viết `return std::move(local_obj);` Lại Làm Chậm Chương Trình! (Trả về trực tiếp đối tượng cục bộ `return obj;` giúp trình biên dịch dựng thẳng vào ô nhớ người gọi với 0 lần copy và 0 )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài đo kiểm chứng `std::move_if_noexcept` và tối ưu hóa lớp nghiệp vụ theo `Rule of Zero` `noexcept_move_bench.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài đo kiểm chứng `std::move_if_noexcept` và tối ưu hóa lớp nghiệp vụ theo `Rule of Zero` `noexcept_move_bench.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh `std::vector` sẽ lùi về sao chép chậm chạp toàn bộ mảng nếu Move Constructor không c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tại Sao 95% Lớp Ứng Dụng Phải Tuân Thủ `Rule of Zero` & Hậu Quả Hiệu Năng Nặng Nề Nếu Quên Ghi `noexcept` Ở Hàm Di Chuyển Khi Dùng Với `std::vector`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh `std::vector` sẽ lùi về sao chép chậm chạp toàn bộ mảng nếu Move Constructor không cam kết `noexcept`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài đo kiểm chứng `std::move_if_noexcept` và tối ưu hóa lớp nghiệp vụ theo `Rule of Zero` `noexcept_move_bench.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bài đo kiểm chứng `std::move_if_noexcept` và tối ưu hóa lớp nghiệp vụ theo `Rule of Zero` `noexcept_move_bench.cpp`

**Tags:** #cpp1_foundation_memory #day27 #rule_of_zero_idiom #move_noexcept_vector

---

## Day 28 — Tối Ưu Hóa Lược Bỏ Sao Chép Bắt Buộc Từ C++17 (`Guaranteed Copy Elision / RVO` & `NRVO`): Tại Sao Viết `return std::move(local_obj);` Lại Làm Chậm Chương Trình!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trả về trực tiếp đối tượng cục bộ `return obj;` giúp trình biên dịch dựng thẳng vào ô nhớ người gọi với 0 lần copy và 0 lần move!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Triết Lý Cốt Tử Của C++ — `RAII (Resource Acquisition Is Initialization)`: Bọc Tệp Hệ Điều Hành, Khóa Mạng, Bộ Đệm C Để Tự Động Giải Phóng 100% Kể Cả Khi Có Lỗi!): Viết lớp `UniqueFile` và `ScopeExit` đảm bảo không cần một dòng `fclose / free` thủ công nào ở giữa ; Day 25 (Bản Chất Các Nhóm Giá Trị (`lvalue`, `prvalue`, `xvalue`), Tham Chiếu Giá Trị Phải (`T&&`) & Cơ Chế 'Đánh Cắp Con Trỏ Nội Bộ' Của Move Constructor (std::move)): Hiểu rõ bản thân `std::move(x)` KHÔNG di chuyển byte nào mà chỉ ép kiểu sang `xvalue` cho phép hàm t; Day 26 (Thực Hành `Rule of Five` Qua Tự Viết Lớp Chuỗi `MiniString` Có Tối Ưu Chuỗi Ngắn `SSO (23 Byte Lưu Ngay Trên Stack Không Gọi new)` & Hoán Đổi `Copy-and-Swap`): Tự tay cài đặt đủ Hàm hủy, Sao chép, Gán sao chép, Di chuyển, Gán di chuyển an toàn tự gán `a = a`; Day 27 (Tại Sao 95% Lớp Ứng Dụng Phải Tuân Thủ `Rule of Zero` & Hậu Quả Hiệu Năng Nặng Nề Nếu Quên Ghi `noexcept` Ở Hàm Di Chuyển Khi Dùng Với `std::vector`!): Chứng minh `std::vector` sẽ lùi về sao chép chậm chạp toàn bộ mảng nếu Move Constructor không cam kế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Nạp Chồng Toán Tử Chuẩn Mực (`+=, +, [], <<`), Mẫu Thiết Kế `Hidden Friend` & Toán Tử Vũ Trụ 3 Chiều `C++20 <=>` (`std::strong_ordering / partial_ordering`) (Chỉ viết 1 dòng `auto operator<=>(const Version&) const = default;` tự động có đủ cả 6 toán tử `==, !=, <, <=, >, >=`!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thực nghiệm kiểm chứng RVO/NRVO và cảnh báo `-Wpessimizing-move` `rvo_elision_proof.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thực nghiệm kiểm chứng RVO/NRVO và cảnh báo `-Wpessimizing-move` `rvo_elision_proof.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trả về trực tiếp đối tượng cục bộ `return obj;` giúp trình biên dịch dựng thẳng vào ô nhớ người
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tối Ưu Hóa Lược Bỏ Sao Chép Bắt Buộc Từ C++17 (`Guaranteed Copy Elision / RVO` & `NRVO`): Tại Sao Viết `return std::move(local_obj);` Lại Làm Chậm Chương Trình!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trả về trực tiếp đối tượng cục bộ `return obj
- Bài 2: ` giúp trình biên dịch dựng thẳng vào ô nhớ người gọi với 0 lần copy và 0 lần move!
- Sản phẩm đầu ra tự kiểm chứng: Thực nghiệm kiểm chứng RVO/NRVO và cảnh báo `-Wpessimizing-move` `rvo_elision_proof.cpp`

**Tags:** #cpp1_foundation_memory #day28 #guaranteed_copy_elision #pessimizing_move_trap

---

## Day 29 — Nạp Chồng Toán Tử Chuẩn Mực (`+=, +, [], <<`), Mẫu Thiết Kế `Hidden Friend` & Toán Tử Vũ Trụ 3 Chiều `C++20 <=>` (`std::strong_ordering / partial_ordering`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ viết 1 dòng `auto operator<=>(const Version&) const = default;` tự động có đủ cả 6 toán tử `==, !=, <, <=, >, >=`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Bản Chất Các Nhóm Giá Trị (`lvalue`, `prvalue`, `xvalue`), Tham Chiếu Giá Trị Phải (`T&&`) & Cơ Chế 'Đánh Cắp Con Trỏ Nội Bộ' Của Move Constructor (std::move)): Hiểu rõ bản thân `std::move(x)` KHÔNG di chuyển byte nào mà chỉ ép kiểu sang `xvalue` cho phép hàm t; Day 26 (Thực Hành `Rule of Five` Qua Tự Viết Lớp Chuỗi `MiniString` Có Tối Ưu Chuỗi Ngắn `SSO (23 Byte Lưu Ngay Trên Stack Không Gọi new)` & Hoán Đổi `Copy-and-Swap`): Tự tay cài đặt đủ Hàm hủy, Sao chép, Gán sao chép, Di chuyển, Gán di chuyển an toàn tự gán `a = a`; Day 27 (Tại Sao 95% Lớp Ứng Dụng Phải Tuân Thủ `Rule of Zero` & Hậu Quả Hiệu Năng Nặng Nề Nếu Quên Ghi `noexcept` Ở Hàm Di Chuyển Khi Dùng Với `std::vector`!): Chứng minh `std::vector` sẽ lùi về sao chép chậm chạp toàn bộ mảng nếu Move Constructor không cam kế; Day 28 (Tối Ưu Hóa Lược Bỏ Sao Chép Bắt Buộc Từ C++17 (`Guaranteed Copy Elision / RVO` & `NRVO`): Tại Sao Viết `return std::move(local_obj);` Lại Làm Chậm Chương Trình!): Trả về trực tiếp đối tượng cục bộ `return obj;` giúp trình biên dịch dựng thẳng vào ô nhớ người gọi 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Biểu Thức `Lambda` Từ Cơ Bản Đến Chuyên Sâu: Bản Chất Là Một `struct` Có `operator()`, Bắt Giá Trị `[=]`, Tham Chiếu [&], Khởi Tạo Di Chuyển [p = std::move(ptr)] & mutable (Hiểu chính xác kích thước bộ nhớ của một Closure và cách dùng Lambda tùy biến tiêu chí sắp xếp/lọc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện số hữu tỉ và phiên bản ngữ nghĩa `SemVer` dùng `<=>` `semver_spaceship.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện số hữu tỉ và phiên bản ngữ nghĩa `SemVer` dùng `<=>` `semver_spaceship.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ viết 1 dòng `auto operator<=>(const Version&) const = default;` tự động có đủ cả 6 toán tử
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nạp Chồng Toán Tử Chuẩn Mực (`+=, +, [], <<`), Mẫu Thiết Kế `Hidden Friend` & Toán Tử Vũ Trụ 3 Chiều `C++20 <=>` (`std::strong_ordering / partial_ordering`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ viết 1 dòng `auto operator<=>(const Version&) const = default
- Bài 2: ` tự động có đủ cả 6 toán tử `==, !=, <, <=, >, >=`!
- Sản phẩm đầu ra tự kiểm chứng: Thư viện số hữu tỉ và phiên bản ngữ nghĩa `SemVer` dùng `<=>` `semver_spaceship.hpp`

**Tags:** #cpp1_foundation_memory #day29 #cpp20_spaceship_operator #hidden_friend_operators

---

## Day 30 — Biểu Thức `Lambda` Từ Cơ Bản Đến Chuyên Sâu: Bản Chất Là Một `struct` Có `operator()`, Bắt Giá Trị `[=]`, Tham Chiếu [&], Khởi Tạo Di Chuyển [p = std::move(ptr)] & mutable
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu chính xác kích thước bộ nhớ của một Closure và cách dùng Lambda tùy biến tiêu chí sắp xếp/lọc
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Thực Hành `Rule of Five` Qua Tự Viết Lớp Chuỗi `MiniString` Có Tối Ưu Chuỗi Ngắn `SSO (23 Byte Lưu Ngay Trên Stack Không Gọi new)` & Hoán Đổi `Copy-and-Swap`): Tự tay cài đặt đủ Hàm hủy, Sao chép, Gán sao chép, Di chuyển, Gán di chuyển an toàn tự gán `a = a`; Day 27 (Tại Sao 95% Lớp Ứng Dụng Phải Tuân Thủ `Rule of Zero` & Hậu Quả Hiệu Năng Nặng Nề Nếu Quên Ghi `noexcept` Ở Hàm Di Chuyển Khi Dùng Với `std::vector`!): Chứng minh `std::vector` sẽ lùi về sao chép chậm chạp toàn bộ mảng nếu Move Constructor không cam kế; Day 28 (Tối Ưu Hóa Lược Bỏ Sao Chép Bắt Buộc Từ C++17 (`Guaranteed Copy Elision / RVO` & `NRVO`): Tại Sao Viết `return std::move(local_obj);` Lại Làm Chậm Chương Trình!): Trả về trực tiếp đối tượng cục bộ `return obj;` giúp trình biên dịch dựng thẳng vào ô nhớ người gọi ; Day 29 (Nạp Chồng Toán Tử Chuẩn Mực (`+=, +, [], <<`), Mẫu Thiết Kế `Hidden Friend` & Toán Tử Vũ Trụ 3 Chiều `C++20 <=>` (`std::strong_ordering / partial_ordering`)): Chỉ viết 1 dòng `auto operator<=>(const Version&) const = default;` tự động có đủ cả 6 toán tử `==, 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Ôn Tập Nửa Đầu Chương 2: Kiểm Tra Toàn Diện `RAII`, `Move Semantics`, `Rule of Zero/Five`, `RVO` & Toán Tử <=> (Đảm bảo nắm vững cơ chế sở hữu giá trị cốt lõi của C++ trước khi sang Con trỏ thông minh và Đa hình)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ điều phối sự kiện nhẹ sử dụng Lambda khởi tạo di chuyển `lambda_closure_mechanics.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ điều phối sự kiện nhẹ sử dụng Lambda khởi tạo di chuyển `lambda_closure_mechanics.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu chính xác kích thước bộ nhớ của một Closure và cách dùng Lambda tùy biến tiêu chí sắp xếp/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Biểu Thức `Lambda` Từ Cơ Bản Đến Chuyên Sâu: Bản Chất Là Một `struct` Có `operator()`, Bắt Giá Trị `[=]`, Tham Chiếu [&], Khởi Tạo Di Chuyển [p = std::move(ptr)] & mutable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu chính xác kích thước bộ nhớ của một Closure và cách dùng Lambda tùy biến tiêu chí sắp xếp/lọc
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ điều phối sự kiện nhẹ sử dụng Lambda khởi tạo di chuyển `lambda_closure_mechanics.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ điều phối sự kiện nhẹ sử dụng Lambda khởi tạo di chuyển `lambda_closure_mechanics.cpp`

**Tags:** #cpp1_foundation_memory #day30 #lambda_init_capture #functor_closure_anatomy

---

## Day 31 — Ôn Tập Nửa Đầu Chương 2: Kiểm Tra Toàn Diện `RAII`, `Move Semantics`, `Rule of Zero/Five`, `RVO` & Toán Tử <=>
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo nắm vững cơ chế sở hữu giá trị cốt lõi của C++ trước khi sang Con trỏ thông minh và Đa hình
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Tại Sao 95% Lớp Ứng Dụng Phải Tuân Thủ `Rule of Zero` & Hậu Quả Hiệu Năng Nặng Nề Nếu Quên Ghi `noexcept` Ở Hàm Di Chuyển Khi Dùng Với `std::vector`!): Chứng minh `std::vector` sẽ lùi về sao chép chậm chạp toàn bộ mảng nếu Move Constructor không cam kế; Day 28 (Tối Ưu Hóa Lược Bỏ Sao Chép Bắt Buộc Từ C++17 (`Guaranteed Copy Elision / RVO` & `NRVO`): Tại Sao Viết `return std::move(local_obj);` Lại Làm Chậm Chương Trình!): Trả về trực tiếp đối tượng cục bộ `return obj;` giúp trình biên dịch dựng thẳng vào ô nhớ người gọi ; Day 29 (Nạp Chồng Toán Tử Chuẩn Mực (`+=, +, [], <<`), Mẫu Thiết Kế `Hidden Friend` & Toán Tử Vũ Trụ 3 Chiều `C++20 <=>` (`std::strong_ordering / partial_ordering`)): Chỉ viết 1 dòng `auto operator<=>(const Version&) const = default;` tự động có đủ cả 6 toán tử `==, ; Day 30 (Biểu Thức `Lambda` Từ Cơ Bản Đến Chuyên Sâu: Bản Chất Là Một `struct` Có `operator()`, Bắt Giá Trị `[=]`, Tham Chiếu [&], Khởi Tạo Di Chuyển [p = std::move(ptr)] & mutable): Hiểu chính xác kích thước bộ nhớ của một Closure và cách dùng Lambda tùy biến tiêu chí sắp xếp/lọc
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài kiểm tra thiết kế lớp quản lý bộ đệm nhị phân di chuyển 0-sao-chép `u03_buffer_ownership_test.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài kiểm tra thiết kế lớp quản lý bộ đệm nhị phân di chuyển 0-sao-chép `u03_buffer_ownership_test.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo nắm vững cơ chế sở hữu giá trị cốt lõi của C++ trước khi sang Con trỏ thông minh và Đa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Nửa Đầu Chương 2: Kiểm Tra Toàn Diện `RAII`, `Move Semantics`, `Rule of Zero/Five`, `RVO` & Toán Tử <=>
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo nắm vững cơ chế sở hữu giá trị cốt lõi của C++ trước khi sang Con trỏ thông minh và Đa hình
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài kiểm tra thiết kế lớp quản lý bộ đệm nhị phân di chuyển 0-sao-chép `u03_buffer_ownership_test.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bài kiểm tra thiết kế lớp quản lý bộ đệm nhị phân di chuyển 0-sao-chép `u03_buffer_ownership_test.cpp`

**Tags:** #cpp1_foundation_memory #day31 #review #raii_move_semantics #rule_of_zero_five

---

## Day 32 — Chủ Sở Hữu Độc Quyền `std::unique_ptr<T>` (`std::make_unique`), Bộ Hủy Tùy Chỉnh `Custom Deleter` Cho Thư Viện C (`FILE*, sqlite3*`) & Mẫu Ẩn Cài Đặt Pimpl Idiom
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kích thước `unique_ptr<T>` bằng đúng 8 byte của con trỏ thô với 0% chi phí phụ trội lúc chạy!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Giải Phẫu Nội Tại `std::shared_ptr<T>`: Khối Điều Khiển Đếm Tham Chiếu Nguyên Tử (`make_shared` Gộp 1 Lần Cấp Phát) & Dùng `std::weak_ptr` Phá Vòng Tham Chiếu Chéo (Hiểu vì sao lạm dụng `shared_ptr` ở mọi nơi là phản mẫu thiết kế làm chậm đa luồng do tăng/giảm biến đếm `atomic`!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp bọc cơ sở dữ liệu C và mẫu `Pimpl` giấu chi tiết phụ thuộc biên dịch `unique_ptr_pimpl_lab/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp bọc cơ sở dữ liệu C và mẫu `Pimpl` giấu chi tiết phụ thuộc biên dịch `unique_ptr_pimpl_lab/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kích thước `unique_ptr<T>` bằng đúng 8 byte của con trỏ thô với 0% chi phí phụ trội lúc chạy!
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chủ Sở Hữu Độc Quyền `std::unique_ptr<T>` (`std::make_unique`), Bộ Hủy Tùy Chỉnh `Custom Deleter` Cho Thư Viện C (`FILE*, sqlite3*`) & Mẫu Ẩn Cài Đặt Pimpl Idiom
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kích thước `unique_ptr<T>` bằng đúng 8 byte của con trỏ thô với 0% chi phí phụ trội lúc chạy!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp bọc cơ sở dữ liệu C và mẫu `Pimpl` giấu chi tiết phụ thuộc biên dịch `unique_ptr_pimpl_lab/`
- Sản phẩm đầu ra tự kiểm chứng: Lớp bọc cơ sở dữ liệu C và mẫu `Pimpl` giấu chi tiết phụ thuộc biên dịch `unique_ptr_pimpl_lab/`

**Tags:** #cpp1_foundation_memory #day32 #std_unique_ptr_deleter #pimpl_compilation_firewall

---

## Day 33 — Giải Phẫu Nội Tại `std::shared_ptr<T>`: Khối Điều Khiển Đếm Tham Chiếu Nguyên Tử (`make_shared` Gộp 1 Lần Cấp Phát) & Dùng `std::weak_ptr` Phá Vòng Tham Chiếu Chéo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu vì sao lạm dụng `shared_ptr` ở mọi nơi là phản mẫu thiết kế làm chậm đa luồng do tăng/giảm biến đếm `atomic`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Chủ Sở Hữu Độc Quyền `std::unique_ptr<T>` (`std::make_unique`), Bộ Hủy Tùy Chỉnh `Custom Deleter` Cho Thư Viện C (`FILE*, sqlite3*`) & Mẫu Ẩn Cài Đặt Pimpl Idiom): Kích thước `unique_ptr<T>` bằng đúng 8 byte của con trỏ thô với 0% chi phí phụ trội lúc chạy!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Kế Thừa & Đa Hình Thời Gian Chạy (`virtual, override, final`): Giải Phẫu Con Trỏ Ảo `vptr` & Bảng Hàm Ảo `vtable` + Luật Thép 'Lớp Cơ Sở Đa Hình Phải Có Hàm Hủy `virtual`!' (Quên `virtual ~Base() = default;` khi `delete base_ptr;` dẫn thẳng tới hành vi bất định và rò rỉ tài nguyên lớp con!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ nhớ đệm tài nguyên dùng `weak_ptr::lock()` tự giải phóng khi hết người dùng `weak_asset_cache.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ nhớ đệm tài nguyên dùng `weak_ptr::lock()` tự giải phóng khi hết người dùng `weak_asset_cache.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu vì sao lạm dụng `shared_ptr` ở mọi nơi là phản mẫu thiết kế làm chậm đa luồng do tăng/giảm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Nội Tại `std::shared_ptr<T>`: Khối Điều Khiển Đếm Tham Chiếu Nguyên Tử (`make_shared` Gộp 1 Lần Cấp Phát) & Dùng `std::weak_ptr` Phá Vòng Tham Chiếu Chéo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao lạm dụng `shared_ptr` ở mọi nơi là phản mẫu thiết kế làm chậm đa luồng do tăng/giảm biến đếm `atomic`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ nhớ đệm tài nguyên dùng `weak_ptr::lock()` tự giải phóng khi hết người dùng `weak_asset_cache.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ nhớ đệm tài nguyên dùng `weak_ptr::lock()` tự giải phóng khi hết người dùng `weak_asset_cache.hpp`

**Tags:** #cpp1_foundation_memory #day33 #shared_ptr_control_block #weak_ptr_cycle_breaker

---

## Day 34 — Kế Thừa & Đa Hình Thời Gian Chạy (`virtual, override, final`): Giải Phẫu Con Trỏ Ảo `vptr` & Bảng Hàm Ảo `vtable` + Luật Thép 'Lớp Cơ Sở Đa Hình Phải Có Hàm Hủy `virtual`!'
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quên `virtual ~Base() = default;` khi `delete base_ptr;` dẫn thẳng tới hành vi bất định và rò rỉ tài nguyên lớp con!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Chủ Sở Hữu Độc Quyền `std::unique_ptr<T>` (`std::make_unique`), Bộ Hủy Tùy Chỉnh `Custom Deleter` Cho Thư Viện C (`FILE*, sqlite3*`) & Mẫu Ẩn Cài Đặt Pimpl Idiom): Kích thước `unique_ptr<T>` bằng đúng 8 byte của con trỏ thô với 0% chi phí phụ trội lúc chạy!; Day 33 (Giải Phẫu Nội Tại `std::shared_ptr<T>`: Khối Điều Khiển Đếm Tham Chiếu Nguyên Tử (`make_shared` Gộp 1 Lần Cấp Phát) & Dùng `std::weak_ptr` Phá Vòng Tham Chiếu Chéo): Hiểu vì sao lạm dụng `shared_ptr` ở mọi nơi là phản mẫu thiết kế làm chậm đa luồng do tăng/giảm biến
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Đa Hình Kiểu Giá Trị Hiện Đại Với `std::variant<Ts...>` + `std::visit` (`Overloaded Lambda Pattern`): Lưu Trữ Liền Kề Trong Mảng Không Cần Cấp Phát Heap Rời Rạc! (So sánh trực tiếp khi nào dùng Kế thừa `virtual` (tập kiểu mở) và khi nào `std::variant` nhanh gấp 5 lần (tập kiểu đóng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chương trình khảo sát kích thước `vptr` và hậu quả thiếu hàm hủy ảo dưới `ASan` `vtable_destructor_lab.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chương trình khảo sát kích thước `vptr` và hậu quả thiếu hàm hủy ảo dưới `ASan` `vtable_destructor_lab.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quên `virtual ~Base() = default;` khi `delete base_ptr;` dẫn thẳng tới hành vi bất định và rò r
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kế Thừa & Đa Hình Thời Gian Chạy (`virtual, override, final`): Giải Phẫu Con Trỏ Ảo `vptr` & Bảng Hàm Ảo `vtable` + Luật Thép 'Lớp Cơ Sở Đa Hình Phải Có Hàm Hủy `virtual`!'
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quên `virtual ~Base() = default
- Bài 2: ` khi `delete base_ptr
- Bài 3: ` dẫn thẳng tới hành vi bất định và rò rỉ tài nguyên lớp con!
- Sản phẩm đầu ra tự kiểm chứng: Chương trình khảo sát kích thước `vptr` và hậu quả thiếu hàm hủy ảo dưới `ASan` `vtable_destructor_lab.cpp`

**Tags:** #cpp1_foundation_memory #day34 #virtual_vtable_vptr #virtual_destructor_rule

---

## Day 35 — Đa Hình Kiểu Giá Trị Hiện Đại Với `std::variant<Ts...>` + `std::visit` (`Overloaded Lambda Pattern`): Lưu Trữ Liền Kề Trong Mảng Không Cần Cấp Phát Heap Rời Rạc!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** So sánh trực tiếp khi nào dùng Kế thừa `virtual` (tập kiểu mở) và khi nào `std::variant` nhanh gấp 5 lần (tập kiểu đóng như nút AST, sự kiện mạng)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Chủ Sở Hữu Độc Quyền `std::unique_ptr<T>` (`std::make_unique`), Bộ Hủy Tùy Chỉnh `Custom Deleter` Cho Thư Viện C (`FILE*, sqlite3*`) & Mẫu Ẩn Cài Đặt Pimpl Idiom): Kích thước `unique_ptr<T>` bằng đúng 8 byte của con trỏ thô với 0% chi phí phụ trội lúc chạy!; Day 33 (Giải Phẫu Nội Tại `std::shared_ptr<T>`: Khối Điều Khiển Đếm Tham Chiếu Nguyên Tử (`make_shared` Gộp 1 Lần Cấp Phát) & Dùng `std::weak_ptr` Phá Vòng Tham Chiếu Chéo): Hiểu vì sao lạm dụng `shared_ptr` ở mọi nơi là phản mẫu thiết kế làm chậm đa luồng do tăng/giảm biến; Day 34 (Kế Thừa & Đa Hình Thời Gian Chạy (`virtual, override, final`): Giải Phẫu Con Trỏ Ảo `vptr` & Bảng Hàm Ảo `vtable` + Luật Thép 'Lớp Cơ Sở Đa Hình Phải Có Hàm Hủy `virtual`!'): Quên `virtual ~Base() = default;` khi `delete base_ptr;` dẫn thẳng tới hành vi bất định và rò rỉ tài
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Gỡ Bẫy Cắt Xén Đối Tượng (`Object Slicing` Khi Truyền Lớp Con Theo Giá Trị Vào Lớp Cha), Ẩn Tên Hàm (`Name Hiding`) & Tại Sao Ưu Tiên Kết Hợp (`Composition Over Inheritance`) (Nhận diện ngay các thiết kế phân cấp kế thừa sâu cứng nhắc và tái cấu trúc sang thành phần linh hoạt)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình thông dịch biểu thức toán học và máy trạng thái dùng `std::variant` `variant_ast_evaluator.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình thông dịch biểu thức toán học và máy trạng thái dùng `std::variant` `variant_ast_evaluator.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: So sánh trực tiếp khi nào dùng Kế thừa `virtual` (tập kiểu mở) và khi nào `std::variant` nhanh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đa Hình Kiểu Giá Trị Hiện Đại Với `std::variant<Ts...>` + `std::visit` (`Overloaded Lambda Pattern`): Lưu Trữ Liền Kề Trong Mảng Không Cần Cấp Phát Heap Rời Rạc!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh trực tiếp khi nào dùng Kế thừa `virtual` (tập kiểu mở) và khi nào `std::variant` nhanh gấp 5 lần (tập kiểu đóng như nút AST, sự kiện mạng)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình thông dịch biểu thức toán học và máy trạng thái dùng `std::variant` `variant_ast_evaluator.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Trình thông dịch biểu thức toán học và máy trạng thái dùng `std::variant` `variant_ast_evaluator.cpp`

**Tags:** #cpp1_foundation_memory #day35 #std_variant_std_visit #overloaded_lambda_idiom

---

## Day 36 — Gỡ Bẫy Cắt Xén Đối Tượng (`Object Slicing` Khi Truyền Lớp Con Theo Giá Trị Vào Lớp Cha), Ẩn Tên Hàm (`Name Hiding`) & Tại Sao Ưu Tiên Kết Hợp (`Composition Over Inheritance`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhận diện ngay các thiết kế phân cấp kế thừa sâu cứng nhắc và tái cấu trúc sang thành phần linh hoạt
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Chủ Sở Hữu Độc Quyền `std::unique_ptr<T>` (`std::make_unique`), Bộ Hủy Tùy Chỉnh `Custom Deleter` Cho Thư Viện C (`FILE*, sqlite3*`) & Mẫu Ẩn Cài Đặt Pimpl Idiom): Kích thước `unique_ptr<T>` bằng đúng 8 byte của con trỏ thô với 0% chi phí phụ trội lúc chạy!; Day 33 (Giải Phẫu Nội Tại `std::shared_ptr<T>`: Khối Điều Khiển Đếm Tham Chiếu Nguyên Tử (`make_shared` Gộp 1 Lần Cấp Phát) & Dùng `std::weak_ptr` Phá Vòng Tham Chiếu Chéo): Hiểu vì sao lạm dụng `shared_ptr` ở mọi nơi là phản mẫu thiết kế làm chậm đa luồng do tăng/giảm biến; Day 34 (Kế Thừa & Đa Hình Thời Gian Chạy (`virtual, override, final`): Giải Phẫu Con Trỏ Ảo `vptr` & Bảng Hàm Ảo `vtable` + Luật Thép 'Lớp Cơ Sở Đa Hình Phải Có Hàm Hủy `virtual`!'): Quên `virtual ~Base() = default;` khi `delete base_ptr;` dẫn thẳng tới hành vi bất định và rò rỉ tài; Day 35 (Đa Hình Kiểu Giá Trị Hiện Đại Với `std::variant<Ts...>` + `std::visit` (`Overloaded Lambda Pattern`): Lưu Trữ Liền Kề Trong Mảng Không Cần Cấp Phát Heap Rời Rạc!): So sánh trực tiếp khi nào dùng Kế thừa `virtual` (tập kiểu mở) và khi nào `std::variant` nhanh gấp 5
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Ba Cấp Độ Đảm Bảo An Toàn Ngoại Lệ (`Basic, Strong Commit-or-Rollback, Nothrow Guarantee`) & Chi Phí Thực Tế Của `Zero-Cost Exceptions (Bảng Unwind DWARF)` (Đường bình thường không ném lỗi tốn 0 chu kỳ lệnh, nhưng đường `throw` rất đắt — chỉ dùng ngoại lệ cho tình huống thực s)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực hành tái cấu trúc hệ thống nhân vật/thiết bị từ kế thừa rối sang thành phần `composition_refactor.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực hành tái cấu trúc hệ thống nhân vật/thiết bị từ kế thừa rối sang thành phần `composition_refactor.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhận diện ngay các thiết kế phân cấp kế thừa sâu cứng nhắc và tái cấu trúc sang thành phần linh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Cắt Xén Đối Tượng (`Object Slicing` Khi Truyền Lớp Con Theo Giá Trị Vào Lớp Cha), Ẩn Tên Hàm (`Name Hiding`) & Tại Sao Ưu Tiên Kết Hợp (`Composition Over Inheritance`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhận diện ngay các thiết kế phân cấp kế thừa sâu cứng nhắc và tái cấu trúc sang thành phần linh hoạt
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực hành tái cấu trúc hệ thống nhân vật/thiết bị từ kế thừa rối sang thành phần `composition_refactor.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực hành tái cấu trúc hệ thống nhân vật/thiết bị từ kế thừa rối sang thành phần `composition_refactor.cpp`

**Tags:** #cpp1_foundation_memory #day36 #object_slicing_prevention #composition_over_inheritance

---

## Day 37 — Ba Cấp Độ Đảm Bảo An Toàn Ngoại Lệ (`Basic, Strong Commit-or-Rollback, Nothrow Guarantee`) & Chi Phí Thực Tế Của `Zero-Cost Exceptions (Bảng Unwind DWARF)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đường bình thường không ném lỗi tốn 0 chu kỳ lệnh, nhưng đường `throw` rất đắt — chỉ dùng ngoại lệ cho tình huống thực sự bất thường!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Giải Phẫu Nội Tại `std::shared_ptr<T>`: Khối Điều Khiển Đếm Tham Chiếu Nguyên Tử (`make_shared` Gộp 1 Lần Cấp Phát) & Dùng `std::weak_ptr` Phá Vòng Tham Chiếu Chéo): Hiểu vì sao lạm dụng `shared_ptr` ở mọi nơi là phản mẫu thiết kế làm chậm đa luồng do tăng/giảm biến; Day 34 (Kế Thừa & Đa Hình Thời Gian Chạy (`virtual, override, final`): Giải Phẫu Con Trỏ Ảo `vptr` & Bảng Hàm Ảo `vtable` + Luật Thép 'Lớp Cơ Sở Đa Hình Phải Có Hàm Hủy `virtual`!'): Quên `virtual ~Base() = default;` khi `delete base_ptr;` dẫn thẳng tới hành vi bất định và rò rỉ tài; Day 35 (Đa Hình Kiểu Giá Trị Hiện Đại Với `std::variant<Ts...>` + `std::visit` (`Overloaded Lambda Pattern`): Lưu Trữ Liền Kề Trong Mảng Không Cần Cấp Phát Heap Rời Rạc!): So sánh trực tiếp khi nào dùng Kế thừa `virtual` (tập kiểu mở) và khi nào `std::variant` nhanh gấp 5; Day 36 (Gỡ Bẫy Cắt Xén Đối Tượng (`Object Slicing` Khi Truyền Lớp Con Theo Giá Trị Vào Lớp Cha), Ẩn Tên Hàm (`Name Hiding`) & Tại Sao Ưu Tiên Kết Hợp (`Composition Over Inheritance`)): Nhận diện ngay các thiết kế phân cấp kế thừa sâu cứng nhắc và tái cấu trúc sang thành phần linh hoạt
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Đọc Ghi Tệp Nhị Phân Chuẩn Xác (Không Ghi Trực Tiếp `struct` Có Padding!) & Quản Lý Cây Thư Mục Đa Hệ Điều Hành Với `<filesystem>` (`std::filesystem::path, directory_iterator`) (Tuần tự hóa rõ ràng từng trường theo thứ tự Little-Endian cố định để tệp đọc được trên mọi máy tính)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thực hành viết hàm cập nhật giao dịch đạt chuẩn `Strong Exception Guarantee` `strong_exception_tx.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thực hành viết hàm cập nhật giao dịch đạt chuẩn `Strong Exception Guarantee` `strong_exception_tx.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đường bình thường không ném lỗi tốn 0 chu kỳ lệnh, nhưng đường `throw` rất đắt — chỉ dùng ngoại
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ba Cấp Độ Đảm Bảo An Toàn Ngoại Lệ (`Basic, Strong Commit-or-Rollback, Nothrow Guarantee`) & Chi Phí Thực Tế Của `Zero-Cost Exceptions (Bảng Unwind DWARF)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đường bình thường không ném lỗi tốn 0 chu kỳ lệnh, nhưng đường `throw` rất đắt — chỉ dùng ngoại lệ cho tình huống thực sự bất thường!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thực hành viết hàm cập nhật giao dịch đạt chuẩn `Strong Exception Guarantee` `strong_exception_tx.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Thực hành viết hàm cập nhật giao dịch đạt chuẩn `Strong Exception Guarantee` `strong_exception_tx.cpp`

**Tags:** #cpp1_foundation_memory #day37 #strong_exception_guarantee #dwarf_stack_unwinding

---

## Day 38 — Đọc Ghi Tệp Nhị Phân Chuẩn Xác (Không Ghi Trực Tiếp `struct` Có Padding!) & Quản Lý Cây Thư Mục Đa Hệ Điều Hành Với `<filesystem>` (`std::filesystem::path, directory_iterator`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tuần tự hóa rõ ràng từng trường theo thứ tự Little-Endian cố định để tệp đọc được trên mọi máy tính
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Kế Thừa & Đa Hình Thời Gian Chạy (`virtual, override, final`): Giải Phẫu Con Trỏ Ảo `vptr` & Bảng Hàm Ảo `vtable` + Luật Thép 'Lớp Cơ Sở Đa Hình Phải Có Hàm Hủy `virtual`!'): Quên `virtual ~Base() = default;` khi `delete base_ptr;` dẫn thẳng tới hành vi bất định và rò rỉ tài; Day 35 (Đa Hình Kiểu Giá Trị Hiện Đại Với `std::variant<Ts...>` + `std::visit` (`Overloaded Lambda Pattern`): Lưu Trữ Liền Kề Trong Mảng Không Cần Cấp Phát Heap Rời Rạc!): So sánh trực tiếp khi nào dùng Kế thừa `virtual` (tập kiểu mở) và khi nào `std::variant` nhanh gấp 5; Day 36 (Gỡ Bẫy Cắt Xén Đối Tượng (`Object Slicing` Khi Truyền Lớp Con Theo Giá Trị Vào Lớp Cha), Ẩn Tên Hàm (`Name Hiding`) & Tại Sao Ưu Tiên Kết Hợp (`Composition Over Inheritance`)): Nhận diện ngay các thiết kế phân cấp kế thừa sâu cứng nhắc và tái cấu trúc sang thành phần linh hoạt; Day 37 (Ba Cấp Độ Đảm Bảo An Toàn Ngoại Lệ (`Basic, Strong Commit-or-Rollback, Nothrow Guarantee`) & Chi Phí Thực Tế Của `Zero-Cost Exceptions (Bảng Unwind DWARF)`): Đường bình thường không ném lỗi tốn 0 chu kỳ lệnh, nhưng đường `throw` rất đắt — chỉ dùng ngoại lệ c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Xây Dựng Quy Trình Kiểm Thử Đơn Vị Tự Động Ngay Từ Khóa 1 Với `CTest` & Khung Kiểm Thử Nhẹ: Kiểm Tra Giá Trị Biên, Ngoại Lệ & Tích Hợp Chạy Tự Động Kèm `ASan` (Mỗi cấu trúc dữ liệu viết ra ở phần tiếp theo đều phải có bộ kiểm thử tự động chứng minh 100% đúng đắn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ quét chỉ mục thư mục và đóng gói tệp lưu trữ `.pak` nhị phân `pak_archiver_cli/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ quét chỉ mục thư mục và đóng gói tệp lưu trữ `.pak` nhị phân `pak_archiver_cli/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tuần tự hóa rõ ràng từng trường theo thứ tự Little-Endian cố định để tệp đọc được trên mọi máy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đọc Ghi Tệp Nhị Phân Chuẩn Xác (Không Ghi Trực Tiếp `struct` Có Padding!) & Quản Lý Cây Thư Mục Đa Hệ Điều Hành Với `<filesystem>` (`std::filesystem::path, directory_iterator`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tuần tự hóa rõ ràng từng trường theo thứ tự Little-Endian cố định để tệp đọc được trên mọi máy tính
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ quét chỉ mục thư mục và đóng gói tệp lưu trữ `.pak` nhị phân `pak_archiver_cli/`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ quét chỉ mục thư mục và đóng gói tệp lưu trữ `.pak` nhị phân `pak_archiver_cli/`

**Tags:** #cpp1_foundation_memory #day38 #std_filesystem_path #portable_binary_io

---

## Day 39 — Xây Dựng Quy Trình Kiểm Thử Đơn Vị Tự Động Ngay Từ Khóa 1 Với `CTest` & Khung Kiểm Thử Nhẹ: Kiểm Tra Giá Trị Biên, Ngoại Lệ & Tích Hợp Chạy Tự Động Kèm `ASan`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mỗi cấu trúc dữ liệu viết ra ở phần tiếp theo đều phải có bộ kiểm thử tự động chứng minh 100% đúng đắn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Đa Hình Kiểu Giá Trị Hiện Đại Với `std::variant<Ts...>` + `std::visit` (`Overloaded Lambda Pattern`): Lưu Trữ Liền Kề Trong Mảng Không Cần Cấp Phát Heap Rời Rạc!): So sánh trực tiếp khi nào dùng Kế thừa `virtual` (tập kiểu mở) và khi nào `std::variant` nhanh gấp 5; Day 36 (Gỡ Bẫy Cắt Xén Đối Tượng (`Object Slicing` Khi Truyền Lớp Con Theo Giá Trị Vào Lớp Cha), Ẩn Tên Hàm (`Name Hiding`) & Tại Sao Ưu Tiên Kết Hợp (`Composition Over Inheritance`)): Nhận diện ngay các thiết kế phân cấp kế thừa sâu cứng nhắc và tái cấu trúc sang thành phần linh hoạt; Day 37 (Ba Cấp Độ Đảm Bảo An Toàn Ngoại Lệ (`Basic, Strong Commit-or-Rollback, Nothrow Guarantee`) & Chi Phí Thực Tế Của `Zero-Cost Exceptions (Bảng Unwind DWARF)`): Đường bình thường không ném lỗi tốn 0 chu kỳ lệnh, nhưng đường `throw` rất đắt — chỉ dùng ngoại lệ c; Day 38 (Đọc Ghi Tệp Nhị Phân Chuẩn Xác (Không Ghi Trực Tiếp `struct` Có Padding!) & Quản Lý Cây Thư Mục Đa Hệ Điều Hành Với `<filesystem>` (`std::filesystem::path, directory_iterator`)): Tuần tự hóa rõ ràng từng trường theo thứ tự Little-Endian cố định để tệp đọc được trên mọi máy tính
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Ôn Tập Giữa Chương 2: Tổng Duyệt `unique_ptr / shared_ptr / weak_ptr`, `virtual` vs `std::variant`, An Toàn Ngoại Lệ & `<filesystem>` (Chọn đúng công cụ kiến trúc cho từng bài toán quản lý đối tượng trong dự án thực tế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung kiểm thử vi mô một tệp tiêu đề kết nối `CMake enable_testing()` `micro_test_harness.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung kiểm thử vi mô một tệp tiêu đề kết nối `CMake enable_testing()` `micro_test_harness.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mỗi cấu trúc dữ liệu viết ra ở phần tiếp theo đều phải có bộ kiểm thử tự động chứng minh 100% đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Quy Trình Kiểm Thử Đơn Vị Tự Động Ngay Từ Khóa 1 Với `CTest` & Khung Kiểm Thử Nhẹ: Kiểm Tra Giá Trị Biên, Ngoại Lệ & Tích Hợp Chạy Tự Động Kèm `ASan`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mỗi cấu trúc dữ liệu viết ra ở phần tiếp theo đều phải có bộ kiểm thử tự động chứng minh 100% đúng đắn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung kiểm thử vi mô một tệp tiêu đề kết nối `CMake enable_testing()` `micro_test_harness.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung kiểm thử vi mô một tệp tiêu đề kết nối `CMake enable_testing()` `micro_test_harness.hpp`

**Tags:** #cpp1_foundation_memory #day39 #cmake_ctest_automation #boundary_unit_testing

---

## Day 40 — Ôn Tập Giữa Chương 2: Tổng Duyệt `unique_ptr / shared_ptr / weak_ptr`, `virtual` vs `std::variant`, An Toàn Ngoại Lệ & `<filesystem>`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chọn đúng công cụ kiến trúc cho từng bài toán quản lý đối tượng trong dự án thực tế
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Gỡ Bẫy Cắt Xén Đối Tượng (`Object Slicing` Khi Truyền Lớp Con Theo Giá Trị Vào Lớp Cha), Ẩn Tên Hàm (`Name Hiding`) & Tại Sao Ưu Tiên Kết Hợp (`Composition Over Inheritance`)): Nhận diện ngay các thiết kế phân cấp kế thừa sâu cứng nhắc và tái cấu trúc sang thành phần linh hoạt; Day 37 (Ba Cấp Độ Đảm Bảo An Toàn Ngoại Lệ (`Basic, Strong Commit-or-Rollback, Nothrow Guarantee`) & Chi Phí Thực Tế Của `Zero-Cost Exceptions (Bảng Unwind DWARF)`): Đường bình thường không ném lỗi tốn 0 chu kỳ lệnh, nhưng đường `throw` rất đắt — chỉ dùng ngoại lệ c; Day 38 (Đọc Ghi Tệp Nhị Phân Chuẩn Xác (Không Ghi Trực Tiếp `struct` Có Padding!) & Quản Lý Cây Thư Mục Đa Hệ Điều Hành Với `<filesystem>` (`std::filesystem::path, directory_iterator`)): Tuần tự hóa rõ ràng từng trường theo thứ tự Little-Endian cố định để tệp đọc được trên mọi máy tính; Day 39 (Xây Dựng Quy Trình Kiểm Thử Đơn Vị Tự Động Ngay Từ Khóa 1 Với `CTest` & Khung Kiểm Thử Nhẹ: Kiểm Tra Giá Trị Biên, Ngoại Lệ & Tích Hợp Chạy Tự Động Kèm `ASan`): Mỗi cấu trúc dữ liệu viết ra ở phần tiếp theo đều phải có bộ kiểm thử tự động chứng minh 100% đúng đ
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng quản lý plugin/lệnh mở rộng kết hợp tệp lưu trữ nhị phân `u04_command_plugin_hub/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng quản lý plugin/lệnh mở rộng kết hợp tệp lưu trữ nhị phân `u04_command_plugin_hub/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chọn đúng công cụ kiến trúc cho từng bài toán quản lý đối tượng trong dự án thực tế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Giữa Chương 2: Tổng Duyệt `unique_ptr / shared_ptr / weak_ptr`, `virtual` vs `std::variant`, An Toàn Ngoại Lệ & `<filesystem>`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chọn đúng công cụ kiến trúc cho từng bài toán quản lý đối tượng trong dự án thực tế
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng quản lý plugin/lệnh mở rộng kết hợp tệp lưu trữ nhị phân `u04_command_plugin_hub/`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng quản lý plugin/lệnh mở rộng kết hợp tệp lưu trữ nhị phân `u04_command_plugin_hub/`

**Tags:** #cpp1_foundation_memory #day40 #review #smart_pointers_variant #exception_safety_io

---

## Day 41 — Tách Rời 'Cấp Phát Vùng Nhớ Thô (`::operator new` Có Căn Lề)' Khỏi 'Khởi Tạo Đối Tượng (`std::construct_at / placement new` & `std::destroy_at`)'
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bí mật cốt lõi để xây dựng `std::vector` không yêu cầu kiểu `T` phải có hàm tạo mặc định (`Default Constructor`)!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Tự Cài Đặt Hoàn Chỉnh `RawVector<T>` Từ Con Số 0: Nhân Đôi Dung Lượng, Di Chuyển Bằng `noexcept`, Xóa Giữa Mảng & Đếm Chính Xác Số Lần Gọi Constructor/Destructor (Đạt hiệu năng ngang ngửa `std::vector` và vượt qua bài kiểm thử ném ngoại lệ giữa chừng khi đang cấp phát lại)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phòng thí nghiệm quản lý bộ nhớ chưa khởi tạo an toàn ngoại lệ `uninitialized_memory_lab.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phòng thí nghiệm quản lý bộ nhớ chưa khởi tạo an toàn ngoại lệ `uninitialized_memory_lab.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bí mật cốt lõi để xây dựng `std::vector` không yêu cầu kiểu `T` phải có hàm tạo mặc định (`Defa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tách Rời 'Cấp Phát Vùng Nhớ Thô (`::operator new` Có Căn Lề)' Khỏi 'Khởi Tạo Đối Tượng (`std::construct_at / placement new` & `std::destroy_at`)'
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bí mật cốt lõi để xây dựng `std::vector` không yêu cầu kiểu `T` phải có hàm tạo mặc định (`Default Constructor`)!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phòng thí nghiệm quản lý bộ nhớ chưa khởi tạo an toàn ngoại lệ `uninitialized_memory_lab.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Phòng thí nghiệm quản lý bộ nhớ chưa khởi tạo an toàn ngoại lệ `uninitialized_memory_lab.cpp`

**Tags:** #cpp1_foundation_memory #day41 #placement_new_construct_at #raw_aligned_allocation

---

## Day 42 — Tự Cài Đặt Hoàn Chỉnh `RawVector<T>` Từ Con Số 0: Nhân Đôi Dung Lượng, Di Chuyển Bằng `noexcept`, Xóa Giữa Mảng & Đếm Chính Xác Số Lần Gọi Constructor/Destructor
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đạt hiệu năng ngang ngửa `std::vector` và vượt qua bài kiểm thử ném ngoại lệ giữa chừng khi đang cấp phát lại
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Tách Rời 'Cấp Phát Vùng Nhớ Thô (`::operator new` Có Căn Lề)' Khỏi 'Khởi Tạo Đối Tượng (`std::construct_at / placement new` & `std::destroy_at`)'): Bí mật cốt lõi để xây dựng `std::vector` không yêu cầu kiểu `T` phải có hàm tạo mặc định (`Default C
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Tự Cài Đặt Bộ Cấp Phát Tuyến Tính Siêu Tốc `Arena / Bump Allocator`: Cấp Phát Chỉ Bằng 1 Phép Cộng Con Trỏ `O(1)` & Giải Phóng Toàn Bộ Trong 1 Chu Kỳ Lệnh! (Kỹ thuật nền tảng của trình biên dịch, máy chủ Web và động cơ CSDL giúp nhanh hơn `malloc/new` rời rạc gấp 20 lần)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện `RawVector<T>` hoàn chỉnh kèm 35 ca kiểm thử vòng đời đối tượng `raw_vector.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện `RawVector<T>` hoàn chỉnh kèm 35 ca kiểm thử vòng đời đối tượng `raw_vector.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đạt hiệu năng ngang ngửa `std::vector` và vượt qua bài kiểm thử ném ngoại lệ giữa chừng khi đan
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Cài Đặt Hoàn Chỉnh `RawVector<T>` Từ Con Số 0: Nhân Đôi Dung Lượng, Di Chuyển Bằng `noexcept`, Xóa Giữa Mảng & Đếm Chính Xác Số Lần Gọi Constructor/Destructor
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đạt hiệu năng ngang ngửa `std::vector` và vượt qua bài kiểm thử ném ngoại lệ giữa chừng khi đang cấp phát lại
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện `RawVector<T>` hoàn chỉnh kèm 35 ca kiểm thử vòng đời đối tượng `raw_vector.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện `RawVector<T>` hoàn chỉnh kèm 35 ca kiểm thử vòng đời đối tượng `raw_vector.hpp`

**Tags:** #cpp1_foundation_memory #day42 #custom_vector_from_scratch #strong_realloc_safety

---

## Day 43 — Tự Cài Đặt Bộ Cấp Phát Tuyến Tính Siêu Tốc `Arena / Bump Allocator`: Cấp Phát Chỉ Bằng 1 Phép Cộng Con Trỏ `O(1)` & Giải Phóng Toàn Bộ Trong 1 Chu Kỳ Lệnh!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kỹ thuật nền tảng của trình biên dịch, máy chủ Web và động cơ CSDL giúp nhanh hơn `malloc/new` rời rạc gấp 20 lần
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Tách Rời 'Cấp Phát Vùng Nhớ Thô (`::operator new` Có Căn Lề)' Khỏi 'Khởi Tạo Đối Tượng (`std::construct_at / placement new` & `std::destroy_at`)'): Bí mật cốt lõi để xây dựng `std::vector` không yêu cầu kiểu `T` phải có hàm tạo mặc định (`Default C; Day 42 (Tự Cài Đặt Hoàn Chỉnh `RawVector<T>` Từ Con Số 0: Nhân Đôi Dung Lượng, Di Chuyển Bằng `noexcept`, Xóa Giữa Mảng & Đếm Chính Xác Số Lần Gọi Constructor/Destructor): Đạt hiệu năng ngang ngửa `std::vector` và vượt qua bài kiểm thử ném ngoại lệ giữa chừng khi đang cấp
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Tự Cài Đặt Hồ Đối Tượng Cố Định Kích Thước `ObjectPool<T>` Dùng Danh Sách Rảnh Nội Tại (`Embedded Free-List`): Cấp Phát & Thu Hồi Đều `O(1)` Không Phân Mảnh! (Tái sử dụng chính các byte trống của ô nhớ chưa dùng để lưu con trỏ mắt xích tiếp theo với 0 byte chi phí phụ!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ cấp phát vùng nhớ căn lề chuẩn `LinearArena` hỗ trợ điểm khôi phục tạm `linear_arena.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ cấp phát vùng nhớ căn lề chuẩn `LinearArena` hỗ trợ điểm khôi phục tạm `linear_arena.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kỹ thuật nền tảng của trình biên dịch, máy chủ Web và động cơ CSDL giúp nhanh hơn `malloc/new`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Cài Đặt Bộ Cấp Phát Tuyến Tính Siêu Tốc `Arena / Bump Allocator`: Cấp Phát Chỉ Bằng 1 Phép Cộng Con Trỏ `O(1)` & Giải Phóng Toàn Bộ Trong 1 Chu Kỳ Lệnh!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kỹ thuật nền tảng của trình biên dịch, máy chủ Web và động cơ CSDL giúp nhanh hơn `malloc/new` rời rạc gấp 20 lần
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ cấp phát vùng nhớ căn lề chuẩn `LinearArena` hỗ trợ điểm khôi phục tạm `linear_arena.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ cấp phát vùng nhớ căn lề chuẩn `LinearArena` hỗ trợ điểm khôi phục tạm `linear_arena.hpp`

**Tags:** #cpp1_foundation_memory #day43 #arena_bump_allocator #zero_fragmentation_memory

---

## Day 44 — Tự Cài Đặt Hồ Đối Tượng Cố Định Kích Thước `ObjectPool<T>` Dùng Danh Sách Rảnh Nội Tại (`Embedded Free-List`): Cấp Phát & Thu Hồi Đều `O(1)` Không Phân Mảnh!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tái sử dụng chính các byte trống của ô nhớ chưa dùng để lưu con trỏ mắt xích tiếp theo với 0 byte chi phí phụ!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Tách Rời 'Cấp Phát Vùng Nhớ Thô (`::operator new` Có Căn Lề)' Khỏi 'Khởi Tạo Đối Tượng (`std::construct_at / placement new` & `std::destroy_at`)'): Bí mật cốt lõi để xây dựng `std::vector` không yêu cầu kiểu `T` phải có hàm tạo mặc định (`Default C; Day 42 (Tự Cài Đặt Hoàn Chỉnh `RawVector<T>` Từ Con Số 0: Nhân Đôi Dung Lượng, Di Chuyển Bằng `noexcept`, Xóa Giữa Mảng & Đếm Chính Xác Số Lần Gọi Constructor/Destructor): Đạt hiệu năng ngang ngửa `std::vector` và vượt qua bài kiểm thử ném ngoại lệ giữa chừng khi đang cấp; Day 43 (Tự Cài Đặt Bộ Cấp Phát Tuyến Tính Siêu Tốc `Arena / Bump Allocator`: Cấp Phát Chỉ Bằng 1 Phép Cộng Con Trỏ `O(1)` & Giải Phóng Toàn Bộ Trong 1 Chu Kỳ Lệnh!): Kỹ thuật nền tảng của trình biên dịch, máy chủ Web và động cơ CSDL giúp nhanh hơn `malloc/new` rời r
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Danh Sách Liên Kết Kép Nội Tại (`Intrusive List` Kiểu Nhân Linux & Sổ Lệnh Tài Chính) Đối Chiếu `std::list`: Xóa Nút Bất Kỳ Trong `O(1)` Với `0` Lần Cấp Phát Heap! (Giải thích vì sao `std::list` gần như bị cấm trong mã hiệu năng cao còn `Intrusive List` lại cực kỳ đắt giá)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện `FixedObjectPool<T>` cấp phát tất định cho hệ thống thời gian thực `object_pool.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện `FixedObjectPool<T>` cấp phát tất định cho hệ thống thời gian thực `object_pool.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tái sử dụng chính các byte trống của ô nhớ chưa dùng để lưu con trỏ mắt xích tiếp theo với 0 by
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Cài Đặt Hồ Đối Tượng Cố Định Kích Thước `ObjectPool<T>` Dùng Danh Sách Rảnh Nội Tại (`Embedded Free-List`): Cấp Phát & Thu Hồi Đều `O(1)` Không Phân Mảnh!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tái sử dụng chính các byte trống của ô nhớ chưa dùng để lưu con trỏ mắt xích tiếp theo với 0 byte chi phí phụ!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện `FixedObjectPool<T>` cấp phát tất định cho hệ thống thời gian thực `object_pool.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện `FixedObjectPool<T>` cấp phát tất định cho hệ thống thời gian thực `object_pool.hpp`

**Tags:** #cpp1_foundation_memory #day44 #embedded_freelist_pool #o1_slab_allocation

---

## Day 45 — Danh Sách Liên Kết Kép Nội Tại (`Intrusive List` Kiểu Nhân Linux & Sổ Lệnh Tài Chính) Đối Chiếu `std::list`: Xóa Nút Bất Kỳ Trong `O(1)` Với `0` Lần Cấp Phát Heap!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải thích vì sao `std::list` gần như bị cấm trong mã hiệu năng cao còn `Intrusive List` lại cực kỳ đắt giá
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Tách Rời 'Cấp Phát Vùng Nhớ Thô (`::operator new` Có Căn Lề)' Khỏi 'Khởi Tạo Đối Tượng (`std::construct_at / placement new` & `std::destroy_at`)'): Bí mật cốt lõi để xây dựng `std::vector` không yêu cầu kiểu `T` phải có hàm tạo mặc định (`Default C; Day 42 (Tự Cài Đặt Hoàn Chỉnh `RawVector<T>` Từ Con Số 0: Nhân Đôi Dung Lượng, Di Chuyển Bằng `noexcept`, Xóa Giữa Mảng & Đếm Chính Xác Số Lần Gọi Constructor/Destructor): Đạt hiệu năng ngang ngửa `std::vector` và vượt qua bài kiểm thử ném ngoại lệ giữa chừng khi đang cấp; Day 43 (Tự Cài Đặt Bộ Cấp Phát Tuyến Tính Siêu Tốc `Arena / Bump Allocator`: Cấp Phát Chỉ Bằng 1 Phép Cộng Con Trỏ `O(1)` & Giải Phóng Toàn Bộ Trong 1 Chu Kỳ Lệnh!): Kỹ thuật nền tảng của trình biên dịch, máy chủ Web và động cơ CSDL giúp nhanh hơn `malloc/new` rời r; Day 44 (Tự Cài Đặt Hồ Đối Tượng Cố Định Kích Thước `ObjectPool<T>` Dùng Danh Sách Rảnh Nội Tại (`Embedded Free-List`): Cấp Phát & Thu Hồi Đều `O(1)` Không Phân Mảnh!): Tái sử dụng chính các byte trống của ô nhớ chưa dùng để lưu con trỏ mắt xích tiếp theo với 0 byte ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Tự Cài Đặt Hàng Đợi Vòng Mảng Tĩnh `RingBuffer<T, N>` Sử Dụng Phép Mặt Nạ Bit Lũy Thừa Của 2 (`index & (N - 1)`) Thay Phép Chia Lấy Dư `%` Tốn Chu Kỳ! (Cấu trúc cốt lõi cho bộ đệm âm thanh, luồng mạng TCP và giao tiếp vi điều khiển)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện `IntrusiveList<T>` và bộ nhớ đệm `LRU Cache O(1)` không cấp phát nút rời `intrusive_lru_cache.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện `IntrusiveList<T>` và bộ nhớ đệm `LRU Cache O(1)` không cấp phát nút rời `intrusive_lru_cache.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải thích vì sao `std::list` gần như bị cấm trong mã hiệu năng cao còn `Intrusive List` lại cự
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Danh Sách Liên Kết Kép Nội Tại (`Intrusive List` Kiểu Nhân Linux & Sổ Lệnh Tài Chính) Đối Chiếu `std::list`: Xóa Nút Bất Kỳ Trong `O(1)` Với `0` Lần Cấp Phát Heap!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải thích vì sao `std::list` gần như bị cấm trong mã hiệu năng cao còn `Intrusive List` lại cực kỳ đắt giá
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện `IntrusiveList<T>` và bộ nhớ đệm `LRU Cache O(1)` không cấp phát nút rời `intrusive_lru_cache.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện `IntrusiveList<T>` và bộ nhớ đệm `LRU Cache O(1)` không cấp phát nút rời `intrusive_lru_cache.hpp`

**Tags:** #cpp1_foundation_memory #day45 #intrusive_linked_list #zero_alloc_lru_cache

---

## Day 46 — Tự Cài Đặt Hàng Đợi Vòng Mảng Tĩnh `RingBuffer<T, N>` Sử Dụng Phép Mặt Nạ Bit Lũy Thừa Của 2 (`index & (N - 1)`) Thay Phép Chia Lấy Dư `%` Tốn Chu Kỳ!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu trúc cốt lõi cho bộ đệm âm thanh, luồng mạng TCP và giao tiếp vi điều khiển
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Tự Cài Đặt Hoàn Chỉnh `RawVector<T>` Từ Con Số 0: Nhân Đôi Dung Lượng, Di Chuyển Bằng `noexcept`, Xóa Giữa Mảng & Đếm Chính Xác Số Lần Gọi Constructor/Destructor): Đạt hiệu năng ngang ngửa `std::vector` và vượt qua bài kiểm thử ném ngoại lệ giữa chừng khi đang cấp; Day 43 (Tự Cài Đặt Bộ Cấp Phát Tuyến Tính Siêu Tốc `Arena / Bump Allocator`: Cấp Phát Chỉ Bằng 1 Phép Cộng Con Trỏ `O(1)` & Giải Phóng Toàn Bộ Trong 1 Chu Kỳ Lệnh!): Kỹ thuật nền tảng của trình biên dịch, máy chủ Web và động cơ CSDL giúp nhanh hơn `malloc/new` rời r; Day 44 (Tự Cài Đặt Hồ Đối Tượng Cố Định Kích Thước `ObjectPool<T>` Dùng Danh Sách Rảnh Nội Tại (`Embedded Free-List`): Cấp Phát & Thu Hồi Đều `O(1)` Không Phân Mảnh!): Tái sử dụng chính các byte trống của ô nhớ chưa dùng để lưu con trỏ mắt xích tiếp theo với 0 byte ch; Day 45 (Danh Sách Liên Kết Kép Nội Tại (`Intrusive List` Kiểu Nhân Linux & Sổ Lệnh Tài Chính) Đối Chiếu `std::list`: Xóa Nút Bất Kỳ Trong `O(1)` Với `0` Lần Cấp Phát Heap!): Giải thích vì sao `std::list` gần như bị cấm trong mã hiệu năng cao còn `Intrusive List` lại cực kỳ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Bản Chất Hàm Băm Tốc Độ Cao Cho Bảng Băm Trong RAM (`FNV-1a, Murmur3, xxHash/wyhash` vs Mật Mã `SHA-256`) & Hiểm Họa Tấn Công Đụng Độ Băm (`Hash DoS`!) (Tại sao `std::hash<int>` mặc định đôi khi là hàm đồng nhất gây tụ cụm nặng khi khóa có quy luật bậc hai!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hàng đợi vòng tốc độ cao `PowerOfTwoRingBuffer` hỗ trợ đọc/ghi theo khối `ring_buffer.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hàng đợi vòng tốc độ cao `PowerOfTwoRingBuffer` hỗ trợ đọc/ghi theo khối `ring_buffer.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu trúc cốt lõi cho bộ đệm âm thanh, luồng mạng TCP và giao tiếp vi điều khiển
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Cài Đặt Hàng Đợi Vòng Mảng Tĩnh `RingBuffer<T, N>` Sử Dụng Phép Mặt Nạ Bit Lũy Thừa Của 2 (`index & (N - 1)`) Thay Phép Chia Lấy Dư `%` Tốn Chu Kỳ!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu trúc cốt lõi cho bộ đệm âm thanh, luồng mạng TCP và giao tiếp vi điều khiển
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hàng đợi vòng tốc độ cao `PowerOfTwoRingBuffer` hỗ trợ đọc/ghi theo khối `ring_buffer.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Hàng đợi vòng tốc độ cao `PowerOfTwoRingBuffer` hỗ trợ đọc/ghi theo khối `ring_buffer.hpp`

**Tags:** #cpp1_foundation_memory #day46 #circular_ring_buffer #power_of_two_bitmask

---

## Day 47 — Bản Chất Hàm Băm Tốc Độ Cao Cho Bảng Băm Trong RAM (`FNV-1a, Murmur3, xxHash/wyhash` vs Mật Mã `SHA-256`) & Hiểm Họa Tấn Công Đụng Độ Băm (`Hash DoS`!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tại sao `std::hash<int>` mặc định đôi khi là hàm đồng nhất gây tụ cụm nặng khi khóa có quy luật bậc hai!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 43 (Tự Cài Đặt Bộ Cấp Phát Tuyến Tính Siêu Tốc `Arena / Bump Allocator`: Cấp Phát Chỉ Bằng 1 Phép Cộng Con Trỏ `O(1)` & Giải Phóng Toàn Bộ Trong 1 Chu Kỳ Lệnh!): Kỹ thuật nền tảng của trình biên dịch, máy chủ Web và động cơ CSDL giúp nhanh hơn `malloc/new` rời r; Day 44 (Tự Cài Đặt Hồ Đối Tượng Cố Định Kích Thước `ObjectPool<T>` Dùng Danh Sách Rảnh Nội Tại (`Embedded Free-List`): Cấp Phát & Thu Hồi Đều `O(1)` Không Phân Mảnh!): Tái sử dụng chính các byte trống của ô nhớ chưa dùng để lưu con trỏ mắt xích tiếp theo với 0 byte ch; Day 45 (Danh Sách Liên Kết Kép Nội Tại (`Intrusive List` Kiểu Nhân Linux & Sổ Lệnh Tài Chính) Đối Chiếu `std::list`: Xóa Nút Bất Kỳ Trong `O(1)` Với `0` Lần Cấp Phát Heap!): Giải thích vì sao `std::list` gần như bị cấm trong mã hiệu năng cao còn `Intrusive List` lại cực kỳ ; Day 46 (Tự Cài Đặt Hàng Đợi Vòng Mảng Tĩnh `RingBuffer<T, N>` Sử Dụng Phép Mặt Nạ Bit Lũy Thừa Của 2 (`index & (N - 1)`) Thay Phép Chia Lấy Dư `%` Tốn Chu Kỳ!): Cấu trúc cốt lõi cho bộ đệm âm thanh, luồng mạng TCP và giao tiếp vi điều khiển
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Tự Cài Đặt Bảng Băm Địa Chỉ Mở Thân Thiện Cache `FlatHashMap<K, V>` (`Linear Probing + Robin Hood Hashing` & Xóa Không Dùng Bia Mộ `Backward-Shift Deletion`) (Nhanh gấp 3–5 lần `std::unordered_map` nhờ toàn bộ khóa–giá trị nằm phẳng trong một mảng duy nhất trên L1/L2 Cache!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ đo độ phân tán tuyết lở (`Avalanche Effect`) và tốc độ GB/s của các hàm băm `hash_functions_bench.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ đo độ phân tán tuyết lở (`Avalanche Effect`) và tốc độ GB/s của các hàm băm `hash_functions_bench.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tại sao `std::hash<int>` mặc định đôi khi là hàm đồng nhất gây tụ cụm nặng khi khóa có quy luật
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bản Chất Hàm Băm Tốc Độ Cao Cho Bảng Băm Trong RAM (`FNV-1a, Murmur3, xxHash/wyhash` vs Mật Mã `SHA-256`) & Hiểm Họa Tấn Công Đụng Độ Băm (`Hash DoS`!)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tại sao `std::hash<int>` mặc định đôi khi là hàm đồng nhất gây tụ cụm nặng khi khóa có quy luật bậc hai!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ đo độ phân tán tuyết lở (`Avalanche Effect`) và tốc độ GB/s của các hàm băm `hash_functions_bench.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ đo độ phân tán tuyết lở (`Avalanche Effect`) và tốc độ GB/s của các hàm băm `hash_functions_bench.cpp`

**Tags:** #cpp1_foundation_memory #day47 #non_cryptographic_hashing #hash_avalanche_collision

---

## Day 48 — Tự Cài Đặt Bảng Băm Địa Chỉ Mở Thân Thiện Cache `FlatHashMap<K, V>` (`Linear Probing + Robin Hood Hashing` & Xóa Không Dùng Bia Mộ `Backward-Shift Deletion`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhanh gấp 3–5 lần `std::unordered_map` nhờ toàn bộ khóa–giá trị nằm phẳng trong một mảng duy nhất trên L1/L2 Cache!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 44 (Tự Cài Đặt Hồ Đối Tượng Cố Định Kích Thước `ObjectPool<T>` Dùng Danh Sách Rảnh Nội Tại (`Embedded Free-List`): Cấp Phát & Thu Hồi Đều `O(1)` Không Phân Mảnh!): Tái sử dụng chính các byte trống của ô nhớ chưa dùng để lưu con trỏ mắt xích tiếp theo với 0 byte ch; Day 45 (Danh Sách Liên Kết Kép Nội Tại (`Intrusive List` Kiểu Nhân Linux & Sổ Lệnh Tài Chính) Đối Chiếu `std::list`: Xóa Nút Bất Kỳ Trong `O(1)` Với `0` Lần Cấp Phát Heap!): Giải thích vì sao `std::list` gần như bị cấm trong mã hiệu năng cao còn `Intrusive List` lại cực kỳ ; Day 46 (Tự Cài Đặt Hàng Đợi Vòng Mảng Tĩnh `RingBuffer<T, N>` Sử Dụng Phép Mặt Nạ Bit Lũy Thừa Của 2 (`index & (N - 1)`) Thay Phép Chia Lấy Dư `%` Tốn Chu Kỳ!): Cấu trúc cốt lõi cho bộ đệm âm thanh, luồng mạng TCP và giao tiếp vi điều khiển; Day 47 (Bản Chất Hàm Băm Tốc Độ Cao Cho Bảng Băm Trong RAM (`FNV-1a, Murmur3, xxHash/wyhash` vs Mật Mã `SHA-256`) & Hiểm Họa Tấn Công Đụng Độ Băm (`Hash DoS`!)): Tại sao `std::hash<int>` mặc định đôi khi là hàm đồng nhất gây tụ cụm nặng khi khóa có quy luật bậc 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Tự Cài Đặt Đống Nhị Phân Dạng Mảng `BinaryHeap<T>` (`sift_up / sift_down`, Dựng Đống Tuyến Tính `Floyd O(N)`) Cho Bộ Lập Lịch Hẹn Giờ Sự Kiện (Không dùng con trỏ cây nhị phân rời rạc; tính chỉ số cha `(i-1)/2` và con `2i+1, 2i+2` trực tiếp trên mảng phẳng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng băm `RobinHoodMap<K, V>` hoàn chỉnh kèm phép đo đối đầu `std::unordered_map` `robin_hood_map.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng băm `RobinHoodMap<K, V>` hoàn chỉnh kèm phép đo đối đầu `std::unordered_map` `robin_hood_map.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhanh gấp 3–5 lần `std::unordered_map` nhờ toàn bộ khóa–giá trị nằm phẳng trong một mảng duy nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Cài Đặt Bảng Băm Địa Chỉ Mở Thân Thiện Cache `FlatHashMap<K, V>` (`Linear Probing + Robin Hood Hashing` & Xóa Không Dùng Bia Mộ `Backward-Shift Deletion`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhanh gấp 3–5 lần `std::unordered_map` nhờ toàn bộ khóa–giá trị nằm phẳng trong một mảng duy nhất trên L1/L2 Cache!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng băm `RobinHoodMap<K, V>` hoàn chỉnh kèm phép đo đối đầu `std::unordered_map` `robin_hood_map.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bảng băm `RobinHoodMap<K, V>` hoàn chỉnh kèm phép đo đối đầu `std::unordered_map` `robin_hood_map.hpp`

**Tags:** #cpp1_foundation_memory #day48 #robin_hood_flat_hashmap #backward_shift_deletion

---

## Day 49 — Tự Cài Đặt Đống Nhị Phân Dạng Mảng `BinaryHeap<T>` (`sift_up / sift_down`, Dựng Đống Tuyến Tính `Floyd O(N)`) Cho Bộ Lập Lịch Hẹn Giờ Sự Kiện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không dùng con trỏ cây nhị phân rời rạc; tính chỉ số cha `(i-1)/2` và con `2i+1, 2i+2` trực tiếp trên mảng phẳng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 45 (Danh Sách Liên Kết Kép Nội Tại (`Intrusive List` Kiểu Nhân Linux & Sổ Lệnh Tài Chính) Đối Chiếu `std::list`: Xóa Nút Bất Kỳ Trong `O(1)` Với `0` Lần Cấp Phát Heap!): Giải thích vì sao `std::list` gần như bị cấm trong mã hiệu năng cao còn `Intrusive List` lại cực kỳ ; Day 46 (Tự Cài Đặt Hàng Đợi Vòng Mảng Tĩnh `RingBuffer<T, N>` Sử Dụng Phép Mặt Nạ Bit Lũy Thừa Của 2 (`index & (N - 1)`) Thay Phép Chia Lấy Dư `%` Tốn Chu Kỳ!): Cấu trúc cốt lõi cho bộ đệm âm thanh, luồng mạng TCP và giao tiếp vi điều khiển; Day 47 (Bản Chất Hàm Băm Tốc Độ Cao Cho Bảng Băm Trong RAM (`FNV-1a, Murmur3, xxHash/wyhash` vs Mật Mã `SHA-256`) & Hiểm Họa Tấn Công Đụng Độ Băm (`Hash DoS`!)): Tại sao `std::hash<int>` mặc định đôi khi là hàm đồng nhất gây tụ cụm nặng khi khóa có quy luật bậc ; Day 48 (Tự Cài Đặt Bảng Băm Địa Chỉ Mở Thân Thiện Cache `FlatHashMap<K, V>` (`Linear Probing + Robin Hood Hashing` & Xóa Không Dùng Bia Mộ `Backward-Shift Deletion`)): Nhanh gấp 3–5 lần `std::unordered_map` nhờ toàn bộ khóa–giá trị nằm phẳng trong một mảng duy nhất tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Cây Tiền Tố Nén `Radix Tree / Compact Trie` Lưu Trong `Arena`: Tự Động Hoàn Tất Từ Khóa & Định Tuyến Đường Dẫn URL Tốc Độ `O(Độ Dài Khóa)` (Nén các nhánh đơn lẻ thành một nhãn chuỗi chung tiết kiệm 75% bộ nhớ so với cây Trie 256 nhánh ngây thơ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ lập lịch sự kiện theo mốc thời gian dùng `BinaryHeap` `timer_heap_scheduler.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ lập lịch sự kiện theo mốc thời gian dùng `BinaryHeap` `timer_heap_scheduler.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không dùng con trỏ cây nhị phân rời rạc; tính chỉ số cha `(i-1)/2` và con `2i+1, 2i+2` trực tiế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Cài Đặt Đống Nhị Phân Dạng Mảng `BinaryHeap<T>` (`sift_up / sift_down`, Dựng Đống Tuyến Tính `Floyd O(N)`) Cho Bộ Lập Lịch Hẹn Giờ Sự Kiện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không dùng con trỏ cây nhị phân rời rạc
- Bài 2: tính chỉ số cha `(i-1)/2` và con `2i+1, 2i+2` trực tiếp trên mảng phẳng
- Sản phẩm đầu ra tự kiểm chứng: Bộ lập lịch sự kiện theo mốc thời gian dùng `BinaryHeap` `timer_heap_scheduler.hpp`

**Tags:** #cpp1_foundation_memory #day49 #array_binary_heap #floyd_o_n_make_heap

---

## Day 50 — Cây Tiền Tố Nén `Radix Tree / Compact Trie` Lưu Trong `Arena`: Tự Động Hoàn Tất Từ Khóa & Định Tuyến Đường Dẫn URL Tốc Độ `O(Độ Dài Khóa)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nén các nhánh đơn lẻ thành một nhãn chuỗi chung tiết kiệm 75% bộ nhớ so với cây Trie 256 nhánh ngây thơ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Tự Cài Đặt Hàng Đợi Vòng Mảng Tĩnh `RingBuffer<T, N>` Sử Dụng Phép Mặt Nạ Bit Lũy Thừa Của 2 (`index & (N - 1)`) Thay Phép Chia Lấy Dư `%` Tốn Chu Kỳ!): Cấu trúc cốt lõi cho bộ đệm âm thanh, luồng mạng TCP và giao tiếp vi điều khiển; Day 47 (Bản Chất Hàm Băm Tốc Độ Cao Cho Bảng Băm Trong RAM (`FNV-1a, Murmur3, xxHash/wyhash` vs Mật Mã `SHA-256`) & Hiểm Họa Tấn Công Đụng Độ Băm (`Hash DoS`!)): Tại sao `std::hash<int>` mặc định đôi khi là hàm đồng nhất gây tụ cụm nặng khi khóa có quy luật bậc ; Day 48 (Tự Cài Đặt Bảng Băm Địa Chỉ Mở Thân Thiện Cache `FlatHashMap<K, V>` (`Linear Probing + Robin Hood Hashing` & Xóa Không Dùng Bia Mộ `Backward-Shift Deletion`)): Nhanh gấp 3–5 lần `std::unordered_map` nhờ toàn bộ khóa–giá trị nằm phẳng trong một mảng duy nhất tr; Day 49 (Tự Cài Đặt Đống Nhị Phân Dạng Mảng `BinaryHeap<T>` (`sift_up / sift_down`, Dựng Đống Tuyến Tính `Floyd O(N)`) Cho Bộ Lập Lịch Hẹn Giờ Sự Kiện): Không dùng con trỏ cây nhị phân rời rạc; tính chỉ số cha `(i-1)/2` và con `2i+1, 2i+2` trực tiếp trê
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Cấu Trúc Trang Đĩa Cố Định `4KB Slotted Page` Của Các Hệ Quản Trị CSDL: Mảng Con Trỏ Khe Mọc Xuống Đầu Trang, Dữ Liệu Bản Ghi Mọc Lên Cuối Trang! (Nền tảng lưu trữ vật lý trực tiếp của PostgreSQL, SQLite và RocksDB cho bản ghi độ dài biến thiên)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cây tiền tố nén `CompactTrie` dùng cấp phát `LinearArena` `arena_radix_trie.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cây tiền tố nén `CompactTrie` dùng cấp phát `LinearArena` `arena_radix_trie.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nén các nhánh đơn lẻ thành một nhãn chuỗi chung tiết kiệm 75% bộ nhớ so với cây Trie 256 nhánh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cây Tiền Tố Nén `Radix Tree / Compact Trie` Lưu Trong `Arena`: Tự Động Hoàn Tất Từ Khóa & Định Tuyến Đường Dẫn URL Tốc Độ `O(Độ Dài Khóa)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nén các nhánh đơn lẻ thành một nhãn chuỗi chung tiết kiệm 75% bộ nhớ so với cây Trie 256 nhánh ngây thơ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cây tiền tố nén `CompactTrie` dùng cấp phát `LinearArena` `arena_radix_trie.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Cây tiền tố nén `CompactTrie` dùng cấp phát `LinearArena` `arena_radix_trie.hpp`

**Tags:** #cpp1_foundation_memory #day50 #compact_radix_trie #prefix_routing_lookup

---

## Day 51 — Cấu Trúc Trang Đĩa Cố Định `4KB Slotted Page` Của Các Hệ Quản Trị CSDL: Mảng Con Trỏ Khe Mọc Xuống Đầu Trang, Dữ Liệu Bản Ghi Mọc Lên Cuối Trang!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nền tảng lưu trữ vật lý trực tiếp của PostgreSQL, SQLite và RocksDB cho bản ghi độ dài biến thiên
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 47 (Bản Chất Hàm Băm Tốc Độ Cao Cho Bảng Băm Trong RAM (`FNV-1a, Murmur3, xxHash/wyhash` vs Mật Mã `SHA-256`) & Hiểm Họa Tấn Công Đụng Độ Băm (`Hash DoS`!)): Tại sao `std::hash<int>` mặc định đôi khi là hàm đồng nhất gây tụ cụm nặng khi khóa có quy luật bậc ; Day 48 (Tự Cài Đặt Bảng Băm Địa Chỉ Mở Thân Thiện Cache `FlatHashMap<K, V>` (`Linear Probing + Robin Hood Hashing` & Xóa Không Dùng Bia Mộ `Backward-Shift Deletion`)): Nhanh gấp 3–5 lần `std::unordered_map` nhờ toàn bộ khóa–giá trị nằm phẳng trong một mảng duy nhất tr; Day 49 (Tự Cài Đặt Đống Nhị Phân Dạng Mảng `BinaryHeap<T>` (`sift_up / sift_down`, Dựng Đống Tuyến Tính `Floyd O(N)`) Cho Bộ Lập Lịch Hẹn Giờ Sự Kiện): Không dùng con trỏ cây nhị phân rời rạc; tính chỉ số cha `(i-1)/2` và con `2i+1, 2i+2` trực tiếp trê; Day 50 (Cây Tiền Tố Nén `Radix Tree / Compact Trie` Lưu Trong `Arena`: Tự Động Hoàn Tất Từ Khóa & Định Tuyến Đường Dẫn URL Tốc Độ `O(Độ Dài Khóa)`): Nén các nhánh đơn lẻ thành một nhãn chuỗi chung tiết kiệm 75% bộ nhớ so với cây Trie 256 nhánh ngây 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Nút Cây `B+Tree` Trong Bộ Nhớ: Duy Trì Mảng Khóa Sắp Xếp Trong Trang, Tìm Kiếm Nhị Phân `std::lower_bound` & Thuật Toán Tách Nút Đầy (`Node Split`) (Hiểu vì sao B+Tree có hệ số phân nhánh 100–200 lại tối ưu cho cả bộ nhớ đệm CPU lẫn ổ cứng SSD hơn hẳn cây đỏ-đen!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun đóng gói, chèn, xóa và dồn mảnh trang `4KB SlottedPage` `slotted_page_4kb.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun đóng gói, chèn, xóa và dồn mảnh trang `4KB SlottedPage` `slotted_page_4kb.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nền tảng lưu trữ vật lý trực tiếp của PostgreSQL, SQLite và RocksDB cho bản ghi độ dài biến thi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Trúc Trang Đĩa Cố Định `4KB Slotted Page` Của Các Hệ Quản Trị CSDL: Mảng Con Trỏ Khe Mọc Xuống Đầu Trang, Dữ Liệu Bản Ghi Mọc Lên Cuối Trang!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nền tảng lưu trữ vật lý trực tiếp của PostgreSQL, SQLite và RocksDB cho bản ghi độ dài biến thiên
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun đóng gói, chèn, xóa và dồn mảnh trang `4KB SlottedPage` `slotted_page_4kb.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun đóng gói, chèn, xóa và dồn mảnh trang `4KB SlottedPage` `slotted_page_4kb.hpp`

**Tags:** #cpp1_foundation_memory #day51 #database_slotted_page #variable_length_records

---

## Day 52 — Nút Cây `B+Tree` Trong Bộ Nhớ: Duy Trì Mảng Khóa Sắp Xếp Trong Trang, Tìm Kiếm Nhị Phân `std::lower_bound` & Thuật Toán Tách Nút Đầy (`Node Split`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu vì sao B+Tree có hệ số phân nhánh 100–200 lại tối ưu cho cả bộ nhớ đệm CPU lẫn ổ cứng SSD hơn hẳn cây đỏ-đen!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 48 (Tự Cài Đặt Bảng Băm Địa Chỉ Mở Thân Thiện Cache `FlatHashMap<K, V>` (`Linear Probing + Robin Hood Hashing` & Xóa Không Dùng Bia Mộ `Backward-Shift Deletion`)): Nhanh gấp 3–5 lần `std::unordered_map` nhờ toàn bộ khóa–giá trị nằm phẳng trong một mảng duy nhất tr; Day 49 (Tự Cài Đặt Đống Nhị Phân Dạng Mảng `BinaryHeap<T>` (`sift_up / sift_down`, Dựng Đống Tuyến Tính `Floyd O(N)`) Cho Bộ Lập Lịch Hẹn Giờ Sự Kiện): Không dùng con trỏ cây nhị phân rời rạc; tính chỉ số cha `(i-1)/2` và con `2i+1, 2i+2` trực tiếp trê; Day 50 (Cây Tiền Tố Nén `Radix Tree / Compact Trie` Lưu Trong `Arena`: Tự Động Hoàn Tất Từ Khóa & Định Tuyến Đường Dẫn URL Tốc Độ `O(Độ Dài Khóa)`): Nén các nhánh đơn lẻ thành một nhãn chuỗi chung tiết kiệm 75% bộ nhớ so với cây Trie 256 nhánh ngây ; Day 51 (Cấu Trúc Trang Đĩa Cố Định `4KB Slotted Page` Của Các Hệ Quản Trị CSDL: Mảng Con Trỏ Khe Mọc Xuống Đầu Trang, Dữ Liệu Bản Ghi Mọc Lên Cuối Trang!): Nền tảng lưu trữ vật lý trực tiếp của PostgreSQL, SQLite và RocksDB cho bản ghi độ dài biến thiên
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Mảng Bit Nén `BitVector` & Bộ Lọc Xác Suất `Bloom Filter`: Kiểm Tra 'Chắc Chắn Không Tồn Tại' Chỉ Với `10 Bit / Phần Tử` Tiết Kiệm Hàng Triệu Lượt Đọc Đĩa! (Tính số hàm băm tối ưu `k` theo tỷ lệ dương tính giả mong muốn (ví dụ 1%) chỉ bằng 2 hàm băm gốc `Kirsch-Mitzenmacher`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cài đặt cây chỉ mục `InMemoryBPlusTree<K, V>` hỗ trợ tìm điểm và quét dải khóa `bplustree_core.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cài đặt cây chỉ mục `InMemoryBPlusTree<K, V>` hỗ trợ tìm điểm và quét dải khóa `bplustree_core.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu vì sao B+Tree có hệ số phân nhánh 100–200 lại tối ưu cho cả bộ nhớ đệm CPU lẫn ổ cứng SSD
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nút Cây `B+Tree` Trong Bộ Nhớ: Duy Trì Mảng Khóa Sắp Xếp Trong Trang, Tìm Kiếm Nhị Phân `std::lower_bound` & Thuật Toán Tách Nút Đầy (`Node Split`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao B+Tree có hệ số phân nhánh 100–200 lại tối ưu cho cả bộ nhớ đệm CPU lẫn ổ cứng SSD hơn hẳn cây đỏ-đen!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cài đặt cây chỉ mục `InMemoryBPlusTree<K, V>` hỗ trợ tìm điểm và quét dải khóa `bplustree_core.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Cài đặt cây chỉ mục `InMemoryBPlusTree<K, V>` hỗ trợ tìm điểm và quét dải khóa `bplustree_core.hpp`

**Tags:** #cpp1_foundation_memory #day52 #bplustree_node_split #cache_friendly_search_tree

---

## Day 53 — Mảng Bit Nén `BitVector` & Bộ Lọc Xác Suất `Bloom Filter`: Kiểm Tra 'Chắc Chắn Không Tồn Tại' Chỉ Với `10 Bit / Phần Tử` Tiết Kiệm Hàng Triệu Lượt Đọc Đĩa!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính số hàm băm tối ưu `k` theo tỷ lệ dương tính giả mong muốn (ví dụ 1%) chỉ bằng 2 hàm băm gốc `Kirsch-Mitzenmacher`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 49 (Tự Cài Đặt Đống Nhị Phân Dạng Mảng `BinaryHeap<T>` (`sift_up / sift_down`, Dựng Đống Tuyến Tính `Floyd O(N)`) Cho Bộ Lập Lịch Hẹn Giờ Sự Kiện): Không dùng con trỏ cây nhị phân rời rạc; tính chỉ số cha `(i-1)/2` và con `2i+1, 2i+2` trực tiếp trê; Day 50 (Cây Tiền Tố Nén `Radix Tree / Compact Trie` Lưu Trong `Arena`: Tự Động Hoàn Tất Từ Khóa & Định Tuyến Đường Dẫn URL Tốc Độ `O(Độ Dài Khóa)`): Nén các nhánh đơn lẻ thành một nhãn chuỗi chung tiết kiệm 75% bộ nhớ so với cây Trie 256 nhánh ngây ; Day 51 (Cấu Trúc Trang Đĩa Cố Định `4KB Slotted Page` Của Các Hệ Quản Trị CSDL: Mảng Con Trỏ Khe Mọc Xuống Đầu Trang, Dữ Liệu Bản Ghi Mọc Lên Cuối Trang!): Nền tảng lưu trữ vật lý trực tiếp của PostgreSQL, SQLite và RocksDB cho bản ghi độ dài biến thiên; Day 52 (Nút Cây `B+Tree` Trong Bộ Nhớ: Duy Trì Mảng Khóa Sắp Xếp Trong Trang, Tìm Kiếm Nhị Phân `std::lower_bound` & Thuật Toán Tách Nút Đầy (`Node Split`)): Hiểu vì sao B+Tree có hệ số phân nhánh 100–200 lại tối ưu cho cả bộ nhớ đệm CPU lẫn ổ cứng SSD hơn h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Mã Hóa Số Nguyên Độ Dài Biến Thiên `LEB128 / Varint` & Mã Hóa Số Âm `ZigZag` (Chuẩn Nội Tại Của `Protobuf` & Định Dạng Tệp Nén CSDL) (Nén các số nguyên nhỏ `< 128` từ 8 byte xuống chỉ còn đúng 1 byte khi ghi nhật ký giao dịch xuống đĩa!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện `BloomFilter` gọn nhẹ kiểm chứng tỷ lệ dương tính giả thực tế `bloom_filter.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện `BloomFilter` gọn nhẹ kiểm chứng tỷ lệ dương tính giả thực tế `bloom_filter.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính số hàm băm tối ưu `k` theo tỷ lệ dương tính giả mong muốn (ví dụ 1%) chỉ bằng 2 hàm băm gố
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Mảng Bit Nén `BitVector` & Bộ Lọc Xác Suất `Bloom Filter`: Kiểm Tra 'Chắc Chắn Không Tồn Tại' Chỉ Với `10 Bit / Phần Tử` Tiết Kiệm Hàng Triệu Lượt Đọc Đĩa!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính số hàm băm tối ưu `k` theo tỷ lệ dương tính giả mong muốn (ví dụ 1%) chỉ bằng 2 hàm băm gốc `Kirsch-Mitzenmacher`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện `BloomFilter` gọn nhẹ kiểm chứng tỷ lệ dương tính giả thực tế `bloom_filter.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện `BloomFilter` gọn nhẹ kiểm chứng tỷ lệ dương tính giả thực tế `bloom_filter.hpp`

**Tags:** #cpp1_foundation_memory #day53 #probabilistic_bloom_filter #kirsch_mitzenmacher_hash

---

## Day 54 — Mã Hóa Số Nguyên Độ Dài Biến Thiên `LEB128 / Varint` & Mã Hóa Số Âm `ZigZag` (Chuẩn Nội Tại Của `Protobuf` & Định Dạng Tệp Nén CSDL)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nén các số nguyên nhỏ `< 128` từ 8 byte xuống chỉ còn đúng 1 byte khi ghi nhật ký giao dịch xuống đĩa!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 50 (Cây Tiền Tố Nén `Radix Tree / Compact Trie` Lưu Trong `Arena`: Tự Động Hoàn Tất Từ Khóa & Định Tuyến Đường Dẫn URL Tốc Độ `O(Độ Dài Khóa)`): Nén các nhánh đơn lẻ thành một nhãn chuỗi chung tiết kiệm 75% bộ nhớ so với cây Trie 256 nhánh ngây ; Day 51 (Cấu Trúc Trang Đĩa Cố Định `4KB Slotted Page` Của Các Hệ Quản Trị CSDL: Mảng Con Trỏ Khe Mọc Xuống Đầu Trang, Dữ Liệu Bản Ghi Mọc Lên Cuối Trang!): Nền tảng lưu trữ vật lý trực tiếp của PostgreSQL, SQLite và RocksDB cho bản ghi độ dài biến thiên; Day 52 (Nút Cây `B+Tree` Trong Bộ Nhớ: Duy Trì Mảng Khóa Sắp Xếp Trong Trang, Tìm Kiếm Nhị Phân `std::lower_bound` & Thuật Toán Tách Nút Đầy (`Node Split`)): Hiểu vì sao B+Tree có hệ số phân nhánh 100–200 lại tối ưu cho cả bộ nhớ đệm CPU lẫn ổ cứng SSD hơn h; Day 53 (Mảng Bit Nén `BitVector` & Bộ Lọc Xác Suất `Bloom Filter`: Kiểm Tra 'Chắc Chắn Không Tồn Tại' Chỉ Với `10 Bit / Phần Tử` Tiết Kiệm Hàng Triệu Lượt Đọc Đĩa!): Tính số hàm băm tối ưu `k` theo tỷ lệ dương tính giả mong muốn (ví dụ 1%) chỉ bằng 2 hàm băm gốc `Ki
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Phòng Khám Cấu Trúc Dữ Liệu Cấp Thấp: Bắt 10 Lỗi Hành Vi Bất Định Tinh Vi (Đọc Con Trỏ Chưa Căn Lề `Unaligned Access`, Quên `std::launder`, Rò Rỉ Khi Constructor Phần Tử Thứ `k` Ném Lỗi!) (Dùng `UBSan` kiểm chứng không một dòng thao tác bộ nhớ thô nào vi phạm luật đối tượng của C++)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ mã hóa/giải mã luồng nhị phân `Varint + ZigZag` có kiểm tra tràn biên `varint_codec.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ mã hóa/giải mã luồng nhị phân `Varint + ZigZag` có kiểm tra tràn biên `varint_codec.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nén các số nguyên nhỏ `< 128` từ 8 byte xuống chỉ còn đúng 1 byte khi ghi nhật ký giao dịch xuố
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Mã Hóa Số Nguyên Độ Dài Biến Thiên `LEB128 / Varint` & Mã Hóa Số Âm `ZigZag` (Chuẩn Nội Tại Của `Protobuf` & Định Dạng Tệp Nén CSDL)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nén các số nguyên nhỏ `< 128` từ 8 byte xuống chỉ còn đúng 1 byte khi ghi nhật ký giao dịch xuống đĩa!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ mã hóa/giải mã luồng nhị phân `Varint + ZigZag` có kiểm tra tràn biên `varint_codec.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ mã hóa/giải mã luồng nhị phân `Varint + ZigZag` có kiểm tra tràn biên `varint_codec.hpp`

**Tags:** #cpp1_foundation_memory #day54 #leb128_varint_encoding #zigzag_signed_compression

---

## Day 55 — Phòng Khám Cấu Trúc Dữ Liệu Cấp Thấp: Bắt 10 Lỗi Hành Vi Bất Định Tinh Vi (Đọc Con Trỏ Chưa Căn Lề `Unaligned Access`, Quên `std::launder`, Rò Rỉ Khi Constructor Phần Tử Thứ `k` Ném Lỗi!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng `UBSan` kiểm chứng không một dòng thao tác bộ nhớ thô nào vi phạm luật đối tượng của C++
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 51 (Cấu Trúc Trang Đĩa Cố Định `4KB Slotted Page` Của Các Hệ Quản Trị CSDL: Mảng Con Trỏ Khe Mọc Xuống Đầu Trang, Dữ Liệu Bản Ghi Mọc Lên Cuối Trang!): Nền tảng lưu trữ vật lý trực tiếp của PostgreSQL, SQLite và RocksDB cho bản ghi độ dài biến thiên; Day 52 (Nút Cây `B+Tree` Trong Bộ Nhớ: Duy Trì Mảng Khóa Sắp Xếp Trong Trang, Tìm Kiếm Nhị Phân `std::lower_bound` & Thuật Toán Tách Nút Đầy (`Node Split`)): Hiểu vì sao B+Tree có hệ số phân nhánh 100–200 lại tối ưu cho cả bộ nhớ đệm CPU lẫn ổ cứng SSD hơn h; Day 53 (Mảng Bit Nén `BitVector` & Bộ Lọc Xác Suất `Bloom Filter`: Kiểm Tra 'Chắc Chắn Không Tồn Tại' Chỉ Với `10 Bit / Phần Tử` Tiết Kiệm Hàng Triệu Lượt Đọc Đĩa!): Tính số hàm băm tối ưu `k` theo tỷ lệ dương tính giả mong muốn (ví dụ 1%) chỉ bằng 2 hàm băm gốc `Ki; Day 54 (Mã Hóa Số Nguyên Độ Dài Biến Thiên `LEB128 / Varint` & Mã Hóa Số Âm `ZigZag` (Chuẩn Nội Tại Của `Protobuf` & Định Dạng Tệp Nén CSDL)): Nén các số nguyên nhỏ `< 128` từ 8 byte xuống chỉ còn đúng 1 byte khi ghi nhật ký giao dịch xuống đĩ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Đo Kiểm Hồ Sơ Cấp Phát Bộ Nhớ (`Allocation Profiling`): Đếm Chính Xác Số Lần Gọi `operator new / delete` Toàn Chương Trình & So Sánh Tốc Độ Các Cấu Trúc Tự Viết Với STL (Nạp chồng cục bộ/theo dõi cấp phát để chứng minh lợi thế áp đảo của `Arena + FlatHashMap`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử khắc nghiệt tiêm ngoại lệ cho `RawVector` và `RobinHoodMap` `dsa_ub_torture_test.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử khắc nghiệt tiêm ngoại lệ cho `RawVector` và `RobinHoodMap` `dsa_ub_torture_test.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng `UBSan` kiểm chứng không một dòng thao tác bộ nhớ thô nào vi phạm luật đối tượng của C++
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Khám Cấu Trúc Dữ Liệu Cấp Thấp: Bắt 10 Lỗi Hành Vi Bất Định Tinh Vi (Đọc Con Trỏ Chưa Căn Lề `Unaligned Access`, Quên `std::launder`, Rò Rỉ Khi Constructor Phần Tử Thứ `k` Ném Lỗi!)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `UBSan` kiểm chứng không một dòng thao tác bộ nhớ thô nào vi phạm luật đối tượng của C++
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử khắc nghiệt tiêm ngoại lệ cho `RawVector` và `RobinHoodMap` `dsa_ub_torture_test.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử khắc nghiệt tiêm ngoại lệ cho `RawVector` và `RobinHoodMap` `dsa_ub_torture_test.cpp`

**Tags:** #cpp1_foundation_memory #day55 #unaligned_pointer_ub #exception_rollback_ctor

---

## Day 56 — Đo Kiểm Hồ Sơ Cấp Phát Bộ Nhớ (`Allocation Profiling`): Đếm Chính Xác Số Lần Gọi `operator new / delete` Toàn Chương Trình & So Sánh Tốc Độ Các Cấu Trúc Tự Viết Với STL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nạp chồng cục bộ/theo dõi cấp phát để chứng minh lợi thế áp đảo của `Arena + FlatHashMap`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 52 (Nút Cây `B+Tree` Trong Bộ Nhớ: Duy Trì Mảng Khóa Sắp Xếp Trong Trang, Tìm Kiếm Nhị Phân `std::lower_bound` & Thuật Toán Tách Nút Đầy (`Node Split`)): Hiểu vì sao B+Tree có hệ số phân nhánh 100–200 lại tối ưu cho cả bộ nhớ đệm CPU lẫn ổ cứng SSD hơn h; Day 53 (Mảng Bit Nén `BitVector` & Bộ Lọc Xác Suất `Bloom Filter`: Kiểm Tra 'Chắc Chắn Không Tồn Tại' Chỉ Với `10 Bit / Phần Tử` Tiết Kiệm Hàng Triệu Lượt Đọc Đĩa!): Tính số hàm băm tối ưu `k` theo tỷ lệ dương tính giả mong muốn (ví dụ 1%) chỉ bằng 2 hàm băm gốc `Ki; Day 54 (Mã Hóa Số Nguyên Độ Dài Biến Thiên `LEB128 / Varint` & Mã Hóa Số Âm `ZigZag` (Chuẩn Nội Tại Của `Protobuf` & Định Dạng Tệp Nén CSDL)): Nén các số nguyên nhỏ `< 128` từ 8 byte xuống chỉ còn đúng 1 byte khi ghi nhật ký giao dịch xuống đĩ; Day 55 (Phòng Khám Cấu Trúc Dữ Liệu Cấp Thấp: Bắt 10 Lỗi Hành Vi Bất Định Tinh Vi (Đọc Con Trỏ Chưa Căn Lề `Unaligned Access`, Quên `std::launder`, Rò Rỉ Khi Constructor Phần Tử Thứ `k` Ném Lỗi!)): Dùng `UBSan` kiểm chứng không một dòng thao tác bộ nhớ thô nào vi phạm luật đối tượng của C++
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Thiết Kế Bộ Phân Tích Câu Lệnh Tương Tác (`REPL & Command Parser`) Sạch Đẹp Dùng `std::string_view` & `std::variant` Chuẩn Bị Giao Diện Cho Động Cơ `MiniKV` (Hỗ trợ các lệnh `PUT, GET, DEL, SCAN, STATS, COMPACT` kèm báo lỗi cú pháp thân thiện rõ vị trí cột)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng báo cáo đo chuẩn thông lượng và số lần cấp phát Heap của 6 cấu trúc dữ liệu `dsa_benchmark_suite.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng báo cáo đo chuẩn thông lượng và số lần cấp phát Heap của 6 cấu trúc dữ liệu `dsa_benchmark_suite.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nạp chồng cục bộ/theo dõi cấp phát để chứng minh lợi thế áp đảo của `Arena + FlatHashMap`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đo Kiểm Hồ Sơ Cấp Phát Bộ Nhớ (`Allocation Profiling`): Đếm Chính Xác Số Lần Gọi `operator new / delete` Toàn Chương Trình & So Sánh Tốc Độ Các Cấu Trúc Tự Viết Với STL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nạp chồng cục bộ/theo dõi cấp phát để chứng minh lợi thế áp đảo của `Arena + FlatHashMap`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng báo cáo đo chuẩn thông lượng và số lần cấp phát Heap của 6 cấu trúc dữ liệu `dsa_benchmark_suite.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bảng báo cáo đo chuẩn thông lượng và số lần cấp phát Heap của 6 cấu trúc dữ liệu `dsa_benchmark_suite.cpp`

**Tags:** #cpp1_foundation_memory #day56 #heap_allocation_tracking #custom_vs_stl_benchmark

---

## Day 57 — Thiết Kế Bộ Phân Tích Câu Lệnh Tương Tác (`REPL & Command Parser`) Sạch Đẹp Dùng `std::string_view` & `std::variant` Chuẩn Bị Giao Diện Cho Động Cơ `MiniKV`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hỗ trợ các lệnh `PUT, GET, DEL, SCAN, STATS, COMPACT` kèm báo lỗi cú pháp thân thiện rõ vị trí cột
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 53 (Mảng Bit Nén `BitVector` & Bộ Lọc Xác Suất `Bloom Filter`: Kiểm Tra 'Chắc Chắn Không Tồn Tại' Chỉ Với `10 Bit / Phần Tử` Tiết Kiệm Hàng Triệu Lượt Đọc Đĩa!): Tính số hàm băm tối ưu `k` theo tỷ lệ dương tính giả mong muốn (ví dụ 1%) chỉ bằng 2 hàm băm gốc `Ki; Day 54 (Mã Hóa Số Nguyên Độ Dài Biến Thiên `LEB128 / Varint` & Mã Hóa Số Âm `ZigZag` (Chuẩn Nội Tại Của `Protobuf` & Định Dạng Tệp Nén CSDL)): Nén các số nguyên nhỏ `< 128` từ 8 byte xuống chỉ còn đúng 1 byte khi ghi nhật ký giao dịch xuống đĩ; Day 55 (Phòng Khám Cấu Trúc Dữ Liệu Cấp Thấp: Bắt 10 Lỗi Hành Vi Bất Định Tinh Vi (Đọc Con Trỏ Chưa Căn Lề `Unaligned Access`, Quên `std::launder`, Rò Rỉ Khi Constructor Phần Tử Thứ `k` Ném Lỗi!)): Dùng `UBSan` kiểm chứng không một dòng thao tác bộ nhớ thô nào vi phạm luật đối tượng của C++; Day 56 (Đo Kiểm Hồ Sơ Cấp Phát Bộ Nhớ (`Allocation Profiling`): Đếm Chính Xác Số Lần Gọi `operator new / delete` Toàn Chương Trình & So Sánh Tốc Độ Các Cấu Trúc Tự Viết Với STL): Nạp chồng cục bộ/theo dõi cấp phát để chứng minh lợi thế áp đảo của `Arena + FlatHashMap`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Thiết Kế Hệ Thống Báo Lỗi Tường Minh Cho Phần Mềm Hệ Thống (`Status / Result<T>` Không Phụ Thuộc Ngoại Lệ Khi Xử Lý Hỏng Tệp Đĩa Hoặc Mất Kết Nối) (Mỗi thao tác đĩa đều trả trạng thái `Ok, NotFound, Corruption, IoError` bắt buộc kiểm tra bằng `[[nodiscard]]`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ phân tích câu lệnh truy vấn không sao chép `kv_command_parser.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ phân tích câu lệnh truy vấn không sao chép `kv_command_parser.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hỗ trợ các lệnh `PUT, GET, DEL, SCAN, STATS, COMPACT` kèm báo lỗi cú pháp thân thiện rõ vị trí
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Bộ Phân Tích Câu Lệnh Tương Tác (`REPL & Command Parser`) Sạch Đẹp Dùng `std::string_view` & `std::variant` Chuẩn Bị Giao Diện Cho Động Cơ `MiniKV`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hỗ trợ các lệnh `PUT, GET, DEL, SCAN, STATS, COMPACT` kèm báo lỗi cú pháp thân thiện rõ vị trí cột
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ phân tích câu lệnh truy vấn không sao chép `kv_command_parser.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ phân tích câu lệnh truy vấn không sao chép `kv_command_parser.hpp`

**Tags:** #cpp1_foundation_memory #day57 #zero_copy_repl_parser #variant_command_ast

---

## Day 58 — Thiết Kế Hệ Thống Báo Lỗi Tường Minh Cho Phần Mềm Hệ Thống (`Status / Result<T>` Không Phụ Thuộc Ngoại Lệ Khi Xử Lý Hỏng Tệp Đĩa Hoặc Mất Kết Nối)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mỗi thao tác đĩa đều trả trạng thái `Ok, NotFound, Corruption, IoError` bắt buộc kiểm tra bằng `[[nodiscard]]`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 54 (Mã Hóa Số Nguyên Độ Dài Biến Thiên `LEB128 / Varint` & Mã Hóa Số Âm `ZigZag` (Chuẩn Nội Tại Của `Protobuf` & Định Dạng Tệp Nén CSDL)): Nén các số nguyên nhỏ `< 128` từ 8 byte xuống chỉ còn đúng 1 byte khi ghi nhật ký giao dịch xuống đĩ; Day 55 (Phòng Khám Cấu Trúc Dữ Liệu Cấp Thấp: Bắt 10 Lỗi Hành Vi Bất Định Tinh Vi (Đọc Con Trỏ Chưa Căn Lề `Unaligned Access`, Quên `std::launder`, Rò Rỉ Khi Constructor Phần Tử Thứ `k` Ném Lỗi!)): Dùng `UBSan` kiểm chứng không một dòng thao tác bộ nhớ thô nào vi phạm luật đối tượng của C++; Day 56 (Đo Kiểm Hồ Sơ Cấp Phát Bộ Nhớ (`Allocation Profiling`): Đếm Chính Xác Số Lần Gọi `operator new / delete` Toàn Chương Trình & So Sánh Tốc Độ Các Cấu Trúc Tự Viết Với STL): Nạp chồng cục bộ/theo dõi cấp phát để chứng minh lợi thế áp đảo của `Arena + FlatHashMap`; Day 57 (Thiết Kế Bộ Phân Tích Câu Lệnh Tương Tác (`REPL & Command Parser`) Sạch Đẹp Dùng `std::string_view` & `std::variant` Chuẩn Bị Giao Diện Cho Động Cơ `MiniKV`): Hỗ trợ các lệnh `PUT, GET, DEL, SCAN, STATS, COMPACT` kèm báo lỗi cú pháp thân thiện rõ vị trí cột
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Nguyên Lý Bền Vững Dữ Liệu Qua Sự Cố Sập Nguồn (`Crash Consistency`): Tại Sao Ghi Tệp Xong Mất Điện Vẫn Mất Dữ Liệu Nếu Chưa `fsync / FlushFileBuffers` & Đổi Tên Nguyên Tử! (Hiểu bộ đệm trang của hệ điều hành (`OS Page Cache`) và quy tắc vàng `Write-Ahead Log + CRC32`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kiểu `Status` và `Result<T>` nhẹ cho tầng lưu trữ đĩa `storage_status.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kiểu `Status` và `Result<T>` nhẹ cho tầng lưu trữ đĩa `storage_status.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mỗi thao tác đĩa đều trả trạng thái `Ok, NotFound, Corruption, IoError` bắt buộc kiểm tra bằng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Hệ Thống Báo Lỗi Tường Minh Cho Phần Mềm Hệ Thống (`Status / Result<T>` Không Phụ Thuộc Ngoại Lệ Khi Xử Lý Hỏng Tệp Đĩa Hoặc Mất Kết Nối)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mỗi thao tác đĩa đều trả trạng thái `Ok, NotFound, Corruption, IoError` bắt buộc kiểm tra bằng `[[nodiscard]]`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kiểu `Status` và `Result<T>` nhẹ cho tầng lưu trữ đĩa `storage_status.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Kiểu `Status` và `Result<T>` nhẹ cho tầng lưu trữ đĩa `storage_status.hpp`

**Tags:** #cpp1_foundation_memory #day58 #nodiscard_status_result #corruption_error_handling

---

## Day 59 — Nguyên Lý Bền Vững Dữ Liệu Qua Sự Cố Sập Nguồn (`Crash Consistency`): Tại Sao Ghi Tệp Xong Mất Điện Vẫn Mất Dữ Liệu Nếu Chưa `fsync / FlushFileBuffers` & Đổi Tên Nguyên Tử!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu bộ đệm trang của hệ điều hành (`OS Page Cache`) và quy tắc vàng `Write-Ahead Log + CRC32`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 55 (Phòng Khám Cấu Trúc Dữ Liệu Cấp Thấp: Bắt 10 Lỗi Hành Vi Bất Định Tinh Vi (Đọc Con Trỏ Chưa Căn Lề `Unaligned Access`, Quên `std::launder`, Rò Rỉ Khi Constructor Phần Tử Thứ `k` Ném Lỗi!)): Dùng `UBSan` kiểm chứng không một dòng thao tác bộ nhớ thô nào vi phạm luật đối tượng của C++; Day 56 (Đo Kiểm Hồ Sơ Cấp Phát Bộ Nhớ (`Allocation Profiling`): Đếm Chính Xác Số Lần Gọi `operator new / delete` Toàn Chương Trình & So Sánh Tốc Độ Các Cấu Trúc Tự Viết Với STL): Nạp chồng cục bộ/theo dõi cấp phát để chứng minh lợi thế áp đảo của `Arena + FlatHashMap`; Day 57 (Thiết Kế Bộ Phân Tích Câu Lệnh Tương Tác (`REPL & Command Parser`) Sạch Đẹp Dùng `std::string_view` & `std::variant` Chuẩn Bị Giao Diện Cho Động Cơ `MiniKV`): Hỗ trợ các lệnh `PUT, GET, DEL, SCAN, STATS, COMPACT` kèm báo lỗi cú pháp thân thiện rõ vị trí cột; Day 58 (Thiết Kế Hệ Thống Báo Lỗi Tường Minh Cho Phần Mềm Hệ Thống (`Status / Result<T>` Không Phụ Thuộc Ngoại Lệ Khi Xử Lý Hỏng Tệp Đĩa Hoặc Mất Kết Nối)): Mỗi thao tác đĩa đều trả trạng thái `Ok, NotFound, Corruption, IoError` bắt buộc kiểm tra bằng `[[no
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Ôn Tập Trước Capstone Khóa 1: Tổng Duyệt `RAII`, Bộ Nhớ Thô, `RobinHoodMap`, `B+Tree`, `BloomFilter`, SlottedPage & Bền Vững Đĩa WAL (Sẵn sàng ghép nối toàn bộ các viên gạch đã tự tay rèn đúc thành Động cơ Lưu trữ Bền vững `MiniKV` trong 8 ngày Capstone)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô phỏng cắt nguồn đột ngột kiểm tra tính toàn vẹn khung bản ghi nhật ký `crash_safe_io_lab.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô phỏng cắt nguồn đột ngột kiểm tra tính toàn vẹn khung bản ghi nhật ký `crash_safe_io_lab.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu bộ đệm trang của hệ điều hành (`OS Page Cache`) và quy tắc vàng `Write-Ahead Log + CRC32`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nguyên Lý Bền Vững Dữ Liệu Qua Sự Cố Sập Nguồn (`Crash Consistency`): Tại Sao Ghi Tệp Xong Mất Điện Vẫn Mất Dữ Liệu Nếu Chưa `fsync / FlushFileBuffers` & Đổi Tên Nguyên Tử!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu bộ đệm trang của hệ điều hành (`OS Page Cache`) và quy tắc vàng `Write-Ahead Log + CRC32`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô phỏng cắt nguồn đột ngột kiểm tra tính toàn vẹn khung bản ghi nhật ký `crash_safe_io_lab.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô phỏng cắt nguồn đột ngột kiểm tra tính toàn vẹn khung bản ghi nhật ký `crash_safe_io_lab.cpp`

**Tags:** #cpp1_foundation_memory #day59 #os_page_cache_fsync #atomic_file_rename

---

## Day 60 — Ôn Tập Trước Capstone Khóa 1: Tổng Duyệt `RAII`, Bộ Nhớ Thô, `RobinHoodMap`, `B+Tree`, `BloomFilter`, SlottedPage & Bền Vững Đĩa WAL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sẵn sàng ghép nối toàn bộ các viên gạch đã tự tay rèn đúc thành Động cơ Lưu trữ Bền vững `MiniKV` trong 8 ngày Capstone
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 56 (Đo Kiểm Hồ Sơ Cấp Phát Bộ Nhớ (`Allocation Profiling`): Đếm Chính Xác Số Lần Gọi `operator new / delete` Toàn Chương Trình & So Sánh Tốc Độ Các Cấu Trúc Tự Viết Với STL): Nạp chồng cục bộ/theo dõi cấp phát để chứng minh lợi thế áp đảo của `Arena + FlatHashMap`; Day 57 (Thiết Kế Bộ Phân Tích Câu Lệnh Tương Tác (`REPL & Command Parser`) Sạch Đẹp Dùng `std::string_view` & `std::variant` Chuẩn Bị Giao Diện Cho Động Cơ `MiniKV`): Hỗ trợ các lệnh `PUT, GET, DEL, SCAN, STATS, COMPACT` kèm báo lỗi cú pháp thân thiện rõ vị trí cột; Day 58 (Thiết Kế Hệ Thống Báo Lỗi Tường Minh Cho Phần Mềm Hệ Thống (`Status / Result<T>` Không Phụ Thuộc Ngoại Lệ Khi Xử Lý Hỏng Tệp Đĩa Hoặc Mất Kết Nối)): Mỗi thao tác đĩa đều trả trạng thái `Ok, NotFound, Corruption, IoError` bắt buộc kiểm tra bằng `[[no; Day 59 (Nguyên Lý Bền Vững Dữ Liệu Qua Sự Cố Sập Nguồn (`Crash Consistency`): Tại Sao Ghi Tệp Xong Mất Điện Vẫn Mất Dữ Liệu Nếu Chưa `fsync / FlushFileBuffers` & Đổi Tên Nguyên Tử!): Hiểu bộ đệm trang của hệ điều hành (`OS Page Cache`) và quy tắc vàng `Write-Ahead Log + CRC32`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Capstone Khóa 1 (Ngày 1/8): Xây Dựng Động Cơ Lưu Trữ `MiniKV` — Định Dạng Bản Ghi Nhật Ký Ghi Trước `Write-Ahead Log (WAL)` Dùng `Varint + CRC32` (Mỗi thao tác `Put / Tombstone Delete` được ghi nối đuôi tuần tự xuống đĩa kèm kiểm tổng phát hiện bản ghi ghi dở khi mất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản thiết kế kiến trúc tổng thể động cơ lưu trữ `MiniKV` `minikv_architecture_spec.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản thiết kế kiến trúc tổng thể động cơ lưu trữ `MiniKV` `minikv_architecture_spec.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sẵn sàng ghép nối toàn bộ các viên gạch đã tự tay rèn đúc thành Động cơ Lưu trữ Bền vững `MiniK
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Trước Capstone Khóa 1: Tổng Duyệt `RAII`, Bộ Nhớ Thô, `RobinHoodMap`, `B+Tree`, `BloomFilter`, SlottedPage & Bền Vững Đĩa WAL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sẵn sàng ghép nối toàn bộ các viên gạch đã tự tay rèn đúc thành Động cơ Lưu trữ Bền vững `MiniKV` trong 8 ngày Capstone
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản thiết kế kiến trúc tổng thể động cơ lưu trữ `MiniKV` `minikv_architecture_spec.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản thiết kế kiến trúc tổng thể động cơ lưu trữ `MiniKV` `minikv_architecture_spec.md`

**Tags:** #cpp1_foundation_memory #day60 #review #raii_custom_dsa_gate #storage_engine_foundations

---

## Day 61 — Capstone Khóa 1 (Ngày 1/8): Xây Dựng Động Cơ Lưu Trữ `MiniKV` — Định Dạng Bản Ghi Nhật Ký Ghi Trước `Write-Ahead Log (WAL)` Dùng `Varint + CRC32`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mỗi thao tác `Put / Tombstone Delete` được ghi nối đuôi tuần tự xuống đĩa kèm kiểm tổng phát hiện bản ghi ghi dở khi mất điện
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 57 (Thiết Kế Bộ Phân Tích Câu Lệnh Tương Tác (`REPL & Command Parser`) Sạch Đẹp Dùng `std::string_view` & `std::variant` Chuẩn Bị Giao Diện Cho Động Cơ `MiniKV`): Hỗ trợ các lệnh `PUT, GET, DEL, SCAN, STATS, COMPACT` kèm báo lỗi cú pháp thân thiện rõ vị trí cột; Day 58 (Thiết Kế Hệ Thống Báo Lỗi Tường Minh Cho Phần Mềm Hệ Thống (`Status / Result<T>` Không Phụ Thuộc Ngoại Lệ Khi Xử Lý Hỏng Tệp Đĩa Hoặc Mất Kết Nối)): Mỗi thao tác đĩa đều trả trạng thái `Ok, NotFound, Corruption, IoError` bắt buộc kiểm tra bằng `[[no; Day 59 (Nguyên Lý Bền Vững Dữ Liệu Qua Sự Cố Sập Nguồn (`Crash Consistency`): Tại Sao Ghi Tệp Xong Mất Điện Vẫn Mất Dữ Liệu Nếu Chưa `fsync / FlushFileBuffers` & Đổi Tên Nguyên Tử!): Hiểu bộ đệm trang của hệ điều hành (`OS Page Cache`) và quy tắc vàng `Write-Ahead Log + CRC32`; Day 60 (Ôn Tập Trước Capstone Khóa 1: Tổng Duyệt `RAII`, Bộ Nhớ Thô, `RobinHoodMap`, `B+Tree`, `BloomFilter`, SlottedPage & Bền Vững Đĩa WAL): Sẵn sàng ghép nối toàn bộ các viên gạch đã tự tay rèn đúc thành Động cơ Lưu trữ Bền vững `MiniKV` tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Capstone Khóa 1 (Ngày 2/8): Phân Hệ Bộ Nhớ Trong RAM — Cấp Phát Khóa/Giá Trị Trên `LinearArena` Kết Hợp Chỉ Mục `B+Tree` & `RobinHoodMap` Tra Điểm Siêu Tốc (Đạt tốc độ đọc điểm O(1) và quét dải khóa theo thứ tự từ điển O(log N + K) với 0 phân mảnh Heap)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ nhật ký bền vững và phục hồi tự động `minikv/wal_log.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ nhật ký bền vững và phục hồi tự động `minikv/wal_log.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mỗi thao tác `Put / Tombstone Delete` được ghi nối đuôi tuần tự xuống đĩa kèm kiểm tổng phát hi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 1/8): Xây Dựng Động Cơ Lưu Trữ `MiniKV` — Định Dạng Bản Ghi Nhật Ký Ghi Trước `Write-Ahead Log (WAL)` Dùng `Varint + CRC32`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mỗi thao tác `Put / Tombstone Delete` được ghi nối đuôi tuần tự xuống đĩa kèm kiểm tổng phát hiện bản ghi ghi dở khi mất điện
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ nhật ký bền vững và phục hồi tự động `minikv/wal_log.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ nhật ký bền vững và phục hồi tự động `minikv/wal_log.cpp`

**Tags:** #cpp1_foundation_memory #day61 #capstone #minikv_wal_crc32

---

## Day 62 — Capstone Khóa 1 (Ngày 2/8): Phân Hệ Bộ Nhớ Trong RAM — Cấp Phát Khóa/Giá Trị Trên `LinearArena` Kết Hợp Chỉ Mục `B+Tree` & `RobinHoodMap` Tra Điểm Siêu Tốc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đạt tốc độ đọc điểm O(1) và quét dải khóa theo thứ tự từ điển O(log N + K) với 0 phân mảnh Heap
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 58 (Thiết Kế Hệ Thống Báo Lỗi Tường Minh Cho Phần Mềm Hệ Thống (`Status / Result<T>` Không Phụ Thuộc Ngoại Lệ Khi Xử Lý Hỏng Tệp Đĩa Hoặc Mất Kết Nối)): Mỗi thao tác đĩa đều trả trạng thái `Ok, NotFound, Corruption, IoError` bắt buộc kiểm tra bằng `[[no; Day 59 (Nguyên Lý Bền Vững Dữ Liệu Qua Sự Cố Sập Nguồn (`Crash Consistency`): Tại Sao Ghi Tệp Xong Mất Điện Vẫn Mất Dữ Liệu Nếu Chưa `fsync / FlushFileBuffers` & Đổi Tên Nguyên Tử!): Hiểu bộ đệm trang của hệ điều hành (`OS Page Cache`) và quy tắc vàng `Write-Ahead Log + CRC32`; Day 60 (Ôn Tập Trước Capstone Khóa 1: Tổng Duyệt `RAII`, Bộ Nhớ Thô, `RobinHoodMap`, `B+Tree`, `BloomFilter`, SlottedPage & Bền Vững Đĩa WAL): Sẵn sàng ghép nối toàn bộ các viên gạch đã tự tay rèn đúc thành Động cơ Lưu trữ Bền vững `MiniKV` tr; Day 61 (Capstone Khóa 1 (Ngày 1/8): Xây Dựng Động Cơ Lưu Trữ `MiniKV` — Định Dạng Bản Ghi Nhật Ký Ghi Trước `Write-Ahead Log (WAL)` Dùng `Varint + CRC32`): Mỗi thao tác `Put / Tombstone Delete` được ghi nối đuôi tuần tự xuống đĩa kèm kiểm tổng phát hiện bả
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Capstone Khóa 1 (Ngày 3/8): Phân Hệ Tệp Phân Đoạn Bất Biến Trên Đĩa (`Data Segments`) Tổ Chức Theo Trang `4KB Slotted Page` & Khối Chỉ Mục Thưa (`Sparse Index`) (Khi bảng nhớ đầy ngưỡng cấu hình (ví dụ 4MB), kết xuất xuống tệp phân đoạn có sắp xếp trên đĩa)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ bảng nhớ trung tâm `minikv/mem_index.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ bảng nhớ trung tâm `minikv/mem_index.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đạt tốc độ đọc điểm O(1) và quét dải khóa theo thứ tự từ điển O(log N + K) với 0 phân mảnh Heap
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 2/8): Phân Hệ Bộ Nhớ Trong RAM — Cấp Phát Khóa/Giá Trị Trên `LinearArena` Kết Hợp Chỉ Mục `B+Tree` & `RobinHoodMap` Tra Điểm Siêu Tốc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đạt tốc độ đọc điểm O(1) và quét dải khóa theo thứ tự từ điển O(log N + K) với 0 phân mảnh Heap
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ bảng nhớ trung tâm `minikv/mem_index.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ bảng nhớ trung tâm `minikv/mem_index.hpp`

**Tags:** #cpp1_foundation_memory #day62 #capstone #arena_bplustree_memtable

---

## Day 63 — Capstone Khóa 1 (Ngày 3/8): Phân Hệ Tệp Phân Đoạn Bất Biến Trên Đĩa (`Data Segments`) Tổ Chức Theo Trang `4KB Slotted Page` & Khối Chỉ Mục Thưa (`Sparse Index`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi bảng nhớ đầy ngưỡng cấu hình (ví dụ 4MB), kết xuất xuống tệp phân đoạn có sắp xếp trên đĩa
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 59 (Nguyên Lý Bền Vững Dữ Liệu Qua Sự Cố Sập Nguồn (`Crash Consistency`): Tại Sao Ghi Tệp Xong Mất Điện Vẫn Mất Dữ Liệu Nếu Chưa `fsync / FlushFileBuffers` & Đổi Tên Nguyên Tử!): Hiểu bộ đệm trang của hệ điều hành (`OS Page Cache`) và quy tắc vàng `Write-Ahead Log + CRC32`; Day 60 (Ôn Tập Trước Capstone Khóa 1: Tổng Duyệt `RAII`, Bộ Nhớ Thô, `RobinHoodMap`, `B+Tree`, `BloomFilter`, SlottedPage & Bền Vững Đĩa WAL): Sẵn sàng ghép nối toàn bộ các viên gạch đã tự tay rèn đúc thành Động cơ Lưu trữ Bền vững `MiniKV` tr; Day 61 (Capstone Khóa 1 (Ngày 1/8): Xây Dựng Động Cơ Lưu Trữ `MiniKV` — Định Dạng Bản Ghi Nhật Ký Ghi Trước `Write-Ahead Log (WAL)` Dùng `Varint + CRC32`): Mỗi thao tác `Put / Tombstone Delete` được ghi nối đuôi tuần tự xuống đĩa kèm kiểm tổng phát hiện bả; Day 62 (Capstone Khóa 1 (Ngày 2/8): Phân Hệ Bộ Nhớ Trong RAM — Cấp Phát Khóa/Giá Trị Trên `LinearArena` Kết Hợp Chỉ Mục `B+Tree` & `RobinHoodMap` Tra Điểm Siêu Tốc): Đạt tốc độ đọc điểm O(1) và quét dải khóa theo thứ tự từ điển O(log N + K) với 0 phân mảnh Heap
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Capstone Khóa 1 (Ngày 4/8): Tích Hợp `Bloom Filter` Cho Từng Phân Đoạn & Bộ Nhớ Đệm Trang `LRU Block Cache` Dùng `Intrusive List` (0 Cấp Phát Lúc Đọc!) (Bỏ qua ngay 99% tệp phân đoạn không chứa khóa cần tìm và giữ các trang nóng nằm sẵn trong RAM)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ ghi và đọc trang phân đoạn `4KB` `minikv/segment_file.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ ghi và đọc trang phân đoạn `4KB` `minikv/segment_file.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi bảng nhớ đầy ngưỡng cấu hình (ví dụ 4MB), kết xuất xuống tệp phân đoạn có sắp xếp trên đĩa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 3/8): Phân Hệ Tệp Phân Đoạn Bất Biến Trên Đĩa (`Data Segments`) Tổ Chức Theo Trang `4KB Slotted Page` & Khối Chỉ Mục Thưa (`Sparse Index`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi bảng nhớ đầy ngưỡng cấu hình (ví dụ 4MB), kết xuất xuống tệp phân đoạn có sắp xếp trên đĩa
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ ghi và đọc trang phân đoạn `4KB` `minikv/segment_file.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ ghi và đọc trang phân đoạn `4KB` `minikv/segment_file.cpp`

**Tags:** #cpp1_foundation_memory #day63 #capstone #immutable_segment_pages

---

## Day 64 — Capstone Khóa 1 (Ngày 4/8): Tích Hợp `Bloom Filter` Cho Từng Phân Đoạn & Bộ Nhớ Đệm Trang `LRU Block Cache` Dùng `Intrusive List` (0 Cấp Phát Lúc Đọc!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bỏ qua ngay 99% tệp phân đoạn không chứa khóa cần tìm và giữ các trang nóng nằm sẵn trong RAM
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 60 (Ôn Tập Trước Capstone Khóa 1: Tổng Duyệt `RAII`, Bộ Nhớ Thô, `RobinHoodMap`, `B+Tree`, `BloomFilter`, SlottedPage & Bền Vững Đĩa WAL): Sẵn sàng ghép nối toàn bộ các viên gạch đã tự tay rèn đúc thành Động cơ Lưu trữ Bền vững `MiniKV` tr; Day 61 (Capstone Khóa 1 (Ngày 1/8): Xây Dựng Động Cơ Lưu Trữ `MiniKV` — Định Dạng Bản Ghi Nhật Ký Ghi Trước `Write-Ahead Log (WAL)` Dùng `Varint + CRC32`): Mỗi thao tác `Put / Tombstone Delete` được ghi nối đuôi tuần tự xuống đĩa kèm kiểm tổng phát hiện bả; Day 62 (Capstone Khóa 1 (Ngày 2/8): Phân Hệ Bộ Nhớ Trong RAM — Cấp Phát Khóa/Giá Trị Trên `LinearArena` Kết Hợp Chỉ Mục `B+Tree` & `RobinHoodMap` Tra Điểm Siêu Tốc): Đạt tốc độ đọc điểm O(1) và quét dải khóa theo thứ tự từ điển O(log N + K) với 0 phân mảnh Heap; Day 63 (Capstone Khóa 1 (Ngày 3/8): Phân Hệ Tệp Phân Đoạn Bất Biến Trên Đĩa (`Data Segments`) Tổ Chức Theo Trang `4KB Slotted Page` & Khối Chỉ Mục Thưa (`Sparse Index`)): Khi bảng nhớ đầy ngưỡng cấu hình (ví dụ 4MB), kết xuất xuống tệp phân đoạn có sắp xếp trên đĩa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 65: Capstone Khóa 1 (Ngày 5/8): Bộ Thu Gom & Hợp Nhất Nén Phân Đoạn (`Merge Compaction`): Loại Bỏ Các Bản Ghi Đã Ghi Đè Hoặc Đánh Dấu Xóa (`Tombstones`) Thu Hồi Đĩa (Hợp nhất nhiều tệp phân đoạn cũ thành tệp mới gọn sạch bằng đống nhị phân `BinaryHeap (K-Way Merge)`!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ `BloomFilter` + `IntrusiveLruCache` trong `minikv/page_cache.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ `BloomFilter` + `IntrusiveLruCache` trong `minikv/page_cache.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bỏ qua ngay 99% tệp phân đoạn không chứa khóa cần tìm và giữ các trang nóng nằm sẵn trong RAM
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 4/8): Tích Hợp `Bloom Filter` Cho Từng Phân Đoạn & Bộ Nhớ Đệm Trang `LRU Block Cache` Dùng `Intrusive List` (0 Cấp Phát Lúc Đọc!)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bỏ qua ngay 99% tệp phân đoạn không chứa khóa cần tìm và giữ các trang nóng nằm sẵn trong RAM
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ `BloomFilter` + `IntrusiveLruCache` trong `minikv/page_cache.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ `BloomFilter` + `IntrusiveLruCache` trong `minikv/page_cache.hpp`

**Tags:** #cpp1_foundation_memory #day64 #capstone #segment_bloom_lru_cache

---

## Day 65 — Capstone Khóa 1 (Ngày 5/8): Bộ Thu Gom & Hợp Nhất Nén Phân Đoạn (`Merge Compaction`): Loại Bỏ Các Bản Ghi Đã Ghi Đè Hoặc Đánh Dấu Xóa (`Tombstones`) Thu Hồi Đĩa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hợp nhất nhiều tệp phân đoạn cũ thành tệp mới gọn sạch bằng đống nhị phân `BinaryHeap (K-Way Merge)`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 61 (Capstone Khóa 1 (Ngày 1/8): Xây Dựng Động Cơ Lưu Trữ `MiniKV` — Định Dạng Bản Ghi Nhật Ký Ghi Trước `Write-Ahead Log (WAL)` Dùng `Varint + CRC32`): Mỗi thao tác `Put / Tombstone Delete` được ghi nối đuôi tuần tự xuống đĩa kèm kiểm tổng phát hiện bả; Day 62 (Capstone Khóa 1 (Ngày 2/8): Phân Hệ Bộ Nhớ Trong RAM — Cấp Phát Khóa/Giá Trị Trên `LinearArena` Kết Hợp Chỉ Mục `B+Tree` & `RobinHoodMap` Tra Điểm Siêu Tốc): Đạt tốc độ đọc điểm O(1) và quét dải khóa theo thứ tự từ điển O(log N + K) với 0 phân mảnh Heap; Day 63 (Capstone Khóa 1 (Ngày 3/8): Phân Hệ Tệp Phân Đoạn Bất Biến Trên Đĩa (`Data Segments`) Tổ Chức Theo Trang `4KB Slotted Page` & Khối Chỉ Mục Thưa (`Sparse Index`)): Khi bảng nhớ đầy ngưỡng cấu hình (ví dụ 4MB), kết xuất xuống tệp phân đoạn có sắp xếp trên đĩa; Day 64 (Capstone Khóa 1 (Ngày 4/8): Tích Hợp `Bloom Filter` Cho Từng Phân Đoạn & Bộ Nhớ Đệm Trang `LRU Block Cache` Dùng `Intrusive List` (0 Cấp Phát Lúc Đọc!)): Bỏ qua ngay 99% tệp phân đoạn không chứa khóa cần tìm và giữ các trang nóng nằm sẵn trong RAM
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 66: Capstone Khóa 1 (Ngày 6/8): Hỗ Trợ Lô Ghi Nguyên Tử (`WriteBatch` — Thành Công Tất Cả Hoặc Không Ghi Gì) & Truy Vấn Quét Tiền Tố Có Bộ Lặp (`Range Iterator`) (Đảm bảo tính nguyên tử khi cập nhật đồng thời nhiều khóa liên quan trong một giao dịch nghiệp vụ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ nén hợp nhất đa luồng dữ liệu `minikv/kway_compactor.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ nén hợp nhất đa luồng dữ liệu `minikv/kway_compactor.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hợp nhất nhiều tệp phân đoạn cũ thành tệp mới gọn sạch bằng đống nhị phân `BinaryHeap (K-Way Me
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 5/8): Bộ Thu Gom & Hợp Nhất Nén Phân Đoạn (`Merge Compaction`): Loại Bỏ Các Bản Ghi Đã Ghi Đè Hoặc Đánh Dấu Xóa (`Tombstones`) Thu Hồi Đĩa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hợp nhất nhiều tệp phân đoạn cũ thành tệp mới gọn sạch bằng đống nhị phân `BinaryHeap (K-Way Merge)`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ nén hợp nhất đa luồng dữ liệu `minikv/kway_compactor.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ nén hợp nhất đa luồng dữ liệu `minikv/kway_compactor.cpp`

**Tags:** #cpp1_foundation_memory #day65 #capstone #kway_merge_compaction

---

## Day 66 — Capstone Khóa 1 (Ngày 6/8): Hỗ Trợ Lô Ghi Nguyên Tử (`WriteBatch` — Thành Công Tất Cả Hoặc Không Ghi Gì) & Truy Vấn Quét Tiền Tố Có Bộ Lặp (`Range Iterator`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo tính nguyên tử khi cập nhật đồng thời nhiều khóa liên quan trong một giao dịch nghiệp vụ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 62 (Capstone Khóa 1 (Ngày 2/8): Phân Hệ Bộ Nhớ Trong RAM — Cấp Phát Khóa/Giá Trị Trên `LinearArena` Kết Hợp Chỉ Mục `B+Tree` & `RobinHoodMap` Tra Điểm Siêu Tốc): Đạt tốc độ đọc điểm O(1) và quét dải khóa theo thứ tự từ điển O(log N + K) với 0 phân mảnh Heap; Day 63 (Capstone Khóa 1 (Ngày 3/8): Phân Hệ Tệp Phân Đoạn Bất Biến Trên Đĩa (`Data Segments`) Tổ Chức Theo Trang `4KB Slotted Page` & Khối Chỉ Mục Thưa (`Sparse Index`)): Khi bảng nhớ đầy ngưỡng cấu hình (ví dụ 4MB), kết xuất xuống tệp phân đoạn có sắp xếp trên đĩa; Day 64 (Capstone Khóa 1 (Ngày 4/8): Tích Hợp `Bloom Filter` Cho Từng Phân Đoạn & Bộ Nhớ Đệm Trang `LRU Block Cache` Dùng `Intrusive List` (0 Cấp Phát Lúc Đọc!)): Bỏ qua ngay 99% tệp phân đoạn không chứa khóa cần tìm và giữ các trang nóng nằm sẵn trong RAM; Day 65 (Capstone Khóa 1 (Ngày 5/8): Bộ Thu Gom & Hợp Nhất Nén Phân Đoạn (`Merge Compaction`): Loại Bỏ Các Bản Ghi Đã Ghi Đè Hoặc Đánh Dấu Xóa (`Tombstones`) Thu Hồi Đĩa): Hợp nhất nhiều tệp phân đoạn cũ thành tệp mới gọn sạch bằng đống nhị phân `BinaryHeap (K-Way Merge)`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 67: Capstone Khóa 1 (Ngày 7/8): Giao Diện Dòng Lệnh Tương Tác `minikv-cli`, Lệnh Kiểm Toán Hỏng Đĩa & Bộ Kiểm Thử Giả Lập Sập Nguồn 1.000 Lần Liên Tiếp (Chứng minh không mất bất kỳ bản ghi đã xác nhận nào và phát hiện chính xác byte bị sửa đổi trái phép trên đĩa)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ `WriteBatch` và bộ lặp quét khoảng khóa `minikv/write_batch_iter.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ `WriteBatch` và bộ lặp quét khoảng khóa `minikv/write_batch_iter.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo tính nguyên tử khi cập nhật đồng thời nhiều khóa liên quan trong một giao dịch nghiệp v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 6/8): Hỗ Trợ Lô Ghi Nguyên Tử (`WriteBatch` — Thành Công Tất Cả Hoặc Không Ghi Gì) & Truy Vấn Quét Tiền Tố Có Bộ Lặp (`Range Iterator`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo tính nguyên tử khi cập nhật đồng thời nhiều khóa liên quan trong một giao dịch nghiệp vụ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ `WriteBatch` và bộ lặp quét khoảng khóa `minikv/write_batch_iter.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ `WriteBatch` và bộ lặp quét khoảng khóa `minikv/write_batch_iter.hpp`

**Tags:** #cpp1_foundation_memory #day66 #capstone #atomic_write_batch

---

## Day 67 — Capstone Khóa 1 (Ngày 7/8): Giao Diện Dòng Lệnh Tương Tác `minikv-cli`, Lệnh Kiểm Toán Hỏng Đĩa & Bộ Kiểm Thử Giả Lập Sập Nguồn 1.000 Lần Liên Tiếp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh không mất bất kỳ bản ghi đã xác nhận nào và phát hiện chính xác byte bị sửa đổi trái phép trên đĩa
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 63 (Capstone Khóa 1 (Ngày 3/8): Phân Hệ Tệp Phân Đoạn Bất Biến Trên Đĩa (`Data Segments`) Tổ Chức Theo Trang `4KB Slotted Page` & Khối Chỉ Mục Thưa (`Sparse Index`)): Khi bảng nhớ đầy ngưỡng cấu hình (ví dụ 4MB), kết xuất xuống tệp phân đoạn có sắp xếp trên đĩa; Day 64 (Capstone Khóa 1 (Ngày 4/8): Tích Hợp `Bloom Filter` Cho Từng Phân Đoạn & Bộ Nhớ Đệm Trang `LRU Block Cache` Dùng `Intrusive List` (0 Cấp Phát Lúc Đọc!)): Bỏ qua ngay 99% tệp phân đoạn không chứa khóa cần tìm và giữ các trang nóng nằm sẵn trong RAM; Day 65 (Capstone Khóa 1 (Ngày 5/8): Bộ Thu Gom & Hợp Nhất Nén Phân Đoạn (`Merge Compaction`): Loại Bỏ Các Bản Ghi Đã Ghi Đè Hoặc Đánh Dấu Xóa (`Tombstones`) Thu Hồi Đĩa): Hợp nhất nhiều tệp phân đoạn cũ thành tệp mới gọn sạch bằng đống nhị phân `BinaryHeap (K-Way Merge)`; Day 66 (Capstone Khóa 1 (Ngày 6/8): Hỗ Trợ Lô Ghi Nguyên Tử (`WriteBatch` — Thành Công Tất Cả Hoặc Không Ghi Gì) & Truy Vấn Quét Tiền Tố Có Bộ Lặp (`Range Iterator`)): Đảm bảo tính nguyên tử khi cập nhật đồng thời nhiều khóa liên quan trong một giao dịch nghiệp vụ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 68: Capstone Khóa 1 (Ngày 8/8): Kiểm Định Sạch 100% Dưới `ASan + UBSan + LSan` (0 Byte Leak!), Đo Đạt `>300.000 Ops/s` & Nghiệm Thu Tốt Nghiệp Khóa 1 (Đóng gói thư viện CMake chuẩn mực kèm báo cáo kiến trúc bộ nhớ sẵn sàng tiến lên C++20/23/26 nâng cao ở Khóa 2)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng `minikv-cli` và bộ kiểm thử chịu lỗi sập nguồn `minikv/tests/crash_torture.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng `minikv-cli` và bộ kiểm thử chịu lỗi sập nguồn `minikv/tests/crash_torture.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh không mất bất kỳ bản ghi đã xác nhận nào và phát hiện chính xác byte bị sửa đổi trái
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 7/8): Giao Diện Dòng Lệnh Tương Tác `minikv-cli`, Lệnh Kiểm Toán Hỏng Đĩa & Bộ Kiểm Thử Giả Lập Sập Nguồn 1.000 Lần Liên Tiếp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh không mất bất kỳ bản ghi đã xác nhận nào và phát hiện chính xác byte bị sửa đổi trái phép trên đĩa
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng `minikv-cli` và bộ kiểm thử chịu lỗi sập nguồn `minikv/tests/crash_torture.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng `minikv-cli` và bộ kiểm thử chịu lỗi sập nguồn `minikv/tests/crash_torture.cpp`

**Tags:** #cpp1_foundation_memory #day67 #capstone #crash_recovery_torture

---

## Day 68 — Capstone Khóa 1 (Ngày 8/8): Kiểm Định Sạch 100% Dưới `ASan + UBSan + LSan` (0 Byte Leak!), Đo Đạt `>300.000 Ops/s` & Nghiệm Thu Tốt Nghiệp Khóa 1
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống | Chương: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) | Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đóng gói thư viện CMake chuẩn mực kèm báo cáo kiến trúc bộ nhớ sẵn sàng tiến lên C++20/23/26 nâng cao ở Khóa 2
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 64 (Capstone Khóa 1 (Ngày 4/8): Tích Hợp `Bloom Filter` Cho Từng Phân Đoạn & Bộ Nhớ Đệm Trang `LRU Block Cache` Dùng `Intrusive List` (0 Cấp Phát Lúc Đọc!)): Bỏ qua ngay 99% tệp phân đoạn không chứa khóa cần tìm và giữ các trang nóng nằm sẵn trong RAM; Day 65 (Capstone Khóa 1 (Ngày 5/8): Bộ Thu Gom & Hợp Nhất Nén Phân Đoạn (`Merge Compaction`): Loại Bỏ Các Bản Ghi Đã Ghi Đè Hoặc Đánh Dấu Xóa (`Tombstones`) Thu Hồi Đĩa): Hợp nhất nhiều tệp phân đoạn cũ thành tệp mới gọn sạch bằng đống nhị phân `BinaryHeap (K-Way Merge)`; Day 66 (Capstone Khóa 1 (Ngày 6/8): Hỗ Trợ Lô Ghi Nguyên Tử (`WriteBatch` — Thành Công Tất Cả Hoặc Không Ghi Gì) & Truy Vấn Quét Tiền Tố Có Bộ Lặp (`Range Iterator`)): Đảm bảo tính nguyên tử khi cập nhật đồng thời nhiều khóa liên quan trong một giao dịch nghiệp vụ; Day 67 (Capstone Khóa 1 (Ngày 7/8): Giao Diện Dòng Lệnh Tương Tác `minikv-cli`, Lệnh Kiểm Toán Hỏng Đĩa & Bộ Kiểm Thử Giả Lập Sập Nguồn 1.000 Lần Liên Tiếp): Chứng minh không mất bất kỳ bản ghi đã xác nhận nào và phát hiện chính xác byte bị sửa đổi trái phép
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản phát hành hoàn chỉnh `MiniKV v1.0` sạch 100% Sanitizers kèm báo cáo thông lượng
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản phát hành hoàn chỉnh `MiniKV v1.0` sạch 100% Sanitizers kèm báo cáo thông lượng; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đóng gói thư viện CMake chuẩn mực kèm báo cáo kiến trúc bộ nhớ sẵn sàng tiến lên C++20/23/26 nâ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 8/8): Kiểm Định Sạch 100% Dưới `ASan + UBSan + LSan` (0 Byte Leak!), Đo Đạt `>300.000 Ops/s` & Nghiệm Thu Tốt Nghiệp Khóa 1
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói thư viện CMake chuẩn mực kèm báo cáo kiến trúc bộ nhớ sẵn sàng tiến lên C++20/23/26 nâng cao ở Khóa 2
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản phát hành hoàn chỉnh `MiniKV v1.0` sạch 100% Sanitizers kèm báo cáo thông lượng
- Sản phẩm đầu ra tự kiểm chứng: Bản phát hành hoàn chỉnh `MiniKV v1.0` sạch 100% Sanitizers kèm báo cáo thông lượng

**Tags:** #cpp1_foundation_memory #day68 #capstone #cpp1_minikv_signoff

---
