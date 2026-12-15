# Giáo trình: Khóa 1: Kiến Trúc Máy Tính, Chuỗi Biên Dịch, Bộ Nhớ Stack–Heap, RAII, Smart Pointers & Tự Cài Đặt Cấu Trúc Dữ Liệu Hệ Thống

- **Lĩnh vực:** C++23 Systems Foundation, Compiler & Linker, Memory Alignment, Pointers/Span, RAII & Move Semantics, Sanitizers & Custom Systems Data Structures
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 2 Chương · 68 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Hiểu sâu 4 bước biên dịch C++, biểu diễn bù hai, IEEE-754, căn lề struct padding, std::span/string_view và gỡ lỗi bằng GDB + ASan/UBSan
- Vận dụng thuần thục RAII, Move Semantics, RVO, Rule of Zero/Five, toán tử <=> cùng unique_ptr/shared_ptr/weak_ptr và std::variant
- Tự cài đặt LinearArena, ObjectPool, RawVector, IntrusiveList, RobinHoodMap, BinaryHeap, B+Tree, BloomFilter và động cơ lưu trữ MiniKV có WAL

## Chương 1: Chương 1: Kiến Trúc Phần Cứng, Chuỗi Biên Dịch `GCC / Clang / MSVC`, Số Học Nhị Phân, Con Trỏ – Vùng Nhớ & Gỡ Lỗi Bằng `GDB + ASan/UBSan` (Day 1–22 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng nền móng kỹ sư hệ thống từ con số 0: hiểu rõ mã C++ biến thành mã máy ELF/PE như thế nào, từng biến nằm ở địa chỉ nào trong RAM và chặn sạch lỗi bộ nhớ ngay từ ngày đầu.
### Unit: Kiến trúc CPU–RAM, 4 pha biên dịch (Preprocessor -> Compiler -> Assembler -> Linker), CMake hiện đại, Kiểu cố định <cstdint>, Bù hai, IEEE-754, Toán tử Bit & Luồng điều khiển (11 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Máy Tính Cho Lập Trình Viên C++: Chu Trình Nạp–Giải Mã–Thực Thi Lệnh CPU, Thanh Ghi, Thứ Tự Byte `Little-Endian vs Big-Endian` & Không Gian Địa Chỉ 64-Bit
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu 4 Giai Đoạn Biên Dịch C++ (`g++ -E -S -c`): Từ Tiền Xử Lý `.ii`, Mã Hợp Ngữ `Assembly .s`, Tệp Đối Tượng `.o` Đến Thực Thi ELF / PE
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thư Viện Liên Kết Tĩnh (`.a / .lib`) Đối Chiếu Thư Viện Liên Kết Động (`.so / .dll`), Quy Tắc Định Nghĩa Duy Nhất (`ODR`) & Lỗi `Undefined Reference`
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Khởi Tạo Dự Án Chuẩn Công Nghiệp Với `Modern CMake (target_compile_features cxx_std_23)`, `CMakePresets.json` & Trình Dựng Siêu Tốc `Ninja`
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Số Nguyên Cố Định Độ Rộng (`<cstdint>`: `int32_t, uint64_t, size_t, ptrdiff_t`), Biểu Diễn Bù Hai & Hiểm Họa Tràn Số Có Dấu (`Signed Overflow UB`)
- **Day 6** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Khởi Tạo Đồng Nhất Bằng Ngoặc Nhọn `Brace Initialization {}`, Từ Khóa `auto` Có Kiểm Soát & Chặn Đứng Bẫy Thu Hẹp Kiểu Ngầm Định (`Narrowing`)
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Số Thực Dấu Phẩy Động `IEEE-754` (`float, double`: Bit Dấu, Số Mũ, Định Trị), Sai Số Tích Lũy `0.1 + 0.2 != 0.3`, `Inf / NaN` & So Sánh Epsilon
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Toán Tử Thao Tác Bit (`&, |, ^, ~, <<, >>`) & Thư Viện Chuẩn `<bit>` (`std::popcount, std::countl_zero, std::has_single_bit, std::rotl`) Cho Thanh Ghi & Giao Thức
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Điều Khiển Hiện Đại (`if / switch` Có Khởi Tạo Biến Cục Bộ, Thuộc Tính `[[nodiscard]], [[fallthrough]]`) & Kiểu Liệt Kê An Toàn `enum class`
- **Day 10** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hàm C++: Nạp Chồng Hàm (`Function Overloading`), Cấm Ép Kiểu Bằng `= delete`, Đệ Quy Đuôi & Hàm Tính Ngay Lúc Biên Dịch `constexpr`
- **Day 11** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Nửa Đầu Chương 1: Chuỗi Biên Dịch `CMake`, Kiểu Số Học Bit, Khởi Tạo `{}` & Hàm `constexpr` Sạch Cảnh Báo
### Unit: Bản đồ bộ nhớ tiến trình (Text/ROData/Data/BSS/Stack/Heap), Căn lề Alignment/Padding, Con trỏ & Const-correctness, Tham chiếu, std::array/vector/span/string_view & GDB + ASan/UBSan (11 ngày · chiến lược `component`)
- **Day 12** [concept · 60p · 🖼️ `diagram_mermaid`]: Bản Đồ Bộ Nhớ Tiến Trình (`Text, ROData, Data, BSS, Stack Frame, Heap`) & Quan Sát Thanh Ghi Ngăn Xếp `RSP / RBP` Khi Gọi Đệ Quy
- **Day 13** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Căn Lề Bộ Nhớ Phần Cứng (`alignof, alignas`) & Hiện Tượng Đệm Byte Trống Trong `struct` (`Struct Padding`): Giảm 30–50% RAM Chỉ Bằng Sắp Lại Thứ Tự Trường!
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Con Trỏ (`T*`), Toán Số Học Địa Chỉ, `nullptr` & Quy Luật Bất Di Bất Dịch `Const-Correctness` (`const T*` vs T* const vs const T* const)
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tham Chiếu (`T&`, `const T&`): Khi Nào Truyền Tham Chiếu Hằng Và Khi Nào Truyền Giá Trị Trực Tiếp Rẻ Hơn Truyền Tham Chiếu (Kiểu Nhỏ `<= 16 Byte`: `int, double, span, string_view`)!
- **Day 16** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mảng Tĩnh `std::array<T, N>` (Trên Stack) & Mảng Động Liên Tục `std::vector<T>` (Trên Heap): Cơ Chế Nhân Đôi `capacity()`, `reserve()` & Vô Hiệu Hóa Con Trỏ Khi Cấp Phát Lại!
- **Day 17** [concept · 60p · 🖼️ `diagram_mermaid`]: Xóa Sổ Mảng C Thô Bị Mất Kích Thước (`Array Decay`) Bằng `C++20 std::span<T>`: Một Hàm Duy Nhất Nhận Được Cả `C-Array`, `std::array` Lẫn std::vector Mà Không Sao Chép!
- **Day 18** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuỗi `std::string`, Cơ Chế Tối Ưu Chuỗi Ngắn (`SSO`) & Tách Từ Tốc Độ Ánh Sáng 0 Lần Cấp Phát Heap Với `std::string_view`
- **Day 19** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Trình Gỡ Lỗi Hệ Thống `GDB / LLDB`: Đặt Điểm Dừng Có Điều Kiện, Canh Ô Nhớ Bị Ghi Đè (`Hardware Watchpoint`), Đọc `backtrace` & Kiểm Tra Thanh Ghi/RAM
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lá Chắn Thép Bắt Lỗi Bộ Nhớ Tự Động: `AddressSanitizer (ASan)`, `LeakSanitizer` & `UndefinedBehaviorSanitizer (UBSan)` (`-fsanitize=address,undefined`)
- **Day 21** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Vòng Đời Đối Tượng Tạm (`Temporary Lifetime`): Tại Sao `std::string_view sv = get_name() + "_v1";` Trỏ Thẳng Vào Vùng Nhớ Chết Ngay Cuối Dấu Chấm Phẩy!
- **Day 22** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Chuỗi Biên Dịch, Bản Đồ Bộ Nhớ, `Const-Correctness`, `span/string_view` & Kiểm Chứng Sạch Dưới `ASan + UBSan`

## Chương 2: Chương 2: Thiết Kế Lớp Bất Biến, Nguyên Lý Sống Còn `RAII`, `Move Semantics`, Con Trỏ Thông Minh, Đa Hình & Tự Cài Đặt Cấu Trúc Dữ Liệu + Capstone (46 ngày) (Day 23–68 · Độ khó 2/5)
> **Mục tiêu:** Thấu hiểu vũ khí tối thượng giúp C++ quản lý tài nguyên tất định không cần Garbage Collector và tự viết các cấu trúc dữ liệu hiệu năng cao từ vùng nhớ thô.
### Unit: Đóng gói & Bất biến lớp, Constructor/explicit/Initializer List, Triết lý RAII, Phân loại giá trị lvalue/rvalue, Move Semantics, Rule of Zero / Rule of Five & Toán tử <=> (9 ngày · chiến lược `component`)
- **Day 23** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Lớp Có Bất Biến Chặt Chẽ (`Class Invariants`), Danh Sách Khởi Tạo Thành Viên (`Member Initializer List`) & Từ Khóa `explicit` Chặn Ép Kiểu Ngầm Nguy Hiểm
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Triết Lý Cốt Tử Của C++ — `RAII (Resource Acquisition Is Initialization)`: Bọc Tệp Hệ Điều Hành, Khóa Mạng, Bộ Đệm C Để Tự Động Giải Phóng 100% Kể Cả Khi Có Lỗi!
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bản Chất Các Nhóm Giá Trị (`lvalue`, `prvalue`, `xvalue`), Tham Chiếu Giá Trị Phải (`T&&`) & Cơ Chế 'Đánh Cắp Con Trỏ Nội Bộ' Của Move Constructor (std::move)
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành `Rule of Five` Qua Tự Viết Lớp Chuỗi `MiniString` Có Tối Ưu Chuỗi Ngắn `SSO (23 Byte Lưu Ngay Trên Stack Không Gọi new)` & Hoán Đổi `Copy-and-Swap`
- **Day 27** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tại Sao 95% Lớp Ứng Dụng Phải Tuân Thủ `Rule of Zero` & Hậu Quả Hiệu Năng Nặng Nề Nếu Quên Ghi `noexcept` Ở Hàm Di Chuyển Khi Dùng Với `std::vector`!
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Hóa Lược Bỏ Sao Chép Bắt Buộc Từ C++17 (`Guaranteed Copy Elision / RVO` & `NRVO`): Tại Sao Viết `return std::move(local_obj);` Lại Làm Chậm Chương Trình!
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nạp Chồng Toán Tử Chuẩn Mực (`+=, +, [], <<`), Mẫu Thiết Kế `Hidden Friend` & Toán Tử Vũ Trụ 3 Chiều `C++20 <=>` (`std::strong_ordering / partial_ordering`)
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Thức `Lambda` Từ Cơ Bản Đến Chuyên Sâu: Bản Chất Là Một `struct` Có `operator()`, Bắt Giá Trị `[=]`, Tham Chiếu [&], Khởi Tạo Di Chuyển [p = std::move(ptr)] & mutable
- **Day 31** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Nửa Đầu Chương 2: Kiểm Tra Toàn Diện `RAII`, `Move Semantics`, `Rule of Zero/Five`, `RVO` & Toán Tử <=>
### Unit: Con trỏ thông minh (unique_ptr, shared_ptr, weak_ptr), Đa hình vtable vs std::variant, An toàn ngoại lệ, File I/O & <filesystem> (9 ngày · chiến lược `component`)
- **Day 32** [concept · 60p · 🖼️ `diagram_mermaid`]: Chủ Sở Hữu Độc Quyền `std::unique_ptr<T>` (`std::make_unique`), Bộ Hủy Tùy Chỉnh `Custom Deleter` Cho Thư Viện C (`FILE*, sqlite3*`) & Mẫu Ẩn Cài Đặt Pimpl Idiom
- **Day 33** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Nội Tại `std::shared_ptr<T>`: Khối Điều Khiển Đếm Tham Chiếu Nguyên Tử (`make_shared` Gộp 1 Lần Cấp Phát) & Dùng `std::weak_ptr` Phá Vòng Tham Chiếu Chéo
- **Day 34** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kế Thừa & Đa Hình Thời Gian Chạy (`virtual, override, final`): Giải Phẫu Con Trỏ Ảo `vptr` & Bảng Hàm Ảo `vtable` + Luật Thép 'Lớp Cơ Sở Đa Hình Phải Có Hàm Hủy `virtual`!'
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đa Hình Kiểu Giá Trị Hiện Đại Với `std::variant<Ts...>` + `std::visit` (`Overloaded Lambda Pattern`): Lưu Trữ Liền Kề Trong Mảng Không Cần Cấp Phát Heap Rời Rạc!
- **Day 36** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Cắt Xén Đối Tượng (`Object Slicing` Khi Truyền Lớp Con Theo Giá Trị Vào Lớp Cha), Ẩn Tên Hàm (`Name Hiding`) & Tại Sao Ưu Tiên Kết Hợp (`Composition Over Inheritance`)
- **Day 37** [concept · 60p · 🖼️ `diagram_mermaid`]: Ba Cấp Độ Đảm Bảo An Toàn Ngoại Lệ (`Basic, Strong Commit-or-Rollback, Nothrow Guarantee`) & Chi Phí Thực Tế Của `Zero-Cost Exceptions (Bảng Unwind DWARF)`
- **Day 38** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đọc Ghi Tệp Nhị Phân Chuẩn Xác (Không Ghi Trực Tiếp `struct` Có Padding!) & Quản Lý Cây Thư Mục Đa Hệ Điều Hành Với `<filesystem>` (`std::filesystem::path, directory_iterator`)
- **Day 39** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Quy Trình Kiểm Thử Đơn Vị Tự Động Ngay Từ Khóa 1 Với `CTest` & Khung Kiểm Thử Nhẹ: Kiểm Tra Giá Trị Biên, Ngoại Lệ & Tích Hợp Chạy Tự Động Kèm `ASan`
- **Day 40** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Giữa Chương 2: Tổng Duyệt `unique_ptr / shared_ptr / weak_ptr`, `virtual` vs `std::variant`, An Toàn Ngoại Lệ & `<filesystem>`
### Unit: Tự cài đặt Cấu trúc dữ liệu hệ thống từ bộ nhớ thô (Arena Allocator, RawVector placement new, Intrusive List, Robin Hood FlatHashMap, Binary Heap, RingBuffer, B+Tree Node) & Capstone MiniKV (28 ngày) (28 ngày · chiến lược `component`)
- **Day 41** [concept · 60p · 🖼️ `diagram_mermaid`]: Tách Rời 'Cấp Phát Vùng Nhớ Thô (`::operator new` Có Căn Lề)' Khỏi 'Khởi Tạo Đối Tượng (`std::construct_at / placement new` & `std::destroy_at`)'
- **Day 42** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt Hoàn Chỉnh `RawVector<T>` Từ Con Số 0: Nhân Đôi Dung Lượng, Di Chuyển Bằng `noexcept`, Xóa Giữa Mảng & Đếm Chính Xác Số Lần Gọi Constructor/Destructor
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt Bộ Cấp Phát Tuyến Tính Siêu Tốc `Arena / Bump Allocator`: Cấp Phát Chỉ Bằng 1 Phép Cộng Con Trỏ `O(1)` & Giải Phóng Toàn Bộ Trong 1 Chu Kỳ Lệnh!
- **Day 44** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt Hồ Đối Tượng Cố Định Kích Thước `ObjectPool<T>` Dùng Danh Sách Rảnh Nội Tại (`Embedded Free-List`): Cấp Phát & Thu Hồi Đều `O(1)` Không Phân Mảnh!
- **Day 45** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Danh Sách Liên Kết Kép Nội Tại (`Intrusive List` Kiểu Nhân Linux & Sổ Lệnh Tài Chính) Đối Chiếu `std::list`: Xóa Nút Bất Kỳ Trong `O(1)` Với `0` Lần Cấp Phát Heap!
- **Day 46** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt Hàng Đợi Vòng Mảng Tĩnh `RingBuffer<T, N>` Sử Dụng Phép Mặt Nạ Bit Lũy Thừa Của 2 (`index & (N - 1)`) Thay Phép Chia Lấy Dư `%` Tốn Chu Kỳ!
- **Day 47** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bản Chất Hàm Băm Tốc Độ Cao Cho Bảng Băm Trong RAM (`FNV-1a, Murmur3, xxHash/wyhash` vs Mật Mã `SHA-256`) & Hiểm Họa Tấn Công Đụng Độ Băm (`Hash DoS`!)
- **Day 48** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt Bảng Băm Địa Chỉ Mở Thân Thiện Cache `FlatHashMap<K, V>` (`Linear Probing + Robin Hood Hashing` & Xóa Không Dùng Bia Mộ `Backward-Shift Deletion`)
- **Day 49** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt Đống Nhị Phân Dạng Mảng `BinaryHeap<T>` (`sift_up / sift_down`, Dựng Đống Tuyến Tính `Floyd O(N)`) Cho Bộ Lập Lịch Hẹn Giờ Sự Kiện
- **Day 50** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cây Tiền Tố Nén `Radix Tree / Compact Trie` Lưu Trong `Arena`: Tự Động Hoàn Tất Từ Khóa & Định Tuyến Đường Dẫn URL Tốc Độ `O(Độ Dài Khóa)`
- **Day 51** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Trang Đĩa Cố Định `4KB Slotted Page` Của Các Hệ Quản Trị CSDL: Mảng Con Trỏ Khe Mọc Xuống Đầu Trang, Dữ Liệu Bản Ghi Mọc Lên Cuối Trang!
- **Day 52** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nút Cây `B+Tree` Trong Bộ Nhớ: Duy Trì Mảng Khóa Sắp Xếp Trong Trang, Tìm Kiếm Nhị Phân `std::lower_bound` & Thuật Toán Tách Nút Đầy (`Node Split`)
- **Day 53** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mảng Bit Nén `BitVector` & Bộ Lọc Xác Suất `Bloom Filter`: Kiểm Tra 'Chắc Chắn Không Tồn Tại' Chỉ Với `10 Bit / Phần Tử` Tiết Kiệm Hàng Triệu Lượt Đọc Đĩa!
- **Day 54** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mã Hóa Số Nguyên Độ Dài Biến Thiên `LEB128 / Varint` & Mã Hóa Số Âm `ZigZag` (Chuẩn Nội Tại Của `Protobuf` & Định Dạng Tệp Nén CSDL)
- **Day 55** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phòng Khám Cấu Trúc Dữ Liệu Cấp Thấp: Bắt 10 Lỗi Hành Vi Bất Định Tinh Vi (Đọc Con Trỏ Chưa Căn Lề `Unaligned Access`, Quên `std::launder`, Rò Rỉ Khi Constructor Phần Tử Thứ `k` Ném Lỗi!)
- **Day 56** [concept · 60p · 🖼️ `diagram_mermaid`]: Đo Kiểm Hồ Sơ Cấp Phát Bộ Nhớ (`Allocation Profiling`): Đếm Chính Xác Số Lần Gọi `operator new / delete` Toàn Chương Trình & So Sánh Tốc Độ Các Cấu Trúc Tự Viết Với STL
- **Day 57** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Bộ Phân Tích Câu Lệnh Tương Tác (`REPL & Command Parser`) Sạch Đẹp Dùng `std::string_view` & `std::variant` Chuẩn Bị Giao Diện Cho Động Cơ `MiniKV`
- **Day 58** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hệ Thống Báo Lỗi Tường Minh Cho Phần Mềm Hệ Thống (`Status / Result<T>` Không Phụ Thuộc Ngoại Lệ Khi Xử Lý Hỏng Tệp Đĩa Hoặc Mất Kết Nối)
- **Day 59** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nguyên Lý Bền Vững Dữ Liệu Qua Sự Cố Sập Nguồn (`Crash Consistency`): Tại Sao Ghi Tệp Xong Mất Điện Vẫn Mất Dữ Liệu Nếu Chưa `fsync / FlushFileBuffers` & Đổi Tên Nguyên Tử!
- **Day 60** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Trước Capstone Khóa 1: Tổng Duyệt `RAII`, Bộ Nhớ Thô, `RobinHoodMap`, `B+Tree`, `BloomFilter`, SlottedPage & Bền Vững Đĩa WAL
- **Day 61** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 1/8): Xây Dựng Động Cơ Lưu Trữ `MiniKV` — Định Dạng Bản Ghi Nhật Ký Ghi Trước `Write-Ahead Log (WAL)` Dùng `Varint + CRC32`
- **Day 62** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 2/8): Phân Hệ Bộ Nhớ Trong RAM — Cấp Phát Khóa/Giá Trị Trên `LinearArena` Kết Hợp Chỉ Mục `B+Tree` & `RobinHoodMap` Tra Điểm Siêu Tốc
- **Day 63** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 3/8): Phân Hệ Tệp Phân Đoạn Bất Biến Trên Đĩa (`Data Segments`) Tổ Chức Theo Trang `4KB Slotted Page` & Khối Chỉ Mục Thưa (`Sparse Index`)
- **Day 64** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 4/8): Tích Hợp `Bloom Filter` Cho Từng Phân Đoạn & Bộ Nhớ Đệm Trang `LRU Block Cache` Dùng `Intrusive List` (0 Cấp Phát Lúc Đọc!)
- **Day 65** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 5/8): Bộ Thu Gom & Hợp Nhất Nén Phân Đoạn (`Merge Compaction`): Loại Bỏ Các Bản Ghi Đã Ghi Đè Hoặc Đánh Dấu Xóa (`Tombstones`) Thu Hồi Đĩa
- **Day 66** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 6/8): Hỗ Trợ Lô Ghi Nguyên Tử (`WriteBatch` — Thành Công Tất Cả Hoặc Không Ghi Gì) & Truy Vấn Quét Tiền Tố Có Bộ Lặp (`Range Iterator`)
- **Day 67** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 7/8): Giao Diện Dòng Lệnh Tương Tác `minikv-cli`, Lệnh Kiểm Toán Hỏng Đĩa & Bộ Kiểm Thử Giả Lập Sập Nguồn 1.000 Lần Liên Tiếp
- **Day 68** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 8/8): Kiểm Định Sạch 100% Dưới `ASan + UBSan + LSan` (0 Byte Leak!), Đo Đạt `>300.000 Ops/s` & Nghiệm Thu Tốt Nghiệp Khóa 1
