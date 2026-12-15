# Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust

> **Mã khóa:** `k1_core_library` · **Tổng số ngày:** 120 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** Không (bắt đầu từ con số 0)
> **Mục tiêu:** Khóa lõi bắt buộc từ con số 0 (chưa biết gì về máy tính) đến làm chủ Python 3.14/3.15, giải thuật, OOP, No-GIL, AsyncIO và tự viết thư viện mở rộng bằng Cython/C++/Rust PyO3.

> **Lưu ý phần cứng / môi trường:** Chạy hoàn toàn trên mọi máy tính cá nhân Windows/Linux/macOS (RAM ≥ 8GB).

# Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0

## Day 1 — CPU, RAM, Ổ Cứng & Chu Trình Thực Thi Lệnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Kiến trúc máy tính & Biểu diễn dữ liệu | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt CPU/Cache/RAM/SSD, cách chương trình được nạp từ đĩa vào RAM để thực thi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Hệ Nhị Phân, Thập Lục Phân (Hex) & Kích Thước Byte (Quy đổi thập phân ↔ nhị phân ↔ hex, bit/byte/KB/MB/GB và hiện tượng tràn số nguyên.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `sys_inspect.py` in thông số nhân CPU, dung lượng RAM trống và đường dẫn tiến trình hiện tại
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `sys_inspect.py` in thông số nhân CPU, dung lượng RAM trống và đường dẫn tiến trình hiện tại; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt CPU/Cache/RAM/SSD, cách chương trình được nạp từ đĩa vào RAM để thực thi.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: CPU, RAM, Ổ Cứng & Chu Trình Thực Thi Lệnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt CPU/Cache/RAM/SSD, cách chương trình được nạp từ đĩa vào RAM để thực thi.
- Bài 2: Triển khai & kiểm chứng Script `sys_inspect.py` in thông số nhân CPU, dung lượng RAM trống và đường dẫn tiến trình hiện tại
- Sản phẩm đầu ra kiểm chứng: Script `sys_inspect.py` in thông số nhân CPU, dung lượng RAM trống và đường dẫn tiến trình hiện tại

**Tags:** #k1_core_library #day1 #cpu #ram #os #cs0

---

## Day 2 — Hệ Nhị Phân, Thập Lục Phân (Hex) & Kích Thước Byte
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Kiến trúc máy tính & Biểu diễn dữ liệu | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quy đổi thập phân ↔ nhị phân ↔ hex, bit/byte/KB/MB/GB và hiện tượng tràn số nguyên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (CPU, RAM, Ổ Cứng & Chu Trình Thực Thi Lệnh): Phân biệt CPU/Cache/RAM/SSD, cách chương trình được nạp từ đĩa vào RAM để thực thi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Bảng Mã ASCII, Unicode & Mã Hóa UTF-8 Tiếng Việt (Giải mã code point Unicode, vì sao UTF-8 tránh lỗi font mojibake tiếng Việt trên Windows.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ CLI `base_converter.py` chuyển đổi số nguyên giữa hệ 2, 10, 16 kèm kiểm thử bit
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ CLI `base_converter.py` chuyển đổi số nguyên giữa hệ 2, 10, 16 kèm kiểm thử bit; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quy đổi thập phân ↔ nhị phân ↔ hex, bit/byte/KB/MB/GB và hiện tượng tràn số nguyên.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hệ Nhị Phân, Thập Lục Phân (Hex) & Kích Thước Byte
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy đổi thập phân ↔ nhị phân ↔ hex, bit/byte/KB/MB/GB và hiện tượng tràn số nguyên.
- Bài 2: Triển khai & kiểm chứng Công cụ CLI `base_converter.py` chuyển đổi số nguyên giữa hệ 2, 10, 16 kèm kiểm thử bit
- Sản phẩm đầu ra kiểm chứng: Công cụ CLI `base_converter.py` chuyển đổi số nguyên giữa hệ 2, 10, 16 kèm kiểm thử bit

**Tags:** #k1_core_library #day2 #binary #hex #bytes #cs0

---

## Day 3 — Bảng Mã ASCII, Unicode & Mã Hóa UTF-8 Tiếng Việt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Kiến trúc máy tính & Biểu diễn dữ liệu | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giải mã code point Unicode, vì sao UTF-8 tránh lỗi font mojibake tiếng Việt trên Windows.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (CPU, RAM, Ổ Cứng & Chu Trình Thực Thi Lệnh): Phân biệt CPU/Cache/RAM/SSD, cách chương trình được nạp từ đĩa vào RAM để thực thi.; Day 2 (Hệ Nhị Phân, Thập Lục Phân (Hex) & Kích Thước Byte): Quy đổi thập phân ↔ nhị phân ↔ hex, bit/byte/KB/MB/GB và hiện tượng tràn số nguyên.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Hệ Điều Hành, Cây Thư Mục, Đường Dẫn & Tiến Trình (Đường dẫn tuyệt đối/tương đối, biến môi trường PATH, phân biệt Process và Thread.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `utf8_inspector.py` phân tích từng byte UTF-8 của chuỗi tiếng Việt và phát hiện lỗi mojibake
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `utf8_inspector.py` phân tích từng byte UTF-8 của chuỗi tiếng Việt và phát hiện lỗi mojibake; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giải mã code point Unicode, vì sao UTF-8 tránh lỗi font mojibake tiếng Việt trên Windows.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bảng Mã ASCII, Unicode & Mã Hóa UTF-8 Tiếng Việt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải mã code point Unicode, vì sao UTF-8 tránh lỗi font mojibake tiếng Việt trên Windows.
- Bài 2: Triển khai & kiểm chứng Script `utf8_inspector.py` phân tích từng byte UTF-8 của chuỗi tiếng Việt và phát hiện lỗi mojibake
- Sản phẩm đầu ra kiểm chứng: Script `utf8_inspector.py` phân tích từng byte UTF-8 của chuỗi tiếng Việt và phát hiện lỗi mojibake

**Tags:** #k1_core_library #day3 #unicode #utf8 #encoding

---

## Day 4 — Hệ Điều Hành, Cây Thư Mục, Đường Dẫn & Tiến Trình
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Kiến trúc máy tính & Biểu diễn dữ liệu | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đường dẫn tuyệt đối/tương đối, biến môi trường PATH, phân biệt Process và Thread.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (CPU, RAM, Ổ Cứng & Chu Trình Thực Thi Lệnh): Phân biệt CPU/Cache/RAM/SSD, cách chương trình được nạp từ đĩa vào RAM để thực thi.; Day 2 (Hệ Nhị Phân, Thập Lục Phân (Hex) & Kích Thước Byte): Quy đổi thập phân ↔ nhị phân ↔ hex, bit/byte/KB/MB/GB và hiện tượng tràn số nguyên.; Day 3 (Bảng Mã ASCII, Unicode & Mã Hóa UTF-8 Tiếng Việt): Giải mã code point Unicode, vì sao UTF-8 tránh lỗi font mojibake tiếng Việt trên Windows.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `path_env_audit.py` liệt kê PATH, chuẩn hóa đường dẫn Windows/Linux và in PID tiến trình
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `path_env_audit.py` liệt kê PATH, chuẩn hóa đường dẫn Windows/Linux và in PID tiến trình; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đường dẫn tuyệt đối/tương đối, biến môi trường PATH, phân biệt Process và Thread.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hệ Điều Hành, Cây Thư Mục, Đường Dẫn & Tiến Trình
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đường dẫn tuyệt đối/tương đối, biến môi trường PATH, phân biệt Process và Thread.
- Bài 2: Triển khai & kiểm chứng Script `path_env_audit.py` liệt kê PATH, chuẩn hóa đường dẫn Windows/Linux và in PID tiến trình
- Sản phẩm đầu ra kiểm chứng: Script `path_env_audit.py` liệt kê PATH, chuẩn hóa đường dẫn Windows/Linux và in PID tiến trình

**Tags:** #k1_core_library #day4 #filesystem #path #process

---

## Day 5 — Làm Chủ Terminal: PowerShell & Bash Căn Bản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Terminal, Môi trường Python hiện đại, Git & Mạng cơ bản | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Điều hướng thư mục, pipe, redirect output, tìm file và chạy lệnh lặp tự động trên shell.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Cài Đặt Python 3.14+, `uv` & Cấu Hình VS Code Chuẩn (Cài Python qua `uv`, tạo môi trường ảo `.venv`, cấu hình `ruff` formatter và debugger VS Code.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ lệnh thực hành tạo cấu trúc thư mục dự án mẫu và xuất báo cáo danh sách file bằng CLI
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ lệnh thực hành tạo cấu trúc thư mục dự án mẫu và xuất báo cáo danh sách file bằng CLI; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Điều hướng thư mục, pipe, redirect output, tìm file và chạy lệnh lặp tự động trên shell.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Làm Chủ Terminal: PowerShell & Bash Căn Bản
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Điều hướng thư mục, pipe, redirect output, tìm file và chạy lệnh lặp tự động trên shell.
- Bài 2: Triển khai & kiểm chứng Bộ lệnh thực hành tạo cấu trúc thư mục dự án mẫu và xuất báo cáo danh sách file bằng CLI
- Sản phẩm đầu ra kiểm chứng: Bộ lệnh thực hành tạo cấu trúc thư mục dự án mẫu và xuất báo cáo danh sách file bằng CLI

**Tags:** #k1_core_library #day5 #terminal #powershell #bash

---

## Day 6 — Cài Đặt Python 3.14+, `uv` & Cấu Hình VS Code Chuẩn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Terminal, Môi trường Python hiện đại, Git & Mạng cơ bản | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài Python qua `uv`, tạo môi trường ảo `.venv`, cấu hình `ruff` formatter và debugger VS Code.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Làm Chủ Terminal: PowerShell & Bash Căn Bản): Điều hướng thư mục, pipe, redirect output, tìm file và chạy lệnh lặp tự động trên shell.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Git Căn Bản: Init, Commit, Diff, Log & `.gitignore` (Quản lý lịch sử mã nguồn cục bộ, đọc diff, khôi phục file lỗi và cấu hình `.gitignore` chuẩn Python.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khởi tạo project `hello_uv` dùng `pyproject.toml`, cài `pytest` bằng `uv add` và chạy breakpoint debug
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Khởi tạo project `hello_uv` dùng `pyproject.toml`, cài `pytest` bằng `uv add` và chạy breakpoint debug; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài Python qua `uv`, tạo môi trường ảo `.venv`, cấu hình `ruff` formatter và debugger VS C
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cài Đặt Python 3.14+, `uv` & Cấu Hình VS Code Chuẩn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài Python qua `uv`, tạo môi trường ảo `.venv`, cấu hình `ruff` formatter và debugger VS Code.
- Bài 2: Triển khai & kiểm chứng Khởi tạo project `hello_uv` dùng `pyproject.toml`, cài `pytest` bằng `uv add` và chạy breakpoint debug
- Sản phẩm đầu ra kiểm chứng: Khởi tạo project `hello_uv` dùng `pyproject.toml`, cài `pytest` bằng `uv add` và chạy breakpoint debug

**Tags:** #k1_core_library #day6 #python314 #uv #vscode #venv

---

## Day 7 — Git Căn Bản: Init, Commit, Diff, Log & `.gitignore`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Terminal, Môi trường Python hiện đại, Git & Mạng cơ bản | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quản lý lịch sử mã nguồn cục bộ, đọc diff, khôi phục file lỗi và cấu hình `.gitignore` chuẩn Python.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Làm Chủ Terminal: PowerShell & Bash Căn Bản): Điều hướng thư mục, pipe, redirect output, tìm file và chạy lệnh lặp tự động trên shell.; Day 6 (Cài Đặt Python 3.14+, `uv` & Cấu Hình VS Code Chuẩn): Cài Python qua `uv`, tạo môi trường ảo `.venv`, cấu hình `ruff` formatter và debugger VS Code.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Git Branch, Merge, Conflict & Đẩy Code Lên GitHub (Tạo nhánh tính năng, giải quyết xung đột merge có kiểm soát và thiết lập SSH/PR workflow.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tạo repo `my_first_repo`, thực hiện 4 commit có ý nghĩa và rollback 1 thay đổi hỏng an toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tạo repo `my_first_repo`, thực hiện 4 commit có ý nghĩa và rollback 1 thay đổi hỏng an toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quản lý lịch sử mã nguồn cục bộ, đọc diff, khôi phục file lỗi và cấu hình `.gitignore` chu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Git Căn Bản: Init, Commit, Diff, Log & `.gitignore`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý lịch sử mã nguồn cục bộ, đọc diff, khôi phục file lỗi và cấu hình `.gitignore` chuẩn Python.
- Bài 2: Triển khai & kiểm chứng Tạo repo `my_first_repo`, thực hiện 4 commit có ý nghĩa và rollback 1 thay đổi hỏng an toàn
- Sản phẩm đầu ra kiểm chứng: Tạo repo `my_first_repo`, thực hiện 4 commit có ý nghĩa và rollback 1 thay đổi hỏng an toàn

**Tags:** #k1_core_library #day7 #git #version_control #gitignore

---

## Day 8 — Git Branch, Merge, Conflict & Đẩy Code Lên GitHub
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Terminal, Môi trường Python hiện đại, Git & Mạng cơ bản | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo nhánh tính năng, giải quyết xung đột merge có kiểm soát và thiết lập SSH/PR workflow.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Làm Chủ Terminal: PowerShell & Bash Căn Bản): Điều hướng thư mục, pipe, redirect output, tìm file và chạy lệnh lặp tự động trên shell.; Day 6 (Cài Đặt Python 3.14+, `uv` & Cấu Hình VS Code Chuẩn): Cài Python qua `uv`, tạo môi trường ảo `.venv`, cấu hình `ruff` formatter và debugger VS Code.; Day 7 (Git Căn Bản: Init, Commit, Diff, Log & `.gitignore`): Quản lý lịch sử mã nguồn cục bộ, đọc diff, khôi phục file lỗi và cấu hình `.gitignore` chuẩn Python.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Mạng Máy Tính Căn Bản: IP, Port, DNS, TCP & UDP (Cách hai máy tính tìm thấy nhau qua DNS/IP/Port, bắt tay TCP 3 bước vs gói tin UDP.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thực hành tạo 2 nhánh sửa cùng 1 file, giải quyết merge conflict sạch và tạo tag phiên bản `v0.1.0`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thực hành tạo 2 nhánh sửa cùng 1 file, giải quyết merge conflict sạch và tạo tag phiên bản `v0.1.0`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo nhánh tính năng, giải quyết xung đột merge có kiểm soát và thiết lập SSH/PR workflow.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Git Branch, Merge, Conflict & Đẩy Code Lên GitHub
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo nhánh tính năng, giải quyết xung đột merge có kiểm soát và thiết lập SSH/PR workflow.
- Bài 2: Triển khai & kiểm chứng Thực hành tạo 2 nhánh sửa cùng 1 file, giải quyết merge conflict sạch và tạo tag phiên bản `v0.1.0`
- Sản phẩm đầu ra kiểm chứng: Thực hành tạo 2 nhánh sửa cùng 1 file, giải quyết merge conflict sạch và tạo tag phiên bản `v0.1.0`

**Tags:** #k1_core_library #day8 #git_branch #merge #github

---

## Day 9 — Mạng Máy Tính Căn Bản: IP, Port, DNS, TCP & UDP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Terminal, Môi trường Python hiện đại, Git & Mạng cơ bản | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cách hai máy tính tìm thấy nhau qua DNS/IP/Port, bắt tay TCP 3 bước vs gói tin UDP.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Làm Chủ Terminal: PowerShell & Bash Căn Bản): Điều hướng thư mục, pipe, redirect output, tìm file và chạy lệnh lặp tự động trên shell.; Day 6 (Cài Đặt Python 3.14+, `uv` & Cấu Hình VS Code Chuẩn): Cài Python qua `uv`, tạo môi trường ảo `.venv`, cấu hình `ruff` formatter và debugger VS Code.; Day 7 (Git Căn Bản: Init, Commit, Diff, Log & `.gitignore`): Quản lý lịch sử mã nguồn cục bộ, đọc diff, khôi phục file lỗi và cấu hình `.gitignore` chuẩn Python.; Day 8 (Git Branch, Merge, Conflict & Đẩy Code Lên GitHub): Tạo nhánh tính năng, giải quyết xung đột merge có kiểm soát và thiết lập SSH/PR workflow.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: HTTP/HTTPS, Chứng Chỉ TLS & Lệnh Linux Thiết Yếu Cho Dev (Cấu trúc request/response HTTP, mã hóa TLS cơ bản và 15 lệnh Linux/SSH hay dùng khi triển khai server.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `net_probe.py` tra cứu DNS bằng `socket.getaddrinfo` và đo thời gian kết nối cổng TCP localhost
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `net_probe.py` tra cứu DNS bằng `socket.getaddrinfo` và đo thời gian kết nối cổng TCP localhost; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cách hai máy tính tìm thấy nhau qua DNS/IP/Port, bắt tay TCP 3 bước vs gói tin UDP.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mạng Máy Tính Căn Bản: IP, Port, DNS, TCP & UDP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách hai máy tính tìm thấy nhau qua DNS/IP/Port, bắt tay TCP 3 bước vs gói tin UDP.
- Bài 2: Triển khai & kiểm chứng Script `net_probe.py` tra cứu DNS bằng `socket.getaddrinfo` và đo thời gian kết nối cổng TCP localhost
- Sản phẩm đầu ra kiểm chứng: Script `net_probe.py` tra cứu DNS bằng `socket.getaddrinfo` và đo thời gian kết nối cổng TCP localhost

**Tags:** #k1_core_library #day9 #networking #tcp #udp #dns

---

## Day 10 — HTTP/HTTPS, Chứng Chỉ TLS & Lệnh Linux Thiết Yếu Cho Dev
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Terminal, Môi trường Python hiện đại, Git & Mạng cơ bản | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cấu trúc request/response HTTP, mã hóa TLS cơ bản và 15 lệnh Linux/SSH hay dùng khi triển khai server.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Cài Đặt Python 3.14+, `uv` & Cấu Hình VS Code Chuẩn): Cài Python qua `uv`, tạo môi trường ảo `.venv`, cấu hình `ruff` formatter và debugger VS Code.; Day 7 (Git Căn Bản: Init, Commit, Diff, Log & `.gitignore`): Quản lý lịch sử mã nguồn cục bộ, đọc diff, khôi phục file lỗi và cấu hình `.gitignore` chuẩn Python.; Day 8 (Git Branch, Merge, Conflict & Đẩy Code Lên GitHub): Tạo nhánh tính năng, giải quyết xung đột merge có kiểm soát và thiết lập SSH/PR workflow.; Day 9 (Mạng Máy Tính Căn Bản: IP, Port, DNS, TCP & UDP): Cách hai máy tính tìm thấy nhau qua DNS/IP/Port, bắt tay TCP 3 bước vs gói tin UDP.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Tư Duy Phân Rã Bài Toán & Viết Mã Giả (Pseudocode) (Biến yêu cầu đời thực thành Input → Xử lý → Output, vẽ lưu đồ thuật toán trước khi gõ code.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `http_header_check.py` gửi yêu cầu HEAD an toàn, đọc mã trạng thái và kiểm tra chứng chỉ TLS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `http_header_check.py` gửi yêu cầu HEAD an toàn, đọc mã trạng thái và kiểm tra chứng chỉ TLS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cấu trúc request/response HTTP, mã hóa TLS cơ bản và 15 lệnh Linux/SSH hay dùng khi triển
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: HTTP/HTTPS, Chứng Chỉ TLS & Lệnh Linux Thiết Yếu Cho Dev
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu trúc request/response HTTP, mã hóa TLS cơ bản và 15 lệnh Linux/SSH hay dùng khi triển khai server.
- Bài 2: Triển khai & kiểm chứng Script `http_header_check.py` gửi yêu cầu HEAD an toàn, đọc mã trạng thái và kiểm tra chứng chỉ TLS
- Sản phẩm đầu ra kiểm chứng: Script `http_header_check.py` gửi yêu cầu HEAD an toàn, đọc mã trạng thái và kiểm tra chứng chỉ TLS

**Tags:** #k1_core_library #day10 #http #tls #linux #ssh

---

## Day 11 — Tư Duy Phân Rã Bài Toán & Viết Mã Giả (Pseudocode)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Terminal, Môi trường Python hiện đại, Git & Mạng cơ bản | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến yêu cầu đời thực thành Input → Xử lý → Output, vẽ lưu đồ thuật toán trước khi gõ code.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Git Căn Bản: Init, Commit, Diff, Log & `.gitignore`): Quản lý lịch sử mã nguồn cục bộ, đọc diff, khôi phục file lỗi và cấu hình `.gitignore` chuẩn Python.; Day 8 (Git Branch, Merge, Conflict & Đẩy Code Lên GitHub): Tạo nhánh tính năng, giải quyết xung đột merge có kiểm soát và thiết lập SSH/PR workflow.; Day 9 (Mạng Máy Tính Căn Bản: IP, Port, DNS, TCP & UDP): Cách hai máy tính tìm thấy nhau qua DNS/IP/Port, bắt tay TCP 3 bước vs gói tin UDP.; Day 10 (HTTP/HTTPS, Chứng Chỉ TLS & Lệnh Linux Thiết Yếu Cho Dev): Cấu trúc request/response HTTP, mã hóa TLS cơ bản và 15 lệnh Linux/SSH hay dùng khi triển khai serve
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Nền Tảng CS0 (Tổng hợp kiến thức phần cứng, UTF-8, Terminal, `uv`, Git và mạng TCP/HTTP qua bộ bài tập liên thông.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản vẽ lưu đồ Mermaid + mã giả cho bài toán tính tiền điện bậc thang và kiểm chứng 5 trường hợp biên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bản vẽ lưu đồ Mermaid + mã giả cho bài toán tính tiền điện bậc thang và kiểm chứng 5 trường hợp biên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biến yêu cầu đời thực thành Input → Xử lý → Output, vẽ lưu đồ thuật toán trước khi gõ code
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tư Duy Phân Rã Bài Toán & Viết Mã Giả (Pseudocode)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến yêu cầu đời thực thành Input → Xử lý → Output, vẽ lưu đồ thuật toán trước khi gõ code.
- Bài 2: Triển khai & kiểm chứng Bản vẽ lưu đồ Mermaid + mã giả cho bài toán tính tiền điện bậc thang và kiểm chứng 5 trường hợp biên
- Sản phẩm đầu ra kiểm chứng: Bản vẽ lưu đồ Mermaid + mã giả cho bài toán tính tiền điện bậc thang và kiểm chứng 5 trường hợp biên

**Tags:** #k1_core_library #day11 #pseudocode #flowchart #problem_solving

---

## Day 12 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Nền Tảng CS0
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 | Unit: Terminal, Môi trường Python hiện đại, Git & Mạng cơ bản | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp kiến thức phần cứng, UTF-8, Terminal, `uv`, Git và mạng TCP/HTTP qua bộ bài tập liên thông.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (Git Branch, Merge, Conflict & Đẩy Code Lên GitHub): Tạo nhánh tính năng, giải quyết xung đột merge có kiểm soát và thiết lập SSH/PR workflow.; Day 9 (Mạng Máy Tính Căn Bản: IP, Port, DNS, TCP & UDP): Cách hai máy tính tìm thấy nhau qua DNS/IP/Port, bắt tay TCP 3 bước vs gói tin UDP.; Day 10 (HTTP/HTTPS, Chứng Chỉ TLS & Lệnh Linux Thiết Yếu Cho Dev): Cấu trúc request/response HTTP, mã hóa TLS cơ bản và 15 lệnh Linux/SSH hay dùng khi triển khai serve; Day 11 (Tư Duy Phân Rã Bài Toán & Viết Mã Giả (Pseudocode)): Biến yêu cầu đời thực thành Input → Xử lý → Output, vẽ lưu đồ thuật toán trước khi gõ code.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ 20 câu tự kiểm tra kèm đáp án chi tiết + script `dev_doctor.py` kiểm tra toàn bộ môi trường lập trình
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ 20 câu tự kiểm tra kèm đáp án chi tiết + script `dev_doctor.py` kiểm tra toàn bộ môi trường lập trình; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp kiến thức phần cứng, UTF-8, Terminal, `uv`, Git và mạng TCP/HTTP qua bộ bài tập l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Nền Tảng CS0
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp kiến thức phần cứng, UTF-8, Terminal, `uv`, Git và mạng TCP/HTTP qua bộ bài tập liên thông.
- Bài 2: Triển khai & kiểm chứng Bộ 20 câu tự kiểm tra kèm đáp án chi tiết + script `dev_doctor.py` kiểm tra toàn bộ môi trường lập trình
- Sản phẩm đầu ra kiểm chứng: Bộ 20 câu tự kiểm tra kèm đáp án chi tiết + script `dev_doctor.py` kiểm tra toàn bộ môi trường lập trình

**Tags:** #k1_core_library #day12 #review #cs0 #checklist

---

# Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi

## Day 13 — Biến Là Nhãn Tham Chiếu, `int`, `float`, `bool` & `None`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Biến, Kiểu dữ liệu & Biểu thức | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu biến Python trỏ tới đối tượng trong heap (`id()`, `type()`), phân biệt `is` và `==`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Số Học, Toán Tử Bitwise & Xử Lý Tiền Tệ Với `Decimal` (Tránh sai số dấu phẩy động `0.1 + 0.2`, dùng `decimal.Decimal` và `fractions.Fraction`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `object_identity_lab.py` minh họa tham chiếu, small-int caching và so sánh `None` chuẩn PEP 8
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `object_identity_lab.py` minh họa tham chiếu, small-int caching và so sánh `None` chuẩn PEP 8; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu biến Python trỏ tới đối tượng trong heap (`id()`, `type()`), phân biệt `is` và `==`.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biến Là Nhãn Tham Chiếu, `int`, `float`, `bool` & `None`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu biến Python trỏ tới đối tượng trong heap (`id()`, `type()`), phân biệt `is` và `==`.
- Bài 2: Triển khai & kiểm chứng Script `object_identity_lab.py` minh họa tham chiếu, small-int caching và so sánh `None` chuẩn PEP 8
- Sản phẩm đầu ra kiểm chứng: Script `object_identity_lab.py` minh họa tham chiếu, small-int caching và so sánh `None` chuẩn PEP 8

**Tags:** #k1_core_library #day13 #variables #objects #none

---

## Day 14 — Số Học, Toán Tử Bitwise & Xử Lý Tiền Tệ Với `Decimal`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Biến, Kiểu dữ liệu & Biểu thức | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh sai số dấu phẩy động `0.1 + 0.2`, dùng `decimal.Decimal` và `fractions.Fraction`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Biến Là Nhãn Tham Chiếu, `int`, `float`, `bool` & `None`): Hiểu biến Python trỏ tới đối tượng trong heap (`id()`, `type()`), phân biệt `is` và `==`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Chuỗi `str`: Indexing, Slicing, Immutability & Phương Thức Xử Lý (Cắt chuỗi âm/dương, chuẩn hóa khoảng trắng, `split`/`join`/`partition` và hiệu năng ghép chuỗi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `invoice_calc.py` tính hóa đơn thuế VAT chính xác từng đồng bằng `Decimal` kèm unit test
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `invoice_calc.py` tính hóa đơn thuế VAT chính xác từng đồng bằng `Decimal` kèm unit test; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh sai số dấu phẩy động `0.1 + 0.2`, dùng `decimal.Decimal` và `fractions.Fraction`.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Số Học, Toán Tử Bitwise & Xử Lý Tiền Tệ Với `Decimal`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh sai số dấu phẩy động `0.1 + 0.2`, dùng `decimal.Decimal` và `fractions.Fraction`.
- Bài 2: Triển khai & kiểm chứng Module `invoice_calc.py` tính hóa đơn thuế VAT chính xác từng đồng bằng `Decimal` kèm unit test
- Sản phẩm đầu ra kiểm chứng: Module `invoice_calc.py` tính hóa đơn thuế VAT chính xác từng đồng bằng `Decimal` kèm unit test

**Tags:** #k1_core_library #day14 #decimal #arithmetic #precision

---

## Day 15 — Chuỗi `str`: Indexing, Slicing, Immutability & Phương Thức Xử Lý
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Biến, Kiểu dữ liệu & Biểu thức | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cắt chuỗi âm/dương, chuẩn hóa khoảng trắng, `split`/`join`/`partition` và hiệu năng ghép chuỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Biến Là Nhãn Tham Chiếu, `int`, `float`, `bool` & `None`): Hiểu biến Python trỏ tới đối tượng trong heap (`id()`, `type()`), phân biệt `is` và `==`.; Day 14 (Số Học, Toán Tử Bitwise & Xử Lý Tiền Tệ Với `Decimal`): Tránh sai số dấu phẩy động `0.1 + 0.2`, dùng `decimal.Decimal` và `fractions.Fraction`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Định Dạng Chuỗi `f-string` & Template Strings `t-strings` (Python 3.14 PEP 750) (Format số/bảng với f-string, và cơ chế `t"..."` tách phần tĩnh/động chống SQL/HTML injection.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ tiện ích `text_cleaner.py` chuẩn hóa tên tiếng Việt, tách họ tên và đếm tần suất ký tự
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ tiện ích `text_cleaner.py` chuẩn hóa tên tiếng Việt, tách họ tên và đếm tần suất ký tự; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cắt chuỗi âm/dương, chuẩn hóa khoảng trắng, `split`/`join`/`partition` và hiệu năng ghép c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chuỗi `str`: Indexing, Slicing, Immutability & Phương Thức Xử Lý
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cắt chuỗi âm/dương, chuẩn hóa khoảng trắng, `split`/`join`/`partition` và hiệu năng ghép chuỗi.
- Bài 2: Triển khai & kiểm chứng Bộ tiện ích `text_cleaner.py` chuẩn hóa tên tiếng Việt, tách họ tên và đếm tần suất ký tự
- Sản phẩm đầu ra kiểm chứng: Bộ tiện ích `text_cleaner.py` chuẩn hóa tên tiếng Việt, tách họ tên và đếm tần suất ký tự

**Tags:** #k1_core_library #day15 #strings #slicing #text

---

## Day 16 — Định Dạng Chuỗi `f-string` & Template Strings `t-strings` (Python 3.14 PEP 750)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Biến, Kiểu dữ liệu & Biểu thức | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Format số/bảng với f-string, và cơ chế `t"..."` tách phần tĩnh/động chống SQL/HTML injection.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Biến Là Nhãn Tham Chiếu, `int`, `float`, `bool` & `None`): Hiểu biến Python trỏ tới đối tượng trong heap (`id()`, `type()`), phân biệt `is` và `==`.; Day 14 (Số Học, Toán Tử Bitwise & Xử Lý Tiền Tệ Với `Decimal`): Tránh sai số dấu phẩy động `0.1 + 0.2`, dùng `decimal.Decimal` và `fractions.Fraction`.; Day 15 (Chuỗi `str`: Indexing, Slicing, Immutability & Phương Thức Xử Lý): Cắt chuỗi âm/dương, chuẩn hóa khoảng trắng, `split`/`join`/`partition` và hiệu năng ghép chuỗi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Nhập/Xuất Dữ Liệu CLI, Ép Kiểu An Toàn & `repr` vs `str` (Phân biệt hiển thị người dùng (`str`) với gỡ lỗi (`repr`), xác thực input không làm crash chương trình.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `safe_template.py` trình diễn bảng báo cáo căn lề f-string và bộ lọc HTML escape bằng `t-string`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `safe_template.py` trình diễn bảng báo cáo căn lề f-string và bộ lọc HTML escape bằng `t-string`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Format số/bảng với f-string, và cơ chế `t"..."` tách phần tĩnh/động chống SQL/HTML injecti
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Định Dạng Chuỗi `f-string` & Template Strings `t-strings` (Python 3.14 PEP 750)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Format số/bảng với f-string, và cơ chế `t"..."` tách phần tĩnh/động chống SQL/HTML injection.
- Bài 2: Triển khai & kiểm chứng Module `safe_template.py` trình diễn bảng báo cáo căn lề f-string và bộ lọc HTML escape bằng `t-string`
- Sản phẩm đầu ra kiểm chứng: Module `safe_template.py` trình diễn bảng báo cáo căn lề f-string và bộ lọc HTML escape bằng `t-string`

**Tags:** #k1_core_library #day16 #fstring #tstring #pep750 #python314

---

## Day 17 — Nhập/Xuất Dữ Liệu CLI, Ép Kiểu An Toàn & `repr` vs `str`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Biến, Kiểu dữ liệu & Biểu thức | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt hiển thị người dùng (`str`) với gỡ lỗi (`repr`), xác thực input không làm crash chương trình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Biến Là Nhãn Tham Chiếu, `int`, `float`, `bool` & `None`): Hiểu biến Python trỏ tới đối tượng trong heap (`id()`, `type()`), phân biệt `is` và `==`.; Day 14 (Số Học, Toán Tử Bitwise & Xử Lý Tiền Tệ Với `Decimal`): Tránh sai số dấu phẩy động `0.1 + 0.2`, dùng `decimal.Decimal` và `fractions.Fraction`.; Day 15 (Chuỗi `str`: Indexing, Slicing, Immutability & Phương Thức Xử Lý): Cắt chuỗi âm/dương, chuẩn hóa khoảng trắng, `split`/`join`/`partition` và hiệu năng ghép chuỗi.; Day 16 (Định Dạng Chuỗi `f-string` & Template Strings `t-strings` (Python 3.14 PEP 750)): Format số/bảng với f-string, và cơ chế `t"..."` tách phần tĩnh/động chống SQL/HTML injection.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Chương trình CLI `bmi_tracker.py` nhập thông số, kiểm tra hợp lệ và in bảng kết quả rõ ràng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Chương trình CLI `bmi_tracker.py` nhập thông số, kiểm tra hợp lệ và in bảng kết quả rõ ràng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt hiển thị người dùng (`str`) với gỡ lỗi (`repr`), xác thực input không làm crash
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nhập/Xuất Dữ Liệu CLI, Ép Kiểu An Toàn & `repr` vs `str`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt hiển thị người dùng (`str`) với gỡ lỗi (`repr`), xác thực input không làm crash chương trình.
- Bài 2: Triển khai & kiểm chứng Chương trình CLI `bmi_tracker.py` nhập thông số, kiểm tra hợp lệ và in bảng kết quả rõ ràng
- Sản phẩm đầu ra kiểm chứng: Chương trình CLI `bmi_tracker.py` nhập thông số, kiểm tra hợp lệ và in bảng kết quả rõ ràng

**Tags:** #k1_core_library #day17 #io #repr #validation

---

## Day 18 — Rẽ Nhánh `if/elif/else`, Truthiness & Biểu Thức Điều Kiện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Điều khiển luồng, Pattern Matching & Hàm | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quy tắc giá trị đúng/sai của các kiểu dữ liệu, short-circuit `and`/`or` và guard clauses giảm lồng khối.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Structural Pattern Matching (`match`/`case`) Với Guard & Sequence (Khớp mẫu cấu trúc dữ liệu (dict, tuple, class) mạnh hơn `switch/case` truyền thống.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `discount_engine.py` tính mức chiết khấu đa tầng dùng guard clause sạch không lồng quá 2 cấp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `discount_engine.py` tính mức chiết khấu đa tầng dùng guard clause sạch không lồng quá 2 cấp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quy tắc giá trị đúng/sai của các kiểu dữ liệu, short-circuit `and`/`or` và guard clauses g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Rẽ Nhánh `if/elif/else`, Truthiness & Biểu Thức Điều Kiện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy tắc giá trị đúng/sai của các kiểu dữ liệu, short-circuit `and`/`or` và guard clauses giảm lồng khối.
- Bài 2: Triển khai & kiểm chứng Module `discount_engine.py` tính mức chiết khấu đa tầng dùng guard clause sạch không lồng quá 2 cấp
- Sản phẩm đầu ra kiểm chứng: Module `discount_engine.py` tính mức chiết khấu đa tầng dùng guard clause sạch không lồng quá 2 cấp

**Tags:** #k1_core_library #day18 #conditionals #truthiness #guard_clause

---

## Day 19 — Structural Pattern Matching (`match`/`case`) Với Guard & Sequence
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Điều khiển luồng, Pattern Matching & Hàm | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khớp mẫu cấu trúc dữ liệu (dict, tuple, class) mạnh hơn `switch/case` truyền thống.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Rẽ Nhánh `if/elif/else`, Truthiness & Biểu Thức Điều Kiện): Quy tắc giá trị đúng/sai của các kiểu dữ liệu, short-circuit `and`/`or` và guard clauses giảm lồng k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Vòng Lặp `for/while`, `range`, `enumerate`, `zip` & for...else (Duyệt chỉ số sạch bằng `enumerate`, ghép song song `zip(..., strict=True)` và ý nghĩa khối `else`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ phân tích lệnh `command_router.py` định tuyến 8 dạng lệnh CLI bằng `match/case`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ phân tích lệnh `command_router.py` định tuyến 8 dạng lệnh CLI bằng `match/case`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khớp mẫu cấu trúc dữ liệu (dict, tuple, class) mạnh hơn `switch/case` truyền thống.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Structural Pattern Matching (`match`/`case`) Với Guard & Sequence
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khớp mẫu cấu trúc dữ liệu (dict, tuple, class) mạnh hơn `switch/case` truyền thống.
- Bài 2: Triển khai & kiểm chứng Bộ phân tích lệnh `command_router.py` định tuyến 8 dạng lệnh CLI bằng `match/case`
- Sản phẩm đầu ra kiểm chứng: Bộ phân tích lệnh `command_router.py` định tuyến 8 dạng lệnh CLI bằng `match/case`

**Tags:** #k1_core_library #day19 #match_case #pattern_matching

---

## Day 20 — Vòng Lặp `for/while`, `range`, `enumerate`, `zip` & for...else
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Điều khiển luồng, Pattern Matching & Hàm | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Duyệt chỉ số sạch bằng `enumerate`, ghép song song `zip(..., strict=True)` và ý nghĩa khối `else`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Rẽ Nhánh `if/elif/else`, Truthiness & Biểu Thức Điều Kiện): Quy tắc giá trị đúng/sai của các kiểu dữ liệu, short-circuit `and`/`or` và guard clauses giảm lồng k; Day 19 (Structural Pattern Matching (`match`/`case`) Với Guard & Sequence): Khớp mẫu cấu trúc dữ liệu (dict, tuple, class) mạnh hơn `switch/case` truyền thống.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: List/Dict/Set Comprehension, Unpacking (PEP 798) & Walrus (`:=`) (Biểu thức tạo tập gọn sạch, giải nén `*`/`**` trong comprehension và tránh lặp tính toán với `:=`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `grade_matrix.py` đối chiếu bảng điểm 2 môn bằng `zip(strict=True)` và tìm học sinh đầu bảng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `grade_matrix.py` đối chiếu bảng điểm 2 môn bằng `zip(strict=True)` và tìm học sinh đầu bảng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Duyệt chỉ số sạch bằng `enumerate`, ghép song song `zip(..., strict=True)` và ý nghĩa khối
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Vòng Lặp `for/while`, `range`, `enumerate`, `zip` & for...else
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Duyệt chỉ số sạch bằng `enumerate`, ghép song song `zip(..., strict=True)` và ý nghĩa khối `else`.
- Bài 2: Triển khai & kiểm chứng Script `grade_matrix.py` đối chiếu bảng điểm 2 môn bằng `zip(strict=True)` và tìm học sinh đầu bảng
- Sản phẩm đầu ra kiểm chứng: Script `grade_matrix.py` đối chiếu bảng điểm 2 môn bằng `zip(strict=True)` và tìm học sinh đầu bảng

**Tags:** #k1_core_library #day20 #loops #enumerate #zip

---

## Day 21 — List/Dict/Set Comprehension, Unpacking (PEP 798) & Walrus (`:=`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Điều khiển luồng, Pattern Matching & Hàm | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biểu thức tạo tập gọn sạch, giải nén `*`/`**` trong comprehension và tránh lặp tính toán với `:=`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Rẽ Nhánh `if/elif/else`, Truthiness & Biểu Thức Điều Kiện): Quy tắc giá trị đúng/sai của các kiểu dữ liệu, short-circuit `and`/`or` và guard clauses giảm lồng k; Day 19 (Structural Pattern Matching (`match`/`case`) Với Guard & Sequence): Khớp mẫu cấu trúc dữ liệu (dict, tuple, class) mạnh hơn `switch/case` truyền thống.; Day 20 (Vòng Lặp `for/while`, `range`, `enumerate`, `zip` & for...else): Duyệt chỉ số sạch bằng `enumerate`, ghép song song `zip(..., strict=True)` và ý nghĩa khối `else`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Hàm `def`: Positional-Only (`/`), Keyword-Only (`*`), Default Mutable Trap (Thiết kế chữ ký hàm rõ ràng và triệt tiêu lỗi kinh điển `def f(items=[])`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `log_filter.py` lọc và thống kê lỗi từ 1.000 dòng log chỉ trong các biểu thức dễ đọc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `log_filter.py` lọc và thống kê lỗi từ 1.000 dòng log chỉ trong các biểu thức dễ đọc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biểu thức tạo tập gọn sạch, giải nén `*`/`**` trong comprehension và tránh lặp tính toán v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: List/Dict/Set Comprehension, Unpacking (PEP 798) & Walrus (`:=`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biểu thức tạo tập gọn sạch, giải nén `*`/`**` trong comprehension và tránh lặp tính toán với `:=`.
- Bài 2: Triển khai & kiểm chứng Script `log_filter.py` lọc và thống kê lỗi từ 1.000 dòng log chỉ trong các biểu thức dễ đọc
- Sản phẩm đầu ra kiểm chứng: Script `log_filter.py` lọc và thống kê lỗi từ 1.000 dòng log chỉ trong các biểu thức dễ đọc

**Tags:** #k1_core_library #day21 #comprehension #walrus #pep798

---

## Day 22 — Hàm `def`: Positional-Only (`/`), Keyword-Only (`*`), Default Mutable Trap
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Điều khiển luồng, Pattern Matching & Hàm | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế chữ ký hàm rõ ràng và triệt tiêu lỗi kinh điển `def f(items=[])`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Rẽ Nhánh `if/elif/else`, Truthiness & Biểu Thức Điều Kiện): Quy tắc giá trị đúng/sai của các kiểu dữ liệu, short-circuit `and`/`or` và guard clauses giảm lồng k; Day 19 (Structural Pattern Matching (`match`/`case`) Với Guard & Sequence): Khớp mẫu cấu trúc dữ liệu (dict, tuple, class) mạnh hơn `switch/case` truyền thống.; Day 20 (Vòng Lặp `for/while`, `range`, `enumerate`, `zip` & for...else): Duyệt chỉ số sạch bằng `enumerate`, ghép song song `zip(..., strict=True)` và ý nghĩa khối `else`.; Day 21 (List/Dict/Set Comprehension, Unpacking (PEP 798) & Walrus (`:=`)): Biểu thức tạo tập gọn sạch, giải nén `*`/`**` trong comprehension và tránh lặp tính toán với `:=`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Hàm Nâng Cao: `*args`, `**kwargs`, Closure, `lambda` & `functools.partial` (Truyền tham số động, đóng gói trạng thái bằng closure và hàm bậc cao (`sorted` key, `partial`).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện nhỏ `math_stats.py` gồm 6 hàm thống kê có chữ ký keyword-only an toàn và docstring chuẩn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện nhỏ `math_stats.py` gồm 6 hàm thống kê có chữ ký keyword-only an toàn và docstring chuẩn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế chữ ký hàm rõ ràng và triệt tiêu lỗi kinh điển `def f(items=[])`.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hàm `def`: Positional-Only (`/`), Keyword-Only (`*`), Default Mutable Trap
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế chữ ký hàm rõ ràng và triệt tiêu lỗi kinh điển `def f(items=[])`.
- Bài 2: Triển khai & kiểm chứng Thư viện nhỏ `math_stats.py` gồm 6 hàm thống kê có chữ ký keyword-only an toàn và docstring chuẩn
- Sản phẩm đầu ra kiểm chứng: Thư viện nhỏ `math_stats.py` gồm 6 hàm thống kê có chữ ký keyword-only an toàn và docstring chuẩn

**Tags:** #k1_core_library #day22 #functions #parameters #mutable_default

---

## Day 23 — Hàm Nâng Cao: `*args`, `**kwargs`, Closure, `lambda` & `functools.partial`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Điều khiển luồng, Pattern Matching & Hàm | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Truyền tham số động, đóng gói trạng thái bằng closure và hàm bậc cao (`sorted` key, `partial`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (Structural Pattern Matching (`match`/`case`) Với Guard & Sequence): Khớp mẫu cấu trúc dữ liệu (dict, tuple, class) mạnh hơn `switch/case` truyền thống.; Day 20 (Vòng Lặp `for/while`, `range`, `enumerate`, `zip` & for...else): Duyệt chỉ số sạch bằng `enumerate`, ghép song song `zip(..., strict=True)` và ý nghĩa khối `else`.; Day 21 (List/Dict/Set Comprehension, Unpacking (PEP 798) & Walrus (`:=`)): Biểu thức tạo tập gọn sạch, giải nén `*`/`**` trong comprehension và tránh lặp tính toán với `:=`.; Day 22 (Hàm `def`: Positional-Only (`/`), Keyword-Only (`*`), Default Mutable Trap): Thiết kế chữ ký hàm rõ ràng và triệt tiêu lỗi kinh điển `def f(items=[])`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Quy Tắc Phạm Vi Biến LEGB, `global`, `nonlocal` & Tránh Trạng Thái Ẩn (Thứ tự tra cứu Local → Enclosing → Global → Built-in và cách thiết kế hàm thuần khiết (pure).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pipeline_ops.py` xây chuỗi biến đổi dữ liệu ghép nối nhiều hàm nhỏ dùng closure & `partial`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pipeline_ops.py` xây chuỗi biến đổi dữ liệu ghép nối nhiều hàm nhỏ dùng closure & `partial`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Truyền tham số động, đóng gói trạng thái bằng closure và hàm bậc cao (`sorted` key, `parti
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hàm Nâng Cao: `*args`, `**kwargs`, Closure, `lambda` & `functools.partial`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền tham số động, đóng gói trạng thái bằng closure và hàm bậc cao (`sorted` key, `partial`).
- Bài 2: Triển khai & kiểm chứng Module `pipeline_ops.py` xây chuỗi biến đổi dữ liệu ghép nối nhiều hàm nhỏ dùng closure & `partial`
- Sản phẩm đầu ra kiểm chứng: Module `pipeline_ops.py` xây chuỗi biến đổi dữ liệu ghép nối nhiều hàm nhỏ dùng closure & `partial`

**Tags:** #k1_core_library #day23 #args_kwargs #closure #functools

---

## Day 24 — Quy Tắc Phạm Vi Biến LEGB, `global`, `nonlocal` & Tránh Trạng Thái Ẩn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Điều khiển luồng, Pattern Matching & Hàm | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thứ tự tra cứu Local → Enclosing → Global → Built-in và cách thiết kế hàm thuần khiết (pure).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Vòng Lặp `for/while`, `range`, `enumerate`, `zip` & for...else): Duyệt chỉ số sạch bằng `enumerate`, ghép song song `zip(..., strict=True)` và ý nghĩa khối `else`.; Day 21 (List/Dict/Set Comprehension, Unpacking (PEP 798) & Walrus (`:=`)): Biểu thức tạo tập gọn sạch, giải nén `*`/`**` trong comprehension và tránh lặp tính toán với `:=`.; Day 22 (Hàm `def`: Positional-Only (`/`), Keyword-Only (`*`), Default Mutable Trap): Thiết kế chữ ký hàm rõ ràng và triệt tiêu lỗi kinh điển `def f(items=[])`.; Day 23 (Hàm Nâng Cao: `*args`, `**kwargs`, Closure, `lambda` & `functools.partial`): Truyền tham số động, đóng gói trạng thái bằng closure và hàm bậc cao (`sorted` key, `partial`).
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ đếm & bộ đệm nhỏ `rate_window.py` dùng `nonlocal` đúng chuẩn kèm bài test chứng minh không rò biến toàn cục
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ đếm & bộ đệm nhỏ `rate_window.py` dùng `nonlocal` đúng chuẩn kèm bài test chứng minh không rò biến toàn cục; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thứ tự tra cứu Local → Enclosing → Global → Built-in và cách thiết kế hàm thuần khiết (pur
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quy Tắc Phạm Vi Biến LEGB, `global`, `nonlocal` & Tránh Trạng Thái Ẩn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thứ tự tra cứu Local → Enclosing → Global → Built-in và cách thiết kế hàm thuần khiết (pure).
- Bài 2: Triển khai & kiểm chứng Bộ đếm & bộ đệm nhỏ `rate_window.py` dùng `nonlocal` đúng chuẩn kèm bài test chứng minh không rò biến toàn cục
- Sản phẩm đầu ra kiểm chứng: Bộ đếm & bộ đệm nhỏ `rate_window.py` dùng `nonlocal` đúng chuẩn kèm bài test chứng minh không rò biến toàn cục

**Tags:** #k1_core_library #day24 #legb #scope #nonlocal

---

## Day 25 — List: Cơ Chế Dynamic Array, Slicing, Shallow Copy vs Deep Copy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Cấu trúc dữ liệu tích hợp & Chuyên sâu `collections` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cách List cấp phát bộ nhớ mở rộng, lỗi chia sẻ tham chiếu khi nhân list lồng nhau (`[[0]*3]*3`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Tuple Bất Biến, Packing/Unpacking Mở Rộng & `NamedTuple` (Dùng Tuple làm khóa dict, giải nén `head, *middle, tail` và `typing.NamedTuple` có kiểu rõ ràng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `matrix_copy_lab.py` so sánh `copy.copy`, `copy.deepcopy` và benchmark `append` vs `insert(0)`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `matrix_copy_lab.py` so sánh `copy.copy`, `copy.deepcopy` và benchmark `append` vs `insert(0)`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cách List cấp phát bộ nhớ mở rộng, lỗi chia sẻ tham chiếu khi nhân list lồng nhau (`[[0]*3
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: List: Cơ Chế Dynamic Array, Slicing, Shallow Copy vs Deep Copy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách List cấp phát bộ nhớ mở rộng, lỗi chia sẻ tham chiếu khi nhân list lồng nhau (`[[0]*3]*3`).
- Bài 2: Triển khai & kiểm chứng Script `matrix_copy_lab.py` so sánh `copy.copy`, `copy.deepcopy` và benchmark `append` vs `insert(0)`
- Sản phẩm đầu ra kiểm chứng: Script `matrix_copy_lab.py` so sánh `copy.copy`, `copy.deepcopy` và benchmark `append` vs `insert(0)`

**Tags:** #k1_core_library #day25 #list #deepcopy #dynamic_array

---

## Day 26 — Tuple Bất Biến, Packing/Unpacking Mở Rộng & `NamedTuple`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Cấu trúc dữ liệu tích hợp & Chuyên sâu `collections` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng Tuple làm khóa dict, giải nén `head, *middle, tail` và `typing.NamedTuple` có kiểu rõ ràng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (List: Cơ Chế Dynamic Array, Slicing, Shallow Copy vs Deep Copy): Cách List cấp phát bộ nhớ mở rộng, lỗi chia sẻ tham chiếu khi nhân list lồng nhau (`[[0]*3]*3`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Dictionary (Hash Table), Merge `|` & `frozendict` Bất Biến (PEP 814) (Bản chất bảng băm $O(1)$, bảo toàn thứ tự chèn, toán tử gộp `d1 | d2` và dict bất biến `frozendict`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `geo_point.py` biểu diễn tọa độ bản đồ bất biến bằng `NamedTuple` và tính khoảng cách Haversine
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `geo_point.py` biểu diễn tọa độ bản đồ bất biến bằng `NamedTuple` và tính khoảng cách Haversine; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng Tuple làm khóa dict, giải nén `head, *middle, tail` và `typing.NamedTuple` có kiểu rõ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tuple Bất Biến, Packing/Unpacking Mở Rộng & `NamedTuple`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng Tuple làm khóa dict, giải nén `head, *middle, tail` và `typing.NamedTuple` có kiểu rõ ràng.
- Bài 2: Triển khai & kiểm chứng Module `geo_point.py` biểu diễn tọa độ bản đồ bất biến bằng `NamedTuple` và tính khoảng cách Haversine
- Sản phẩm đầu ra kiểm chứng: Module `geo_point.py` biểu diễn tọa độ bản đồ bất biến bằng `NamedTuple` và tính khoảng cách Haversine

**Tags:** #k1_core_library #day26 #tuple #namedtuple #unpacking

---

## Day 27 — Dictionary (Hash Table), Merge `|` & `frozendict` Bất Biến (PEP 814)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Cấu trúc dữ liệu tích hợp & Chuyên sâu `collections` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bản chất bảng băm $O(1)$, bảo toàn thứ tự chèn, toán tử gộp `d1 | d2` và dict bất biến `frozendict`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (List: Cơ Chế Dynamic Array, Slicing, Shallow Copy vs Deep Copy): Cách List cấp phát bộ nhớ mở rộng, lỗi chia sẻ tham chiếu khi nhân list lồng nhau (`[[0]*3]*3`).; Day 26 (Tuple Bất Biến, Packing/Unpacking Mở Rộng & `NamedTuple`): Dùng Tuple làm khóa dict, giải nén `head, *middle, tail` và `typing.NamedTuple` có kiểu rõ ràng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Set & `frozenset`: Toán Tập Hợp, Lọc Trùng & Tối Ưu Tra Cứu $O(1)$ (Phép hợp/giao/hiệu/đối xứng trên tập hợp và tăng tốc kiểm tra thành viên từ $O(n)$ xuống $O(1)$.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống cấu hình `config_merger.py` hợp nhất cấu hình mặc định + file + biến môi trường bất biến
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống cấu hình `config_merger.py` hợp nhất cấu hình mặc định + file + biến môi trường bất biến; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Bản chất bảng băm $O(1)$, bảo toàn thứ tự chèn, toán tử gộp `d1 | d2` và dict bất biến `fr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dictionary (Hash Table), Merge `|` & `frozendict` Bất Biến (PEP 814)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bản chất bảng băm $O(1)$, bảo toàn thứ tự chèn, toán tử gộp `d1 | d2` và dict bất biến `frozendict`.
- Bài 2: Triển khai & kiểm chứng Hệ thống cấu hình `config_merger.py` hợp nhất cấu hình mặc định + file + biến môi trường bất biến
- Sản phẩm đầu ra kiểm chứng: Hệ thống cấu hình `config_merger.py` hợp nhất cấu hình mặc định + file + biến môi trường bất biến

**Tags:** #k1_core_library #day27 #dict #hash_table #frozendict #pep814

---

## Day 28 — Set & `frozenset`: Toán Tập Hợp, Lọc Trùng & Tối Ưu Tra Cứu $O(1)$
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Cấu trúc dữ liệu tích hợp & Chuyên sâu `collections` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phép hợp/giao/hiệu/đối xứng trên tập hợp và tăng tốc kiểm tra thành viên từ $O(n)$ xuống $O(1)$.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (List: Cơ Chế Dynamic Array, Slicing, Shallow Copy vs Deep Copy): Cách List cấp phát bộ nhớ mở rộng, lỗi chia sẻ tham chiếu khi nhân list lồng nhau (`[[0]*3]*3`).; Day 26 (Tuple Bất Biến, Packing/Unpacking Mở Rộng & `NamedTuple`): Dùng Tuple làm khóa dict, giải nén `head, *middle, tail` và `typing.NamedTuple` có kiểu rõ ràng.; Day 27 (Dictionary (Hash Table), Merge `|` & `frozendict` Bất Biến (PEP 814)): Bản chất bảng băm $O(1)$, bảo toàn thứ tự chèn, toán tử gộp `d1 | d2` và dict bất biến `frozendict`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Thư Viện `collections`: `deque`, `Counter`, `defaultdict` & ChainMap (Hàng đợi 2 đầu $O(1)$, đếm tần suất nhanh và gom nhóm dữ liệu không cần `if key not in d`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `tag_recommender.py` tìm bài viết liên quan theo độ tương đồng Jaccard trên tập `frozenset`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `tag_recommender.py` tìm bài viết liên quan theo độ tương đồng Jaccard trên tập `frozenset`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phép hợp/giao/hiệu/đối xứng trên tập hợp và tăng tốc kiểm tra thành viên từ $O(n)$ xuống $
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Set & `frozenset`: Toán Tập Hợp, Lọc Trùng & Tối Ưu Tra Cứu $O(1)$
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phép hợp/giao/hiệu/đối xứng trên tập hợp và tăng tốc kiểm tra thành viên từ $O(n)$ xuống $O(1)$.
- Bài 2: Triển khai & kiểm chứng Công cụ `tag_recommender.py` tìm bài viết liên quan theo độ tương đồng Jaccard trên tập `frozenset`
- Sản phẩm đầu ra kiểm chứng: Công cụ `tag_recommender.py` tìm bài viết liên quan theo độ tương đồng Jaccard trên tập `frozenset`

**Tags:** #k1_core_library #day28 #set #frozenset #jaccard

---

## Day 29 — Thư Viện `collections`: `deque`, `Counter`, `defaultdict` & ChainMap
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Cấu trúc dữ liệu tích hợp & Chuyên sâu `collections` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hàng đợi 2 đầu $O(1)$, đếm tần suất nhanh và gom nhóm dữ liệu không cần `if key not in d`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (List: Cơ Chế Dynamic Array, Slicing, Shallow Copy vs Deep Copy): Cách List cấp phát bộ nhớ mở rộng, lỗi chia sẻ tham chiếu khi nhân list lồng nhau (`[[0]*3]*3`).; Day 26 (Tuple Bất Biến, Packing/Unpacking Mở Rộng & `NamedTuple`): Dùng Tuple làm khóa dict, giải nén `head, *middle, tail` và `typing.NamedTuple` có kiểu rõ ràng.; Day 27 (Dictionary (Hash Table), Merge `|` & `frozendict` Bất Biến (PEP 814)): Bản chất bảng băm $O(1)$, bảo toàn thứ tự chèn, toán tử gộp `d1 | d2` và dict bất biến `frozendict`.; Day 28 (Set & `frozenset`: Toán Tập Hợp, Lọc Trùng & Tối Ưu Tra Cứu $O(1)$): Phép hợp/giao/hiệu/đối xứng trên tập hợp và tăng tốc kiểm tra thành viên từ $O(n)$ xuống $O(1)$.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ phân tích văn bản `word_freq_window.py` dùng `Counter` + `deque` theo dõi từ khóa trượt theo thời gian
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ phân tích văn bản `word_freq_window.py` dùng `Counter` + `deque` theo dõi từ khóa trượt theo thời gian; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hàng đợi 2 đầu $O(1)$, đếm tần suất nhanh và gom nhóm dữ liệu không cần `if key not in d`.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thư Viện `collections`: `deque`, `Counter`, `defaultdict` & ChainMap
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hàng đợi 2 đầu $O(1)$, đếm tần suất nhanh và gom nhóm dữ liệu không cần `if key not in d`.
- Bài 2: Triển khai & kiểm chứng Bộ phân tích văn bản `word_freq_window.py` dùng `Counter` + `deque` theo dõi từ khóa trượt theo thời gian
- Sản phẩm đầu ra kiểm chứng: Bộ phân tích văn bản `word_freq_window.py` dùng `Counter` + `deque` theo dõi từ khóa trượt theo thời gian

**Tags:** #k1_core_library #day29 #collections #deque #counter

---

## Day 30 — Xử Lý Ngoại Lệ: `try/except/else/finally`, Custom Exception & `ExceptionGroup`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Ngoại lệ, File I/O, Định dạng dữ liệu & Thư viện chuẩn | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo hệ phân cấp lỗi riêng cho ứng dụng, bắt nhiều lỗi song song bằng `except*` (Python 3.11+).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: File I/O Hiện Đại Với `pathlib.Path` & Ghi Tệp An Toàn (Atomic Write) (Đọc/ghi văn bản UTF-8, nhị phân, duyệt cây thư mục và ghi qua file tạm + `os.replace` chống mất dữ liệu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `validator_chain.py` gom toàn bộ lỗi nhập liệu thành `ExceptionGroup` thay vì dừng ở lỗi đầu tiên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `validator_chain.py` gom toàn bộ lỗi nhập liệu thành `ExceptionGroup` thay vì dừng ở lỗi đầu tiên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo hệ phân cấp lỗi riêng cho ứng dụng, bắt nhiều lỗi song song bằng `except*` (Python 3.1
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xử Lý Ngoại Lệ: `try/except/else/finally`, Custom Exception & `ExceptionGroup`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo hệ phân cấp lỗi riêng cho ứng dụng, bắt nhiều lỗi song song bằng `except*` (Python 3.11+).
- Bài 2: Triển khai & kiểm chứng Module `validator_chain.py` gom toàn bộ lỗi nhập liệu thành `ExceptionGroup` thay vì dừng ở lỗi đầu tiên
- Sản phẩm đầu ra kiểm chứng: Module `validator_chain.py` gom toàn bộ lỗi nhập liệu thành `ExceptionGroup` thay vì dừng ở lỗi đầu tiên

**Tags:** #k1_core_library #day30 #exceptions #exception_group #error_handling

---

## Day 31 — File I/O Hiện Đại Với `pathlib.Path` & Ghi Tệp An Toàn (Atomic Write)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Ngoại lệ, File I/O, Định dạng dữ liệu & Thư viện chuẩn | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc/ghi văn bản UTF-8, nhị phân, duyệt cây thư mục và ghi qua file tạm + `os.replace` chống mất dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Xử Lý Ngoại Lệ: `try/except/else/finally`, Custom Exception & `ExceptionGroup`): Tạo hệ phân cấp lỗi riêng cho ứng dụng, bắt nhiều lỗi song song bằng `except*` (Python 3.11+).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Đọc/Ghi Dữ Liệu Cấu Trúc: `json`, `csv`, `tomllib` & YAML (Xử lý chuẩn tiếng Việt (`ensure_ascii=False`), CSV có dấu phẩy trong ngoặc kép và đọc `pyproject.toml` bằng `tomllib`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích `safe_file_store.py` đọc/ghi atomic có tự sao lưu `.bak` và kiểm chứng khi mô phỏng mất điện
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tiện ích `safe_file_store.py` đọc/ghi atomic có tự sao lưu `.bak` và kiểm chứng khi mô phỏng mất điện; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc/ghi văn bản UTF-8, nhị phân, duyệt cây thư mục và ghi qua file tạm + `os.replace` chốn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: File I/O Hiện Đại Với `pathlib.Path` & Ghi Tệp An Toàn (Atomic Write)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc/ghi văn bản UTF-8, nhị phân, duyệt cây thư mục và ghi qua file tạm + `os.replace` chống mất dữ liệu.
- Bài 2: Triển khai & kiểm chứng Tiện ích `safe_file_store.py` đọc/ghi atomic có tự sao lưu `.bak` và kiểm chứng khi mô phỏng mất điện
- Sản phẩm đầu ra kiểm chứng: Tiện ích `safe_file_store.py` đọc/ghi atomic có tự sao lưu `.bak` và kiểm chứng khi mô phỏng mất điện

**Tags:** #k1_core_library #day31 #pathlib #file_io #atomic_write

---

## Day 32 — Đọc/Ghi Dữ Liệu Cấu Trúc: `json`, `csv`, `tomllib` & YAML
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Ngoại lệ, File I/O, Định dạng dữ liệu & Thư viện chuẩn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý chuẩn tiếng Việt (`ensure_ascii=False`), CSV có dấu phẩy trong ngoặc kép và đọc `pyproject.toml` bằng `tomllib`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Xử Lý Ngoại Lệ: `try/except/else/finally`, Custom Exception & `ExceptionGroup`): Tạo hệ phân cấp lỗi riêng cho ứng dụng, bắt nhiều lỗi song song bằng `except*` (Python 3.11+).; Day 31 (File I/O Hiện Đại Với `pathlib.Path` & Ghi Tệp An Toàn (Atomic Write)): Đọc/ghi văn bản UTF-8, nhị phân, duyệt cây thư mục và ghi qua file tạm + `os.replace` chống mất dữ l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Biểu Thức Chính Quy (`re`): Nhóm Bắt, Lookahead & Tránh ReDoS (Viết regex dễ đọc với `re.VERBOSE`, trích xuất email/ngày/mã đơn hàng và phòng chống lỗi treo ReDoS.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `data_migrator.py` chuyển đổi 2 chiều CSV ↔ JSON ↔ TOML kèm xác thực cột bắt buộc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `data_migrator.py` chuyển đổi 2 chiều CSV ↔ JSON ↔ TOML kèm xác thực cột bắt buộc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý chuẩn tiếng Việt (`ensure_ascii=False`), CSV có dấu phẩy trong ngoặc kép và đọc `pyp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đọc/Ghi Dữ Liệu Cấu Trúc: `json`, `csv`, `tomllib` & YAML
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý chuẩn tiếng Việt (`ensure_ascii=False`), CSV có dấu phẩy trong ngoặc kép và đọc `pyproject.toml` bằng `tomllib`.
- Bài 2: Triển khai & kiểm chứng Công cụ `data_migrator.py` chuyển đổi 2 chiều CSV ↔ JSON ↔ TOML kèm xác thực cột bắt buộc
- Sản phẩm đầu ra kiểm chứng: Công cụ `data_migrator.py` chuyển đổi 2 chiều CSV ↔ JSON ↔ TOML kèm xác thực cột bắt buộc

**Tags:** #k1_core_library #day32 #json #csv #tomllib #yaml

---

## Day 33 — Biểu Thức Chính Quy (`re`): Nhóm Bắt, Lookahead & Tránh ReDoS
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Ngoại lệ, File I/O, Định dạng dữ liệu & Thư viện chuẩn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết regex dễ đọc với `re.VERBOSE`, trích xuất email/ngày/mã đơn hàng và phòng chống lỗi treo ReDoS.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Xử Lý Ngoại Lệ: `try/except/else/finally`, Custom Exception & `ExceptionGroup`): Tạo hệ phân cấp lỗi riêng cho ứng dụng, bắt nhiều lỗi song song bằng `except*` (Python 3.11+).; Day 31 (File I/O Hiện Đại Với `pathlib.Path` & Ghi Tệp An Toàn (Atomic Write)): Đọc/ghi văn bản UTF-8, nhị phân, duyệt cây thư mục và ghi qua file tạm + `os.replace` chống mất dữ l; Day 32 (Đọc/Ghi Dữ Liệu Cấu Trúc: `json`, `csv`, `tomllib` & YAML): Xử lý chuẩn tiếng Việt (`ensure_ascii=False`), CSV có dấu phẩy trong ngoặc kép và đọc `pyproject.tom
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Ngày Giờ & Múi Giờ Chuẩn Với `datetime` & `zoneinfo` (ISO-8601) (Phân biệt naive vs aware datetime, lưu trữ UTC và hiển thị đúng giờ Việt Nam (`Asia/Ho_Chi_Minh`).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ trích xuất `invoice_regex_parser.py` đọc số hóa đơn, ngày và số tiền từ văn bản thô kèm 10 test case
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ trích xuất `invoice_regex_parser.py` đọc số hóa đơn, ngày và số tiền từ văn bản thô kèm 10 test case; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết regex dễ đọc với `re.VERBOSE`, trích xuất email/ngày/mã đơn hàng và phòng chống lỗi t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biểu Thức Chính Quy (`re`): Nhóm Bắt, Lookahead & Tránh ReDoS
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết regex dễ đọc với `re.VERBOSE`, trích xuất email/ngày/mã đơn hàng và phòng chống lỗi treo ReDoS.
- Bài 2: Triển khai & kiểm chứng Bộ trích xuất `invoice_regex_parser.py` đọc số hóa đơn, ngày và số tiền từ văn bản thô kèm 10 test case
- Sản phẩm đầu ra kiểm chứng: Bộ trích xuất `invoice_regex_parser.py` đọc số hóa đơn, ngày và số tiền từ văn bản thô kèm 10 test case

**Tags:** #k1_core_library #day33 #regex #parsing #redos

---

## Day 34 — Ngày Giờ & Múi Giờ Chuẩn Với `datetime` & `zoneinfo` (ISO-8601)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Ngoại lệ, File I/O, Định dạng dữ liệu & Thư viện chuẩn | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt naive vs aware datetime, lưu trữ UTC và hiển thị đúng giờ Việt Nam (`Asia/Ho_Chi_Minh`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Xử Lý Ngoại Lệ: `try/except/else/finally`, Custom Exception & `ExceptionGroup`): Tạo hệ phân cấp lỗi riêng cho ứng dụng, bắt nhiều lỗi song song bằng `except*` (Python 3.11+).; Day 31 (File I/O Hiện Đại Với `pathlib.Path` & Ghi Tệp An Toàn (Atomic Write)): Đọc/ghi văn bản UTF-8, nhị phân, duyệt cây thư mục và ghi qua file tạm + `os.replace` chống mất dữ l; Day 32 (Đọc/Ghi Dữ Liệu Cấu Trúc: `json`, `csv`, `tomllib` & YAML): Xử lý chuẩn tiếng Việt (`ensure_ascii=False`), CSV có dấu phẩy trong ngoặc kép và đọc `pyproject.tom; Day 33 (Biểu Thức Chính Quy (`re`): Nhóm Bắt, Lookahead & Tránh ReDoS): Viết regex dễ đọc với `re.VERBOSE`, trích xuất email/ngày/mã đơn hàng và phòng chống lỗi treo ReDoS.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Thư Viện Chuẩn Nâng Cao: `itertools`, `bisect`, `shutil` & `logging` (Tạo tổ hợp/chỉnh hợp/nhóm lười (`groupby`, `batched`), tìm kiếm nhị phân `bisect` và cấu hình log chuẩn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình lập lịch `meeting_scheduler.py` quy đổi lịch họp giữa 4 múi giờ và tính hạn chót làm việc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình lập lịch `meeting_scheduler.py` quy đổi lịch họp giữa 4 múi giờ và tính hạn chót làm việc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt naive vs aware datetime, lưu trữ UTC và hiển thị đúng giờ Việt Nam (`Asia/Ho_Chi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ngày Giờ & Múi Giờ Chuẩn Với `datetime` & `zoneinfo` (ISO-8601)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt naive vs aware datetime, lưu trữ UTC và hiển thị đúng giờ Việt Nam (`Asia/Ho_Chi_Minh`).
- Bài 2: Triển khai & kiểm chứng Trình lập lịch `meeting_scheduler.py` quy đổi lịch họp giữa 4 múi giờ và tính hạn chót làm việc
- Sản phẩm đầu ra kiểm chứng: Trình lập lịch `meeting_scheduler.py` quy đổi lịch họp giữa 4 múi giờ và tính hạn chót làm việc

**Tags:** #k1_core_library #day34 #datetime #zoneinfo #timezone

---

## Day 35 — Thư Viện Chuẩn Nâng Cao: `itertools`, `bisect`, `shutil` & `logging`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Ngoại lệ, File I/O, Định dạng dữ liệu & Thư viện chuẩn | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo tổ hợp/chỉnh hợp/nhóm lười (`groupby`, `batched`), tìm kiếm nhị phân `bisect` và cấu hình log chuẩn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (File I/O Hiện Đại Với `pathlib.Path` & Ghi Tệp An Toàn (Atomic Write)): Đọc/ghi văn bản UTF-8, nhị phân, duyệt cây thư mục và ghi qua file tạm + `os.replace` chống mất dữ l; Day 32 (Đọc/Ghi Dữ Liệu Cấu Trúc: `json`, `csv`, `tomllib` & YAML): Xử lý chuẩn tiếng Việt (`ensure_ascii=False`), CSV có dấu phẩy trong ngoặc kép và đọc `pyproject.tom; Day 33 (Biểu Thức Chính Quy (`re`): Nhóm Bắt, Lookahead & Tránh ReDoS): Viết regex dễ đọc với `re.VERBOSE`, trích xuất email/ngày/mã đơn hàng và phòng chống lỗi treo ReDoS.; Day 34 (Ngày Giờ & Múi Giờ Chuẩn Với `datetime` & `zoneinfo` (ISO-8601)): Phân biệt naive vs aware datetime, lưu trữ UTC và hiển thị đúng giờ Việt Nam (`Asia/Ho_Chi_Minh`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Tổ Chức Module/Package, `__all__` & Explicit `lazy import` (PEP 810) (Thiết kế cấu trúc thư mục `src/`, tránh vòng lặp import và giảm thời gian khởi động CLI nhờ lazy import.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `file_organizer_cli.py` tự phân loại tệp theo ngày/đuôi có ghi log xoay vòng `RotatingFileHandler`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `file_organizer_cli.py` tự phân loại tệp theo ngày/đuôi có ghi log xoay vòng `RotatingFileHandler`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo tổ hợp/chỉnh hợp/nhóm lười (`groupby`, `batched`), tìm kiếm nhị phân `bisect` và cấu h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thư Viện Chuẩn Nâng Cao: `itertools`, `bisect`, `shutil` & `logging`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo tổ hợp/chỉnh hợp/nhóm lười (`groupby`, `batched`), tìm kiếm nhị phân `bisect` và cấu hình log chuẩn.
- Bài 2: Triển khai & kiểm chứng Script `file_organizer_cli.py` tự phân loại tệp theo ngày/đuôi có ghi log xoay vòng `RotatingFileHandler`
- Sản phẩm đầu ra kiểm chứng: Script `file_organizer_cli.py` tự phân loại tệp theo ngày/đuôi có ghi log xoay vòng `RotatingFileHandler`

**Tags:** #k1_core_library #day35 #itertools #logging #shutil

---

## Day 36 — Tổ Chức Module/Package, `__all__` & Explicit `lazy import` (PEP 810)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Ngoại lệ, File I/O, Định dạng dữ liệu & Thư viện chuẩn | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế cấu trúc thư mục `src/`, tránh vòng lặp import và giảm thời gian khởi động CLI nhờ lazy import.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 32 (Đọc/Ghi Dữ Liệu Cấu Trúc: `json`, `csv`, `tomllib` & YAML): Xử lý chuẩn tiếng Việt (`ensure_ascii=False`), CSV có dấu phẩy trong ngoặc kép và đọc `pyproject.tom; Day 33 (Biểu Thức Chính Quy (`re`): Nhóm Bắt, Lookahead & Tránh ReDoS): Viết regex dễ đọc với `re.VERBOSE`, trích xuất email/ngày/mã đơn hàng và phòng chống lỗi treo ReDoS.; Day 34 (Ngày Giờ & Múi Giờ Chuẩn Với `datetime` & `zoneinfo` (ISO-8601)): Phân biệt naive vs aware datetime, lưu trữ UTC và hiển thị đúng giờ Việt Nam (`Asia/Ho_Chi_Minh`).; Day 35 (Thư Viện Chuẩn Nâng Cao: `itertools`, `bisect`, `shutil` & `logging`): Tạo tổ hợp/chỉnh hợp/nhóm lười (`groupby`, `batched`), tìm kiếm nhị phân `bisect` và cấu hình log ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Ôn Tập Tích Lũy Chương 2: Mini-App Quản Lý Chi Tiêu CLI (Kết nối toàn bộ kiểu dữ liệu, `Decimal`, `pathlib`, JSON/CSV, `match/case`, `logging` vào 1 dự án hoàn chỉnh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tái cấu trúc 1 script đơn thành package `budget_pkg` 4 module có điểm vào `python -m budget_pkg`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tái cấu trúc 1 script đơn thành package `budget_pkg` 4 module có điểm vào `python -m budget_pkg`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế cấu trúc thư mục `src/`, tránh vòng lặp import và giảm thời gian khởi động CLI nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tổ Chức Module/Package, `__all__` & Explicit `lazy import` (PEP 810)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế cấu trúc thư mục `src/`, tránh vòng lặp import và giảm thời gian khởi động CLI nhờ lazy import.
- Bài 2: Triển khai & kiểm chứng Tái cấu trúc 1 script đơn thành package `budget_pkg` 4 module có điểm vào `python -m budget_pkg`
- Sản phẩm đầu ra kiểm chứng: Tái cấu trúc 1 script đơn thành package `budget_pkg` 4 module có điểm vào `python -m budget_pkg`

**Tags:** #k1_core_library #day36 #modules #packages #lazy_import #pep810

---

## Day 37 — Ôn Tập Tích Lũy Chương 2: Mini-App Quản Lý Chi Tiêu CLI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi | Unit: Ngoại lệ, File I/O, Định dạng dữ liệu & Thư viện chuẩn | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối toàn bộ kiểu dữ liệu, `Decimal`, `pathlib`, JSON/CSV, `match/case`, `logging` vào 1 dự án hoàn chỉnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Biểu Thức Chính Quy (`re`): Nhóm Bắt, Lookahead & Tránh ReDoS): Viết regex dễ đọc với `re.VERBOSE`, trích xuất email/ngày/mã đơn hàng và phòng chống lỗi treo ReDoS.; Day 34 (Ngày Giờ & Múi Giờ Chuẩn Với `datetime` & `zoneinfo` (ISO-8601)): Phân biệt naive vs aware datetime, lưu trữ UTC và hiển thị đúng giờ Việt Nam (`Asia/Ho_Chi_Minh`).; Day 35 (Thư Viện Chuẩn Nâng Cao: `itertools`, `bisect`, `shutil` & `logging`): Tạo tổ hợp/chỉnh hợp/nhóm lười (`groupby`, `batched`), tìm kiếm nhị phân `bisect` và cấu hình log ch; Day 36 (Tổ Chức Module/Package, `__all__` & Explicit `lazy import` (PEP 810)): Thiết kế cấu trúc thư mục `src/`, tránh vòng lặp import và giảm thời gian khởi động CLI nhờ lazy imp
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng CLI `expense_tracker_cli` đầy đủ thêm/sửa/xóa/lọc/thống kê tháng + 15 câu hỏi tự kiểm định kèm đáp án
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng CLI `expense_tracker_cli` đầy đủ thêm/sửa/xóa/lọc/thống kê tháng + 15 câu hỏi tự kiểm định kèm đáp án; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết nối toàn bộ kiểu dữ liệu, `Decimal`, `pathlib`, JSON/CSV, `match/case`, `logging` vào
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Mini-App Quản Lý Chi Tiêu CLI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối toàn bộ kiểu dữ liệu, `Decimal`, `pathlib`, JSON/CSV, `match/case`, `logging` vào 1 dự án hoàn chỉnh.
- Bài 2: Triển khai & kiểm chứng Ứng dụng CLI `expense_tracker_cli` đầy đủ thêm/sửa/xóa/lọc/thống kê tháng + 15 câu hỏi tự kiểm định kèm đáp án
- Sản phẩm đầu ra kiểm chứng: Ứng dụng CLI `expense_tracker_cli` đầy đủ thêm/sửa/xóa/lọc/thống kê tháng + 15 câu hỏi tự kiểm định kèm đáp án

**Tags:** #k1_core_library #day37 #review #cli_project #python_basics

---

# Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python

## Day 38 — Độ Phức Tạp Thời Gian & Bộ Nhớ (Big-O) Qua Đo Thực Nghiệm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Độ phức tạp Big-O & Cấu trúc tuyến tính | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt $O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$ và dùng `timeit` kiểm chứng thực tế.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Kỹ Thuật Hai Con Trỏ (Two Pointers) & Cửa Sổ Trượt (Sliding Window) (Biến bài toán dãy con từ $O(n^2)$ về $O(n)$ trên mảng và chuỗi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `bigo_bench.py` đo thời gian thực thi 5 thuật toán trên kích thước $10^2 \rightarrow 10^5$ và in bảng tăng trưởng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `bigo_bench.py` đo thời gian thực thi 5 thuật toán trên kích thước $10^2 \rightarrow 10^5$ và in bảng tăng trưởng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt $O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$ và dùng `timeit` kiểm chứng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Độ Phức Tạp Thời Gian & Bộ Nhớ (Big-O) Qua Đo Thực Nghiệm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt $O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$ và dùng `timeit` kiểm chứng thực tế.
- Bài 2: Triển khai & kiểm chứng Script `bigo_bench.py` đo thời gian thực thi 5 thuật toán trên kích thước $10^2 \rightarrow 10^5$ và in bảng tăng trưởng
- Sản phẩm đầu ra kiểm chứng: Script `bigo_bench.py` đo thời gian thực thi 5 thuật toán trên kích thước $10^2 \rightarrow 10^5$ và in bảng tăng trưởng

**Tags:** #k1_core_library #day38 #bigo #complexity #benchmark

---

## Day 39 — Kỹ Thuật Hai Con Trỏ (Two Pointers) & Cửa Sổ Trượt (Sliding Window)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Độ phức tạp Big-O & Cấu trúc tuyến tính | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến bài toán dãy con từ $O(n^2)$ về $O(n)$ trên mảng và chuỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 38 (Độ Phức Tạp Thời Gian & Bộ Nhớ (Big-O) Qua Đo Thực Nghiệm): Phân biệt $O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$ và dùng `timeit` kiểm chứng thực tế.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Tự Code Singly & Doubly Linked List + LRU Cache Căn Bản (Thao tác con trỏ `next`/`prev`, đảo ngược danh sách tại chỗ và hiểu cách xây dựng LRU Cache $O(1)$.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `window_algorithms.py` giải 4 bài toán thực tế: tổng cặp mục tiêu, chuỗi con không lặp dài nhất, trung bình trượt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `window_algorithms.py` giải 4 bài toán thực tế: tổng cặp mục tiêu, chuỗi con không lặp dài nhất, trung bình trượt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biến bài toán dãy con từ $O(n^2)$ về $O(n)$ trên mảng và chuỗi.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kỹ Thuật Hai Con Trỏ (Two Pointers) & Cửa Sổ Trượt (Sliding Window)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến bài toán dãy con từ $O(n^2)$ về $O(n)$ trên mảng và chuỗi.
- Bài 2: Triển khai & kiểm chứng Module `window_algorithms.py` giải 4 bài toán thực tế: tổng cặp mục tiêu, chuỗi con không lặp dài nhất, trung bình trượt
- Sản phẩm đầu ra kiểm chứng: Module `window_algorithms.py` giải 4 bài toán thực tế: tổng cặp mục tiêu, chuỗi con không lặp dài nhất, trung bình trượt

**Tags:** #k1_core_library #day39 #two_pointers #sliding_window #arrays

---

## Day 40 — Tự Code Singly & Doubly Linked List + LRU Cache Căn Bản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Độ phức tạp Big-O & Cấu trúc tuyến tính | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thao tác con trỏ `next`/`prev`, đảo ngược danh sách tại chỗ và hiểu cách xây dựng LRU Cache $O(1)$.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 38 (Độ Phức Tạp Thời Gian & Bộ Nhớ (Big-O) Qua Đo Thực Nghiệm): Phân biệt $O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$ và dùng `timeit` kiểm chứng thực tế.; Day 39 (Kỹ Thuật Hai Con Trỏ (Two Pointers) & Cửa Sổ Trượt (Sliding Window)): Biến bài toán dãy con từ $O(n^2)$ về $O(n)$ trên mảng và chuỗi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Stack & Monotonic Stack Trong Kiểm Tra Cú Pháp & Biểu Thức (Ứng dụng ngăn xếp cho kiểm tra ngoặc lồng nhau, tính biểu thức hậu tố (RPN) và bài toán phần tử lớn hơn kế tiếp.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_lru_cache.py` tự cài đặt Doubly Linked List + Hash Map khớp kết quả `functools.lru_cache`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_lru_cache.py` tự cài đặt Doubly Linked List + Hash Map khớp kết quả `functools.lru_cache`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thao tác con trỏ `next`/`prev`, đảo ngược danh sách tại chỗ và hiểu cách xây dựng LRU Cach
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Singly & Doubly Linked List + LRU Cache Căn Bản
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thao tác con trỏ `next`/`prev`, đảo ngược danh sách tại chỗ và hiểu cách xây dựng LRU Cache $O(1)$.
- Bài 2: Triển khai & kiểm chứng Module `my_lru_cache.py` tự cài đặt Doubly Linked List + Hash Map khớp kết quả `functools.lru_cache`
- Sản phẩm đầu ra kiểm chứng: Module `my_lru_cache.py` tự cài đặt Doubly Linked List + Hash Map khớp kết quả `functools.lru_cache`

**Tags:** #k1_core_library #day40 #linked_list #lru_cache #pointers

---

## Day 41 — Stack & Monotonic Stack Trong Kiểm Tra Cú Pháp & Biểu Thức
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Độ phức tạp Big-O & Cấu trúc tuyến tính | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ứng dụng ngăn xếp cho kiểm tra ngoặc lồng nhau, tính biểu thức hậu tố (RPN) và bài toán phần tử lớn hơn kế tiếp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 38 (Độ Phức Tạp Thời Gian & Bộ Nhớ (Big-O) Qua Đo Thực Nghiệm): Phân biệt $O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$ và dùng `timeit` kiểm chứng thực tế.; Day 39 (Kỹ Thuật Hai Con Trỏ (Two Pointers) & Cửa Sổ Trượt (Sliding Window)): Biến bài toán dãy con từ $O(n^2)$ về $O(n)$ trên mảng và chuỗi.; Day 40 (Tự Code Singly & Doubly Linked List + LRU Cache Căn Bản): Thao tác con trỏ `next`/`prev`, đảo ngược danh sách tại chỗ và hiểu cách xây dựng LRU Cache $O(1)$.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Queue, Priority Queue & Tự Cài Đặt Binary Heap (`heapq`) (Cơ chế sàng lên/sàng xuống (`sift_up`/`sift_down`) của min-heap và bài toán gộp K luồng đã sắp xếp.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ tính toán `rpn_calculator.py` chuyển biểu thức trung tố sang hậu tố (Shunting-Yard) và tính giá trị chính xác
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ tính toán `rpn_calculator.py` chuyển biểu thức trung tố sang hậu tố (Shunting-Yard) và tính giá trị chính xác; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ứng dụng ngăn xếp cho kiểm tra ngoặc lồng nhau, tính biểu thức hậu tố (RPN) và bài toán ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Stack & Monotonic Stack Trong Kiểm Tra Cú Pháp & Biểu Thức
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ứng dụng ngăn xếp cho kiểm tra ngoặc lồng nhau, tính biểu thức hậu tố (RPN) và bài toán phần tử lớn hơn kế tiếp.
- Bài 2: Triển khai & kiểm chứng Bộ tính toán `rpn_calculator.py` chuyển biểu thức trung tố sang hậu tố (Shunting-Yard) và tính giá trị chính xác
- Sản phẩm đầu ra kiểm chứng: Bộ tính toán `rpn_calculator.py` chuyển biểu thức trung tố sang hậu tố (Shunting-Yard) và tính giá trị chính xác

**Tags:** #k1_core_library #day41 #stack #monotonic_stack #rpn

---

## Day 42 — Queue, Priority Queue & Tự Cài Đặt Binary Heap (`heapq`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Độ phức tạp Big-O & Cấu trúc tuyến tính | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cơ chế sàng lên/sàng xuống (`sift_up`/`sift_down`) của min-heap và bài toán gộp K luồng đã sắp xếp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 38 (Độ Phức Tạp Thời Gian & Bộ Nhớ (Big-O) Qua Đo Thực Nghiệm): Phân biệt $O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$ và dùng `timeit` kiểm chứng thực tế.; Day 39 (Kỹ Thuật Hai Con Trỏ (Two Pointers) & Cửa Sổ Trượt (Sliding Window)): Biến bài toán dãy con từ $O(n^2)$ về $O(n)$ trên mảng và chuỗi.; Day 40 (Tự Code Singly & Doubly Linked List + LRU Cache Căn Bản): Thao tác con trỏ `next`/`prev`, đảo ngược danh sách tại chỗ và hiểu cách xây dựng LRU Cache $O(1)$.; Day 41 (Stack & Monotonic Stack Trong Kiểm Tra Cú Pháp & Biểu Thức): Ứng dụng ngăn xếp cho kiểm tra ngoặc lồng nhau, tính biểu thức hậu tố (RPN) và bài toán phần tử lớn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Tự Code Hash Table Từ Con Số 0: Hàm Băm, Xử Lý Đụng Độ & Resizing (Cài đặt Separate Chaining và Open Addressing, hệ số tải (load factor) và tái băm (rehash).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `task_scheduler_heap.py` tự cài `MinHeap` từ mảng Python và lập lịch công việc theo độ ưu tiên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `task_scheduler_heap.py` tự cài `MinHeap` từ mảng Python và lập lịch công việc theo độ ưu tiên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cơ chế sàng lên/sàng xuống (`sift_up`/`sift_down`) của min-heap và bài toán gộp K luồng đã
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Queue, Priority Queue & Tự Cài Đặt Binary Heap (`heapq`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế sàng lên/sàng xuống (`sift_up`/`sift_down`) của min-heap và bài toán gộp K luồng đã sắp xếp.
- Bài 2: Triển khai & kiểm chứng Module `task_scheduler_heap.py` tự cài `MinHeap` từ mảng Python và lập lịch công việc theo độ ưu tiên
- Sản phẩm đầu ra kiểm chứng: Module `task_scheduler_heap.py` tự cài `MinHeap` từ mảng Python và lập lịch công việc theo độ ưu tiên

**Tags:** #k1_core_library #day42 #heap #priority_queue #heapq

---

## Day 43 — Tự Code Hash Table Từ Con Số 0: Hàm Băm, Xử Lý Đụng Độ & Resizing
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Độ phức tạp Big-O & Cấu trúc tuyến tính | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài đặt Separate Chaining và Open Addressing, hệ số tải (load factor) và tái băm (rehash).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (Kỹ Thuật Hai Con Trỏ (Two Pointers) & Cửa Sổ Trượt (Sliding Window)): Biến bài toán dãy con từ $O(n^2)$ về $O(n)$ trên mảng và chuỗi.; Day 40 (Tự Code Singly & Doubly Linked List + LRU Cache Căn Bản): Thao tác con trỏ `next`/`prev`, đảo ngược danh sách tại chỗ và hiểu cách xây dựng LRU Cache $O(1)$.; Day 41 (Stack & Monotonic Stack Trong Kiểm Tra Cú Pháp & Biểu Thức): Ứng dụng ngăn xếp cho kiểm tra ngoặc lồng nhau, tính biểu thức hậu tố (RPN) và bài toán phần tử lớn ; Day 42 (Queue, Priority Queue & Tự Cài Đặt Binary Heap (`heapq`)): Cơ chế sàng lên/sàng xuống (`sift_up`/`sift_down`) của min-heap và bài toán gộp K luồng đã sắp xếp.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `my_hashmap.py` hỗ trợ `set/get/delete/len` vượt qua 12 unit test va chạm băm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `my_hashmap.py` hỗ trợ `set/get/delete/len` vượt qua 12 unit test va chạm băm; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài đặt Separate Chaining và Open Addressing, hệ số tải (load factor) và tái băm (rehash).
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Code Hash Table Từ Con Số 0: Hàm Băm, Xử Lý Đụng Độ & Resizing
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài đặt Separate Chaining và Open Addressing, hệ số tải (load factor) và tái băm (rehash).
- Bài 2: Triển khai & kiểm chứng Module `my_hashmap.py` hỗ trợ `set/get/delete/len` vượt qua 12 unit test va chạm băm
- Sản phẩm đầu ra kiểm chứng: Module `my_hashmap.py` hỗ trợ `set/get/delete/len` vượt qua 12 unit test va chạm băm

**Tags:** #k1_core_library #day43 #hash_table #collision #rehashing

---

## Day 44 — Đệ Quy, Call Stack & Quay Lui (Backtracking) Giải Bài Toán Tổ Hợp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Đệ quy, Chia để trị, Sắp xếp & Tìm kiếm | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xác định điều kiện dừng, cắt nhánh (pruning) và giải Sudoku / N-Queens / sinh tổ hợp hợp lệ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Tìm Kiếm Nhị Phân Trên Mảng & Tìm Kiếm Trên Không Gian Đáp Án (Mẫu vòng lặp `lo < hi` không lặp vô hạn và ứng dụng tìm kiếm nhị phân cho bài toán phân bổ tài nguyên.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `sudoku_solver.py` giải bảng Sudoku 9×9 bằng Backtracking có cắt tỉa tập ứng viên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `sudoku_solver.py` giải bảng Sudoku 9×9 bằng Backtracking có cắt tỉa tập ứng viên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xác định điều kiện dừng, cắt nhánh (pruning) và giải Sudoku / N-Queens / sinh tổ hợp hợp l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đệ Quy, Call Stack & Quay Lui (Backtracking) Giải Bài Toán Tổ Hợp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định điều kiện dừng, cắt nhánh (pruning) và giải Sudoku / N-Queens / sinh tổ hợp hợp lệ.
- Bài 2: Triển khai & kiểm chứng Module `sudoku_solver.py` giải bảng Sudoku 9×9 bằng Backtracking có cắt tỉa tập ứng viên
- Sản phẩm đầu ra kiểm chứng: Module `sudoku_solver.py` giải bảng Sudoku 9×9 bằng Backtracking có cắt tỉa tập ứng viên

**Tags:** #k1_core_library #day44 #recursion #backtracking #pruning

---

## Day 45 — Tìm Kiếm Nhị Phân Trên Mảng & Tìm Kiếm Trên Không Gian Đáp Án
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Đệ quy, Chia để trị, Sắp xếp & Tìm kiếm | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mẫu vòng lặp `lo < hi` không lặp vô hạn và ứng dụng tìm kiếm nhị phân cho bài toán phân bổ tài nguyên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Đệ Quy, Call Stack & Quay Lui (Backtracking) Giải Bài Toán Tổ Hợp): Xác định điều kiện dừng, cắt nhánh (pruning) và giải Sudoku / N-Queens / sinh tổ hợp hợp lệ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Merge Sort, Quick Sort & Bản Chất Thuật Toán Timsort Của Python (So sánh tính ổn định (stability), trường hợp xấu nhất của Quick Sort và vì sao Timsort cực nhanh trên dữ liệu thực.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `binary_search_kit.py` cài `lower_bound`, `upper_bound` và bài toán tối ưu dung lượng tải theo ngày
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `binary_search_kit.py` cài `lower_bound`, `upper_bound` và bài toán tối ưu dung lượng tải theo ngày; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mẫu vòng lặp `lo < hi` không lặp vô hạn và ứng dụng tìm kiếm nhị phân cho bài toán phân bổ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tìm Kiếm Nhị Phân Trên Mảng & Tìm Kiếm Trên Không Gian Đáp Án
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mẫu vòng lặp `lo < hi` không lặp vô hạn và ứng dụng tìm kiếm nhị phân cho bài toán phân bổ tài nguyên.
- Bài 2: Triển khai & kiểm chứng Module `binary_search_kit.py` cài `lower_bound`, `upper_bound` và bài toán tối ưu dung lượng tải theo ngày
- Sản phẩm đầu ra kiểm chứng: Module `binary_search_kit.py` cài `lower_bound`, `upper_bound` và bài toán tối ưu dung lượng tải theo ngày

**Tags:** #k1_core_library #day45 #binary_search #bisect #optimization

---

## Day 46 — Merge Sort, Quick Sort & Bản Chất Thuật Toán Timsort Của Python
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Đệ quy, Chia để trị, Sắp xếp & Tìm kiếm | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh tính ổn định (stability), trường hợp xấu nhất của Quick Sort và vì sao Timsort cực nhanh trên dữ liệu thực.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Đệ Quy, Call Stack & Quay Lui (Backtracking) Giải Bài Toán Tổ Hợp): Xác định điều kiện dừng, cắt nhánh (pruning) và giải Sudoku / N-Queens / sinh tổ hợp hợp lệ.; Day 45 (Tìm Kiếm Nhị Phân Trên Mảng & Tìm Kiếm Trên Không Gian Đáp Án): Mẫu vòng lặp `lo < hi` không lặp vô hạn và ứng dụng tìm kiếm nhị phân cho bài toán phân bổ tài nguyê
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Thao Tác Bit (Bitmask) Cho Cờ Quyền Hạn & Tập Con Nhỏ (Dùng `&`, `|`, `^`, `<<`, `>>` để biểu diễn tập quyền (RBAC flags) và bài toán XOR tìm phần tử đơn lẻ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `sort_lab.py` tự cài Merge Sort + Quick Sort 3-way và đo tốc độ đối chiếu `list.sort()`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `sort_lab.py` tự cài Merge Sort + Quick Sort 3-way và đo tốc độ đối chiếu `list.sort()`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh tính ổn định (stability), trường hợp xấu nhất của Quick Sort và vì sao Timsort cực
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Merge Sort, Quick Sort & Bản Chất Thuật Toán Timsort Của Python
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh tính ổn định (stability), trường hợp xấu nhất của Quick Sort và vì sao Timsort cực nhanh trên dữ liệu thực.
- Bài 2: Triển khai & kiểm chứng Script `sort_lab.py` tự cài Merge Sort + Quick Sort 3-way và đo tốc độ đối chiếu `list.sort()`
- Sản phẩm đầu ra kiểm chứng: Script `sort_lab.py` tự cài Merge Sort + Quick Sort 3-way và đo tốc độ đối chiếu `list.sort()`

**Tags:** #k1_core_library #day46 #sorting #mergesort #quicksort #timsort

---

## Day 47 — Thao Tác Bit (Bitmask) Cho Cờ Quyền Hạn & Tập Con Nhỏ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Đệ quy, Chia để trị, Sắp xếp & Tìm kiếm | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng `&`, `|`, `^`, `<<`, `>>` để biểu diễn tập quyền (RBAC flags) và bài toán XOR tìm phần tử đơn lẻ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Đệ Quy, Call Stack & Quay Lui (Backtracking) Giải Bài Toán Tổ Hợp): Xác định điều kiện dừng, cắt nhánh (pruning) và giải Sudoku / N-Queens / sinh tổ hợp hợp lệ.; Day 45 (Tìm Kiếm Nhị Phân Trên Mảng & Tìm Kiếm Trên Không Gian Đáp Án): Mẫu vòng lặp `lo < hi` không lặp vô hạn và ứng dụng tìm kiếm nhị phân cho bài toán phân bổ tài nguyê; Day 46 (Merge Sort, Quick Sort & Bản Chất Thuật Toán Timsort Của Python): So sánh tính ổn định (stability), trường hợp xấu nhất của Quick Sort và vì sao Timsort cực nhanh trê
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `permission_bitmask.py` quản lý tổ hợp quyền đọc/ghi/thực thi/quản trị gọn trong 1 số nguyên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `permission_bitmask.py` quản lý tổ hợp quyền đọc/ghi/thực thi/quản trị gọn trong 1 số nguyên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng `&`, `|`, `^`, `<<`, `>>` để biểu diễn tập quyền (RBAC flags) và bài toán XOR tìm phầ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thao Tác Bit (Bitmask) Cho Cờ Quyền Hạn & Tập Con Nhỏ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `&`, `|`, `^`, `<<`, `>>` để biểu diễn tập quyền (RBAC flags) và bài toán XOR tìm phần tử đơn lẻ.
- Bài 2: Triển khai & kiểm chứng Module `permission_bitmask.py` quản lý tổ hợp quyền đọc/ghi/thực thi/quản trị gọn trong 1 số nguyên
- Sản phẩm đầu ra kiểm chứng: Module `permission_bitmask.py` quản lý tổ hợp quyền đọc/ghi/thực thi/quản trị gọn trong 1 số nguyên

**Tags:** #k1_core_library #day47 #bitmask #bitwise #xor

---

## Day 48 — Cây Nhị Phân, Duyệt DFS/BFS & Binary Search Tree (BST)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Duyệt tiền/trung/hậu thứ tự (đệ quy + lặp không đệ quy), duyệt theo tầng và chèn/xóa nút BST.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Cây Tiền Tố (Trie) Xây Bộ Gợi Ý Tìm Kiếm Từ Khóa Tức Thì (Lưu trữ và tra cứu tiền tố trong $O(L)$ bất kể số lượng từ điển.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `bst_index.py` cài BST hỗ trợ chèn, xóa, tìm phạm vi `[min_k, max_k]` và kiểm tra hợp lệ BST
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `bst_index.py` cài BST hỗ trợ chèn, xóa, tìm phạm vi `[min_k, max_k]` và kiểm tra hợp lệ BST; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Duyệt tiền/trung/hậu thứ tự (đệ quy + lặp không đệ quy), duyệt theo tầng và chèn/xóa nút B
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cây Nhị Phân, Duyệt DFS/BFS & Binary Search Tree (BST)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Duyệt tiền/trung/hậu thứ tự (đệ quy + lặp không đệ quy), duyệt theo tầng và chèn/xóa nút BST.
- Bài 2: Triển khai & kiểm chứng Module `bst_index.py` cài BST hỗ trợ chèn, xóa, tìm phạm vi `[min_k, max_k]` và kiểm tra hợp lệ BST
- Sản phẩm đầu ra kiểm chứng: Module `bst_index.py` cài BST hỗ trợ chèn, xóa, tìm phạm vi `[min_k, max_k]` và kiểm tra hợp lệ BST

**Tags:** #k1_core_library #day48 #binary_tree #bst #dfs #bfs

---

## Day 49 — Cây Tiền Tố (Trie) Xây Bộ Gợi Ý Tìm Kiếm Từ Khóa Tức Thì
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lưu trữ và tra cứu tiền tố trong $O(L)$ bất kể số lượng từ điển.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Cây Nhị Phân, Duyệt DFS/BFS & Binary Search Tree (BST)): Duyệt tiền/trung/hậu thứ tự (đệ quy + lặp không đệ quy), duyệt theo tầng và chèn/xóa nút BST.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Biểu Diễn Đồ Thị (Adjacency List), BFS Tìm Đường Ngắn Nhất & Thành Phần Liên Thông (Mô hình hóa mạng xã hội/bản đồ bằng dict danh sách kề, phát hiện chu trình đồ thị vô hướng/có hướng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Engine `prefix_autocomplete.py` gợi ý top-5 từ tiếng Việt/Anh theo tần suất gõ trong < 1ms
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Engine `prefix_autocomplete.py` gợi ý top-5 từ tiếng Việt/Anh theo tần suất gõ trong < 1ms; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Lưu trữ và tra cứu tiền tố trong $O(L)$ bất kể số lượng từ điển.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cây Tiền Tố (Trie) Xây Bộ Gợi Ý Tìm Kiếm Từ Khóa Tức Thì
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu trữ và tra cứu tiền tố trong $O(L)$ bất kể số lượng từ điển.
- Bài 2: Triển khai & kiểm chứng Engine `prefix_autocomplete.py` gợi ý top-5 từ tiếng Việt/Anh theo tần suất gõ trong < 1ms
- Sản phẩm đầu ra kiểm chứng: Engine `prefix_autocomplete.py` gợi ý top-5 từ tiếng Việt/Anh theo tần suất gõ trong < 1ms

**Tags:** #k1_core_library #day49 #trie #autocomplete #prefix_tree

---

## Day 50 — Biểu Diễn Đồ Thị (Adjacency List), BFS Tìm Đường Ngắn Nhất & Thành Phần Liên Thông
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mô hình hóa mạng xã hội/bản đồ bằng dict danh sách kề, phát hiện chu trình đồ thị vô hướng/có hướng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Cây Nhị Phân, Duyệt DFS/BFS & Binary Search Tree (BST)): Duyệt tiền/trung/hậu thứ tự (đệ quy + lặp không đệ quy), duyệt theo tầng và chèn/xóa nút BST.; Day 49 (Cây Tiền Tố (Trie) Xây Bộ Gợi Ý Tìm Kiếm Từ Khóa Tức Thì): Lưu trữ và tra cứu tiền tố trong $O(L)$ bất kể số lượng từ điển.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Sắp Xếp Topo (Kahn's Algorithm) & Giải Quyết Phụ Thuộc DAG (Xếp thứ tự biên dịch gói phần mềm / lịch học có môn tiên quyết và báo lỗi chính xác khi có vòng phụ thuộc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `graph_explorer.py` tìm đường ngắn nhất không trọng số và đếm cụm kết nối trên đồ thị 500 đỉnh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `graph_explorer.py` tìm đường ngắn nhất không trọng số và đếm cụm kết nối trên đồ thị 500 đỉnh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mô hình hóa mạng xã hội/bản đồ bằng dict danh sách kề, phát hiện chu trình đồ thị vô hướng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biểu Diễn Đồ Thị (Adjacency List), BFS Tìm Đường Ngắn Nhất & Thành Phần Liên Thông
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mô hình hóa mạng xã hội/bản đồ bằng dict danh sách kề, phát hiện chu trình đồ thị vô hướng/có hướng.
- Bài 2: Triển khai & kiểm chứng Module `graph_explorer.py` tìm đường ngắn nhất không trọng số và đếm cụm kết nối trên đồ thị 500 đỉnh
- Sản phẩm đầu ra kiểm chứng: Module `graph_explorer.py` tìm đường ngắn nhất không trọng số và đếm cụm kết nối trên đồ thị 500 đỉnh

**Tags:** #k1_core_library #day50 #graph #bfs #dfs #cycle_detection

---

## Day 51 — Sắp Xếp Topo (Kahn's Algorithm) & Giải Quyết Phụ Thuộc DAG
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xếp thứ tự biên dịch gói phần mềm / lịch học có môn tiên quyết và báo lỗi chính xác khi có vòng phụ thuộc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Cây Nhị Phân, Duyệt DFS/BFS & Binary Search Tree (BST)): Duyệt tiền/trung/hậu thứ tự (đệ quy + lặp không đệ quy), duyệt theo tầng và chèn/xóa nút BST.; Day 49 (Cây Tiền Tố (Trie) Xây Bộ Gợi Ý Tìm Kiếm Từ Khóa Tức Thì): Lưu trữ và tra cứu tiền tố trong $O(L)$ bất kể số lượng từ điển.; Day 50 (Biểu Diễn Đồ Thị (Adjacency List), BFS Tìm Đường Ngắn Nhất & Thành Phần Liên Thông): Mô hình hóa mạng xã hội/bản đồ bằng dict danh sách kề, phát hiện chu trình đồ thị vô hướng/có hướng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Đường Đi Ngắn Nhất Có Trọng Số: Thuật Toán Dijkstra & Heuristic A* (Kết hợp Priority Queue để tìm lộ trình chi phí thấp nhất trên bản đồ lưới có vật cản.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `dep_resolver.py` giải thứ tự cài đặt 15 gói phụ thuộc và in chính xác chu trình lỗi nếu có
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `dep_resolver.py` giải thứ tự cài đặt 15 gói phụ thuộc và in chính xác chu trình lỗi nếu có; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xếp thứ tự biên dịch gói phần mềm / lịch học có môn tiên quyết và báo lỗi chính xác khi có
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Sắp Xếp Topo (Kahn's Algorithm) & Giải Quyết Phụ Thuộc DAG
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xếp thứ tự biên dịch gói phần mềm / lịch học có môn tiên quyết và báo lỗi chính xác khi có vòng phụ thuộc.
- Bài 2: Triển khai & kiểm chứng Module `dep_resolver.py` giải thứ tự cài đặt 15 gói phụ thuộc và in chính xác chu trình lỗi nếu có
- Sản phẩm đầu ra kiểm chứng: Module `dep_resolver.py` giải thứ tự cài đặt 15 gói phụ thuộc và in chính xác chu trình lỗi nếu có

**Tags:** #k1_core_library #day51 #topological_sort #dag #kahn

---

## Day 52 — Đường Đi Ngắn Nhất Có Trọng Số: Thuật Toán Dijkstra & Heuristic A*
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp Priority Queue để tìm lộ trình chi phí thấp nhất trên bản đồ lưới có vật cản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Cây Nhị Phân, Duyệt DFS/BFS & Binary Search Tree (BST)): Duyệt tiền/trung/hậu thứ tự (đệ quy + lặp không đệ quy), duyệt theo tầng và chèn/xóa nút BST.; Day 49 (Cây Tiền Tố (Trie) Xây Bộ Gợi Ý Tìm Kiếm Từ Khóa Tức Thì): Lưu trữ và tra cứu tiền tố trong $O(L)$ bất kể số lượng từ điển.; Day 50 (Biểu Diễn Đồ Thị (Adjacency List), BFS Tìm Đường Ngắn Nhất & Thành Phần Liên Thông): Mô hình hóa mạng xã hội/bản đồ bằng dict danh sách kề, phát hiện chu trình đồ thị vô hướng/có hướng.; Day 51 (Sắp Xếp Topo (Kahn's Algorithm) & Giải Quyết Phụ Thuộc DAG): Xếp thứ tự biên dịch gói phần mềm / lịch học có môn tiên quyết và báo lỗi chính xác khi có vòng phụ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Disjoint Set Union (Union-Find) & Cây Khung Nhỏ Nhất Kruskal (Tối ưu Path Compression + Union by Rank đạt $O(\alpha(n))$ gần hằng số cho bài toán nối mạng tối thiểu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình tìm đường `grid_pathfinder.py` so sánh số ô duyệt giữa Dijkstra và A* (Manhattan/Euclidean)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình tìm đường `grid_pathfinder.py` so sánh số ô duyệt giữa Dijkstra và A* (Manhattan/Euclidean); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết hợp Priority Queue để tìm lộ trình chi phí thấp nhất trên bản đồ lưới có vật cản.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đường Đi Ngắn Nhất Có Trọng Số: Thuật Toán Dijkstra & Heuristic A*
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp Priority Queue để tìm lộ trình chi phí thấp nhất trên bản đồ lưới có vật cản.
- Bài 2: Triển khai & kiểm chứng Trình tìm đường `grid_pathfinder.py` so sánh số ô duyệt giữa Dijkstra và A* (Manhattan/Euclidean)
- Sản phẩm đầu ra kiểm chứng: Trình tìm đường `grid_pathfinder.py` so sánh số ô duyệt giữa Dijkstra và A* (Manhattan/Euclidean)

**Tags:** #k1_core_library #day52 #dijkstra #astar #shortest_path

---

## Day 53 — Disjoint Set Union (Union-Find) & Cây Khung Nhỏ Nhất Kruskal
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tối ưu Path Compression + Union by Rank đạt $O(\alpha(n))$ gần hằng số cho bài toán nối mạng tối thiểu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (Cây Tiền Tố (Trie) Xây Bộ Gợi Ý Tìm Kiếm Từ Khóa Tức Thì): Lưu trữ và tra cứu tiền tố trong $O(L)$ bất kể số lượng từ điển.; Day 50 (Biểu Diễn Đồ Thị (Adjacency List), BFS Tìm Đường Ngắn Nhất & Thành Phần Liên Thông): Mô hình hóa mạng xã hội/bản đồ bằng dict danh sách kề, phát hiện chu trình đồ thị vô hướng/có hướng.; Day 51 (Sắp Xếp Topo (Kahn's Algorithm) & Giải Quyết Phụ Thuộc DAG): Xếp thứ tự biên dịch gói phần mềm / lịch học có môn tiên quyết và báo lỗi chính xác khi có vòng phụ ; Day 52 (Đường Đi Ngắn Nhất Có Trọng Số: Thuật Toán Dijkstra & Heuristic A*): Kết hợp Priority Queue để tìm lộ trình chi phí thấp nhất trên bản đồ lưới có vật cản.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Quy Hoạch Động (DP) Phần 1/3: Top-Down Memoization vs Bottom-Up Tabulation (Nhận diện bài toán con gối nhau & cấu trúc con tối ưu qua Fibonacci, Leo cầu thang và Đổi tiền ít xu nhất.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `network_mst.py` tìm phương án nối dây cáp ít tốn kém nhất giữa 20 trạm dữ liệu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `network_mst.py` tìm phương án nối dây cáp ít tốn kém nhất giữa 20 trạm dữ liệu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tối ưu Path Compression + Union by Rank đạt $O(\alpha(n))$ gần hằng số cho bài toán nối mạ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Disjoint Set Union (Union-Find) & Cây Khung Nhỏ Nhất Kruskal
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tối ưu Path Compression + Union by Rank đạt $O(\alpha(n))$ gần hằng số cho bài toán nối mạng tối thiểu.
- Bài 2: Triển khai & kiểm chứng Module `network_mst.py` tìm phương án nối dây cáp ít tốn kém nhất giữa 20 trạm dữ liệu
- Sản phẩm đầu ra kiểm chứng: Module `network_mst.py` tìm phương án nối dây cáp ít tốn kém nhất giữa 20 trạm dữ liệu

**Tags:** #k1_core_library #day53 #union_find #dsu #kruskal #mst

---

## Day 54 — Quy Hoạch Động (DP) Phần 1/3: Top-Down Memoization vs Bottom-Up Tabulation
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nhận diện bài toán con gối nhau & cấu trúc con tối ưu qua Fibonacci, Leo cầu thang và Đổi tiền ít xu nhất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 50 (Biểu Diễn Đồ Thị (Adjacency List), BFS Tìm Đường Ngắn Nhất & Thành Phần Liên Thông): Mô hình hóa mạng xã hội/bản đồ bằng dict danh sách kề, phát hiện chu trình đồ thị vô hướng/có hướng.; Day 51 (Sắp Xếp Topo (Kahn's Algorithm) & Giải Quyết Phụ Thuộc DAG): Xếp thứ tự biên dịch gói phần mềm / lịch học có môn tiên quyết và báo lỗi chính xác khi có vòng phụ ; Day 52 (Đường Đi Ngắn Nhất Có Trọng Số: Thuật Toán Dijkstra & Heuristic A*): Kết hợp Priority Queue để tìm lộ trình chi phí thấp nhất trên bản đồ lưới có vật cản.; Day 53 (Disjoint Set Union (Union-Find) & Cây Khung Nhỏ Nhất Kruskal): Tối ưu Path Compression + Union by Rank đạt $O(\alpha(n))$ gần hằng số cho bài toán nối mạng tối thi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Quy Hoạch Động (DP) Phần 2/3: Bài Toán Cái Túi (0/1 Knapsack) & Chuỗi Con Chung (LCS/Diff) (Thiết kế bảng trạng thái 2 chiều, tối ưu mảng cuộn 1 chiều và cài công cụ so sánh sự khác biệt văn bản.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `dp_coin_change.py` vừa trả số xu tối thiểu vừa truy vết chính xác các mệnh giá đã chọn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `dp_coin_change.py` vừa trả số xu tối thiểu vừa truy vết chính xác các mệnh giá đã chọn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nhận diện bài toán con gối nhau & cấu trúc con tối ưu qua Fibonacci, Leo cầu thang và Đổi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quy Hoạch Động (DP) Phần 1/3: Top-Down Memoization vs Bottom-Up Tabulation
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhận diện bài toán con gối nhau & cấu trúc con tối ưu qua Fibonacci, Leo cầu thang và Đổi tiền ít xu nhất.
- Bài 2: Triển khai & kiểm chứng Module `dp_coin_change.py` vừa trả số xu tối thiểu vừa truy vết chính xác các mệnh giá đã chọn
- Sản phẩm đầu ra kiểm chứng: Module `dp_coin_change.py` vừa trả số xu tối thiểu vừa truy vết chính xác các mệnh giá đã chọn

**Tags:** #k1_core_library #day54 #dynamic_programming #memoization #tabulation

---

## Day 55 — Quy Hoạch Động (DP) Phần 2/3: Bài Toán Cái Túi (0/1 Knapsack) & Chuỗi Con Chung (LCS/Diff)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế bảng trạng thái 2 chiều, tối ưu mảng cuộn 1 chiều và cài công cụ so sánh sự khác biệt văn bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Sắp Xếp Topo (Kahn's Algorithm) & Giải Quyết Phụ Thuộc DAG): Xếp thứ tự biên dịch gói phần mềm / lịch học có môn tiên quyết và báo lỗi chính xác khi có vòng phụ ; Day 52 (Đường Đi Ngắn Nhất Có Trọng Số: Thuật Toán Dijkstra & Heuristic A*): Kết hợp Priority Queue để tìm lộ trình chi phí thấp nhất trên bản đồ lưới có vật cản.; Day 53 (Disjoint Set Union (Union-Find) & Cây Khung Nhỏ Nhất Kruskal): Tối ưu Path Compression + Union by Rank đạt $O(\alpha(n))$ gần hằng số cho bài toán nối mạng tối thi; Day 54 (Quy Hoạch Động (DP) Phần 1/3: Top-Down Memoization vs Bottom-Up Tabulation): Nhận diện bài toán con gối nhau & cấu trúc con tối ưu qua Fibonacci, Leo cầu thang và Đổi tiền ít xu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Quy Hoạch Động (DP) Phần 3/3: Khoảng Cách Chỉnh Sửa (Levenshtein) & Gợi Ý Sửa Chính Tả (Tính chi phí chèn/xóa/thay ký tự để xây bộ sửa lỗi chính tả tiếng Việt/Anh đơn giản.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `mini_diff.py` tính Longest Common Subsequence (LCS) và in dòng thêm/xóa giữa 2 phiên bản văn bản
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `mini_diff.py` tính Longest Common Subsequence (LCS) và in dòng thêm/xóa giữa 2 phiên bản văn bản; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế bảng trạng thái 2 chiều, tối ưu mảng cuộn 1 chiều và cài công cụ so sánh sự khác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quy Hoạch Động (DP) Phần 2/3: Bài Toán Cái Túi (0/1 Knapsack) & Chuỗi Con Chung (LCS/Diff)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế bảng trạng thái 2 chiều, tối ưu mảng cuộn 1 chiều và cài công cụ so sánh sự khác biệt văn bản.
- Bài 2: Triển khai & kiểm chứng Công cụ `mini_diff.py` tính Longest Common Subsequence (LCS) và in dòng thêm/xóa giữa 2 phiên bản văn bản
- Sản phẩm đầu ra kiểm chứng: Công cụ `mini_diff.py` tính Longest Common Subsequence (LCS) và in dòng thêm/xóa giữa 2 phiên bản văn bản

**Tags:** #k1_core_library #day55 #knapsack #lcs #text_diff

---

## Day 56 — Quy Hoạch Động (DP) Phần 3/3: Khoảng Cách Chỉnh Sửa (Levenshtein) & Gợi Ý Sửa Chính Tả
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính chi phí chèn/xóa/thay ký tự để xây bộ sửa lỗi chính tả tiếng Việt/Anh đơn giản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Đường Đi Ngắn Nhất Có Trọng Số: Thuật Toán Dijkstra & Heuristic A*): Kết hợp Priority Queue để tìm lộ trình chi phí thấp nhất trên bản đồ lưới có vật cản.; Day 53 (Disjoint Set Union (Union-Find) & Cây Khung Nhỏ Nhất Kruskal): Tối ưu Path Compression + Union by Rank đạt $O(\alpha(n))$ gần hằng số cho bài toán nối mạng tối thi; Day 54 (Quy Hoạch Động (DP) Phần 1/3: Top-Down Memoization vs Bottom-Up Tabulation): Nhận diện bài toán con gối nhau & cấu trúc con tối ưu qua Fibonacci, Leo cầu thang và Đổi tiền ít xu; Day 55 (Quy Hoạch Động (DP) Phần 2/3: Bài Toán Cái Túi (0/1 Knapsack) & Chuỗi Con Chung (LCS/Diff)): Thiết kế bảng trạng thái 2 chiều, tối ưu mảng cuộn 1 chiều và cài công cụ so sánh sự khác biệt văn b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Thuật Toán Tham Lam (Greedy) & Hợp Nhất Khoảng Thời Gian (Intervals) (Chứng minh điều kiện chọn tham lam đúng qua bài toán xếp phòng họp tối đa và nén khoảng thời gian.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `spell_suggester.py` tìm top-3 từ gần nhất theo Levenshtein trên từ điển 5.000 từ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `spell_suggester.py` tìm top-3 từ gần nhất theo Levenshtein trên từ điển 5.000 từ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính chi phí chèn/xóa/thay ký tự để xây bộ sửa lỗi chính tả tiếng Việt/Anh đơn giản.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quy Hoạch Động (DP) Phần 3/3: Khoảng Cách Chỉnh Sửa (Levenshtein) & Gợi Ý Sửa Chính Tả
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính chi phí chèn/xóa/thay ký tự để xây bộ sửa lỗi chính tả tiếng Việt/Anh đơn giản.
- Bài 2: Triển khai & kiểm chứng Module `spell_suggester.py` tìm top-3 từ gần nhất theo Levenshtein trên từ điển 5.000 từ
- Sản phẩm đầu ra kiểm chứng: Module `spell_suggester.py` tìm top-3 từ gần nhất theo Levenshtein trên từ điển 5.000 từ

**Tags:** #k1_core_library #day56 #edit_distance #levenshtein #dp

---

## Day 57 — Thuật Toán Tham Lam (Greedy) & Hợp Nhất Khoảng Thời Gian (Intervals)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chứng minh điều kiện chọn tham lam đúng qua bài toán xếp phòng họp tối đa và nén khoảng thời gian.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Disjoint Set Union (Union-Find) & Cây Khung Nhỏ Nhất Kruskal): Tối ưu Path Compression + Union by Rank đạt $O(\alpha(n))$ gần hằng số cho bài toán nối mạng tối thi; Day 54 (Quy Hoạch Động (DP) Phần 1/3: Top-Down Memoization vs Bottom-Up Tabulation): Nhận diện bài toán con gối nhau & cấu trúc con tối ưu qua Fibonacci, Leo cầu thang và Đổi tiền ít xu; Day 55 (Quy Hoạch Động (DP) Phần 2/3: Bài Toán Cái Túi (0/1 Knapsack) & Chuỗi Con Chung (LCS/Diff)): Thiết kế bảng trạng thái 2 chiều, tối ưu mảng cuộn 1 chiều và cài công cụ so sánh sự khác biệt văn b; Day 56 (Quy Hoạch Động (DP) Phần 3/3: Khoảng Cách Chỉnh Sửa (Levenshtein) & Gợi Ý Sửa Chính Tả): Tính chi phí chèn/xóa/thay ký tự để xây bộ sửa lỗi chính tả tiếng Việt/Anh đơn giản.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Tìm Kiếm Chuỗi Nhanh: KMP & Rolling Hash (Rabin-Karp) (Tránh quay lui vô ích khi khớp mẫu lớn trên văn bản dài bằng bảng tiền tố LPS và hàm băm trượt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `room_scheduler.py` tính số phòng họp tối thiểu cần thiết cho 100 lịch họp chồng chéo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `room_scheduler.py` tính số phòng họp tối thiểu cần thiết cho 100 lịch họp chồng chéo; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chứng minh điều kiện chọn tham lam đúng qua bài toán xếp phòng họp tối đa và nén khoảng th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thuật Toán Tham Lam (Greedy) & Hợp Nhất Khoảng Thời Gian (Intervals)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh điều kiện chọn tham lam đúng qua bài toán xếp phòng họp tối đa và nén khoảng thời gian.
- Bài 2: Triển khai & kiểm chứng Module `room_scheduler.py` tính số phòng họp tối thiểu cần thiết cho 100 lịch họp chồng chéo
- Sản phẩm đầu ra kiểm chứng: Module `room_scheduler.py` tính số phòng họp tối thiểu cần thiết cho 100 lịch họp chồng chéo

**Tags:** #k1_core_library #day57 #greedy #intervals #scheduling

---

## Day 58 — Tìm Kiếm Chuỗi Nhanh: KMP & Rolling Hash (Rabin-Karp)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh quay lui vô ích khi khớp mẫu lớn trên văn bản dài bằng bảng tiền tố LPS và hàm băm trượt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Quy Hoạch Động (DP) Phần 1/3: Top-Down Memoization vs Bottom-Up Tabulation): Nhận diện bài toán con gối nhau & cấu trúc con tối ưu qua Fibonacci, Leo cầu thang và Đổi tiền ít xu; Day 55 (Quy Hoạch Động (DP) Phần 2/3: Bài Toán Cái Túi (0/1 Knapsack) & Chuỗi Con Chung (LCS/Diff)): Thiết kế bảng trạng thái 2 chiều, tối ưu mảng cuộn 1 chiều và cài công cụ so sánh sự khác biệt văn b; Day 56 (Quy Hoạch Động (DP) Phần 3/3: Khoảng Cách Chỉnh Sửa (Levenshtein) & Gợi Ý Sửa Chính Tả): Tính chi phí chèn/xóa/thay ký tự để xây bộ sửa lỗi chính tả tiếng Việt/Anh đơn giản.; Day 57 (Thuật Toán Tham Lam (Greedy) & Hợp Nhất Khoảng Thời Gian (Intervals)): Chứng minh điều kiện chọn tham lam đúng qua bài toán xếp phòng họp tối đa và nén khoảng thời gian.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Lựa Chọn Cấu Trúc Dữ Liệu Thực Chiến Cho Bài Toán Hệ Thống (Ánh xạ yêu cầu sản phẩm thực (Rate Limiter, Autocomplete, Dependency Graph, Diff) sang cấu trúc dữ liệu tối ưu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `fast_substring.py` cài KMP và tìm tất cả vị trí xuất hiện mẫu trong tệp 1MB nhanh hơn duyệt vét cạn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `fast_substring.py` cài KMP và tìm tất cả vị trí xuất hiện mẫu trong tệp 1MB nhanh hơn duyệt vét cạn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh quay lui vô ích khi khớp mẫu lớn trên văn bản dài bằng bảng tiền tố LPS và hàm băm t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tìm Kiếm Chuỗi Nhanh: KMP & Rolling Hash (Rabin-Karp)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh quay lui vô ích khi khớp mẫu lớn trên văn bản dài bằng bảng tiền tố LPS và hàm băm trượt.
- Bài 2: Triển khai & kiểm chứng Module `fast_substring.py` cài KMP và tìm tất cả vị trí xuất hiện mẫu trong tệp 1MB nhanh hơn duyệt vét cạn
- Sản phẩm đầu ra kiểm chứng: Module `fast_substring.py` cài KMP và tìm tất cả vị trí xuất hiện mẫu trong tệp 1MB nhanh hơn duyệt vét cạn

**Tags:** #k1_core_library #day58 #kmp #rabin_karp #string_matching

---

## Day 59 — Lựa Chọn Cấu Trúc Dữ Liệu Thực Chiến Cho Bài Toán Hệ Thống
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ánh xạ yêu cầu sản phẩm thực (Rate Limiter, Autocomplete, Dependency Graph, Diff) sang cấu trúc dữ liệu tối ưu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 55 (Quy Hoạch Động (DP) Phần 2/3: Bài Toán Cái Túi (0/1 Knapsack) & Chuỗi Con Chung (LCS/Diff)): Thiết kế bảng trạng thái 2 chiều, tối ưu mảng cuộn 1 chiều và cài công cụ so sánh sự khác biệt văn b; Day 56 (Quy Hoạch Động (DP) Phần 3/3: Khoảng Cách Chỉnh Sửa (Levenshtein) & Gợi Ý Sửa Chính Tả): Tính chi phí chèn/xóa/thay ký tự để xây bộ sửa lỗi chính tả tiếng Việt/Anh đơn giản.; Day 57 (Thuật Toán Tham Lam (Greedy) & Hợp Nhất Khoảng Thời Gian (Intervals)): Chứng minh điều kiện chọn tham lam đúng qua bài toán xếp phòng họp tối đa và nén khoảng thời gian.; Day 58 (Tìm Kiếm Chuỗi Nhanh: KMP & Rolling Hash (Rabin-Karp)): Tránh quay lui vô ích khi khớp mẫu lớn trên văn bản dài bằng bảng tiền tố LPS và hàm băm trượt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Ôn Tập Tích Lũy Chương 3: Thư Viện Thuật Toán Cá Nhân `my_algo_kit` (Tổng hợp toàn bộ CTDL & Giải thuật, vẽ sơ đồ quyết định chọn thuật toán và làm đề kiểm tra 20 câu kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tài liệu quyết định kiến trúc + `rate_limiter_token_bucket.py` cài Token Bucket kèm test mô phỏng tải
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tài liệu quyết định kiến trúc + `rate_limiter_token_bucket.py` cài Token Bucket kèm test mô phỏng tải; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ánh xạ yêu cầu sản phẩm thực (Rate Limiter, Autocomplete, Dependency Graph, Diff) sang cấu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lựa Chọn Cấu Trúc Dữ Liệu Thực Chiến Cho Bài Toán Hệ Thống
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ánh xạ yêu cầu sản phẩm thực (Rate Limiter, Autocomplete, Dependency Graph, Diff) sang cấu trúc dữ liệu tối ưu.
- Bài 2: Triển khai & kiểm chứng Tài liệu quyết định kiến trúc + `rate_limiter_token_bucket.py` cài Token Bucket kèm test mô phỏng tải
- Sản phẩm đầu ra kiểm chứng: Tài liệu quyết định kiến trúc + `rate_limiter_token_bucket.py` cài Token Bucket kèm test mô phỏng tải

**Tags:** #k1_core_library #day59 #system_design #rate_limiter #dsa

---

## Day 60 — Ôn Tập Tích Lũy Chương 3: Thư Viện Thuật Toán Cá Nhân `my_algo_kit`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python | Unit: Cây, Đồ thị, Trie & Quy hoạch động | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp toàn bộ CTDL & Giải thuật, vẽ sơ đồ quyết định chọn thuật toán và làm đề kiểm tra 20 câu kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Quy Hoạch Động (DP) Phần 3/3: Khoảng Cách Chỉnh Sửa (Levenshtein) & Gợi Ý Sửa Chính Tả): Tính chi phí chèn/xóa/thay ký tự để xây bộ sửa lỗi chính tả tiếng Việt/Anh đơn giản.; Day 57 (Thuật Toán Tham Lam (Greedy) & Hợp Nhất Khoảng Thời Gian (Intervals)): Chứng minh điều kiện chọn tham lam đúng qua bài toán xếp phòng họp tối đa và nén khoảng thời gian.; Day 58 (Tìm Kiếm Chuỗi Nhanh: KMP & Rolling Hash (Rabin-Karp)): Tránh quay lui vô ích khi khớp mẫu lớn trên văn bản dài bằng bảng tiền tố LPS và hàm băm trượt.; Day 59 (Lựa Chọn Cấu Trúc Dữ Liệu Thực Chiến Cho Bài Toán Hệ Thống): Ánh xạ yêu cầu sản phẩm thực (Rate Limiter, Autocomplete, Dependency Graph, Diff) sang cấu trúc dữ l
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói kiểm thử `test_my_algo_kit.py` chạy pass toàn bộ Trie, Heap, Dijkstra, TopoSort, LCS và LRU Cache
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói kiểm thử `test_my_algo_kit.py` chạy pass toàn bộ Trie, Heap, Dijkstra, TopoSort, LCS và LRU Cache; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp toàn bộ CTDL & Giải thuật, vẽ sơ đồ quyết định chọn thuật toán và làm đề kiểm tra
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Thư Viện Thuật Toán Cá Nhân `my_algo_kit`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp toàn bộ CTDL & Giải thuật, vẽ sơ đồ quyết định chọn thuật toán và làm đề kiểm tra 20 câu kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Gói kiểm thử `test_my_algo_kit.py` chạy pass toàn bộ Trie, Heap, Dijkstra, TopoSort, LCS và LRU Cache
- Sản phẩm đầu ra kiểm chứng: Gói kiểm thử `test_my_algo_kit.py` chạy pass toàn bộ Trie, Heap, Dijkstra, TopoSort, LCS và LRU Cache

**Tags:** #k1_core_library #day60 #review #dsa #algorithms

---

# Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code

## Day 61 — Class, Instance, Đóng Gói Dữ Liệu & `@property` Validation
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: OOP Hiện Đại & Giao Thức Dữ Liệu | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế đối tượng có trạng thái hợp lệ bất biến (invariant), dùng `@property` thay getter/setter kiểu Java.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Hợp Thành (Composition) vs Kế Thừa, `super()` & Thứ Tự MRO C3 (Ưu tiên Composition over Inheritance, hiểu cách Python giải quyết đa kế thừa bằng `cls.__mro__`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `bank_account.py` quản lý tài khoản có lịch sử giao dịch bất biến và chặn số dư âm bằng `@property`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `bank_account.py` quản lý tài khoản có lịch sử giao dịch bất biến và chặn số dư âm bằng `@property`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế đối tượng có trạng thái hợp lệ bất biến (invariant), dùng `@property` thay getter
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Class, Instance, Đóng Gói Dữ Liệu & `@property` Validation
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế đối tượng có trạng thái hợp lệ bất biến (invariant), dùng `@property` thay getter/setter kiểu Java.
- Bài 2: Triển khai & kiểm chứng Module `bank_account.py` quản lý tài khoản có lịch sử giao dịch bất biến và chặn số dư âm bằng `@property`
- Sản phẩm đầu ra kiểm chứng: Module `bank_account.py` quản lý tài khoản có lịch sử giao dịch bất biến và chặn số dư âm bằng `@property`

**Tags:** #k1_core_library #day61 #oop #property #encapsulation

---

## Day 62 — Hợp Thành (Composition) vs Kế Thừa, `super()` & Thứ Tự MRO C3
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: OOP Hiện Đại & Giao Thức Dữ Liệu | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ưu tiên Composition over Inheritance, hiểu cách Python giải quyết đa kế thừa bằng `cls.__mro__`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Class, Instance, Đóng Gói Dữ Liệu & `@property` Validation): Thiết kế đối tượng có trạng thái hợp lệ bất biến (invariant), dùng `@property` thay getter/setter ki
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Python Data Model: Dunder Methods (`__repr__`, `__eq__`, `__hash__`, `__len__`, __add__) (Biến class tự viết hoạt động tự nhiên như kiểu built-in (so sánh, băm trong set/dict, toán tử số học).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `notification_router.py` kết hợp linh hoạt kênh Email/SMS/Console bằng Composition không cần cây kế thừa sâu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `notification_router.py` kết hợp linh hoạt kênh Email/SMS/Console bằng Composition không cần cây kế thừa sâu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ưu tiên Composition over Inheritance, hiểu cách Python giải quyết đa kế thừa bằng `cls.__m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hợp Thành (Composition) vs Kế Thừa, `super()` & Thứ Tự MRO C3
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ưu tiên Composition over Inheritance, hiểu cách Python giải quyết đa kế thừa bằng `cls.__mro__`.
- Bài 2: Triển khai & kiểm chứng Module `notification_router.py` kết hợp linh hoạt kênh Email/SMS/Console bằng Composition không cần cây kế thừa sâu
- Sản phẩm đầu ra kiểm chứng: Module `notification_router.py` kết hợp linh hoạt kênh Email/SMS/Console bằng Composition không cần cây kế thừa sâu

**Tags:** #k1_core_library #day62 #composition #inheritance #mro

---

## Day 63 — Python Data Model: Dunder Methods (`__repr__`, `__eq__`, `__hash__`, `__len__`, __add__)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: OOP Hiện Đại & Giao Thức Dữ Liệu | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến class tự viết hoạt động tự nhiên như kiểu built-in (so sánh, băm trong set/dict, toán tử số học).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Class, Instance, Đóng Gói Dữ Liệu & `@property` Validation): Thiết kế đối tượng có trạng thái hợp lệ bất biến (invariant), dùng `@property` thay getter/setter ki; Day 62 (Hợp Thành (Composition) vs Kế Thừa, `super()` & Thứ Tự MRO C3): Ưu tiên Composition over Inheritance, hiểu cách Python giải quyết đa kế thừa bằng `cls.__mro__`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Dataclasses (`frozen`, `slots`, `field`, `__post_init__`) & Enum (Giảm boilerplate class dữ liệu, tiết kiệm RAM bằng `slots=True` và biểu diễn trạng thái hữu hạn bằng `StrEnum`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lớp `Money` hỗ trợ cộng/trừ/so sánh cùng loại tiền tệ, băm an toàn và tự từ chối cộng khác ngoại tệ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lớp `Money` hỗ trợ cộng/trừ/so sánh cùng loại tiền tệ, băm an toàn và tự từ chối cộng khác ngoại tệ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biến class tự viết hoạt động tự nhiên như kiểu built-in (so sánh, băm trong set/dict, toán
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Python Data Model: Dunder Methods (`__repr__`, `__eq__`, `__hash__`, `__len__`, __add__)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến class tự viết hoạt động tự nhiên như kiểu built-in (so sánh, băm trong set/dict, toán tử số học).
- Bài 2: Triển khai & kiểm chứng Lớp `Money` hỗ trợ cộng/trừ/so sánh cùng loại tiền tệ, băm an toàn và tự từ chối cộng khác ngoại tệ
- Sản phẩm đầu ra kiểm chứng: Lớp `Money` hỗ trợ cộng/trừ/so sánh cùng loại tiền tệ, băm an toàn và tự từ chối cộng khác ngoại tệ

**Tags:** #k1_core_library #day63 #dunder #data_model #magic_methods

---

## Day 64 — Dataclasses (`frozen`, `slots`, `field`, `__post_init__`) & Enum
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: OOP Hiện Đại & Giao Thức Dữ Liệu | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giảm boilerplate class dữ liệu, tiết kiệm RAM bằng `slots=True` và biểu diễn trạng thái hữu hạn bằng `StrEnum`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Class, Instance, Đóng Gói Dữ Liệu & `@property` Validation): Thiết kế đối tượng có trạng thái hợp lệ bất biến (invariant), dùng `@property` thay getter/setter ki; Day 62 (Hợp Thành (Composition) vs Kế Thừa, `super()` & Thứ Tự MRO C3): Ưu tiên Composition over Inheritance, hiểu cách Python giải quyết đa kế thừa bằng `cls.__mro__`.; Day 63 (Python Data Model: Dunder Methods (`__repr__`, `__eq__`, `__hash__`, `__len__`, __add__)): Biến class tự viết hoạt động tự nhiên như kiểu built-in (so sánh, băm trong set/dict, toán tử số học
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 65: ABC (Abstract Base Class) vs `typing.Protocol` (Structural Subtyping) (So sánh kế thừa tường minh (ABC) với Duck Typing có kiểm tra tĩnh (`Protocol`) theo chuẩn Python hiện đại.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `order_domain.py` định nghĩa mô hình đơn hàng bất biến dùng `@dataclass(frozen=True, slots=True)` & `StrEnum`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `order_domain.py` định nghĩa mô hình đơn hàng bất biến dùng `@dataclass(frozen=True, slots=True)` & `StrEnum`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giảm boilerplate class dữ liệu, tiết kiệm RAM bằng `slots=True` và biểu diễn trạng thái hữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dataclasses (`frozen`, `slots`, `field`, `__post_init__`) & Enum
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm boilerplate class dữ liệu, tiết kiệm RAM bằng `slots=True` và biểu diễn trạng thái hữu hạn bằng `StrEnum`.
- Bài 2: Triển khai & kiểm chứng Module `order_domain.py` định nghĩa mô hình đơn hàng bất biến dùng `@dataclass(frozen=True, slots=True)` & `StrEnum`
- Sản phẩm đầu ra kiểm chứng: Module `order_domain.py` định nghĩa mô hình đơn hàng bất biến dùng `@dataclass(frozen=True, slots=True)` & `StrEnum`

**Tags:** #k1_core_library #day64 #dataclass #slots #enum

---

## Day 65 — ABC (Abstract Base Class) vs `typing.Protocol` (Structural Subtyping)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: OOP Hiện Đại & Giao Thức Dữ Liệu | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh kế thừa tường minh (ABC) với Duck Typing có kiểm tra tĩnh (`Protocol`) theo chuẩn Python hiện đại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Class, Instance, Đóng Gói Dữ Liệu & `@property` Validation): Thiết kế đối tượng có trạng thái hợp lệ bất biến (invariant), dùng `@property` thay getter/setter ki; Day 62 (Hợp Thành (Composition) vs Kế Thừa, `super()` & Thứ Tự MRO C3): Ưu tiên Composition over Inheritance, hiểu cách Python giải quyết đa kế thừa bằng `cls.__mro__`.; Day 63 (Python Data Model: Dunder Methods (`__repr__`, `__eq__`, `__hash__`, `__len__`, __add__)): Biến class tự viết hoạt động tự nhiên như kiểu built-in (so sánh, băm trong set/dict, toán tử số học; Day 64 (Dataclasses (`frozen`, `slots`, `field`, `__post_init__`) & Enum): Giảm boilerplate class dữ liệu, tiết kiệm RAM bằng `slots=True` và biểu diễn trạng thái hữu hạn bằng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 66: 5 Nguyên Lý SOLID Trong Python (Cách Viết Đơn Giản Không Over-Engineering) (Áp dụng SRP, OCP, LSP, ISP, DIP đúng chất Python bằng hàm, Protocol và Dependency Injection nhẹ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `storage_protocols.py` định nghĩa `StorageBackend(Protocol)` với 2 bản cài đặt Memory và JSON File
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `storage_protocols.py` định nghĩa `StorageBackend(Protocol)` với 2 bản cài đặt Memory và JSON File; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh kế thừa tường minh (ABC) với Duck Typing có kiểm tra tĩnh (`Protocol`) theo chuẩn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: ABC (Abstract Base Class) vs `typing.Protocol` (Structural Subtyping)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh kế thừa tường minh (ABC) với Duck Typing có kiểm tra tĩnh (`Protocol`) theo chuẩn Python hiện đại.
- Bài 2: Triển khai & kiểm chứng Module `storage_protocols.py` định nghĩa `StorageBackend(Protocol)` với 2 bản cài đặt Memory và JSON File
- Sản phẩm đầu ra kiểm chứng: Module `storage_protocols.py` định nghĩa `StorageBackend(Protocol)` với 2 bản cài đặt Memory và JSON File

**Tags:** #k1_core_library #day65 #abc #protocol #duck_typing

---

## Day 66 — 5 Nguyên Lý SOLID Trong Python (Cách Viết Đơn Giản Không Over-Engineering)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: OOP Hiện Đại & Giao Thức Dữ Liệu | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Áp dụng SRP, OCP, LSP, ISP, DIP đúng chất Python bằng hàm, Protocol và Dependency Injection nhẹ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 62 (Hợp Thành (Composition) vs Kế Thừa, `super()` & Thứ Tự MRO C3): Ưu tiên Composition over Inheritance, hiểu cách Python giải quyết đa kế thừa bằng `cls.__mro__`.; Day 63 (Python Data Model: Dunder Methods (`__repr__`, `__eq__`, `__hash__`, `__len__`, __add__)): Biến class tự viết hoạt động tự nhiên như kiểu built-in (so sánh, băm trong set/dict, toán tử số học; Day 64 (Dataclasses (`frozen`, `slots`, `field`, `__post_init__`) & Enum): Giảm boilerplate class dữ liệu, tiết kiệm RAM bằng `slots=True` và biểu diễn trạng thái hữu hạn bằng; Day 65 (ABC (Abstract Base Class) vs `typing.Protocol` (Structural Subtyping)): So sánh kế thừa tường minh (ABC) với Duck Typing có kiểm tra tĩnh (`Protocol`) theo chuẩn Python hiệ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 67: Design Patterns Thực Dụng Trong Python: Strategy, Factory, Observer & State (Thay thế pattern rườm rà bằng first-class functions, registry decorator và state machine rõ ràng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tái cấu trúc 1 class `ReportGenerator` ôm đồm 200 dòng thành 4 thành phần rời dễ test độc lập
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tái cấu trúc 1 class `ReportGenerator` ôm đồm 200 dòng thành 4 thành phần rời dễ test độc lập; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Áp dụng SRP, OCP, LSP, ISP, DIP đúng chất Python bằng hàm, Protocol và Dependency Injectio
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: 5 Nguyên Lý SOLID Trong Python (Cách Viết Đơn Giản Không Over-Engineering)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng SRP, OCP, LSP, ISP, DIP đúng chất Python bằng hàm, Protocol và Dependency Injection nhẹ.
- Bài 2: Triển khai & kiểm chứng Tái cấu trúc 1 class `ReportGenerator` ôm đồm 200 dòng thành 4 thành phần rời dễ test độc lập
- Sản phẩm đầu ra kiểm chứng: Tái cấu trúc 1 class `ReportGenerator` ôm đồm 200 dòng thành 4 thành phần rời dễ test độc lập

**Tags:** #k1_core_library #day66 #solid #clean_code #refactoring

---

## Day 67 — Design Patterns Thực Dụng Trong Python: Strategy, Factory, Observer & State
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: OOP Hiện Đại & Giao Thức Dữ Liệu | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thay thế pattern rườm rà bằng first-class functions, registry decorator và state machine rõ ràng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 63 (Python Data Model: Dunder Methods (`__repr__`, `__eq__`, `__hash__`, `__len__`, __add__)): Biến class tự viết hoạt động tự nhiên như kiểu built-in (so sánh, băm trong set/dict, toán tử số học; Day 64 (Dataclasses (`frozen`, `slots`, `field`, `__post_init__`) & Enum): Giảm boilerplate class dữ liệu, tiết kiệm RAM bằng `slots=True` và biểu diễn trạng thái hữu hạn bằng; Day 65 (ABC (Abstract Base Class) vs `typing.Protocol` (Structural Subtyping)): So sánh kế thừa tường minh (ABC) với Duck Typing có kiểm tra tĩnh (`Protocol`) theo chuẩn Python hiệ; Day 66 (5 Nguyên Lý SOLID Trong Python (Cách Viết Đơn Giản Không Over-Engineering)): Áp dụng SRP, OCP, LSP, ISP, DIP đúng chất Python bằng hàm, Protocol và Dependency Injection nhẹ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 68: Repository Pattern, Unit of Work & Kiến Trúc Phân Tầng Sạch (Tách logic nghiệp vụ cốt lõi khỏi chi tiết lưu trữ file/SQLite để dễ thay đổi và kiểm thử.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Engine xử lý quy trình duyệt đơn `workflow_state_machine.py` dùng State + Observer phát sự kiện thay đổi trạng thái
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Engine xử lý quy trình duyệt đơn `workflow_state_machine.py` dùng State + Observer phát sự kiện thay đổi trạng thái; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thay thế pattern rườm rà bằng first-class functions, registry decorator và state machine r
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Design Patterns Thực Dụng Trong Python: Strategy, Factory, Observer & State
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế pattern rườm rà bằng first-class functions, registry decorator và state machine rõ ràng.
- Bài 2: Triển khai & kiểm chứng Engine xử lý quy trình duyệt đơn `workflow_state_machine.py` dùng State + Observer phát sự kiện thay đổi trạng thái
- Sản phẩm đầu ra kiểm chứng: Engine xử lý quy trình duyệt đơn `workflow_state_machine.py` dùng State + Observer phát sự kiện thay đổi trạng thái

**Tags:** #k1_core_library #day67 #design_patterns #strategy #observer #state

---

## Day 68 — Repository Pattern, Unit of Work & Kiến Trúc Phân Tầng Sạch
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: OOP Hiện Đại & Giao Thức Dữ Liệu | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách logic nghiệp vụ cốt lõi khỏi chi tiết lưu trữ file/SQLite để dễ thay đổi và kiểm thử.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 64 (Dataclasses (`frozen`, `slots`, `field`, `__post_init__`) & Enum): Giảm boilerplate class dữ liệu, tiết kiệm RAM bằng `slots=True` và biểu diễn trạng thái hữu hạn bằng; Day 65 (ABC (Abstract Base Class) vs `typing.Protocol` (Structural Subtyping)): So sánh kế thừa tường minh (ABC) với Duck Typing có kiểm tra tĩnh (`Protocol`) theo chuẩn Python hiệ; Day 66 (5 Nguyên Lý SOLID Trong Python (Cách Viết Đơn Giản Không Over-Engineering)): Áp dụng SRP, OCP, LSP, ISP, DIP đúng chất Python bằng hàm, Protocol và Dependency Injection nhẹ.; Day 67 (Design Patterns Thực Dụng Trong Python: Strategy, Factory, Observer & State): Thay thế pattern rườm rà bằng first-class functions, registry decorator và state machine rõ ràng.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `inventory_clean_arch/` gồm 3 lớp `domain/`, `ports/`, `adapters/` chạy thử với SQLite và InMemory
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `inventory_clean_arch/` gồm 3 lớp `domain/`, `ports/`, `adapters/` chạy thử với SQLite và InMemory; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách logic nghiệp vụ cốt lõi khỏi chi tiết lưu trữ file/SQLite để dễ thay đổi và kiểm thử.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Repository Pattern, Unit of Work & Kiến Trúc Phân Tầng Sạch
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách logic nghiệp vụ cốt lõi khỏi chi tiết lưu trữ file/SQLite để dễ thay đổi và kiểm thử.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `inventory_clean_arch/` gồm 3 lớp `domain/`, `ports/`, `adapters/` chạy thử với SQLite và InMemory
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `inventory_clean_arch/` gồm 3 lớp `domain/`, `ports/`, `adapters/` chạy thử với SQLite và InMemory

**Tags:** #k1_core_library #day68 #clean_architecture #repository #uow

---

## Day 69 — Type Hints Hiện Đại: `Generic[T]` (PEP 695), `Union |`, `Literal`, `TypedDict`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Hệ thống Kiểu Tĩnh & Công cụ Chất lượng Mã 2026 | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết hàm/class tổng quát bằng cú pháp gọn `def first[T](items: Sequence[T]) -> T` và kiểm tra hẹp kiểu.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 70: Deferred Evaluation of Annotations (PEP 649/749, Python 3.14) & `annotationlib` (Cách Python 3.14 trì hoãn đánh giá type hints tự nhiên giải quyết forward-reference và tăng tốc import.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `typed_result.py` cài kiểu `Result[T, E]` (Ok/Err) an toàn kiểu tĩnh không cần ngoại lệ ẩn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `typed_result.py` cài kiểu `Result[T, E]` (Ok/Err) an toàn kiểu tĩnh không cần ngoại lệ ẩn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết hàm/class tổng quát bằng cú pháp gọn `def first[T](items: Sequence[T]) -> T` và kiểm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Type Hints Hiện Đại: `Generic[T]` (PEP 695), `Union |`, `Literal`, `TypedDict`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết hàm/class tổng quát bằng cú pháp gọn `def first[T](items: Sequence[T]) -> T` và kiểm tra hẹp kiểu.
- Bài 2: Triển khai & kiểm chứng Module `typed_result.py` cài kiểu `Result[T, E]` (Ok/Err) an toàn kiểu tĩnh không cần ngoại lệ ẩn
- Sản phẩm đầu ra kiểm chứng: Module `typed_result.py` cài kiểu `Result[T, E]` (Ok/Err) an toàn kiểu tĩnh không cần ngoại lệ ẩn

**Tags:** #k1_core_library #day69 #typing #generics #pep695 #typeddict

---

## Day 70 — Deferred Evaluation of Annotations (PEP 649/749, Python 3.14) & `annotationlib`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Hệ thống Kiểu Tĩnh & Công cụ Chất lượng Mã 2026 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cách Python 3.14 trì hoãn đánh giá type hints tự nhiên giải quyết forward-reference và tăng tốc import.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 69 (Type Hints Hiện Đại: `Generic[T]` (PEP 695), `Union |`, `Literal`, `TypedDict`): Viết hàm/class tổng quát bằng cú pháp gọn `def first[T](items: Sequence[T]) -> T` và kiểm tra hẹp ki
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 71: Kiểm Tra Kiểu Tĩnh Nghiêm Ngặt Với `mypy --strict` & `pyright` (Đọc và sửa lỗi variance (`Covariance`/`Contravariance`), `TypeGuard`, `TypeIs` và cấu hình `pyproject.toml`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `schema_introspector.py` dùng `inspect` / `annotationlib` tự sinh JSON Schema từ chữ ký hàm có forward-ref
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `schema_introspector.py` dùng `inspect` / `annotationlib` tự sinh JSON Schema từ chữ ký hàm có forward-ref; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cách Python 3.14 trì hoãn đánh giá type hints tự nhiên giải quyết forward-reference và tăn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Deferred Evaluation of Annotations (PEP 649/749, Python 3.14) & `annotationlib`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách Python 3.14 trì hoãn đánh giá type hints tự nhiên giải quyết forward-reference và tăng tốc import.
- Bài 2: Triển khai & kiểm chứng Script `schema_introspector.py` dùng `inspect` / `annotationlib` tự sinh JSON Schema từ chữ ký hàm có forward-ref
- Sản phẩm đầu ra kiểm chứng: Script `schema_introspector.py` dùng `inspect` / `annotationlib` tự sinh JSON Schema từ chữ ký hàm có forward-ref

**Tags:** #k1_core_library #day70 #pep649 #annotationlib #python314

---

## Day 71 — Kiểm Tra Kiểu Tĩnh Nghiêm Ngặt Với `mypy --strict` & `pyright`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Hệ thống Kiểu Tĩnh & Công cụ Chất lượng Mã 2026 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc và sửa lỗi variance (`Covariance`/`Contravariance`), `TypeGuard`, `TypeIs` và cấu hình `pyproject.toml`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 69 (Type Hints Hiện Đại: `Generic[T]` (PEP 695), `Union |`, `Literal`, `TypedDict`): Viết hàm/class tổng quát bằng cú pháp gọn `def first[T](items: Sequence[T]) -> T` và kiểm tra hẹp ki; Day 70 (Deferred Evaluation of Annotations (PEP 649/749, Python 3.14) & `annotationlib`): Cách Python 3.14 trì hoãn đánh giá type hints tự nhiên giải quyết forward-reference và tăng tốc impo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 72: Linting, Formatting & Kiểm Soát Chất Lượng Tự Động Với `ruff` & `pre-commit` (Cấu hình quy tắc `ruff check` + `ruff format` (thay Flake8/Black/isort nhanh gấp 50×) và móc kiểm tra trước khi commit.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Đưa toàn bộ package mẫu `inventory_clean_arch` đạt 0 lỗi dưới chế độ `mypy --strict`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Đưa toàn bộ package mẫu `inventory_clean_arch` đạt 0 lỗi dưới chế độ `mypy --strict`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc và sửa lỗi variance (`Covariance`/`Contravariance`), `TypeGuard`, `TypeIs` và cấu hình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Tra Kiểu Tĩnh Nghiêm Ngặt Với `mypy --strict` & `pyright`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc và sửa lỗi variance (`Covariance`/`Contravariance`), `TypeGuard`, `TypeIs` và cấu hình `pyproject.toml`.
- Bài 2: Triển khai & kiểm chứng Đưa toàn bộ package mẫu `inventory_clean_arch` đạt 0 lỗi dưới chế độ `mypy --strict`
- Sản phẩm đầu ra kiểm chứng: Đưa toàn bộ package mẫu `inventory_clean_arch` đạt 0 lỗi dưới chế độ `mypy --strict`

**Tags:** #k1_core_library #day71 #mypy #pyright #static_typing

---

## Day 72 — Linting, Formatting & Kiểm Soát Chất Lượng Tự Động Với `ruff` & `pre-commit`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Hệ thống Kiểu Tĩnh & Công cụ Chất lượng Mã 2026 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cấu hình quy tắc `ruff check` + `ruff format` (thay Flake8/Black/isort nhanh gấp 50×) và móc kiểm tra trước khi commit.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 69 (Type Hints Hiện Đại: `Generic[T]` (PEP 695), `Union |`, `Literal`, `TypedDict`): Viết hàm/class tổng quát bằng cú pháp gọn `def first[T](items: Sequence[T]) -> T` và kiểm tra hẹp ki; Day 70 (Deferred Evaluation of Annotations (PEP 649/749, Python 3.14) & `annotationlib`): Cách Python 3.14 trì hoãn đánh giá type hints tự nhiên giải quyết forward-reference và tăng tốc impo; Day 71 (Kiểm Tra Kiểu Tĩnh Nghiêm Ngặt Với `mypy --strict` & `pyright`): Đọc và sửa lỗi variance (`Covariance`/`Contravariance`), `TypeGuard`, `TypeIs` và cấu hình `pyprojec
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cấu hình hoàn chỉnh `pyproject.toml` + `.pre-commit-config.yaml` chạy kiểm tra tự động trong < 0.2s
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cấu hình hoàn chỉnh `pyproject.toml` + `.pre-commit-config.yaml` chạy kiểm tra tự động trong < 0.2s; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cấu hình quy tắc `ruff check` + `ruff format` (thay Flake8/Black/isort nhanh gấp 50×) và m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Linting, Formatting & Kiểm Soát Chất Lượng Tự Động Với `ruff` & `pre-commit`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình quy tắc `ruff check` + `ruff format` (thay Flake8/Black/isort nhanh gấp 50×) và móc kiểm tra trước khi commit.
- Bài 2: Triển khai & kiểm chứng Cấu hình hoàn chỉnh `pyproject.toml` + `.pre-commit-config.yaml` chạy kiểm tra tự động trong < 0.2s
- Sản phẩm đầu ra kiểm chứng: Cấu hình hoàn chỉnh `pyproject.toml` + `.pre-commit-config.yaml` chạy kiểm tra tự động trong < 0.2s

**Tags:** #k1_core_library #day72 #ruff #precommit #linting

---

## Day 73 — `pytest` Cốt Lõi: Assertions, `parametrize`, `raises` & Tổ Chức Thư Mục Test
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết bộ test bảng dữ liệu (table-driven tests) kiểm phủ nhanh hàng chục ca biên chỉ trong 1 hàm.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 74: Fixtures, `conftest.py`, `tmp_path`, `monkeypatch` & Vòng Đời Tài Nguyên (Tái sử dụng dữ liệu test sạch, cô lập hệ thống tệp và biến môi trường không làm bẩn máy thật.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test `test_discount_matrix.py` phủ 15 kịch bản chiết khấu bằng `@pytest.mark.parametrize`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test `test_discount_matrix.py` phủ 15 kịch bản chiết khấu bằng `@pytest.mark.parametrize`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết bộ test bảng dữ liệu (table-driven tests) kiểm phủ nhanh hàng chục ca biên chỉ trong
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `pytest` Cốt Lõi: Assertions, `parametrize`, `raises` & Tổ Chức Thư Mục Test
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết bộ test bảng dữ liệu (table-driven tests) kiểm phủ nhanh hàng chục ca biên chỉ trong 1 hàm.
- Bài 2: Triển khai & kiểm chứng Bộ test `test_discount_matrix.py` phủ 15 kịch bản chiết khấu bằng `@pytest.mark.parametrize`
- Sản phẩm đầu ra kiểm chứng: Bộ test `test_discount_matrix.py` phủ 15 kịch bản chiết khấu bằng `@pytest.mark.parametrize`

**Tags:** #k1_core_library #day73 #pytest #parametrize #unit_testing

---

## Day 74 — Fixtures, `conftest.py`, `tmp_path`, `monkeypatch` & Vòng Đời Tài Nguyên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tái sử dụng dữ liệu test sạch, cô lập hệ thống tệp và biến môi trường không làm bẩn máy thật.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 73 (`pytest` Cốt Lõi: Assertions, `parametrize`, `raises` & Tổ Chức Thư Mục Test): Viết bộ test bảng dữ liệu (table-driven tests) kiểm phủ nhanh hàng chục ca biên chỉ trong 1 hàm.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 75: Test Doubles: Fake, Stub, Spy & `unittest.mock` (`patch`, `spec=True`) (Phân biệt khi nào nên dùng Fake thay vì Mock quá tay; tránh bug mock sai chữ ký nhờ `autospec=True`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ fixture `conftest.py` tạo kho SQLite tạm + thư mục cấu hình cô lập cho toàn bộ test suite
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ fixture `conftest.py` tạo kho SQLite tạm + thư mục cấu hình cô lập cho toàn bộ test suite; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tái sử dụng dữ liệu test sạch, cô lập hệ thống tệp và biến môi trường không làm bẩn máy th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Fixtures, `conftest.py`, `tmp_path`, `monkeypatch` & Vòng Đời Tài Nguyên
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tái sử dụng dữ liệu test sạch, cô lập hệ thống tệp và biến môi trường không làm bẩn máy thật.
- Bài 2: Triển khai & kiểm chứng Bộ fixture `conftest.py` tạo kho SQLite tạm + thư mục cấu hình cô lập cho toàn bộ test suite
- Sản phẩm đầu ra kiểm chứng: Bộ fixture `conftest.py` tạo kho SQLite tạm + thư mục cấu hình cô lập cho toàn bộ test suite

**Tags:** #k1_core_library #day74 #fixtures #tmp_path #monkeypatch

---

## Day 75 — Test Doubles: Fake, Stub, Spy & `unittest.mock` (`patch`, `spec=True`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt khi nào nên dùng Fake thay vì Mock quá tay; tránh bug mock sai chữ ký nhờ `autospec=True`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 73 (`pytest` Cốt Lõi: Assertions, `parametrize`, `raises` & Tổ Chức Thư Mục Test): Viết bộ test bảng dữ liệu (table-driven tests) kiểm phủ nhanh hàng chục ca biên chỉ trong 1 hàm.; Day 74 (Fixtures, `conftest.py`, `tmp_path`, `monkeypatch` & Vòng Đời Tài Nguyên): Tái sử dụng dữ liệu test sạch, cô lập hệ thống tệp và biến môi trường không làm bẩn máy thật.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 76: Property-Based Testing Với `Hypothesis` Tìm Bug Ẩn Tự Động (Thay vì tự nghĩ từng ví dụ, khai báo bất biến (invariant) để Hypothesis tự sinh hàng trăm đầu vào quái dị.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test `test_payment_gateway.py` mô phỏng lỗi timeout, retry và phản hồi HTTP bằng Fake + `autospec`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test `test_payment_gateway.py` mô phỏng lỗi timeout, retry và phản hồi HTTP bằng Fake + `autospec`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt khi nào nên dùng Fake thay vì Mock quá tay; tránh bug mock sai chữ ký nhờ `autos
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Test Doubles: Fake, Stub, Spy & `unittest.mock` (`patch`, `spec=True`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt khi nào nên dùng Fake thay vì Mock quá tay
- Bài 2: tránh bug mock sai chữ ký nhờ `autospec=True`.
- Sản phẩm đầu ra kiểm chứng: Bộ test `test_payment_gateway.py` mô phỏng lỗi timeout, retry và phản hồi HTTP bằng Fake + `autospec`

**Tags:** #k1_core_library #day75 #mocking #fakes #autospec

---

## Day 76 — Property-Based Testing Với `Hypothesis` Tìm Bug Ẩn Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thay vì tự nghĩ từng ví dụ, khai báo bất biến (invariant) để Hypothesis tự sinh hàng trăm đầu vào quái dị.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 73 (`pytest` Cốt Lõi: Assertions, `parametrize`, `raises` & Tổ Chức Thư Mục Test): Viết bộ test bảng dữ liệu (table-driven tests) kiểm phủ nhanh hàng chục ca biên chỉ trong 1 hàm.; Day 74 (Fixtures, `conftest.py`, `tmp_path`, `monkeypatch` & Vòng Đời Tài Nguyên): Tái sử dụng dữ liệu test sạch, cô lập hệ thống tệp và biến môi trường không làm bẩn máy thật.; Day 75 (Test Doubles: Fake, Stub, Spy & `unittest.mock` (`patch`, `spec=True`)): Phân biệt khi nào nên dùng Fake thay vì Mock quá tay; tránh bug mock sai chữ ký nhờ `autospec=True`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 77: Quy Trình TDD (Red-Green-Refactor) & Đo Độ Phủ Nhánh (`pytest-cov`) (Thực hành viết test trước khi cài đặt, đọc báo cáo branch coverage để tìm nhánh lỗi chưa được kiểm tra.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test `test_serializer_properties.py` chứng minh bất biến `decode(encode(x)) == x` trên mọi chuỗi Unicode
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test `test_serializer_properties.py` chứng minh bất biến `decode(encode(x)) == x` trên mọi chuỗi Unicode; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thay vì tự nghĩ từng ví dụ, khai báo bất biến (invariant) để Hypothesis tự sinh hàng trăm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Property-Based Testing Với `Hypothesis` Tìm Bug Ẩn Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay vì tự nghĩ từng ví dụ, khai báo bất biến (invariant) để Hypothesis tự sinh hàng trăm đầu vào quái dị.
- Bài 2: Triển khai & kiểm chứng Bộ test `test_serializer_properties.py` chứng minh bất biến `decode(encode(x)) == x` trên mọi chuỗi Unicode
- Sản phẩm đầu ra kiểm chứng: Bộ test `test_serializer_properties.py` chứng minh bất biến `decode(encode(x)) == x` trên mọi chuỗi Unicode

**Tags:** #k1_core_library #day76 #hypothesis #property_testing #fuzzing

---

## Day 77 — Quy Trình TDD (Red-Green-Refactor) & Đo Độ Phủ Nhánh (`pytest-cov`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thực hành viết test trước khi cài đặt, đọc báo cáo branch coverage để tìm nhánh lỗi chưa được kiểm tra.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 73 (`pytest` Cốt Lõi: Assertions, `parametrize`, `raises` & Tổ Chức Thư Mục Test): Viết bộ test bảng dữ liệu (table-driven tests) kiểm phủ nhanh hàng chục ca biên chỉ trong 1 hàm.; Day 74 (Fixtures, `conftest.py`, `tmp_path`, `monkeypatch` & Vòng Đời Tài Nguyên): Tái sử dụng dữ liệu test sạch, cô lập hệ thống tệp và biến môi trường không làm bẩn máy thật.; Day 75 (Test Doubles: Fake, Stub, Spy & `unittest.mock` (`patch`, `spec=True`)): Phân biệt khi nào nên dùng Fake thay vì Mock quá tay; tránh bug mock sai chữ ký nhờ `autospec=True`.; Day 76 (Property-Based Testing Với `Hypothesis` Tìm Bug Ẩn Tự Động): Thay vì tự nghĩ từng ví dụ, khai báo bất biến (invariant) để Hypothesis tự sinh hàng trăm đầu vào qu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 78: Gỡ Lỗi Chuyên Sâu: `breakpoint()`, `pdb`, `traceback` & Structured Logging (Đặt breakpoint điều kiện, kiểm tra frame stack khi crash và ghi log JSON có correlation ID.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Xây dựng module `cron_parser.py` theo 5 vòng Red-Green-Refactor đạt ≥ 95% branch coverage
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Xây dựng module `cron_parser.py` theo 5 vòng Red-Green-Refactor đạt ≥ 95% branch coverage; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thực hành viết test trước khi cài đặt, đọc báo cáo branch coverage để tìm nhánh lỗi chưa đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quy Trình TDD (Red-Green-Refactor) & Đo Độ Phủ Nhánh (`pytest-cov`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực hành viết test trước khi cài đặt, đọc báo cáo branch coverage để tìm nhánh lỗi chưa được kiểm tra.
- Bài 2: Triển khai & kiểm chứng Xây dựng module `cron_parser.py` theo 5 vòng Red-Green-Refactor đạt ≥ 95% branch coverage
- Sản phẩm đầu ra kiểm chứng: Xây dựng module `cron_parser.py` theo 5 vòng Red-Green-Refactor đạt ≥ 95% branch coverage

**Tags:** #k1_core_library #day77 #tdd #coverage #branch_coverage

---

## Day 78 — Gỡ Lỗi Chuyên Sâu: `breakpoint()`, `pdb`, `traceback` & Structured Logging
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đặt breakpoint điều kiện, kiểm tra frame stack khi crash và ghi log JSON có correlation ID.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 74 (Fixtures, `conftest.py`, `tmp_path`, `monkeypatch` & Vòng Đời Tài Nguyên): Tái sử dụng dữ liệu test sạch, cô lập hệ thống tệp và biến môi trường không làm bẩn máy thật.; Day 75 (Test Doubles: Fake, Stub, Spy & `unittest.mock` (`patch`, `spec=True`)): Phân biệt khi nào nên dùng Fake thay vì Mock quá tay; tránh bug mock sai chữ ký nhờ `autospec=True`.; Day 76 (Property-Based Testing Với `Hypothesis` Tìm Bug Ẩn Tự Động): Thay vì tự nghĩ từng ví dụ, khai báo bất biến (invariant) để Hypothesis tự sinh hàng trăm đầu vào qu; Day 77 (Quy Trình TDD (Red-Green-Refactor) & Đo Độ Phủ Nhánh (`pytest-cov`)): Thực hành viết test trước khi cài đặt, đọc báo cáo branch coverage để tìm nhánh lỗi chưa được kiểm t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 79: Xác Thực & Chuyển Đổi Dữ Liệu Tốc Độ Rust Với `Pydantic v2` (Dùng `BaseModel`, `Field`, `field_validator`, `model_validator`, `TypeAdapter` và `BaseSettings`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bài thực hành chẩn đoán và sửa 5 lỗi tinh vi (race, floating-point, encoding, mutation) bằng `pdb`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bài thực hành chẩn đoán và sửa 5 lỗi tinh vi (race, floating-point, encoding, mutation) bằng `pdb`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đặt breakpoint điều kiện, kiểm tra frame stack khi crash và ghi log JSON có correlation ID
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Gỡ Lỗi Chuyên Sâu: `breakpoint()`, `pdb`, `traceback` & Structured Logging
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặt breakpoint điều kiện, kiểm tra frame stack khi crash và ghi log JSON có correlation ID.
- Bài 2: Triển khai & kiểm chứng Bài thực hành chẩn đoán và sửa 5 lỗi tinh vi (race, floating-point, encoding, mutation) bằng `pdb`
- Sản phẩm đầu ra kiểm chứng: Bài thực hành chẩn đoán và sửa 5 lỗi tinh vi (race, floating-point, encoding, mutation) bằng `pdb`

**Tags:** #k1_core_library #day78 #debugging #pdb #structured_logging

---

## Day 79 — Xác Thực & Chuyển Đổi Dữ Liệu Tốc Độ Rust Với `Pydantic v2`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng `BaseModel`, `Field`, `field_validator`, `model_validator`, `TypeAdapter` và `BaseSettings`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 75 (Test Doubles: Fake, Stub, Spy & `unittest.mock` (`patch`, `spec=True`)): Phân biệt khi nào nên dùng Fake thay vì Mock quá tay; tránh bug mock sai chữ ký nhờ `autospec=True`.; Day 76 (Property-Based Testing Với `Hypothesis` Tìm Bug Ẩn Tự Động): Thay vì tự nghĩ từng ví dụ, khai báo bất biến (invariant) để Hypothesis tự sinh hàng trăm đầu vào qu; Day 77 (Quy Trình TDD (Red-Green-Refactor) & Đo Độ Phủ Nhánh (`pytest-cov`)): Thực hành viết test trước khi cài đặt, đọc báo cáo branch coverage để tìm nhánh lỗi chưa được kiểm t; Day 78 (Gỡ Lỗi Chuyên Sâu: `breakpoint()`, `pdb`, `traceback` & Structured Logging): Đặt breakpoint điều kiện, kiểm tra frame stack khi crash và ghi log JSON có correlation ID.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 80: Cơ Sở Dữ Liệu Nhúng `sqlite3` Chuẩn Python: Transaction, WAL & Prepared Statements (Dùng SQLite tích hợp sẵn cho app offline/CLI: bật chế độ WAL, dùng tham số `?` chống SQL Injection.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `app_config_schema.py` xác thực cấu hình JSON/ENV chặt chẽ và xuất JSON Schema tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `app_config_schema.py` xác thực cấu hình JSON/ENV chặt chẽ và xuất JSON Schema tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng `BaseModel`, `Field`, `field_validator`, `model_validator`, `TypeAdapter` và `BaseSet
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xác Thực & Chuyển Đổi Dữ Liệu Tốc Độ Rust Với `Pydantic v2`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `BaseModel`, `Field`, `field_validator`, `model_validator`, `TypeAdapter` và `BaseSettings`.
- Bài 2: Triển khai & kiểm chứng Module `app_config_schema.py` xác thực cấu hình JSON/ENV chặt chẽ và xuất JSON Schema tự động
- Sản phẩm đầu ra kiểm chứng: Module `app_config_schema.py` xác thực cấu hình JSON/ENV chặt chẽ và xuất JSON Schema tự động

**Tags:** #k1_core_library #day79 #pydantic #validation #settings

---

## Day 80 — Cơ Sở Dữ Liệu Nhúng `sqlite3` Chuẩn Python: Transaction, WAL & Prepared Statements
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng SQLite tích hợp sẵn cho app offline/CLI: bật chế độ WAL, dùng tham số `?` chống SQL Injection.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 76 (Property-Based Testing Với `Hypothesis` Tìm Bug Ẩn Tự Động): Thay vì tự nghĩ từng ví dụ, khai báo bất biến (invariant) để Hypothesis tự sinh hàng trăm đầu vào qu; Day 77 (Quy Trình TDD (Red-Green-Refactor) & Đo Độ Phủ Nhánh (`pytest-cov`)): Thực hành viết test trước khi cài đặt, đọc báo cáo branch coverage để tìm nhánh lỗi chưa được kiểm t; Day 78 (Gỡ Lỗi Chuyên Sâu: `breakpoint()`, `pdb`, `traceback` & Structured Logging): Đặt breakpoint điều kiện, kiểm tra frame stack khi crash và ghi log JSON có correlation ID.; Day 79 (Xác Thực & Chuyển Đổi Dữ Liệu Tốc Độ Rust Với `Pydantic v2`): Dùng `BaseModel`, `Field`, `field_validator`, `model_validator`, `TypeAdapter` và `BaseSettings`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 81: Ôn Tập Tích Lũy Chương 4: Đánh Giá Thiết Kế & Kiểm Thử Phần Mềm (Tổng hợp OOP, Protocol, Typing, Pydantic v2 và Pytest qua bài kiểm tra kiến trúc 20 câu kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện nhỏ `local_kv_sqlite.py` lưu trữ bền bỉ có chỉ mục tìm kiếm và kiểm thử rollback khi lỗi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện nhỏ `local_kv_sqlite.py` lưu trữ bền bỉ có chỉ mục tìm kiếm và kiểm thử rollback khi lỗi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng SQLite tích hợp sẵn cho app offline/CLI: bật chế độ WAL, dùng tham số `?` chống SQL I
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cơ Sở Dữ Liệu Nhúng `sqlite3` Chuẩn Python: Transaction, WAL & Prepared Statements
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng SQLite tích hợp sẵn cho app offline/CLI: bật chế độ WAL, dùng tham số `?` chống SQL Injection.
- Bài 2: Triển khai & kiểm chứng Thư viện nhỏ `local_kv_sqlite.py` lưu trữ bền bỉ có chỉ mục tìm kiếm và kiểm thử rollback khi lỗi
- Sản phẩm đầu ra kiểm chứng: Thư viện nhỏ `local_kv_sqlite.py` lưu trữ bền bỉ có chỉ mục tìm kiếm và kiểm thử rollback khi lỗi

**Tags:** #k1_core_library #day80 #sqlite3 #wal #transactions

---

## Day 81 — Ôn Tập Tích Lũy Chương 4: Đánh Giá Thiết Kế & Kiểm Thử Phần Mềm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code | Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp OOP, Protocol, Typing, Pydantic v2 và Pytest qua bài kiểm tra kiến trúc 20 câu kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 77 (Quy Trình TDD (Red-Green-Refactor) & Đo Độ Phủ Nhánh (`pytest-cov`)): Thực hành viết test trước khi cài đặt, đọc báo cáo branch coverage để tìm nhánh lỗi chưa được kiểm t; Day 78 (Gỡ Lỗi Chuyên Sâu: `breakpoint()`, `pdb`, `traceback` & Structured Logging): Đặt breakpoint điều kiện, kiểm tra frame stack khi crash và ghi log JSON có correlation ID.; Day 79 (Xác Thực & Chuyển Đổi Dữ Liệu Tốc Độ Rust Với `Pydantic v2`): Dùng `BaseModel`, `Field`, `field_validator`, `model_validator`, `TypeAdapter` và `BaseSettings`.; Day 80 (Cơ Sở Dữ Liệu Nhúng `sqlite3` Chuẩn Python: Transaction, WAL & Prepared Statements): Dùng SQLite tích hợp sẵn cho app offline/CLI: bật chế độ WAL, dùng tham số `?` chống SQL Injection.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tái cấu trúc & đạt 100% pass `mypy --strict`, `ruff`, `pytest --cov` trên dự án `inventory_clean_arch`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tái cấu trúc & đạt 100% pass `mypy --strict`, `ruff`, `pytest --cov` trên dự án `inventory_clean_arch`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp OOP, Protocol, Typing, Pydantic v2 và Pytest qua bài kiểm tra kiến trúc 20 câu kè
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Đánh Giá Thiết Kế & Kiểm Thử Phần Mềm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp OOP, Protocol, Typing, Pydantic v2 và Pytest qua bài kiểm tra kiến trúc 20 câu kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Tái cấu trúc & đạt 100% pass `mypy --strict`, `ruff`, `pytest --cov` trên dự án `inventory_clean_arch`
- Sản phẩm đầu ra kiểm chứng: Tái cấu trúc & đạt 100% pass `mypy --strict`, `ruff`, `pytest --cov` trên dự án `inventory_clean_arch`

**Tags:** #k1_core_library #day81 #review #oop #testing #quality

---

# Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời

## Day 82 — Decorator Có Tham Số, Class Decorator & Bảo Toàn Metadata Với `functools.wraps`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Decorator, Generator, Context Manager, Descriptor & Metaclass | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết decorator đo thời gian, retry có exponential backoff và cache kết quả có TTL.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 83: Iterator Protocol, Generator (`yield`, `yield from`) & Xử Lý Luồng Dữ Liệu Lớn (Xây dựng pipeline lazy xử lý tệp log hàng GB chỉ tốn vài MB RAM thay vì nạp hết vào list.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `resilience_decorators.py` cài `@retry_backoff` và `@ttl_cache` chạy pass 10 test case
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `resilience_decorators.py` cài `@retry_backoff` và `@ttl_cache` chạy pass 10 test case; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết decorator đo thời gian, retry có exponential backoff và cache kết quả có TTL.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Decorator Có Tham Số, Class Decorator & Bảo Toàn Metadata Với `functools.wraps`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết decorator đo thời gian, retry có exponential backoff và cache kết quả có TTL.
- Bài 2: Triển khai & kiểm chứng Module `resilience_decorators.py` cài `@retry_backoff` và `@ttl_cache` chạy pass 10 test case
- Sản phẩm đầu ra kiểm chứng: Module `resilience_decorators.py` cài `@retry_backoff` và `@ttl_cache` chạy pass 10 test case

**Tags:** #k1_core_library #day82 #decorator #wraps #retry

---

## Day 83 — Iterator Protocol, Generator (`yield`, `yield from`) & Xử Lý Luồng Dữ Liệu Lớn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Decorator, Generator, Context Manager, Descriptor & Metaclass | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây dựng pipeline lazy xử lý tệp log hàng GB chỉ tốn vài MB RAM thay vì nạp hết vào list.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 82 (Decorator Có Tham Số, Class Decorator & Bảo Toàn Metadata Với `functools.wraps`): Viết decorator đo thời gian, retry có exponential backoff và cache kết quả có TTL.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 84: Context Manager (`__enter__`/`__exit__`, `contextlib.ExitStack`) (Quản lý tài nguyên an toàn (khóa file, kết nối, đo thời gian) và gom nhiều context động với `ExitStack`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `stream_log_analyzer.py` đọc luồng 500.000 dòng giả lập với mức dùng RAM hằng số $O(1)$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `stream_log_analyzer.py` đọc luồng 500.000 dòng giả lập với mức dùng RAM hằng số $O(1)$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây dựng pipeline lazy xử lý tệp log hàng GB chỉ tốn vài MB RAM thay vì nạp hết vào list.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Iterator Protocol, Generator (`yield`, `yield from`) & Xử Lý Luồng Dữ Liệu Lớn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng pipeline lazy xử lý tệp log hàng GB chỉ tốn vài MB RAM thay vì nạp hết vào list.
- Bài 2: Triển khai & kiểm chứng Pipeline `stream_log_analyzer.py` đọc luồng 500.000 dòng giả lập với mức dùng RAM hằng số $O(1)$
- Sản phẩm đầu ra kiểm chứng: Pipeline `stream_log_analyzer.py` đọc luồng 500.000 dòng giả lập với mức dùng RAM hằng số $O(1)$

**Tags:** #k1_core_library #day83 #generator #iterator #lazy_streaming

---

## Day 84 — Context Manager (`__enter__`/`__exit__`, `contextlib.ExitStack`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Decorator, Generator, Context Manager, Descriptor & Metaclass | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quản lý tài nguyên an toàn (khóa file, kết nối, đo thời gian) và gom nhiều context động với `ExitStack`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 82 (Decorator Có Tham Số, Class Decorator & Bảo Toàn Metadata Với `functools.wraps`): Viết decorator đo thời gian, retry có exponential backoff và cache kết quả có TTL.; Day 83 (Iterator Protocol, Generator (`yield`, `yield from`) & Xử Lý Luồng Dữ Liệu Lớn): Xây dựng pipeline lazy xử lý tệp log hàng GB chỉ tốn vài MB RAM thay vì nạp hết vào list.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 85: Descriptor Protocol (`__get__`, `__set__`, `__set_name__`) — Cơ Chế Của `@property` & ORM (Phân biệt Data Descriptor vs Non-Data Descriptor và cách SQLAlchemy/Django ánh xạ cột dữ liệu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `resource_guards.py` cài `atomic_directory_lock` và `timed_stage` hỗ trợ ngoại lệ an toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `resource_guards.py` cài `atomic_directory_lock` và `timed_stage` hỗ trợ ngoại lệ an toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quản lý tài nguyên an toàn (khóa file, kết nối, đo thời gian) và gom nhiều context động vớ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Context Manager (`__enter__`/`__exit__`, `contextlib.ExitStack`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý tài nguyên an toàn (khóa file, kết nối, đo thời gian) và gom nhiều context động với `ExitStack`.
- Bài 2: Triển khai & kiểm chứng Module `resource_guards.py` cài `atomic_directory_lock` và `timed_stage` hỗ trợ ngoại lệ an toàn
- Sản phẩm đầu ra kiểm chứng: Module `resource_guards.py` cài `atomic_directory_lock` và `timed_stage` hỗ trợ ngoại lệ an toàn

**Tags:** #k1_core_library #day84 #context_manager #exitstack #contextlib

---

## Day 85 — Descriptor Protocol (`__get__`, `__set__`, `__set_name__`) — Cơ Chế Của `@property` & ORM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Decorator, Generator, Context Manager, Descriptor & Metaclass | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt Data Descriptor vs Non-Data Descriptor và cách SQLAlchemy/Django ánh xạ cột dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 82 (Decorator Có Tham Số, Class Decorator & Bảo Toàn Metadata Với `functools.wraps`): Viết decorator đo thời gian, retry có exponential backoff và cache kết quả có TTL.; Day 83 (Iterator Protocol, Generator (`yield`, `yield from`) & Xử Lý Luồng Dữ Liệu Lớn): Xây dựng pipeline lazy xử lý tệp log hàng GB chỉ tốn vài MB RAM thay vì nạp hết vào list.; Day 84 (Context Manager (`__enter__`/`__exit__`, `contextlib.ExitStack`)): Quản lý tài nguyên an toàn (khóa file, kết nối, đo thời gian) và gom nhiều context động với `ExitSta
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 86: `__init_subclass__`, Class Decorators & Metaclass (`type`, `__new__`) (Khi nào dùng `__init_subclass__` gọn nhẹ vs khi nào thực sự cần Metaclass để tự đăng ký plugin.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mini-validator `field_descriptors.py` tự cài `PositiveInt`, `BoundedFloat` và `NonEmptyStr` bằng Descriptor
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mini-validator `field_descriptors.py` tự cài `PositiveInt`, `BoundedFloat` và `NonEmptyStr` bằng Descriptor; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt Data Descriptor vs Non-Data Descriptor và cách SQLAlchemy/Django ánh xạ cột dữ l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Descriptor Protocol (`__get__`, `__set__`, `__set_name__`) — Cơ Chế Của `@property` & ORM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt Data Descriptor vs Non-Data Descriptor và cách SQLAlchemy/Django ánh xạ cột dữ liệu.
- Bài 2: Triển khai & kiểm chứng Mini-validator `field_descriptors.py` tự cài `PositiveInt`, `BoundedFloat` và `NonEmptyStr` bằng Descriptor
- Sản phẩm đầu ra kiểm chứng: Mini-validator `field_descriptors.py` tự cài `PositiveInt`, `BoundedFloat` và `NonEmptyStr` bằng Descriptor

**Tags:** #k1_core_library #day85 #descriptor #orm_internals #python_data_model

---

## Day 86 — `__init_subclass__`, Class Decorators & Metaclass (`type`, `__new__`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Decorator, Generator, Context Manager, Descriptor & Metaclass | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khi nào dùng `__init_subclass__` gọn nhẹ vs khi nào thực sự cần Metaclass để tự đăng ký plugin.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 82 (Decorator Có Tham Số, Class Decorator & Bảo Toàn Metadata Với `functools.wraps`): Viết decorator đo thời gian, retry có exponential backoff và cache kết quả có TTL.; Day 83 (Iterator Protocol, Generator (`yield`, `yield from`) & Xử Lý Luồng Dữ Liệu Lớn): Xây dựng pipeline lazy xử lý tệp log hàng GB chỉ tốn vài MB RAM thay vì nạp hết vào list.; Day 84 (Context Manager (`__enter__`/`__exit__`, `contextlib.ExitStack`)): Quản lý tài nguyên an toàn (khóa file, kết nối, đo thời gian) và gom nhiều context động với `ExitSta; Day 85 (Descriptor Protocol (`__get__`, `__set__`, `__set_name__`) — Cơ Chế Của `@property` & ORM): Phân biệt Data Descriptor vs Non-Data Descriptor và cách SQLAlchemy/Django ánh xạ cột dữ liệu.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 87: Phân Tích Mã Nguồn Với Module `ast` & `inspect` (Duyệt cây cú pháp trừu tượng `ast.NodeVisitor`, viết rule kiểm tra code tĩnh tùy chỉnh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `plugin_registry.py` tự động đăng ký và xác thực chữ ký plugin khi khai báo class con
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `plugin_registry.py` tự động đăng ký và xác thực chữ ký plugin khi khai báo class con; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khi nào dùng `__init_subclass__` gọn nhẹ vs khi nào thực sự cần Metaclass để tự đăng ký pl
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `__init_subclass__`, Class Decorators & Metaclass (`type`, `__new__`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi nào dùng `__init_subclass__` gọn nhẹ vs khi nào thực sự cần Metaclass để tự đăng ký plugin.
- Bài 2: Triển khai & kiểm chứng Hệ thống `plugin_registry.py` tự động đăng ký và xác thực chữ ký plugin khi khai báo class con
- Sản phẩm đầu ra kiểm chứng: Hệ thống `plugin_registry.py` tự động đăng ký và xác thực chữ ký plugin khi khai báo class con

**Tags:** #k1_core_library #day86 #metaclass #init_subclass #plugin_system

---

## Day 87 — Phân Tích Mã Nguồn Với Module `ast` & `inspect`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Decorator, Generator, Context Manager, Descriptor & Metaclass | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Duyệt cây cú pháp trừu tượng `ast.NodeVisitor`, viết rule kiểm tra code tĩnh tùy chỉnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 83 (Iterator Protocol, Generator (`yield`, `yield from`) & Xử Lý Luồng Dữ Liệu Lớn): Xây dựng pipeline lazy xử lý tệp log hàng GB chỉ tốn vài MB RAM thay vì nạp hết vào list.; Day 84 (Context Manager (`__enter__`/`__exit__`, `contextlib.ExitStack`)): Quản lý tài nguyên an toàn (khóa file, kết nối, đo thời gian) và gom nhiều context động với `ExitSta; Day 85 (Descriptor Protocol (`__get__`, `__set__`, `__set_name__`) — Cơ Chế Của `@property` & ORM): Phân biệt Data Descriptor vs Non-Data Descriptor và cách SQLAlchemy/Django ánh xạ cột dữ liệu.; Day 86 (`__init_subclass__`, Class Decorators & Metaclass (`type`, `__new__`)): Khi nào dùng `__init_subclass__` gọn nhẹ vs khi nào thực sự cần Metaclass để tự đăng ký plugin.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mini-linter `ast_guard.py` tự động phát hiện lời gọi `eval()`, bare `except:` và hàm quá 50 dòng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mini-linter `ast_guard.py` tự động phát hiện lời gọi `eval()`, bare `except:` và hàm quá 50 dòng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Duyệt cây cú pháp trừu tượng `ast.NodeVisitor`, viết rule kiểm tra code tĩnh tùy chỉnh.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phân Tích Mã Nguồn Với Module `ast` & `inspect`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Duyệt cây cú pháp trừu tượng `ast.NodeVisitor`, viết rule kiểm tra code tĩnh tùy chỉnh.
- Bài 2: Triển khai & kiểm chứng Mini-linter `ast_guard.py` tự động phát hiện lời gọi `eval()`, bare `except:` và hàm quá 50 dòng
- Sản phẩm đầu ra kiểm chứng: Mini-linter `ast_guard.py` tự động phát hiện lời gọi `eval()`, bare `except:` và hàm quá 50 dòng

**Tags:** #k1_core_library #day87 #ast #inspect #static_analysis

---

## Day 88 — CPython Bytecode, Module `dis`, Frame Object & Vòng Lặp Đánh Giá PVM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: CPython Internals, Bộ nhớ, JIT & Profiling 2026 | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc mã bytecode của hàm Python để hiểu vì sao biến cục bộ (`LOAD_FAST`) nhanh hơn biến toàn cục.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 89: Quản Lý Bộ Nhớ: Reference Counting, Cyclic GC, `weakref` & `tracemalloc` (Cơ chế dọn rác 3 thế hệ, nguyên nhân rò rỉ bộ nhớ vòng tham chiếu và cách bắt memory leak bằng `tracemalloc`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `bytecode_compare.py` dùng `dis` so sánh bytecode của vòng lặp `for`, `listcomp` và `map`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `bytecode_compare.py` dùng `dis` so sánh bytecode của vòng lặp `for`, `listcomp` và `map`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc mã bytecode của hàm Python để hiểu vì sao biến cục bộ (`LOAD_FAST`) nhanh hơn biến toà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: CPython Bytecode, Module `dis`, Frame Object & Vòng Lặp Đánh Giá PVM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc mã bytecode của hàm Python để hiểu vì sao biến cục bộ (`LOAD_FAST`) nhanh hơn biến toàn cục.
- Bài 2: Triển khai & kiểm chứng Script `bytecode_compare.py` dùng `dis` so sánh bytecode của vòng lặp `for`, `listcomp` và `map`
- Sản phẩm đầu ra kiểm chứng: Script `bytecode_compare.py` dùng `dis` so sánh bytecode của vòng lặp `for`, `listcomp` và `map`

**Tags:** #k1_core_library #day88 #cpython #bytecode #dis

---

## Day 89 — Quản Lý Bộ Nhớ: Reference Counting, Cyclic GC, `weakref` & `tracemalloc`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: CPython Internals, Bộ nhớ, JIT & Profiling 2026 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cơ chế dọn rác 3 thế hệ, nguyên nhân rò rỉ bộ nhớ vòng tham chiếu và cách bắt memory leak bằng `tracemalloc`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 88 (CPython Bytecode, Module `dis`, Frame Object & Vòng Lặp Đánh Giá PVM): Đọc mã bytecode của hàm Python để hiểu vì sao biến cục bộ (`LOAD_FAST`) nhanh hơn biến toàn cục.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 90: Experimental JIT (Python 3.14) & Statistical Profiling (`cProfile`, `py-spy`, Tachyon) (Cách Copy-and-Patch JIT hoạt động, đo điểm nghẽn CPU bằng flamegraph và profiling ít overhead.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lab `leak_hunter.py` tái hiện 1 memory leak vòng tham chiếu, đo bằng `tracemalloc` và triệt tiêu bằng `weakref`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lab `leak_hunter.py` tái hiện 1 memory leak vòng tham chiếu, đo bằng `tracemalloc` và triệt tiêu bằng `weakref`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cơ chế dọn rác 3 thế hệ, nguyên nhân rò rỉ bộ nhớ vòng tham chiếu và cách bắt memory leak
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quản Lý Bộ Nhớ: Reference Counting, Cyclic GC, `weakref` & `tracemalloc`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cơ chế dọn rác 3 thế hệ, nguyên nhân rò rỉ bộ nhớ vòng tham chiếu và cách bắt memory leak bằng `tracemalloc`.
- Bài 2: Triển khai & kiểm chứng Lab `leak_hunter.py` tái hiện 1 memory leak vòng tham chiếu, đo bằng `tracemalloc` và triệt tiêu bằng `weakref`
- Sản phẩm đầu ra kiểm chứng: Lab `leak_hunter.py` tái hiện 1 memory leak vòng tham chiếu, đo bằng `tracemalloc` và triệt tiêu bằng `weakref`

**Tags:** #k1_core_library #day89 #memory #gc #weakref #tracemalloc

---

## Day 90 — Experimental JIT (Python 3.14) & Statistical Profiling (`cProfile`, `py-spy`, Tachyon)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: CPython Internals, Bộ nhớ, JIT & Profiling 2026 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cách Copy-and-Patch JIT hoạt động, đo điểm nghẽn CPU bằng flamegraph và profiling ít overhead.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 88 (CPython Bytecode, Module `dis`, Frame Object & Vòng Lặp Đánh Giá PVM): Đọc mã bytecode của hàm Python để hiểu vì sao biến cục bộ (`LOAD_FAST`) nhanh hơn biến toàn cục.; Day 89 (Quản Lý Bộ Nhớ: Reference Counting, Cyclic GC, `weakref` & `tracemalloc`): Cơ chế dọn rác 3 thế hệ, nguyên nhân rò rỉ bộ nhớ vòng tham chiếu và cách bắt memory leak bằng `trac
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 91: Xử Lý Nhị Phân Zero-Copy Với `memoryview`, `bytearray`, `struct` & `mmap` (Đọc/ghi header tệp nhị phân (PNG/WAV/gói tin mạng) không sao chép thừa bộ nhớ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo benchmark `perf_profile_lab.py` xác định hàm chiếm 80% CPU và tối ưu giảm thời gian chạy ≥ 5×
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo benchmark `perf_profile_lab.py` xác định hàm chiếm 80% CPU và tối ưu giảm thời gian chạy ≥ 5×; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cách Copy-and-Patch JIT hoạt động, đo điểm nghẽn CPU bằng flamegraph và profiling ít overh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Experimental JIT (Python 3.14) & Statistical Profiling (`cProfile`, `py-spy`, Tachyon)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách Copy-and-Patch JIT hoạt động, đo điểm nghẽn CPU bằng flamegraph và profiling ít overhead.
- Bài 2: Triển khai & kiểm chứng Báo cáo benchmark `perf_profile_lab.py` xác định hàm chiếm 80% CPU và tối ưu giảm thời gian chạy ≥ 5×
- Sản phẩm đầu ra kiểm chứng: Báo cáo benchmark `perf_profile_lab.py` xác định hàm chiếm 80% CPU và tối ưu giảm thời gian chạy ≥ 5×

**Tags:** #k1_core_library #day90 #jit #profiling #cprofile #python314

---

## Day 91 — Xử Lý Nhị Phân Zero-Copy Với `memoryview`, `bytearray`, `struct` & `mmap`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: CPython Internals, Bộ nhớ, JIT & Profiling 2026 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc/ghi header tệp nhị phân (PNG/WAV/gói tin mạng) không sao chép thừa bộ nhớ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 88 (CPython Bytecode, Module `dis`, Frame Object & Vòng Lặp Đánh Giá PVM): Đọc mã bytecode của hàm Python để hiểu vì sao biến cục bộ (`LOAD_FAST`) nhanh hơn biến toàn cục.; Day 89 (Quản Lý Bộ Nhớ: Reference Counting, Cyclic GC, `weakref` & `tracemalloc`): Cơ chế dọn rác 3 thế hệ, nguyên nhân rò rỉ bộ nhớ vòng tham chiếu và cách bắt memory leak bằng `trac; Day 90 (Experimental JIT (Python 3.14) & Statistical Profiling (`cProfile`, `py-spy`, Tachyon)): Cách Copy-and-Patch JIT hoạt động, đo điểm nghẽn CPU bằng flamegraph và profiling ít overhead.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ đọc header `binary_header_parser.py` phân tích kích thước ảnh PNG và thông số WAV bằng `struct` + `memoryview`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ đọc header `binary_header_parser.py` phân tích kích thước ảnh PNG và thông số WAV bằng `struct` + `memoryview`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc/ghi header tệp nhị phân (PNG/WAV/gói tin mạng) không sao chép thừa bộ nhớ.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xử Lý Nhị Phân Zero-Copy Với `memoryview`, `bytearray`, `struct` & `mmap`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc/ghi header tệp nhị phân (PNG/WAV/gói tin mạng) không sao chép thừa bộ nhớ.
- Bài 2: Triển khai & kiểm chứng Bộ đọc header `binary_header_parser.py` phân tích kích thước ảnh PNG và thông số WAV bằng `struct` + `memoryview`
- Sản phẩm đầu ra kiểm chứng: Bộ đọc header `binary_header_parser.py` phân tích kích thước ảnh PNG và thông số WAV bằng `struct` + `memoryview`

**Tags:** #k1_core_library #day91 #memoryview #struct #mmap #zero_copy

---

## Day 92 — Bản Chất GIL & Free-Threaded Python Không GIL (PEP 703 / PEP 779 — Python 3.14t)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu vì sao GIL từng cản đa luồng CPU, cách bật/kiểm tra `sys._is_gil_enabled()` và viết code thread-safe dưới No-GIL.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 93: Threading An Toàn: `Lock`, `RLock`, `Event`, `Condition` & Queue Chống Deadlock (Tránh race condition, quy tắc khóa theo thứ tự chống deadlock và mẫu Producer-Consumer với `queue.Queue`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Benchmark `nogil_cpu_bench.py` so sánh chạy đơn luồng vs đa luồng CPU và chứng minh đồng bộ khóa an toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Benchmark `nogil_cpu_bench.py` so sánh chạy đơn luồng vs đa luồng CPU và chứng minh đồng bộ khóa an toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu vì sao GIL từng cản đa luồng CPU, cách bật/kiểm tra `sys._is_gil_enabled()` và viết c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bản Chất GIL & Free-Threaded Python Không GIL (PEP 703 / PEP 779 — Python 3.14t)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao GIL từng cản đa luồng CPU, cách bật/kiểm tra `sys._is_gil_enabled()` và viết code thread-safe dưới No-GIL.
- Bài 2: Triển khai & kiểm chứng Benchmark `nogil_cpu_bench.py` so sánh chạy đơn luồng vs đa luồng CPU và chứng minh đồng bộ khóa an toàn
- Sản phẩm đầu ra kiểm chứng: Benchmark `nogil_cpu_bench.py` so sánh chạy đơn luồng vs đa luồng CPU và chứng minh đồng bộ khóa an toàn

**Tags:** #k1_core_library #day92 #nogil #pep779 #free_threaded #python314

---

## Day 93 — Threading An Toàn: `Lock`, `RLock`, `Event`, `Condition` & Queue Chống Deadlock
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh race condition, quy tắc khóa theo thứ tự chống deadlock và mẫu Producer-Consumer với `queue.Queue`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 92 (Bản Chất GIL & Free-Threaded Python Không GIL (PEP 703 / PEP 779 — Python 3.14t)): Hiểu vì sao GIL từng cản đa luồng CPU, cách bật/kiểm tra `sys._is_gil_enabled()` và viết code thread
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 94: Subinterpreters Chuẩn Thư Viện (`concurrent.interpreters` — PEP 734, Python 3.14) (Chạy nhiều thông dịch viên cô lập trong cùng 1 tiến trình và truyền dữ liệu qua channel nhẹ hơn Multiprocessing.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ xử lý hàng đợi `threaded_downloader_sim.py` chạy 8 worker thread với graceful shutdown qua `Event`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ xử lý hàng đợi `threaded_downloader_sim.py` chạy 8 worker thread với graceful shutdown qua `Event`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh race condition, quy tắc khóa theo thứ tự chống deadlock và mẫu Producer-Consumer với
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Threading An Toàn: `Lock`, `RLock`, `Event`, `Condition` & Queue Chống Deadlock
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh race condition, quy tắc khóa theo thứ tự chống deadlock và mẫu Producer-Consumer với `queue.Queue`.
- Bài 2: Triển khai & kiểm chứng Bộ xử lý hàng đợi `threaded_downloader_sim.py` chạy 8 worker thread với graceful shutdown qua `Event`
- Sản phẩm đầu ra kiểm chứng: Bộ xử lý hàng đợi `threaded_downloader_sim.py` chạy 8 worker thread với graceful shutdown qua `Event`

**Tags:** #k1_core_library #day93 #threading #locks #deadlock #queue

---

## Day 94 — Subinterpreters Chuẩn Thư Viện (`concurrent.interpreters` — PEP 734, Python 3.14)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy nhiều thông dịch viên cô lập trong cùng 1 tiến trình và truyền dữ liệu qua channel nhẹ hơn Multiprocessing.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 92 (Bản Chất GIL & Free-Threaded Python Không GIL (PEP 703 / PEP 779 — Python 3.14t)): Hiểu vì sao GIL từng cản đa luồng CPU, cách bật/kiểm tra `sys._is_gil_enabled()` và viết code thread; Day 93 (Threading An Toàn: `Lock`, `RLock`, `Event`, `Condition` & Queue Chống Deadlock): Tránh race condition, quy tắc khóa theo thứ tự chống deadlock và mẫu Producer-Consumer với `queue.Qu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 95: Multiprocessing, `ProcessPoolExecutor` & Bộ Nhớ Chia Sẻ (`SharedMemory`) (Vượt qua chi phí pickle IPC khi xử lý mảng lớn giữa nhiều nhân CPU bằng `multiprocessing.shared_memory`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `subinterp_pool.py` chạy song song tác vụ CPU cô lập trên các interpreter và so sánh thời gian khởi tạo với Process
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `subinterp_pool.py` chạy song song tác vụ CPU cô lập trên các interpreter và so sánh thời gian khởi tạo với Process; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy nhiều thông dịch viên cô lập trong cùng 1 tiến trình và truyền dữ liệu qua channel nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Subinterpreters Chuẩn Thư Viện (`concurrent.interpreters` — PEP 734, Python 3.14)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy nhiều thông dịch viên cô lập trong cùng 1 tiến trình và truyền dữ liệu qua channel nhẹ hơn Multiprocessing.
- Bài 2: Triển khai & kiểm chứng Script `subinterp_pool.py` chạy song song tác vụ CPU cô lập trên các interpreter và so sánh thời gian khởi tạo với Process
- Sản phẩm đầu ra kiểm chứng: Script `subinterp_pool.py` chạy song song tác vụ CPU cô lập trên các interpreter và so sánh thời gian khởi tạo với Process

**Tags:** #k1_core_library #day94 #subinterpreters #pep734 #python314

---

## Day 95 — Multiprocessing, `ProcessPoolExecutor` & Bộ Nhớ Chia Sẻ (`SharedMemory`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vượt qua chi phí pickle IPC khi xử lý mảng lớn giữa nhiều nhân CPU bằng `multiprocessing.shared_memory`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 92 (Bản Chất GIL & Free-Threaded Python Không GIL (PEP 703 / PEP 779 — Python 3.14t)): Hiểu vì sao GIL từng cản đa luồng CPU, cách bật/kiểm tra `sys._is_gil_enabled()` và viết code thread; Day 93 (Threading An Toàn: `Lock`, `RLock`, `Event`, `Condition` & Queue Chống Deadlock): Tránh race condition, quy tắc khóa theo thứ tự chống deadlock và mẫu Producer-Consumer với `queue.Qu; Day 94 (Subinterpreters Chuẩn Thư Viện (`concurrent.interpreters` — PEP 734, Python 3.14)): Chạy nhiều thông dịch viên cô lập trong cùng 1 tiến trình và truyền dữ liệu qua channel nhẹ hơn Mult
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 96: AsyncIO Cốt Lõi: Event Loop, `async`/`await`, Coroutine, `Task` & `asyncio.run` (Hiểu đa nhiệm hợp tác (cooperative multitasking) cho hàng nghìn kết nối I/O và sai lầm gọi hàm blocking trong async.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `parallel_image_filter.py` xử lý mảng pixel lớn song song trên nhiều nhân dùng `SharedMemory` không copy thừa
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `parallel_image_filter.py` xử lý mảng pixel lớn song song trên nhiều nhân dùng `SharedMemory` không copy thừa; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vượt qua chi phí pickle IPC khi xử lý mảng lớn giữa nhiều nhân CPU bằng `multiprocessing.s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Multiprocessing, `ProcessPoolExecutor` & Bộ Nhớ Chia Sẻ (`SharedMemory`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vượt qua chi phí pickle IPC khi xử lý mảng lớn giữa nhiều nhân CPU bằng `multiprocessing.shared_memory`.
- Bài 2: Triển khai & kiểm chứng Module `parallel_image_filter.py` xử lý mảng pixel lớn song song trên nhiều nhân dùng `SharedMemory` không copy thừa
- Sản phẩm đầu ra kiểm chứng: Module `parallel_image_filter.py` xử lý mảng pixel lớn song song trên nhiều nhân dùng `SharedMemory` không copy thừa

**Tags:** #k1_core_library #day95 #multiprocessing #shared_memory #parallel

---

## Day 96 — AsyncIO Cốt Lõi: Event Loop, `async`/`await`, Coroutine, `Task` & `asyncio.run`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu đa nhiệm hợp tác (cooperative multitasking) cho hàng nghìn kết nối I/O và sai lầm gọi hàm blocking trong async.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 92 (Bản Chất GIL & Free-Threaded Python Không GIL (PEP 703 / PEP 779 — Python 3.14t)): Hiểu vì sao GIL từng cản đa luồng CPU, cách bật/kiểm tra `sys._is_gil_enabled()` và viết code thread; Day 93 (Threading An Toàn: `Lock`, `RLock`, `Event`, `Condition` & Queue Chống Deadlock): Tránh race condition, quy tắc khóa theo thứ tự chống deadlock và mẫu Producer-Consumer với `queue.Qu; Day 94 (Subinterpreters Chuẩn Thư Viện (`concurrent.interpreters` — PEP 734, Python 3.14)): Chạy nhiều thông dịch viên cô lập trong cùng 1 tiến trình và truyền dữ liệu qua channel nhẹ hơn Mult; Day 95 (Multiprocessing, `ProcessPoolExecutor` & Bộ Nhớ Chia Sẻ (`SharedMemory`)): Vượt qua chi phí pickle IPC khi xử lý mảng lớn giữa nhiều nhân CPU bằng `multiprocessing.shared_memo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 97: Structured Concurrency Với `asyncio.TaskGroup`, `Timeout`, `Semaphore` & `Queue` (Hủy toàn bộ tác vụ con sạch khi 1 nhánh lỗi (tránh task mồ côi) và kiểm soát độ đồng thời bằng `Semaphore`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `async_health_checker.py` kiểm tra đồng thời 50 endpoint mô phỏng với giới hạn tốc độ an toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `async_health_checker.py` kiểm tra đồng thời 50 endpoint mô phỏng với giới hạn tốc độ an toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu đa nhiệm hợp tác (cooperative multitasking) cho hàng nghìn kết nối I/O và sai lầm gọi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: AsyncIO Cốt Lõi: Event Loop, `async`/`await`, Coroutine, `Task` & `asyncio.run`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu đa nhiệm hợp tác (cooperative multitasking) cho hàng nghìn kết nối I/O và sai lầm gọi hàm blocking trong async.
- Bài 2: Triển khai & kiểm chứng Công cụ `async_health_checker.py` kiểm tra đồng thời 50 endpoint mô phỏng với giới hạn tốc độ an toàn
- Sản phẩm đầu ra kiểm chứng: Công cụ `async_health_checker.py` kiểm tra đồng thời 50 endpoint mô phỏng với giới hạn tốc độ an toàn

**Tags:** #k1_core_library #day96 #asyncio #event_loop #coroutines

---

## Day 97 — Structured Concurrency Với `asyncio.TaskGroup`, `Timeout`, `Semaphore` & `Queue`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hủy toàn bộ tác vụ con sạch khi 1 nhánh lỗi (tránh task mồ côi) và kiểm soát độ đồng thời bằng `Semaphore`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 93 (Threading An Toàn: `Lock`, `RLock`, `Event`, `Condition` & Queue Chống Deadlock): Tránh race condition, quy tắc khóa theo thứ tự chống deadlock và mẫu Producer-Consumer với `queue.Qu; Day 94 (Subinterpreters Chuẩn Thư Viện (`concurrent.interpreters` — PEP 734, Python 3.14)): Chạy nhiều thông dịch viên cô lập trong cùng 1 tiến trình và truyền dữ liệu qua channel nhẹ hơn Mult; Day 95 (Multiprocessing, `ProcessPoolExecutor` & Bộ Nhớ Chia Sẻ (`SharedMemory`)): Vượt qua chi phí pickle IPC khi xử lý mảng lớn giữa nhiều nhân CPU bằng `multiprocessing.shared_memo; Day 96 (AsyncIO Cốt Lõi: Event Loop, `async`/`await`, Coroutine, `Task` & `asyncio.run`): Hiểu đa nhiệm hợp tác (cooperative multitasking) cho hàng nghìn kết nối I/O và sai lầm gọi hàm block
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 98: Async Generators (`async for`), Async Context Managers & `asyncio.to_thread` (Tích hợp thư viện đồng bộ cũ vào vòng lặp async không nghẽn event loop và xây TCP echo server bất đồng bộ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Worker pool `async_crawl_pipeline.py` dùng `TaskGroup` + `asyncio.Queue` + `asyncio.timeout` có xử lý `CancelledError`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Worker pool `async_crawl_pipeline.py` dùng `TaskGroup` + `asyncio.Queue` + `asyncio.timeout` có xử lý `CancelledError`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hủy toàn bộ tác vụ con sạch khi 1 nhánh lỗi (tránh task mồ côi) và kiểm soát độ đồng thời
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Structured Concurrency Với `asyncio.TaskGroup`, `Timeout`, `Semaphore` & `Queue`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hủy toàn bộ tác vụ con sạch khi 1 nhánh lỗi (tránh task mồ côi) và kiểm soát độ đồng thời bằng `Semaphore`.
- Bài 2: Triển khai & kiểm chứng Worker pool `async_crawl_pipeline.py` dùng `TaskGroup` + `asyncio.Queue` + `asyncio.timeout` có xử lý `CancelledError`
- Sản phẩm đầu ra kiểm chứng: Worker pool `async_crawl_pipeline.py` dùng `TaskGroup` + `asyncio.Queue` + `asyncio.timeout` có xử lý `CancelledError`

**Tags:** #k1_core_library #day97 #taskgroup #structured_concurrency #semaphore

---

## Day 98 — Async Generators (`async for`), Async Context Managers & `asyncio.to_thread`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tích hợp thư viện đồng bộ cũ vào vòng lặp async không nghẽn event loop và xây TCP echo server bất đồng bộ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 94 (Subinterpreters Chuẩn Thư Viện (`concurrent.interpreters` — PEP 734, Python 3.14)): Chạy nhiều thông dịch viên cô lập trong cùng 1 tiến trình và truyền dữ liệu qua channel nhẹ hơn Mult; Day 95 (Multiprocessing, `ProcessPoolExecutor` & Bộ Nhớ Chia Sẻ (`SharedMemory`)): Vượt qua chi phí pickle IPC khi xử lý mảng lớn giữa nhiều nhân CPU bằng `multiprocessing.shared_memo; Day 96 (AsyncIO Cốt Lõi: Event Loop, `async`/`await`, Coroutine, `Task` & `asyncio.run`): Hiểu đa nhiệm hợp tác (cooperative multitasking) cho hàng nghìn kết nối I/O và sai lầm gọi hàm block; Day 97 (Structured Concurrency Với `asyncio.TaskGroup`, `Timeout`, `Semaphore` & `Queue`): Hủy toàn bộ tác vụ con sạch khi 1 nhánh lỗi (tránh task mồ côi) và kiểm soát độ đồng thời bằng `Sema
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 99: Mẫu Thiết Kế Đồng Thời Thực Chiến: Backpressure, Circuit Breaker & Graceful Shutdown (Ngăn tràn RAM khi producer nhanh hơn consumer và đóng kết nối sạch khi nhận tín hiệu `SIGINT`/`SIGTERM`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Server/Client `async_chat_relay.py` dùng `asyncio.start_server` hỗ trợ nhiều phòng chat đồng thời trên localhost
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Server/Client `async_chat_relay.py` dùng `asyncio.start_server` hỗ trợ nhiều phòng chat đồng thời trên localhost; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tích hợp thư viện đồng bộ cũ vào vòng lặp async không nghẽn event loop và xây TCP echo ser
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Async Generators (`async for`), Async Context Managers & `asyncio.to_thread`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp thư viện đồng bộ cũ vào vòng lặp async không nghẽn event loop và xây TCP echo server bất đồng bộ.
- Bài 2: Triển khai & kiểm chứng Server/Client `async_chat_relay.py` dùng `asyncio.start_server` hỗ trợ nhiều phòng chat đồng thời trên localhost
- Sản phẩm đầu ra kiểm chứng: Server/Client `async_chat_relay.py` dùng `asyncio.start_server` hỗ trợ nhiều phòng chat đồng thời trên localhost

**Tags:** #k1_core_library #day98 #async_streams #to_thread #tcp_async

---

## Day 99 — Mẫu Thiết Kế Đồng Thời Thực Chiến: Backpressure, Circuit Breaker & Graceful Shutdown
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn tràn RAM khi producer nhanh hơn consumer và đóng kết nối sạch khi nhận tín hiệu `SIGINT`/`SIGTERM`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 95 (Multiprocessing, `ProcessPoolExecutor` & Bộ Nhớ Chia Sẻ (`SharedMemory`)): Vượt qua chi phí pickle IPC khi xử lý mảng lớn giữa nhiều nhân CPU bằng `multiprocessing.shared_memo; Day 96 (AsyncIO Cốt Lõi: Event Loop, `async`/`await`, Coroutine, `Task` & `asyncio.run`): Hiểu đa nhiệm hợp tác (cooperative multitasking) cho hàng nghìn kết nối I/O và sai lầm gọi hàm block; Day 97 (Structured Concurrency Với `asyncio.TaskGroup`, `Timeout`, `Semaphore` & `Queue`): Hủy toàn bộ tác vụ con sạch khi 1 nhánh lỗi (tránh task mồ côi) và kiểm soát độ đồng thời bằng `Sema; Day 98 (Async Generators (`async for`), Async Context Managers & `asyncio.to_thread`): Tích hợp thư viện đồng bộ cũ vào vòng lặp async không nghẽn event loop và xây TCP echo server bất đồ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 100: Ôn Tập Tích Lũy Chương 5: Ma Trận Chọn Mô Hình Đồng Thời & Internals (Hệ thống hóa Metaprogramming, CPython Memory/GC, No-GIL, Subinterpreters, Multiprocessing và AsyncIO.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `resilient_async_worker.py` cài hàng đợi có áp suất ngược (bounded queue) + Circuit Breaker có unit test
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `resilient_async_worker.py` cài hàng đợi có áp suất ngược (bounded queue) + Circuit Breaker có unit test; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn tràn RAM khi producer nhanh hơn consumer và đóng kết nối sạch khi nhận tín hiệu `SIGI
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mẫu Thiết Kế Đồng Thời Thực Chiến: Backpressure, Circuit Breaker & Graceful Shutdown
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn tràn RAM khi producer nhanh hơn consumer và đóng kết nối sạch khi nhận tín hiệu `SIGINT`/`SIGTERM`.
- Bài 2: Triển khai & kiểm chứng Module `resilient_async_worker.py` cài hàng đợi có áp suất ngược (bounded queue) + Circuit Breaker có unit test
- Sản phẩm đầu ra kiểm chứng: Module `resilient_async_worker.py` cài hàng đợi có áp suất ngược (bounded queue) + Circuit Breaker có unit test

**Tags:** #k1_core_library #day99 #backpressure #circuit_breaker #shutdown

---

## Day 100 — Ôn Tập Tích Lũy Chương 5: Ma Trận Chọn Mô Hình Đồng Thời & Internals
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời | Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa Metaprogramming, CPython Memory/GC, No-GIL, Subinterpreters, Multiprocessing và AsyncIO.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 96 (AsyncIO Cốt Lõi: Event Loop, `async`/`await`, Coroutine, `Task` & `asyncio.run`): Hiểu đa nhiệm hợp tác (cooperative multitasking) cho hàng nghìn kết nối I/O và sai lầm gọi hàm block; Day 97 (Structured Concurrency Với `asyncio.TaskGroup`, `Timeout`, `Semaphore` & `Queue`): Hủy toàn bộ tác vụ con sạch khi 1 nhánh lỗi (tránh task mồ côi) và kiểm soát độ đồng thời bằng `Sema; Day 98 (Async Generators (`async for`), Async Context Managers & `asyncio.to_thread`): Tích hợp thư viện đồng bộ cũ vào vòng lặp async không nghẽn event loop và xây TCP echo server bất đồ; Day 99 (Mẫu Thiết Kế Đồng Thời Thực Chiến: Backpressure, Circuit Breaker & Graceful Shutdown): Ngăn tràn RAM khi producer nhanh hơn consumer và đóng kết nối sạch khi nhận tín hiệu `SIGINT`/`SIGTE
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Đề tự kiểm tra 20 câu phân tích tình huống kèm đáp án + benchmark so sánh 4 mô hình đồng thời trên 2 loại tải
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Đề tự kiểm tra 20 câu phân tích tình huống kèm đáp án + benchmark so sánh 4 mô hình đồng thời trên 2 loại tải; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa Metaprogramming, CPython Memory/GC, No-GIL, Subinterpreters, Multiprocessing
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 5: Ma Trận Chọn Mô Hình Đồng Thời & Internals
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa Metaprogramming, CPython Memory/GC, No-GIL, Subinterpreters, Multiprocessing và AsyncIO.
- Bài 2: Triển khai & kiểm chứng Đề tự kiểm tra 20 câu phân tích tình huống kèm đáp án + benchmark so sánh 4 mô hình đồng thời trên 2 loại tải
- Sản phẩm đầu ra kiểm chứng: Đề tự kiểm tra 20 câu phân tích tình huống kèm đáp án + benchmark so sánh 4 mô hình đồng thời trên 2 loại tải

**Tags:** #k1_core_library #day100 #review #concurrency #cpython

---

# Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust

## Day 101 — Thiết Kế Public API Sạch: Bề Mặt Nhỏ, Ngoại Lệ Riêng, Semantic Versioning & Deprecation
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Thiết kế Public API, Đóng gói `pyproject.toml`, Docs & PyPI | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quy tắc thiết kế thư viện khiến người khác thích dùng: `__all__`, tham số mặc định hợp lý, `warnings.warn(DeprecationWarning)`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 102: Chuẩn Đóng Gói Hiện Đại: `pyproject.toml` (PEP 621), `uv build`, Wheel vs sdist & Entry Points (Tạo file `.whl` và `.tar.gz`, khai báo CLI script `[project.scripts]` và plugin `[project.entry-points]`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản thiết kế & khung thư viện `fasttextkit` (API công khai rõ ràng, phân tách `_internal/` vs public module)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bản thiết kế & khung thư viện `fasttextkit` (API công khai rõ ràng, phân tách `_internal/` vs public module); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quy tắc thiết kế thư viện khiến người khác thích dùng: `__all__`, tham số mặc định hợp lý,
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thiết Kế Public API Sạch: Bề Mặt Nhỏ, Ngoại Lệ Riêng, Semantic Versioning & Deprecation
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy tắc thiết kế thư viện khiến người khác thích dùng: `__all__`, tham số mặc định hợp lý, `warnings.warn(DeprecationWarning)`.
- Bài 2: Triển khai & kiểm chứng Bản thiết kế & khung thư viện `fasttextkit` (API công khai rõ ràng, phân tách `_internal/` vs public module)
- Sản phẩm đầu ra kiểm chứng: Bản thiết kế & khung thư viện `fasttextkit` (API công khai rõ ràng, phân tách `_internal/` vs public module)

**Tags:** #k1_core_library #day101 #library_design #api_design #semver

---

## Day 102 — Chuẩn Đóng Gói Hiện Đại: `pyproject.toml` (PEP 621), `uv build`, Wheel vs sdist & Entry Points
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Thiết kế Public API, Đóng gói `pyproject.toml`, Docs & PyPI | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo file `.whl` và `.tar.gz`, khai báo CLI script `[project.scripts]` và plugin `[project.entry-points]`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 101 (Thiết Kế Public API Sạch: Bề Mặt Nhỏ, Ngoại Lệ Riêng, Semantic Versioning & Deprecation): Quy tắc thiết kế thư viện khiến người khác thích dùng: `__all__`, tham số mặc định hợp lý, `warnings
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 103: Tài Liệu Thư Viện Tự Động Với `MkDocs Material` + `mkdocstrings` & Doctest (Viết Google-style docstrings tự sinh trang tài liệu API đẹp và chạy kiểm chứng mọi đoạn code ví dụ bằng `doctest`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Đóng gói hoàn chỉnh `fasttextkit` bằng `uv build` và cài thử vào môi trường ảo sạch kiểm tra CLI entry point
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Đóng gói hoàn chỉnh `fasttextkit` bằng `uv build` và cài thử vào môi trường ảo sạch kiểm tra CLI entry point; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo file `.whl` và `.tar.gz`, khai báo CLI script `[project.scripts]` và plugin `[project.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chuẩn Đóng Gói Hiện Đại: `pyproject.toml` (PEP 621), `uv build`, Wheel vs sdist & Entry Points
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo file `.whl` và `.tar.gz`, khai báo CLI script `[project.scripts]` và plugin `[project.entry-points]`.
- Bài 2: Triển khai & kiểm chứng Đóng gói hoàn chỉnh `fasttextkit` bằng `uv build` và cài thử vào môi trường ảo sạch kiểm tra CLI entry point
- Sản phẩm đầu ra kiểm chứng: Đóng gói hoàn chỉnh `fasttextkit` bằng `uv build` và cài thử vào môi trường ảo sạch kiểm tra CLI entry point

**Tags:** #k1_core_library #day102 #pyproject #wheel #packaging #uv

---

## Day 103 — Tài Liệu Thư Viện Tự Động Với `MkDocs Material` + `mkdocstrings` & Doctest
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Thiết kế Public API, Đóng gói `pyproject.toml`, Docs & PyPI | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết Google-style docstrings tự sinh trang tài liệu API đẹp và chạy kiểm chứng mọi đoạn code ví dụ bằng `doctest`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 101 (Thiết Kế Public API Sạch: Bề Mặt Nhỏ, Ngoại Lệ Riêng, Semantic Versioning & Deprecation): Quy tắc thiết kế thư viện khiến người khác thích dùng: `__all__`, tham số mặc định hợp lý, `warnings; Day 102 (Chuẩn Đóng Gói Hiện Đại: `pyproject.toml` (PEP 621), `uv build`, Wheel vs sdist & Entry Points): Tạo file `.whl` và `.tar.gz`, khai báo CLI script `[project.scripts]` và plugin `[project.entry-poin
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 104: Kiểm Thử Đa Phiên Bản (`nox`/`tox`), CI Matrix & Xuất Bản An Toàn Lên TestPyPI/PyPI (Chạy test trên nhiều phiên bản Python (3.12/3.13/3.14), xuất bản không cần token tĩnh bằng Trusted Publishing (OIDC).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cấu hình `mkdocs.yml` + chạy `pytest --doctest-modules` xác nhận 100% ví dụ trong tài liệu đều chạy đúng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cấu hình `mkdocs.yml` + chạy `pytest --doctest-modules` xác nhận 100% ví dụ trong tài liệu đều chạy đúng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết Google-style docstrings tự sinh trang tài liệu API đẹp và chạy kiểm chứng mọi đoạn co
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tài Liệu Thư Viện Tự Động Với `MkDocs Material` + `mkdocstrings` & Doctest
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết Google-style docstrings tự sinh trang tài liệu API đẹp và chạy kiểm chứng mọi đoạn code ví dụ bằng `doctest`.
- Bài 2: Triển khai & kiểm chứng Cấu hình `mkdocs.yml` + chạy `pytest --doctest-modules` xác nhận 100% ví dụ trong tài liệu đều chạy đúng
- Sản phẩm đầu ra kiểm chứng: Cấu hình `mkdocs.yml` + chạy `pytest --doctest-modules` xác nhận 100% ví dụ trong tài liệu đều chạy đúng

**Tags:** #k1_core_library #day103 #mkdocs #docstrings #doctest

---

## Day 104 — Kiểm Thử Đa Phiên Bản (`nox`/`tox`), CI Matrix & Xuất Bản An Toàn Lên TestPyPI/PyPI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Thiết kế Public API, Đóng gói `pyproject.toml`, Docs & PyPI | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy test trên nhiều phiên bản Python (3.12/3.13/3.14), xuất bản không cần token tĩnh bằng Trusted Publishing (OIDC).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 101 (Thiết Kế Public API Sạch: Bề Mặt Nhỏ, Ngoại Lệ Riêng, Semantic Versioning & Deprecation): Quy tắc thiết kế thư viện khiến người khác thích dùng: `__all__`, tham số mặc định hợp lý, `warnings; Day 102 (Chuẩn Đóng Gói Hiện Đại: `pyproject.toml` (PEP 621), `uv build`, Wheel vs sdist & Entry Points): Tạo file `.whl` và `.tar.gz`, khai báo CLI script `[project.scripts]` và plugin `[project.entry-poin; Day 103 (Tài Liệu Thư Viện Tự Động Với `MkDocs Material` + `mkdocstrings` & Doctest): Viết Google-style docstrings tự sinh trang tài liệu API đẹp và chạy kiểm chứng mọi đoạn code ví dụ b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 105: Kiến Trúc Plugin Mở Rộng Bằng `importlib.metadata.entry_points` (Cho phép thư viện bên thứ ba tự cắm thêm bộ định dạng/bộ xử lý vào thư viện của bạn mà không sửa mã lõi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `noxfile.py` + workflow `.github/workflows/publish.yml` build wheel, chạy test matrix và kiểm tra `twine check`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `noxfile.py` + workflow `.github/workflows/publish.yml` build wheel, chạy test matrix và kiểm tra `twine check`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy test trên nhiều phiên bản Python (3.12/3.13/3.14), xuất bản không cần token tĩnh bằng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Thử Đa Phiên Bản (`nox`/`tox`), CI Matrix & Xuất Bản An Toàn Lên TestPyPI/PyPI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy test trên nhiều phiên bản Python (3.12/3.13/3.14), xuất bản không cần token tĩnh bằng Trusted Publishing (OIDC).
- Bài 2: Triển khai & kiểm chứng File `noxfile.py` + workflow `.github/workflows/publish.yml` build wheel, chạy test matrix và kiểm tra `twine check`
- Sản phẩm đầu ra kiểm chứng: File `noxfile.py` + workflow `.github/workflows/publish.yml` build wheel, chạy test matrix và kiểm tra `twine check`

**Tags:** #k1_core_library #day104 #nox #pypi #trusted_publishing #ci

---

## Day 105 — Kiến Trúc Plugin Mở Rộng Bằng `importlib.metadata.entry_points`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Thiết kế Public API, Đóng gói `pyproject.toml`, Docs & PyPI | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép thư viện bên thứ ba tự cắm thêm bộ định dạng/bộ xử lý vào thư viện của bạn mà không sửa mã lõi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 101 (Thiết Kế Public API Sạch: Bề Mặt Nhỏ, Ngoại Lệ Riêng, Semantic Versioning & Deprecation): Quy tắc thiết kế thư viện khiến người khác thích dùng: `__all__`, tham số mặc định hợp lý, `warnings; Day 102 (Chuẩn Đóng Gói Hiện Đại: `pyproject.toml` (PEP 621), `uv build`, Wheel vs sdist & Entry Points): Tạo file `.whl` và `.tar.gz`, khai báo CLI script `[project.scripts]` và plugin `[project.entry-poin; Day 103 (Tài Liệu Thư Viện Tự Động Với `MkDocs Material` + `mkdocstrings` & Doctest): Viết Google-style docstrings tự sinh trang tài liệu API đẹp và chạy kiểm chứng mọi đoạn code ví dụ b; Day 104 (Kiểm Thử Đa Phiên Bản (`nox`/`tox`), CI Matrix & Xuất Bản An Toàn Lên TestPyPI/PyPI): Chạy test trên nhiều phiên bản Python (3.12/3.13/3.14), xuất bản không cần token tĩnh bằng Trusted P
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `fasttextkit` tải động 2 plugin định dạng độc lập qua `entry_points` kèm unit test phát hiện plugin
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `fasttextkit` tải động 2 plugin định dạng độc lập qua `entry_points` kèm unit test phát hiện plugin; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cho phép thư viện bên thứ ba tự cắm thêm bộ định dạng/bộ xử lý vào thư viện của bạn mà khô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Plugin Mở Rộng Bằng `importlib.metadata.entry_points`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép thư viện bên thứ ba tự cắm thêm bộ định dạng/bộ xử lý vào thư viện của bạn mà không sửa mã lõi.
- Bài 2: Triển khai & kiểm chứng Hệ thống `fasttextkit` tải động 2 plugin định dạng độc lập qua `entry_points` kèm unit test phát hiện plugin
- Sản phẩm đầu ra kiểm chứng: Hệ thống `fasttextkit` tải động 2 plugin định dạng độc lập qua `entry_points` kèm unit test phát hiện plugin

**Tags:** #k1_core_library #day105 #entry_points #plugins #importlib

---

## Day 106 — Tăng Tốc Vòng Lặp Số Học Tức Thì Với `Numba` (`@njit`, `prange`, Vectorize)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Tăng tốc 10–100×: Cython, `ctypes`/`cffi`, `pybind11`, Numba & Rust PyO3 (`maturin`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biên dịch hàm số học Python/NumPy sang mã máy LLVM và tránh lỗi fallback object-mode.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 107: Biên Dịch Python Sang C Với `Cython`: `cdef`, Typed Memoryviews & `nogil` (Gắn kiểu tĩnh C cho biến/mảng, giải phóng GIL trong đoạn tính toán C và kiểm tra file chú thích vàng (`cython -a`).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mandelbrot_numba.py` tăng tốc tính lưới 1000×1000 nhanh gấp ≥ 30× so với Python thuần
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mandelbrot_numba.py` tăng tốc tính lưới 1000×1000 nhanh gấp ≥ 30× so với Python thuần; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biên dịch hàm số học Python/NumPy sang mã máy LLVM và tránh lỗi fallback object-mode.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tăng Tốc Vòng Lặp Số Học Tức Thì Với `Numba` (`@njit`, `prange`, Vectorize)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biên dịch hàm số học Python/NumPy sang mã máy LLVM và tránh lỗi fallback object-mode.
- Bài 2: Triển khai & kiểm chứng Module `mandelbrot_numba.py` tăng tốc tính lưới 1000×1000 nhanh gấp ≥ 30× so với Python thuần
- Sản phẩm đầu ra kiểm chứng: Module `mandelbrot_numba.py` tăng tốc tính lưới 1000×1000 nhanh gấp ≥ 30× so với Python thuần

**Tags:** #k1_core_library #day106 #numba #llvm #jit

---

## Day 107 — Biên Dịch Python Sang C Với `Cython`: `cdef`, Typed Memoryviews & `nogil`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Tăng tốc 10–100×: Cython, `ctypes`/`cffi`, `pybind11`, Numba & Rust PyO3 (`maturin`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gắn kiểu tĩnh C cho biến/mảng, giải phóng GIL trong đoạn tính toán C và kiểm tra file chú thích vàng (`cython -a`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 106 (Tăng Tốc Vòng Lặp Số Học Tức Thì Với `Numba` (`@njit`, `prange`, Vectorize)): Biên dịch hàm số học Python/NumPy sang mã máy LLVM và tránh lỗi fallback object-mode.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 108: Gọi Thư Viện Động `.dll`/`.so` Bằng `ctypes` & `cffi` (Khai báo `argtypes`/`restype`, ánh xạ struct C và quản lý vùng nhớ con trỏ an toàn tránh crash segfault.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Extension `fast_distance.pyx` tính ma trận khoảng cách cặp điểm bằng Cython + memoryview nhanh gấp ≥ 20×
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Extension `fast_distance.pyx` tính ma trận khoảng cách cặp điểm bằng Cython + memoryview nhanh gấp ≥ 20×; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Gắn kiểu tĩnh C cho biến/mảng, giải phóng GIL trong đoạn tính toán C và kiểm tra file chú
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biên Dịch Python Sang C Với `Cython`: `cdef`, Typed Memoryviews & `nogil`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn kiểu tĩnh C cho biến/mảng, giải phóng GIL trong đoạn tính toán C và kiểm tra file chú thích vàng (`cython -a`).
- Bài 2: Triển khai & kiểm chứng Extension `fast_distance.pyx` tính ma trận khoảng cách cặp điểm bằng Cython + memoryview nhanh gấp ≥ 20×
- Sản phẩm đầu ra kiểm chứng: Extension `fast_distance.pyx` tính ma trận khoảng cách cặp điểm bằng Cython + memoryview nhanh gấp ≥ 20×

**Tags:** #k1_core_library #day107 #cython #c_extension #memoryview

---

## Day 108 — Gọi Thư Viện Động `.dll`/`.so` Bằng `ctypes` & `cffi`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Tăng tốc 10–100×: Cython, `ctypes`/`cffi`, `pybind11`, Numba & Rust PyO3 (`maturin`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khai báo `argtypes`/`restype`, ánh xạ struct C và quản lý vùng nhớ con trỏ an toàn tránh crash segfault.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 106 (Tăng Tốc Vòng Lặp Số Học Tức Thì Với `Numba` (`@njit`, `prange`, Vectorize)): Biên dịch hàm số học Python/NumPy sang mã máy LLVM và tránh lỗi fallback object-mode.; Day 107 (Biên Dịch Python Sang C Với `Cython`: `cdef`, Typed Memoryviews & `nogil`): Gắn kiểu tĩnh C cho biến/mảng, giải phóng GIL trong đoạn tính toán C và kiểm tra file chú thích vàng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 109: Tích Hợp Mã C++ Hiện Đại Vào Python Với `pybind11` / `nanobind` (Expose class C++, vector, buffer protocol (NumPy zero-copy) và build bánh xe đa nền tảng bằng `scikit-build-core`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Wrapper `clib_bridge.py` gọi hàm chuẩn C/hệ điều hành qua `ctypes` với kiểm tra kiểu chặt chẽ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Wrapper `clib_bridge.py` gọi hàm chuẩn C/hệ điều hành qua `ctypes` với kiểm tra kiểu chặt chẽ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khai báo `argtypes`/`restype`, ánh xạ struct C và quản lý vùng nhớ con trỏ an toàn tránh c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Gọi Thư Viện Động `.dll`/`.so` Bằng `ctypes` & `cffi`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khai báo `argtypes`/`restype`, ánh xạ struct C và quản lý vùng nhớ con trỏ an toàn tránh crash segfault.
- Bài 2: Triển khai & kiểm chứng Wrapper `clib_bridge.py` gọi hàm chuẩn C/hệ điều hành qua `ctypes` với kiểm tra kiểu chặt chẽ
- Sản phẩm đầu ra kiểm chứng: Wrapper `clib_bridge.py` gọi hàm chuẩn C/hệ điều hành qua `ctypes` với kiểm tra kiểu chặt chẽ

**Tags:** #k1_core_library #day108 #ctypes #cffi #ffi

---

## Day 109 — Tích Hợp Mã C++ Hiện Đại Vào Python Với `pybind11` / `nanobind`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Tăng tốc 10–100×: Cython, `ctypes`/`cffi`, `pybind11`, Numba & Rust PyO3 (`maturin`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Expose class C++, vector, buffer protocol (NumPy zero-copy) và build bánh xe đa nền tảng bằng `scikit-build-core`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 106 (Tăng Tốc Vòng Lặp Số Học Tức Thì Với `Numba` (`@njit`, `prange`, Vectorize)): Biên dịch hàm số học Python/NumPy sang mã máy LLVM và tránh lỗi fallback object-mode.; Day 107 (Biên Dịch Python Sang C Với `Cython`: `cdef`, Typed Memoryviews & `nogil`): Gắn kiểu tĩnh C cho biến/mảng, giải phóng GIL trong đoạn tính toán C và kiểm tra file chú thích vàng; Day 108 (Gọi Thư Viện Động `.dll`/`.so` Bằng `ctypes` & `cffi`): Khai báo `argtypes`/`restype`, ánh xạ struct C và quản lý vùng nhớ con trỏ an toàn tránh crash segfa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 110: Tự Viết Extension Rust Cho Python Với `PyO3` & `maturin` — Phần 1/3: Khởi Tạo & Hàm Cơ Bản (Vì sao hệ sinh thái Python 2026 (`ruff`, `uv`, `pydantic`, `polars`) dùng Rust; cài `maturin` và viết module Rust đầu ti)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mẫu project `cpp_fast_ops` expose bộ lọc tín hiệu C++ sang Python kèm test đối chiếu kết quả NumPy
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mẫu project `cpp_fast_ops` expose bộ lọc tín hiệu C++ sang Python kèm test đối chiếu kết quả NumPy; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Expose class C++, vector, buffer protocol (NumPy zero-copy) và build bánh xe đa nền tảng b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tích Hợp Mã C++ Hiện Đại Vào Python Với `pybind11` / `nanobind`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Expose class C++, vector, buffer protocol (NumPy zero-copy) và build bánh xe đa nền tảng bằng `scikit-build-core`.
- Bài 2: Triển khai & kiểm chứng Mẫu project `cpp_fast_ops` expose bộ lọc tín hiệu C++ sang Python kèm test đối chiếu kết quả NumPy
- Sản phẩm đầu ra kiểm chứng: Mẫu project `cpp_fast_ops` expose bộ lọc tín hiệu C++ sang Python kèm test đối chiếu kết quả NumPy

**Tags:** #k1_core_library #day109 #pybind11 #nanobind #cpp_extension

---

## Day 110 — Tự Viết Extension Rust Cho Python Với `PyO3` & `maturin` — Phần 1/3: Khởi Tạo & Hàm Cơ Bản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Tăng tốc 10–100×: Cython, `ctypes`/`cffi`, `pybind11`, Numba & Rust PyO3 (`maturin`) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vì sao hệ sinh thái Python 2026 (`ruff`, `uv`, `pydantic`, `polars`) dùng Rust; cài `maturin` và viết module Rust đầu tiên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 106 (Tăng Tốc Vòng Lặp Số Học Tức Thì Với `Numba` (`@njit`, `prange`, Vectorize)): Biên dịch hàm số học Python/NumPy sang mã máy LLVM và tránh lỗi fallback object-mode.; Day 107 (Biên Dịch Python Sang C Với `Cython`: `cdef`, Typed Memoryviews & `nogil`): Gắn kiểu tĩnh C cho biến/mảng, giải phóng GIL trong đoạn tính toán C và kiểm tra file chú thích vàng; Day 108 (Gọi Thư Viện Động `.dll`/`.so` Bằng `ctypes` & `cffi`): Khai báo `argtypes`/`restype`, ánh xạ struct C và quản lý vùng nhớ con trỏ an toàn tránh crash segfa; Day 109 (Tích Hợp Mã C++ Hiện Đại Vào Python Với `pybind11` / `nanobind`): Expose class C++, vector, buffer protocol (NumPy zero-copy) và build bánh xe đa nền tảng bằng `sciki
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 111: Extension Rust `PyO3` — Phần 2/3: Class `#[pyclass]`, Giải Phóng GIL & Đa Nhân `rayon` (Viết struct Rust ánh xạ thành Python class, nhả GIL bằng `py.allow_threads` và xử lý song song đa nhân bằng `rayon`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Project `rust_text_ops` dùng `maturin develop` expose hàm đếm từ & chuẩn hóa UTF-8 viết bằng Rust
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Project `rust_text_ops` dùng `maturin develop` expose hàm đếm từ & chuẩn hóa UTF-8 viết bằng Rust; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vì sao hệ sinh thái Python 2026 (`ruff`, `uv`, `pydantic`, `polars`) dùng Rust; cài `matur
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Extension Rust Cho Python Với `PyO3` & `maturin` — Phần 1/3: Khởi Tạo & Hàm Cơ Bản
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vì sao hệ sinh thái Python 2026 (`ruff`, `uv`, `pydantic`, `polars`) dùng Rust
- Bài 2: cài `maturin` và viết module Rust đầu tiên.
- Sản phẩm đầu ra kiểm chứng: Project `rust_text_ops` dùng `maturin develop` expose hàm đếm từ & chuẩn hóa UTF-8 viết bằng Rust

**Tags:** #k1_core_library #day110 #rust #pyo3 #maturin

---

## Day 111 — Extension Rust `PyO3` — Phần 2/3: Class `#[pyclass]`, Giải Phóng GIL & Đa Nhân `rayon`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Tăng tốc 10–100×: Cython, `ctypes`/`cffi`, `pybind11`, Numba & Rust PyO3 (`maturin`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết struct Rust ánh xạ thành Python class, nhả GIL bằng `py.allow_threads` và xử lý song song đa nhân bằng `rayon`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 107 (Biên Dịch Python Sang C Với `Cython`: `cdef`, Typed Memoryviews & `nogil`): Gắn kiểu tĩnh C cho biến/mảng, giải phóng GIL trong đoạn tính toán C và kiểm tra file chú thích vàng; Day 108 (Gọi Thư Viện Động `.dll`/`.so` Bằng `ctypes` & `cffi`): Khai báo `argtypes`/`restype`, ánh xạ struct C và quản lý vùng nhớ con trỏ an toàn tránh crash segfa; Day 109 (Tích Hợp Mã C++ Hiện Đại Vào Python Với `pybind11` / `nanobind`): Expose class C++, vector, buffer protocol (NumPy zero-copy) và build bánh xe đa nền tảng bằng `sciki; Day 110 (Tự Viết Extension Rust Cho Python Với `PyO3` & `maturin` — Phần 1/3: Khởi Tạo & Hàm Cơ Bản): Vì sao hệ sinh thái Python 2026 (`ruff`, `uv`, `pydantic`, `polars`) dùng Rust; cài `maturin` và viế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 112: Extension Rust `PyO3` — Phần 3/3: Xử Lý Lỗi `PyResult`, Type Stub `.pyi` & `cibuildwheel` (Ánh xạ lỗi Rust sang Python Exception sạch, viết file `.pyi` cho autocomplete VS Code và build wheel đa OS.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nâng cấp `rust_text_ops` thêm `#[pyclass] FastIndex` tìm kiếm song song trên 100.000 tài liệu nhanh gấp 20×
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Nâng cấp `rust_text_ops` thêm `#[pyclass] FastIndex` tìm kiếm song song trên 100.000 tài liệu nhanh gấp 20×; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết struct Rust ánh xạ thành Python class, nhả GIL bằng `py.allow_threads` và xử lý song
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Extension Rust `PyO3` — Phần 2/3: Class `#[pyclass]`, Giải Phóng GIL & Đa Nhân `rayon`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết struct Rust ánh xạ thành Python class, nhả GIL bằng `py.allow_threads` và xử lý song song đa nhân bằng `rayon`.
- Bài 2: Triển khai & kiểm chứng Nâng cấp `rust_text_ops` thêm `#[pyclass] FastIndex` tìm kiếm song song trên 100.000 tài liệu nhanh gấp 20×
- Sản phẩm đầu ra kiểm chứng: Nâng cấp `rust_text_ops` thêm `#[pyclass] FastIndex` tìm kiếm song song trên 100.000 tài liệu nhanh gấp 20×

**Tags:** #k1_core_library #day111 #pyo3 #rayon #parallel_rust

---

## Day 112 — Extension Rust `PyO3` — Phần 3/3: Xử Lý Lỗi `PyResult`, Type Stub `.pyi` & `cibuildwheel`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Tăng tốc 10–100×: Cython, `ctypes`/`cffi`, `pybind11`, Numba & Rust PyO3 (`maturin`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ánh xạ lỗi Rust sang Python Exception sạch, viết file `.pyi` cho autocomplete VS Code và build wheel đa OS.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 108 (Gọi Thư Viện Động `.dll`/`.so` Bằng `ctypes` & `cffi`): Khai báo `argtypes`/`restype`, ánh xạ struct C và quản lý vùng nhớ con trỏ an toàn tránh crash segfa; Day 109 (Tích Hợp Mã C++ Hiện Đại Vào Python Với `pybind11` / `nanobind`): Expose class C++, vector, buffer protocol (NumPy zero-copy) và build bánh xe đa nền tảng bằng `sciki; Day 110 (Tự Viết Extension Rust Cho Python Với `PyO3` & `maturin` — Phần 1/3: Khởi Tạo & Hàm Cơ Bản): Vì sao hệ sinh thái Python 2026 (`ruff`, `uv`, `pydantic`, `polars`) dùng Rust; cài `maturin` và viế; Day 111 (Extension Rust `PyO3` — Phần 2/3: Class `#[pyclass]`, Giải Phóng GIL & Đa Nhân `rayon`): Viết struct Rust ánh xạ thành Python class, nhả GIL bằng `py.allow_threads` và xử lý song song đa nh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 113: Tự Thiết Kế Mini-Framework Khai Báo Bằng Decorator + AST + Type Hints (Hiểu bản chất bên dưới FastAPI/Typer/Pytest bằng cách tự viết 1 mini-framework định tuyến tự đọc type annotations.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hoàn thiện `rust_text_ops` có file `.pyi`, `pytest` pass 100% và cấu hình `cibuildwheel` cho Windows/Linux/macOS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hoàn thiện `rust_text_ops` có file `.pyi`, `pytest` pass 100% và cấu hình `cibuildwheel` cho Windows/Linux/macOS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ánh xạ lỗi Rust sang Python Exception sạch, viết file `.pyi` cho autocomplete VS Code và b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Extension Rust `PyO3` — Phần 3/3: Xử Lý Lỗi `PyResult`, Type Stub `.pyi` & `cibuildwheel`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ánh xạ lỗi Rust sang Python Exception sạch, viết file `.pyi` cho autocomplete VS Code và build wheel đa OS.
- Bài 2: Triển khai & kiểm chứng Hoàn thiện `rust_text_ops` có file `.pyi`, `pytest` pass 100% và cấu hình `cibuildwheel` cho Windows/Linux/macOS
- Sản phẩm đầu ra kiểm chứng: Hoàn thiện `rust_text_ops` có file `.pyi`, `pytest` pass 100% và cấu hình `cibuildwheel` cho Windows/Linux/macOS

**Tags:** #k1_core_library #day112 #pyi_stubs #cibuildwheel #pyo3

---

## Day 113 — Tự Thiết Kế Mini-Framework Khai Báo Bằng Decorator + AST + Type Hints
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Tăng tốc 10–100×: Cython, `ctypes`/`cffi`, `pybind11`, Numba & Rust PyO3 (`maturin`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu bản chất bên dưới FastAPI/Typer/Pytest bằng cách tự viết 1 mini-framework định tuyến tự đọc type annotations.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 109 (Tích Hợp Mã C++ Hiện Đại Vào Python Với `pybind11` / `nanobind`): Expose class C++, vector, buffer protocol (NumPy zero-copy) và build bánh xe đa nền tảng bằng `sciki; Day 110 (Tự Viết Extension Rust Cho Python Với `PyO3` & `maturin` — Phần 1/3: Khởi Tạo & Hàm Cơ Bản): Vì sao hệ sinh thái Python 2026 (`ruff`, `uv`, `pydantic`, `polars`) dùng Rust; cài `maturin` và viế; Day 111 (Extension Rust `PyO3` — Phần 2/3: Class `#[pyclass]`, Giải Phóng GIL & Đa Nhân `rayon`): Viết struct Rust ánh xạ thành Python class, nhả GIL bằng `py.allow_threads` và xử lý song song đa nh; Day 112 (Extension Rust `PyO3` — Phần 3/3: Xử Lý Lỗi `PyResult`, Type Stub `.pyi` & `cibuildwheel`): Ánh xạ lỗi Rust sang Python Exception sạch, viết file `.pyi` cho autocomplete VS Code và build wheel
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `micro_cli_fw.py` (~120 dòng) tự biến hàm có type hints thành lệnh CLI kèm trợ giúp `--help` tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `micro_cli_fw.py` (~120 dòng) tự biến hàm có type hints thành lệnh CLI kèm trợ giúp `--help` tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu bản chất bên dưới FastAPI/Typer/Pytest bằng cách tự viết 1 mini-framework định tuyến
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Thiết Kế Mini-Framework Khai Báo Bằng Decorator + AST + Type Hints
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu bản chất bên dưới FastAPI/Typer/Pytest bằng cách tự viết 1 mini-framework định tuyến tự đọc type annotations.
- Bài 2: Triển khai & kiểm chứng Thư viện `micro_cli_fw.py` (~120 dòng) tự biến hàm có type hints thành lệnh CLI kèm trợ giúp `--help` tự động
- Sản phẩm đầu ra kiểm chứng: Thư viện `micro_cli_fw.py` (~120 dòng) tự biến hàm có type hints thành lệnh CLI kèm trợ giúp `--help` tự động

**Tags:** #k1_core_library #day113 #framework_design #introspection #dsl

---

## Day 114 — Capstone Khóa 1 — Ngày 1/7: Thiết Kế Kiến Trúc, Public API & Hợp Đồng Giao Thức `PyVaultSearch`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Capstone Khóa 1 (7 Ngày): Tự Xây & Đóng Gói Thư Viện `PyVaultSearch` Chuẩn PyPI | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đặc tả kiến trúc thư viện lập chỉ mục & tìm kiếm tệp cục bộ đa luồng: `pyproject.toml`, Protocol, cấu trúc `src/`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 115: Capstone Khóa 1 — Ngày 2/7: Cài Đặt Chỉ Mục Inverted Index + Trie + Lưu Trữ SQLite WAL (Xây dựng lõi lập chỉ mục văn bản tiếng Việt/Anh chuẩn UTF-8, hỗ trợ gợi ý tiền tố bằng Trie và lưu bền bỉ SQLite.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kho mã nguồn `pyvaultsearch/` hoàn chỉnh kiến trúc, Protocol và bộ dữ liệu kiểm thử mẫu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kho mã nguồn `pyvaultsearch/` hoàn chỉnh kiến trúc, Protocol và bộ dữ liệu kiểm thử mẫu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đặc tả kiến trúc thư viện lập chỉ mục & tìm kiếm tệp cục bộ đa luồng: `pyproject.toml`, Pr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 1 — Ngày 1/7: Thiết Kế Kiến Trúc, Public API & Hợp Đồng Giao Thức `PyVaultSearch`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặc tả kiến trúc thư viện lập chỉ mục & tìm kiếm tệp cục bộ đa luồng: `pyproject.toml`, Protocol, cấu trúc `src/`.
- Bài 2: Triển khai & kiểm chứng Kho mã nguồn `pyvaultsearch/` hoàn chỉnh kiến trúc, Protocol và bộ dữ liệu kiểm thử mẫu
- Sản phẩm đầu ra kiểm chứng: Kho mã nguồn `pyvaultsearch/` hoàn chỉnh kiến trúc, Protocol và bộ dữ liệu kiểm thử mẫu

**Tags:** #k1_core_library #day114 #capstone #architecture #pyvaultsearch

---

## Day 115 — Capstone Khóa 1 — Ngày 2/7: Cài Đặt Chỉ Mục Inverted Index + Trie + Lưu Trữ SQLite WAL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Capstone Khóa 1 (7 Ngày): Tự Xây & Đóng Gói Thư Viện `PyVaultSearch` Chuẩn PyPI | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây dựng lõi lập chỉ mục văn bản tiếng Việt/Anh chuẩn UTF-8, hỗ trợ gợi ý tiền tố bằng Trie và lưu bền bỉ SQLite.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 114 (Capstone Khóa 1 — Ngày 1/7: Thiết Kế Kiến Trúc, Public API & Hợp Đồng Giao Thức `PyVaultSearch`): Đặc tả kiến trúc thư viện lập chỉ mục & tìm kiếm tệp cục bộ đa luồng: `pyproject.toml`, Protocol, cấ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 116: Capstone Khóa 1 — Ngày 3/7: Bộ Quét Thư Mục Bất Đồng Bộ & Hashing Kiểm Tra Thay Đổi (Quét thư mục dùng `asyncio.TaskGroup` + SHA-256 incremental indexing (chỉ lập chỉ mục lại tệp mới sửa).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pyvaultsearch/indexer.py` lập chỉ mục 1.000 văn bản mẫu trong < 1 giây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pyvaultsearch/indexer.py` lập chỉ mục 1.000 văn bản mẫu trong < 1 giây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây dựng lõi lập chỉ mục văn bản tiếng Việt/Anh chuẩn UTF-8, hỗ trợ gợi ý tiền tố bằng Tri
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 1 — Ngày 2/7: Cài Đặt Chỉ Mục Inverted Index + Trie + Lưu Trữ SQLite WAL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng lõi lập chỉ mục văn bản tiếng Việt/Anh chuẩn UTF-8, hỗ trợ gợi ý tiền tố bằng Trie và lưu bền bỉ SQLite.
- Bài 2: Triển khai & kiểm chứng Module `pyvaultsearch/indexer.py` lập chỉ mục 1.000 văn bản mẫu trong < 1 giây
- Sản phẩm đầu ra kiểm chứng: Module `pyvaultsearch/indexer.py` lập chỉ mục 1.000 văn bản mẫu trong < 1 giây

**Tags:** #k1_core_library #day115 #capstone #inverted_index #sqlite

---

## Day 116 — Capstone Khóa 1 — Ngày 3/7: Bộ Quét Thư Mục Bất Đồng Bộ & Hashing Kiểm Tra Thay Đổi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Capstone Khóa 1 (7 Ngày): Tự Xây & Đóng Gói Thư Viện `PyVaultSearch` Chuẩn PyPI | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quét thư mục dùng `asyncio.TaskGroup` + SHA-256 incremental indexing (chỉ lập chỉ mục lại tệp mới sửa).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 114 (Capstone Khóa 1 — Ngày 1/7: Thiết Kế Kiến Trúc, Public API & Hợp Đồng Giao Thức `PyVaultSearch`): Đặc tả kiến trúc thư viện lập chỉ mục & tìm kiếm tệp cục bộ đa luồng: `pyproject.toml`, Protocol, cấ; Day 115 (Capstone Khóa 1 — Ngày 2/7: Cài Đặt Chỉ Mục Inverted Index + Trie + Lưu Trữ SQLite WAL): Xây dựng lõi lập chỉ mục văn bản tiếng Việt/Anh chuẩn UTF-8, hỗ trợ gợi ý tiền tố bằng Trie và lưu b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 117: Capstone Khóa 1 — Ngày 4/7: Tối Ưu Tốc Độ Chấm Điểm Với Cython / Rust PyO3 & Benchmark (Đo điểm nghẽn bằng `cProfile` và tăng tốc vòng lặp chấm điểm độ tương đồng bằng Cython hoặc PyO3 (kèm fallback Python th)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pyvaultsearch/scanner.py` phát hiện chính xác tệp thêm/sửa/xóa và cập nhật chỉ mục tăng dần
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pyvaultsearch/scanner.py` phát hiện chính xác tệp thêm/sửa/xóa và cập nhật chỉ mục tăng dần; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quét thư mục dùng `asyncio.TaskGroup` + SHA-256 incremental indexing (chỉ lập chỉ mục lại
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 1 — Ngày 3/7: Bộ Quét Thư Mục Bất Đồng Bộ & Hashing Kiểm Tra Thay Đổi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quét thư mục dùng `asyncio.TaskGroup` + SHA-256 incremental indexing (chỉ lập chỉ mục lại tệp mới sửa).
- Bài 2: Triển khai & kiểm chứng Module `pyvaultsearch/scanner.py` phát hiện chính xác tệp thêm/sửa/xóa và cập nhật chỉ mục tăng dần
- Sản phẩm đầu ra kiểm chứng: Module `pyvaultsearch/scanner.py` phát hiện chính xác tệp thêm/sửa/xóa và cập nhật chỉ mục tăng dần

**Tags:** #k1_core_library #day116 #capstone #asyncio #incremental_index

---

## Day 117 — Capstone Khóa 1 — Ngày 4/7: Tối Ưu Tốc Độ Chấm Điểm Với Cython / Rust PyO3 & Benchmark
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Capstone Khóa 1 (7 Ngày): Tự Xây & Đóng Gói Thư Viện `PyVaultSearch` Chuẩn PyPI | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo điểm nghẽn bằng `cProfile` và tăng tốc vòng lặp chấm điểm độ tương đồng bằng Cython hoặc PyO3 (kèm fallback Python thuần).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 114 (Capstone Khóa 1 — Ngày 1/7: Thiết Kế Kiến Trúc, Public API & Hợp Đồng Giao Thức `PyVaultSearch`): Đặc tả kiến trúc thư viện lập chỉ mục & tìm kiếm tệp cục bộ đa luồng: `pyproject.toml`, Protocol, cấ; Day 115 (Capstone Khóa 1 — Ngày 2/7: Cài Đặt Chỉ Mục Inverted Index + Trie + Lưu Trữ SQLite WAL): Xây dựng lõi lập chỉ mục văn bản tiếng Việt/Anh chuẩn UTF-8, hỗ trợ gợi ý tiền tố bằng Trie và lưu b; Day 116 (Capstone Khóa 1 — Ngày 3/7: Bộ Quét Thư Mục Bất Đồng Bộ & Hashing Kiểm Tra Thay Đổi): Quét thư mục dùng `asyncio.TaskGroup` + SHA-256 incremental indexing (chỉ lập chỉ mục lại tệp mới sử
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 118: Capstone Khóa 1 — Ngày 5/7: Hệ Thống Plugin Reader (Markdown/JSON/CSV) & CLI Entry Point (Cho phép mở rộng bộ đọc định dạng tệp mới qua `entry_points` và cung cấp lệnh CLI `pyvault index/search`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module tăng tốc có benchmark đối chiếu trước/sau đạt cải thiện ≥ 5× và fallback mượt trên mọi máy
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module tăng tốc có benchmark đối chiếu trước/sau đạt cải thiện ≥ 5× và fallback mượt trên mọi máy; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đo điểm nghẽn bằng `cProfile` và tăng tốc vòng lặp chấm điểm độ tương đồng bằng Cython hoặ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 1 — Ngày 4/7: Tối Ưu Tốc Độ Chấm Điểm Với Cython / Rust PyO3 & Benchmark
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo điểm nghẽn bằng `cProfile` và tăng tốc vòng lặp chấm điểm độ tương đồng bằng Cython hoặc PyO3 (kèm fallback Python thuần).
- Bài 2: Triển khai & kiểm chứng Module tăng tốc có benchmark đối chiếu trước/sau đạt cải thiện ≥ 5× và fallback mượt trên mọi máy
- Sản phẩm đầu ra kiểm chứng: Module tăng tốc có benchmark đối chiếu trước/sau đạt cải thiện ≥ 5× và fallback mượt trên mọi máy

**Tags:** #k1_core_library #day117 #capstone #benchmark #native_accel

---

## Day 118 — Capstone Khóa 1 — Ngày 5/7: Hệ Thống Plugin Reader (Markdown/JSON/CSV) & CLI Entry Point
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Capstone Khóa 1 (7 Ngày): Tự Xây & Đóng Gói Thư Viện `PyVaultSearch` Chuẩn PyPI | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép mở rộng bộ đọc định dạng tệp mới qua `entry_points` và cung cấp lệnh CLI `pyvault index/search`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 114 (Capstone Khóa 1 — Ngày 1/7: Thiết Kế Kiến Trúc, Public API & Hợp Đồng Giao Thức `PyVaultSearch`): Đặc tả kiến trúc thư viện lập chỉ mục & tìm kiếm tệp cục bộ đa luồng: `pyproject.toml`, Protocol, cấ; Day 115 (Capstone Khóa 1 — Ngày 2/7: Cài Đặt Chỉ Mục Inverted Index + Trie + Lưu Trữ SQLite WAL): Xây dựng lõi lập chỉ mục văn bản tiếng Việt/Anh chuẩn UTF-8, hỗ trợ gợi ý tiền tố bằng Trie và lưu b; Day 116 (Capstone Khóa 1 — Ngày 3/7: Bộ Quét Thư Mục Bất Đồng Bộ & Hashing Kiểm Tra Thay Đổi): Quét thư mục dùng `asyncio.TaskGroup` + SHA-256 incremental indexing (chỉ lập chỉ mục lại tệp mới sử; Day 117 (Capstone Khóa 1 — Ngày 4/7: Tối Ưu Tốc Độ Chấm Điểm Với Cython / Rust PyO3 & Benchmark): Đo điểm nghẽn bằng `cProfile` và tăng tốc vòng lặp chấm điểm độ tương đồng bằng Cython hoặc PyO3 (kè
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 119: Capstone Khóa 1 — Ngày 6/7: Kiểm Thử Toàn Diện (`pytest`, `Hypothesis`, `mypy --strict`, `ruff`) (Đạt ≥ 90% branch coverage, 0 lỗi `mypy --strict`, 0 cảnh báo `ruff` và test thuộc tính Unicode tiếng Việt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hoàn thiện CLI `pyvault` hỗ trợ tìm kiếm tô sáng kết quả, lọc đuôi tệp và plugin mẫu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hoàn thiện CLI `pyvault` hỗ trợ tìm kiếm tô sáng kết quả, lọc đuôi tệp và plugin mẫu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cho phép mở rộng bộ đọc định dạng tệp mới qua `entry_points` và cung cấp lệnh CLI `pyvault
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 1 — Ngày 5/7: Hệ Thống Plugin Reader (Markdown/JSON/CSV) & CLI Entry Point
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép mở rộng bộ đọc định dạng tệp mới qua `entry_points` và cung cấp lệnh CLI `pyvault index/search`.
- Bài 2: Triển khai & kiểm chứng Hoàn thiện CLI `pyvault` hỗ trợ tìm kiếm tô sáng kết quả, lọc đuôi tệp và plugin mẫu
- Sản phẩm đầu ra kiểm chứng: Hoàn thiện CLI `pyvault` hỗ trợ tìm kiếm tô sáng kết quả, lọc đuôi tệp và plugin mẫu

**Tags:** #k1_core_library #day118 #capstone #plugins #cli

---

## Day 119 — Capstone Khóa 1 — Ngày 6/7: Kiểm Thử Toàn Diện (`pytest`, `Hypothesis`, `mypy --strict`, `ruff`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Capstone Khóa 1 (7 Ngày): Tự Xây & Đóng Gói Thư Viện `PyVaultSearch` Chuẩn PyPI | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đạt ≥ 90% branch coverage, 0 lỗi `mypy --strict`, 0 cảnh báo `ruff` và test thuộc tính Unicode tiếng Việt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 115 (Capstone Khóa 1 — Ngày 2/7: Cài Đặt Chỉ Mục Inverted Index + Trie + Lưu Trữ SQLite WAL): Xây dựng lõi lập chỉ mục văn bản tiếng Việt/Anh chuẩn UTF-8, hỗ trợ gợi ý tiền tố bằng Trie và lưu b; Day 116 (Capstone Khóa 1 — Ngày 3/7: Bộ Quét Thư Mục Bất Đồng Bộ & Hashing Kiểm Tra Thay Đổi): Quét thư mục dùng `asyncio.TaskGroup` + SHA-256 incremental indexing (chỉ lập chỉ mục lại tệp mới sử; Day 117 (Capstone Khóa 1 — Ngày 4/7: Tối Ưu Tốc Độ Chấm Điểm Với Cython / Rust PyO3 & Benchmark): Đo điểm nghẽn bằng `cProfile` và tăng tốc vòng lặp chấm điểm độ tương đồng bằng Cython hoặc PyO3 (kè; Day 118 (Capstone Khóa 1 — Ngày 5/7: Hệ Thống Plugin Reader (Markdown/JSON/CSV) & CLI Entry Point): Cho phép mở rộng bộ đọc định dạng tệp mới qua `entry_points` và cung cấp lệnh CLI `pyvault index/sea
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 120: Capstone Khóa 1 — Ngày 7/7: Viết Tài Liệu MkDocs, Build Wheel & Checklist Phát Hành PyPI (Sinh tài liệu API tự động, đóng gói `.whl`/`.tar.gz` bằng `uv build` và kiểm tra cài đặt sạch vào venv mới.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo kiểm thử xanh toàn bộ trên bộ test đơn vị + tích hợp + thuộc tính
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo kiểm thử xanh toàn bộ trên bộ test đơn vị + tích hợp + thuộc tính; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đạt ≥ 90% branch coverage, 0 lỗi `mypy --strict`, 0 cảnh báo `ruff` và test thuộc tính Uni
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 1 — Ngày 6/7: Kiểm Thử Toàn Diện (`pytest`, `Hypothesis`, `mypy --strict`, `ruff`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đạt ≥ 90% branch coverage, 0 lỗi `mypy --strict`, 0 cảnh báo `ruff` và test thuộc tính Unicode tiếng Việt.
- Bài 2: Triển khai & kiểm chứng Báo cáo kiểm thử xanh toàn bộ trên bộ test đơn vị + tích hợp + thuộc tính
- Sản phẩm đầu ra kiểm chứng: Báo cáo kiểm thử xanh toàn bộ trên bộ test đơn vị + tích hợp + thuộc tính

**Tags:** #k1_core_library #day119 #capstone #pytest #mypy #hypothesis

---

## Day 120 — Capstone Khóa 1 — Ngày 7/7: Viết Tài Liệu MkDocs, Build Wheel & Checklist Phát Hành PyPI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust | Chương: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust | Unit: Capstone Khóa 1 (7 Ngày): Tự Xây & Đóng Gói Thư Viện `PyVaultSearch` Chuẩn PyPI | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Sinh tài liệu API tự động, đóng gói `.whl`/`.tar.gz` bằng `uv build` và kiểm tra cài đặt sạch vào venv mới.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 116 (Capstone Khóa 1 — Ngày 3/7: Bộ Quét Thư Mục Bất Đồng Bộ & Hashing Kiểm Tra Thay Đổi): Quét thư mục dùng `asyncio.TaskGroup` + SHA-256 incremental indexing (chỉ lập chỉ mục lại tệp mới sử; Day 117 (Capstone Khóa 1 — Ngày 4/7: Tối Ưu Tốc Độ Chấm Điểm Với Cython / Rust PyO3 & Benchmark): Đo điểm nghẽn bằng `cProfile` và tăng tốc vòng lặp chấm điểm độ tương đồng bằng Cython hoặc PyO3 (kè; Day 118 (Capstone Khóa 1 — Ngày 5/7: Hệ Thống Plugin Reader (Markdown/JSON/CSV) & CLI Entry Point): Cho phép mở rộng bộ đọc định dạng tệp mới qua `entry_points` và cung cấp lệnh CLI `pyvault index/sea; Day 119 (Capstone Khóa 1 — Ngày 6/7: Kiểm Thử Toàn Diện (`pytest`, `Hypothesis`, `mypy --strict`, `ruff`)): Đạt ≥ 90% branch coverage, 0 lỗi `mypy --strict`, 0 cảnh báo `ruff` và test thuộc tính Unicode tiếng
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản phát hành hoàn chỉnh `pyvaultsearch-1.0.0-py3-none-any.whl` sẵn sàng cài đặt và tổng kết Khóa 1
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bản phát hành hoàn chỉnh `pyvaultsearch-1.0.0-py3-none-any.whl` sẵn sàng cài đặt và tổng kết Khóa 1; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Sinh tài liệu API tự động, đóng gói `.whl`/`.tar.gz` bằng `uv build` và kiểm tra cài đặt s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 1 — Ngày 7/7: Viết Tài Liệu MkDocs, Build Wheel & Checklist Phát Hành PyPI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sinh tài liệu API tự động, đóng gói `.whl`/`.tar.gz` bằng `uv build` và kiểm tra cài đặt sạch vào venv mới.
- Bài 2: Triển khai & kiểm chứng Bản phát hành hoàn chỉnh `pyvaultsearch-1.0.0-py3-none-any.whl` sẵn sàng cài đặt và tổng kết Khóa 1
- Sản phẩm đầu ra kiểm chứng: Bản phát hành hoàn chỉnh `pyvaultsearch-1.0.0-py3-none-any.whl` sẵn sàng cài đặt và tổng kết Khóa 1

**Tags:** #k1_core_library #day120 #capstone #release #pypi #wheel

---
