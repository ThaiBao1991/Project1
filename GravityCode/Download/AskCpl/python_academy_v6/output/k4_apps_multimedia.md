# Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video

> **Mã khóa:** `k4_apps_multimedia` · **Tổng số ngày:** 69 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** k1_core_library
> **Mục tiêu:** Làm chủ xây dựng mọi loại ứng dụng người dùng cuối bằng Python: CLI/TUI (Textual), Desktop (CustomTkinter, PySide6/QML), Mobile (Flet/Kivy), xử lý Audio/Video (FFmpeg/PyAV/DSP), tự code App Nghe nhạc, App Xem phim có phụ đề AI, Streaming Server HLS/WebRTC và Manim/Blender.

> **Lưu ý phần cứng / môi trường:** Chạy tốt trên máy cá nhân Windows/Linux/macOS; cần cài FFmpeg & libmpv/VLC (miễn phí) cho phần phát media.

# Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`)

## Day 1 — Ứng Dụng CLI Đẹp Mắt Với `Typer` & `Rich`: Bảng, Progress Bar, Tree & Highlight Lỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) | Unit: CLI/TUI Hiện Đại Với `Typer`, `Rich` & `Textual` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây lệnh đa nhánh tự sinh trợ giúp, hiển thị tiến trình đa luồng mượt mà không loạn màn hình.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: TUI Toàn Màn Hình Với `Textual` — Phần 1/3: Widget, TCSS Layout & Phím Tắt (Xây ứng dụng chạy trong terminal có thanh menu, chia khung co giãn và giao diện giống app hiện đại.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `disk_radar_cli.py` quét dung lượng thư mục hiển thị cây màu sắc và thanh tiến trình Rich
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `disk_radar_cli.py` quét dung lượng thư mục hiển thị cây màu sắc và thanh tiến trình Rich; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây lệnh đa nhánh tự sinh trợ giúp, hiển thị tiến trình đa luồng mượt mà không loạn màn hì
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ứng Dụng CLI Đẹp Mắt Với `Typer` & `Rich`: Bảng, Progress Bar, Tree & Highlight Lỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây lệnh đa nhánh tự sinh trợ giúp, hiển thị tiến trình đa luồng mượt mà không loạn màn hình.
- Bài 2: Triển khai & kiểm chứng Công cụ `disk_radar_cli.py` quét dung lượng thư mục hiển thị cây màu sắc và thanh tiến trình Rich
- Sản phẩm đầu ra kiểm chứng: Công cụ `disk_radar_cli.py` quét dung lượng thư mục hiển thị cây màu sắc và thanh tiến trình Rich

**Tags:** #k4_apps_multimedia #day1 #typer #rich #cli_app

---

## Day 2 — TUI Toàn Màn Hình Với `Textual` — Phần 1/3: Widget, TCSS Layout & Phím Tắt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) | Unit: CLI/TUI Hiện Đại Với `Typer`, `Rich` & `Textual` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây ứng dụng chạy trong terminal có thanh menu, chia khung co giãn và giao diện giống app hiện đại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Ứng Dụng CLI Đẹp Mắt Với `Typer` & `Rich`: Bảng, Progress Bar, Tree & Highlight Lỗi): Xây lệnh đa nhánh tự sinh trợ giúp, hiển thị tiến trình đa luồng mượt mà không loạn màn hình.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: TUI Với `Textual` — Phần 2/3: Reactive Attributes, Workers Bất Đồng Bộ & DataTable (Cập nhật giao diện tự động khi dữ liệu đổi và chạy tác vụ nền không khóa phím điều khiển.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** App `textual_file_browser.py` duyệt cây thư mục + xem trước nội dung file có hỗ trợ chuột & phím tắt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: App `textual_file_browser.py` duyệt cây thư mục + xem trước nội dung file có hỗ trợ chuột & phím tắt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây ứng dụng chạy trong terminal có thanh menu, chia khung co giãn và giao diện giống app
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: TUI Toàn Màn Hình Với `Textual` — Phần 1/3: Widget, TCSS Layout & Phím Tắt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây ứng dụng chạy trong terminal có thanh menu, chia khung co giãn và giao diện giống app hiện đại.
- Bài 2: Triển khai & kiểm chứng App `textual_file_browser.py` duyệt cây thư mục + xem trước nội dung file có hỗ trợ chuột & phím tắt
- Sản phẩm đầu ra kiểm chứng: App `textual_file_browser.py` duyệt cây thư mục + xem trước nội dung file có hỗ trợ chuột & phím tắt

**Tags:** #k4_apps_multimedia #day2 #textual #tui #tcss

---

## Day 3 — TUI Với `Textual` — Phần 2/3: Reactive Attributes, Workers Bất Đồng Bộ & DataTable
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) | Unit: CLI/TUI Hiện Đại Với `Typer`, `Rich` & `Textual` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cập nhật giao diện tự động khi dữ liệu đổi và chạy tác vụ nền không khóa phím điều khiển.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Ứng Dụng CLI Đẹp Mắt Với `Typer` & `Rich`: Bảng, Progress Bar, Tree & Highlight Lỗi): Xây lệnh đa nhánh tự sinh trợ giúp, hiển thị tiến trình đa luồng mượt mà không loạn màn hình.; Day 2 (TUI Toàn Màn Hình Với `Textual` — Phần 1/3: Widget, TCSS Layout & Phím Tắt): Xây ứng dụng chạy trong terminal có thanh menu, chia khung co giãn và giao diện giống app hiện đại.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: TUI Với `Textual` — Phần 3/3: Modal Screen, Command Palette & Kiểm Thử Tự Động `Pilot` (Tạo hộp thoại xác nhận, tìm kiếm nhanh Ctrl+P và viết unit test mô phỏng bấm phím trên TUI.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** App `textual_sys_monitor.py` vẽ biểu đồ CPU/RAM/Disk cập nhật mỗi giây và lọc bảng tiến trình tức thì
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: App `textual_sys_monitor.py` vẽ biểu đồ CPU/RAM/Disk cập nhật mỗi giây và lọc bảng tiến trình tức thì; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cập nhật giao diện tự động khi dữ liệu đổi và chạy tác vụ nền không khóa phím điều khiển.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: TUI Với `Textual` — Phần 2/3: Reactive Attributes, Workers Bất Đồng Bộ & DataTable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cập nhật giao diện tự động khi dữ liệu đổi và chạy tác vụ nền không khóa phím điều khiển.
- Bài 2: Triển khai & kiểm chứng App `textual_sys_monitor.py` vẽ biểu đồ CPU/RAM/Disk cập nhật mỗi giây và lọc bảng tiến trình tức thì
- Sản phẩm đầu ra kiểm chứng: App `textual_sys_monitor.py` vẽ biểu đồ CPU/RAM/Disk cập nhật mỗi giây và lọc bảng tiến trình tức thì

**Tags:** #k4_apps_multimedia #day3 #textual #reactive_ui #workers

---

## Day 4 — TUI Với `Textual` — Phần 3/3: Modal Screen, Command Palette & Kiểm Thử Tự Động `Pilot`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) | Unit: CLI/TUI Hiện Đại Với `Typer`, `Rich` & `Textual` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo hộp thoại xác nhận, tìm kiếm nhanh Ctrl+P và viết unit test mô phỏng bấm phím trên TUI.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Ứng Dụng CLI Đẹp Mắt Với `Typer` & `Rich`: Bảng, Progress Bar, Tree & Highlight Lỗi): Xây lệnh đa nhánh tự sinh trợ giúp, hiển thị tiến trình đa luồng mượt mà không loạn màn hình.; Day 2 (TUI Toàn Màn Hình Với `Textual` — Phần 1/3: Widget, TCSS Layout & Phím Tắt): Xây ứng dụng chạy trong terminal có thanh menu, chia khung co giãn và giao diện giống app hiện đại.; Day 3 (TUI Với `Textual` — Phần 2/3: Reactive Attributes, Workers Bất Đồng Bộ & DataTable): Cập nhật giao diện tự động khi dữ liệu đổi và chạy tác vụ nền không khóa phím điều khiển.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test `test_textual_app.py` dùng `app.run_test()` xác minh điều hướng và lọc dữ liệu tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test `test_textual_app.py` dùng `app.run_test()` xác minh điều hướng và lọc dữ liệu tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo hộp thoại xác nhận, tìm kiếm nhanh Ctrl+P và viết unit test mô phỏng bấm phím trên TUI
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: TUI Với `Textual` — Phần 3/3: Modal Screen, Command Palette & Kiểm Thử Tự Động `Pilot`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo hộp thoại xác nhận, tìm kiếm nhanh Ctrl+P và viết unit test mô phỏng bấm phím trên TUI.
- Bài 2: Triển khai & kiểm chứng Bộ test `test_textual_app.py` dùng `app.run_test()` xác minh điều hướng và lọc dữ liệu tự động
- Sản phẩm đầu ra kiểm chứng: Bộ test `test_textual_app.py` dùng `app.run_test()` xác minh điều hướng và lọc dữ liệu tự động

**Tags:** #k4_apps_multimedia #day4 #textual_pilot #ui_testing

---

## Day 5 — `CustomTkinter`: Grid Responsive, Chế Độ Sáng/Tối & Thiết Kế Đa Khung Hiện Đại
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) | Unit: Desktop Nhanh Gọn & Chống Lag Với `Tkinter` / `CustomTkinter` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổ chức bố cục 3 vùng (Sidebar, Main Canvas, Status/Log Bar) co giãn chuẩn trên màn hình HiDPI.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Kỹ Thuật UI 60fps Không Treo: Danh Sách 10.000 Mục Với `ttk.Treeview` & Lọc Tức Thì (Tránh lỗi treo giao diện khi nhồi hàng trăm widget CTkFrame; kết hợp C-engine Treeview/Listbox + virtual paging.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung app `ctk_workspace_shell.py` chuyển tab mượt, nhớ kích thước cửa sổ và đổi Dark/Light mode
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Khung app `ctk_workspace_shell.py` chuyển tab mượt, nhớ kích thước cửa sổ và đổi Dark/Light mode; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổ chức bố cục 3 vùng (Sidebar, Main Canvas, Status/Log Bar) co giãn chuẩn trên màn hình H
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `CustomTkinter`: Grid Responsive, Chế Độ Sáng/Tối & Thiết Kế Đa Khung Hiện Đại
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổ chức bố cục 3 vùng (Sidebar, Main Canvas, Status/Log Bar) co giãn chuẩn trên màn hình HiDPI.
- Bài 2: Triển khai & kiểm chứng Khung app `ctk_workspace_shell.py` chuyển tab mượt, nhớ kích thước cửa sổ và đổi Dark/Light mode
- Sản phẩm đầu ra kiểm chứng: Khung app `ctk_workspace_shell.py` chuyển tab mượt, nhớ kích thước cửa sổ và đổi Dark/Light mode

**Tags:** #k4_apps_multimedia #day5 #customtkinter #desktop_ui #hidpi

---

## Day 6 — Kỹ Thuật UI 60fps Không Treo: Danh Sách 10.000 Mục Với `ttk.Treeview` & Lọc Tức Thì
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) | Unit: Desktop Nhanh Gọn & Chống Lag Với `Tkinter` / `CustomTkinter` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh lỗi treo giao diện khi nhồi hàng trăm widget CTkFrame; kết hợp C-engine Treeview/Listbox + virtual paging.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (`CustomTkinter`: Grid Responsive, Chế Độ Sáng/Tối & Thiết Kế Đa Khung Hiện Đại): Tổ chức bố cục 3 vùng (Sidebar, Main Canvas, Status/Log Bar) co giãn chuẩn trên màn hình HiDPI.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Đa Luồng An Toàn Trong GUI: Worker Thread + `queue.Queue` + `root.after()` (Quy tắc vàng không bao giờ cập nhật widget từ luồng phụ; cài thanh tiến trình và nút Hủy sạch.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `fast_catalog_viewer.py` nạp và tìm kiếm tức thì 10.000 bài hát/phim không giật khung hình
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `fast_catalog_viewer.py` nạp và tìm kiếm tức thì 10.000 bài hát/phim không giật khung hình; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh lỗi treo giao diện khi nhồi hàng trăm widget CTkFrame; kết hợp C-engine Treeview/Lis
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kỹ Thuật UI 60fps Không Treo: Danh Sách 10.000 Mục Với `ttk.Treeview` & Lọc Tức Thì
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh lỗi treo giao diện khi nhồi hàng trăm widget CTkFrame
- Bài 2: kết hợp C-engine Treeview/Listbox + virtual paging.
- Sản phẩm đầu ra kiểm chứng: Demo `fast_catalog_viewer.py` nạp và tìm kiếm tức thì 10.000 bài hát/phim không giật khung hình

**Tags:** #k4_apps_multimedia #day6 #tkinter_perf #treeview #60fps_ui

---

## Day 7 — Đa Luồng An Toàn Trong GUI: Worker Thread + `queue.Queue` + `root.after()`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) | Unit: Desktop Nhanh Gọn & Chống Lag Với `Tkinter` / `CustomTkinter` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quy tắc vàng không bao giờ cập nhật widget từ luồng phụ; cài thanh tiến trình và nút Hủy sạch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (`CustomTkinter`: Grid Responsive, Chế Độ Sáng/Tối & Thiết Kế Đa Khung Hiện Đại): Tổ chức bố cục 3 vùng (Sidebar, Main Canvas, Status/Log Bar) co giãn chuẩn trên màn hình HiDPI.; Day 6 (Kỹ Thuật UI 60fps Không Treo: Danh Sách 10.000 Mục Với `ttk.Treeview` & Lọc Tức Thì): Tránh lỗi treo giao diện khi nhồi hàng trăm widget CTkFrame; kết hợp C-engine Treeview/Listbox + vir
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Vẽ Tương Tác Trên `Canvas`: Biểu Đồ, Kéo Thả & Khung Cắt Ảnh (Crop Box) (Xử lý tọa độ chuột, zoom/pan và chuyển đổi hệ tọa độ màn hình ↔ dữ liệu gốc chính xác từng pixel.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** App `batch_thumbnail_maker.py` xử lý hàng loạt ảnh ở luồng nền, cập nhật log/progress mượt và hủy tức thì
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: App `batch_thumbnail_maker.py` xử lý hàng loạt ảnh ở luồng nền, cập nhật log/progress mượt và hủy tức thì; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quy tắc vàng không bao giờ cập nhật widget từ luồng phụ; cài thanh tiến trình và nút Hủy s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đa Luồng An Toàn Trong GUI: Worker Thread + `queue.Queue` + `root.after()`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy tắc vàng không bao giờ cập nhật widget từ luồng phụ
- Bài 2: cài thanh tiến trình và nút Hủy sạch.
- Sản phẩm đầu ra kiểm chứng: App `batch_thumbnail_maker.py` xử lý hàng loạt ảnh ở luồng nền, cập nhật log/progress mượt và hủy tức thì

**Tags:** #k4_apps_multimedia #day7 #gui_threading #root_after #non_blocking

---

## Day 8 — Vẽ Tương Tác Trên `Canvas`: Biểu Đồ, Kéo Thả & Khung Cắt Ảnh (Crop Box)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) | Unit: Desktop Nhanh Gọn & Chống Lag Với `Tkinter` / `CustomTkinter` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý tọa độ chuột, zoom/pan và chuyển đổi hệ tọa độ màn hình ↔ dữ liệu gốc chính xác từng pixel.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (`CustomTkinter`: Grid Responsive, Chế Độ Sáng/Tối & Thiết Kế Đa Khung Hiện Đại): Tổ chức bố cục 3 vùng (Sidebar, Main Canvas, Status/Log Bar) co giãn chuẩn trên màn hình HiDPI.; Day 6 (Kỹ Thuật UI 60fps Không Treo: Danh Sách 10.000 Mục Với `ttk.Treeview` & Lọc Tức Thì): Tránh lỗi treo giao diện khi nhồi hàng trăm widget CTkFrame; kết hợp C-engine Treeview/Listbox + vir; Day 7 (Đa Luồng An Toàn Trong GUI: Worker Thread + `queue.Queue` + `root.after()`): Quy tắc vàng không bao giờ cập nhật widget từ luồng phụ; cài thanh tiến trình và nút Hủy sạch.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Ôn Tập Tích Lũy Chương 1: So Sánh Kiến Trúc TUI vs Tkinter/CustomTkinter (Hệ thống hóa quản lý sự kiện GUI, chống đóng băng luồng chính và 15 câu hỏi tối ưu desktop UI kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `image_crop_annotator.py` vẽ khung chọn vùng trên ảnh, phóng to thu nhỏ và xuất tọa độ chuẩn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `image_crop_annotator.py` vẽ khung chọn vùng trên ảnh, phóng to thu nhỏ và xuất tọa độ chuẩn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý tọa độ chuột, zoom/pan và chuyển đổi hệ tọa độ màn hình ↔ dữ liệu gốc chính xác từng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Vẽ Tương Tác Trên `Canvas`: Biểu Đồ, Kéo Thả & Khung Cắt Ảnh (Crop Box)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý tọa độ chuột, zoom/pan và chuyển đổi hệ tọa độ màn hình ↔ dữ liệu gốc chính xác từng pixel.
- Bài 2: Triển khai & kiểm chứng Công cụ `image_crop_annotator.py` vẽ khung chọn vùng trên ảnh, phóng to thu nhỏ và xuất tọa độ chuẩn
- Sản phẩm đầu ra kiểm chứng: Công cụ `image_crop_annotator.py` vẽ khung chọn vùng trên ảnh, phóng to thu nhỏ và xuất tọa độ chuẩn

**Tags:** #k4_apps_multimedia #day8 #canvas #drag_drop #coordinates

---

## Day 9 — Ôn Tập Tích Lũy Chương 1: So Sánh Kiến Trúc TUI vs Tkinter/CustomTkinter
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) | Unit: Desktop Nhanh Gọn & Chống Lag Với `Tkinter` / `CustomTkinter` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa quản lý sự kiện GUI, chống đóng băng luồng chính và 15 câu hỏi tối ưu desktop UI kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (`CustomTkinter`: Grid Responsive, Chế Độ Sáng/Tối & Thiết Kế Đa Khung Hiện Đại): Tổ chức bố cục 3 vùng (Sidebar, Main Canvas, Status/Log Bar) co giãn chuẩn trên màn hình HiDPI.; Day 6 (Kỹ Thuật UI 60fps Không Treo: Danh Sách 10.000 Mục Với `ttk.Treeview` & Lọc Tức Thì): Tránh lỗi treo giao diện khi nhồi hàng trăm widget CTkFrame; kết hợp C-engine Treeview/Listbox + vir; Day 7 (Đa Luồng An Toàn Trong GUI: Worker Thread + `queue.Queue` + `root.after()`): Quy tắc vàng không bao giờ cập nhật widget từ luồng phụ; cài thanh tiến trình và nút Hủy sạch.; Day 8 (Vẽ Tương Tác Trên `Canvas`: Biểu Đồ, Kéo Thả & Khung Cắt Ảnh (Crop Box)): Xử lý tọa độ chuột, zoom/pan và chuyển đổi hệ tọa độ màn hình ↔ dữ liệu gốc chính xác từng pixel.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Checklist kiểm tra hiệu năng GUI + hoàn thiện mẫu khung app desktop tái sử dụng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Checklist kiểm tra hiệu năng GUI + hoàn thiện mẫu khung app desktop tái sử dụng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa quản lý sự kiện GUI, chống đóng băng luồng chính và 15 câu hỏi tối ưu desktop
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: So Sánh Kiến Trúc TUI vs Tkinter/CustomTkinter
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa quản lý sự kiện GUI, chống đóng băng luồng chính và 15 câu hỏi tối ưu desktop UI kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Checklist kiểm tra hiệu năng GUI + hoàn thiện mẫu khung app desktop tái sử dụng
- Sản phẩm đầu ra kiểm chứng: Checklist kiểm tra hiệu năng GUI + hoàn thiện mẫu khung app desktop tái sử dụng

**Tags:** #k4_apps_multimedia #day9 #review #desktop_ui #tui

---

# Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành

## Day 10 — `PySide6` Cốt Lõi — Phần 1/2: `QMainWindow`, Layout Linh Hoạt, Menu/Toolbar & Signal/Slot An Toàn Kiểu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khởi tạo ứng dụng Qt6, nối tín hiệu tùy chỉnh (`Signal`) và quản lý trạng thái thanh công cụ/phím tắt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: `PySide6` — Phần 2/2: Thiết Kế Giao Diện Hiện Đại Với `QSS`, `QIcon` SVG & Biến Đổi Dark/Light Theme (Viết bảng kiểu QSS gọn gàng, dùng biểu tượng vector sắc nét trên màn hình 4K và chuyển chủ đề tức thì.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `qt_notepad_pro.py` có nhiều tab soạn thảo, thanh trạng thái và hệ thống phím tắt tùy chỉnh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `qt_notepad_pro.py` có nhiều tab soạn thảo, thanh trạng thái và hệ thống phím tắt tùy chỉnh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khởi tạo ứng dụng Qt6, nối tín hiệu tùy chỉnh (`Signal`) và quản lý trạng thái thanh công
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `PySide6` Cốt Lõi — Phần 1/2: `QMainWindow`, Layout Linh Hoạt, Menu/Toolbar & Signal/Slot An Toàn Kiểu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi tạo ứng dụng Qt6, nối tín hiệu tùy chỉnh (`Signal`) và quản lý trạng thái thanh công cụ/phím tắt.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `qt_notepad_pro.py` có nhiều tab soạn thảo, thanh trạng thái và hệ thống phím tắt tùy chỉnh
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `qt_notepad_pro.py` có nhiều tab soạn thảo, thanh trạng thái và hệ thống phím tắt tùy chỉnh

**Tags:** #k4_apps_multimedia #day10 #pyside6 #qt6 #signals_slots

---

## Day 11 — `PySide6` — Phần 2/2: Thiết Kế Giao Diện Hiện Đại Với `QSS`, `QIcon` SVG & Biến Đổi Dark/Light Theme
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết bảng kiểu QSS gọn gàng, dùng biểu tượng vector sắc nét trên màn hình 4K và chuyển chủ đề tức thì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (`PySide6` Cốt Lõi — Phần 1/2: `QMainWindow`, Layout Linh Hoạt, Menu/Toolbar & Signal/Slot An Toàn Kiểu): Khởi tạo ứng dụng Qt6, nối tín hiệu tùy chỉnh (`Signal`) và quản lý trạng thái thanh công cụ/phím tắ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Kiến Trúc `Model/View` (`QAbstractTableModel` + `QSortFilterProxyModel`) (Hiển thị và sắp xếp/lọc bảng 100.000 dòng dữ liệu tức thì mà chỉ render đúng các dòng đang hiện trên màn hình.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ theme `qt_theme_kit/` chuyển đổi Dark/Light/High-Contrast mượt mà cho toàn ứng dụng Qt6
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ theme `qt_theme_kit/` chuyển đổi Dark/Light/High-Contrast mượt mà cho toàn ứng dụng Qt6; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết bảng kiểu QSS gọn gàng, dùng biểu tượng vector sắc nét trên màn hình 4K và chuyển chủ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `PySide6` — Phần 2/2: Thiết Kế Giao Diện Hiện Đại Với `QSS`, `QIcon` SVG & Biến Đổi Dark/Light Theme
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết bảng kiểu QSS gọn gàng, dùng biểu tượng vector sắc nét trên màn hình 4K và chuyển chủ đề tức thì.
- Bài 2: Triển khai & kiểm chứng Bộ theme `qt_theme_kit/` chuyển đổi Dark/Light/High-Contrast mượt mà cho toàn ứng dụng Qt6
- Sản phẩm đầu ra kiểm chứng: Bộ theme `qt_theme_kit/` chuyển đổi Dark/Light/High-Contrast mượt mà cho toàn ứng dụng Qt6

**Tags:** #k4_apps_multimedia #day11 #qss #qt_theming #hidpi_svg

---

## Day 12 — Kiến Trúc `Model/View` (`QAbstractTableModel` + `QSortFilterProxyModel`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiển thị và sắp xếp/lọc bảng 100.000 dòng dữ liệu tức thì mà chỉ render đúng các dòng đang hiện trên màn hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (`PySide6` Cốt Lõi — Phần 1/2: `QMainWindow`, Layout Linh Hoạt, Menu/Toolbar & Signal/Slot An Toàn Kiểu): Khởi tạo ứng dụng Qt6, nối tín hiệu tùy chỉnh (`Signal`) và quản lý trạng thái thanh công cụ/phím tắ; Day 11 (`PySide6` — Phần 2/2: Thiết Kế Giao Diện Hiện Đại Với `QSS`, `QIcon` SVG & Biến Đổi Dark/Light Theme): Viết bảng kiểu QSS gọn gàng, dùng biểu tượng vector sắc nét trên màn hình 4K và chuyển chủ đề tức th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Tùy Biến Ô Hiển Thị (`QStyledItemDelegate`), Kéo Thả Tệp (`Drag & Drop`) & Clipboard Đa Định Dạng (Vẽ thanh sao đánh giá/ảnh bìa nhỏ ngay trong bảng thư viện và hỗ trợ kéo thả thư mục phim/nhạc từ Explorer.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `qt_media_library_table.py` hiển thị thư viện 50.000 mục có tìm kiếm đa cột và sắp xếp mượt 60fps
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `qt_media_library_table.py` hiển thị thư viện 50.000 mục có tìm kiếm đa cột và sắp xếp mượt 60fps; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiển thị và sắp xếp/lọc bảng 100.000 dòng dữ liệu tức thì mà chỉ render đúng các dòng đang
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `Model/View` (`QAbstractTableModel` + `QSortFilterProxyModel`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị và sắp xếp/lọc bảng 100.000 dòng dữ liệu tức thì mà chỉ render đúng các dòng đang hiện trên màn hình.
- Bài 2: Triển khai & kiểm chứng Module `qt_media_library_table.py` hiển thị thư viện 50.000 mục có tìm kiếm đa cột và sắp xếp mượt 60fps
- Sản phẩm đầu ra kiểm chứng: Module `qt_media_library_table.py` hiển thị thư viện 50.000 mục có tìm kiếm đa cột và sắp xếp mượt 60fps

**Tags:** #k4_apps_multimedia #day12 #qt_model_view #proxy_model #virtual_table

---

## Day 13 — Tùy Biến Ô Hiển Thị (`QStyledItemDelegate`), Kéo Thả Tệp (`Drag & Drop`) & Clipboard Đa Định Dạng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vẽ thanh sao đánh giá/ảnh bìa nhỏ ngay trong bảng thư viện và hỗ trợ kéo thả thư mục phim/nhạc từ Explorer.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (`PySide6` Cốt Lõi — Phần 1/2: `QMainWindow`, Layout Linh Hoạt, Menu/Toolbar & Signal/Slot An Toàn Kiểu): Khởi tạo ứng dụng Qt6, nối tín hiệu tùy chỉnh (`Signal`) và quản lý trạng thái thanh công cụ/phím tắ; Day 11 (`PySide6` — Phần 2/2: Thiết Kế Giao Diện Hiện Đại Với `QSS`, `QIcon` SVG & Biến Đổi Dark/Light Theme): Viết bảng kiểu QSS gọn gàng, dùng biểu tượng vector sắc nét trên màn hình 4K và chuyển chủ đề tức th; Day 12 (Kiến Trúc `Model/View` (`QAbstractTableModel` + `QSortFilterProxyModel`)): Hiển thị và sắp xếp/lọc bảng 100.000 dòng dữ liệu tức thì mà chỉ render đúng các dòng đang hiện trên
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Đa Luồng Chuẩn Qt: `QThreadPool`, `QRunnable`, Worker Signals & Tích Hợp `qasync` (Chạy tác vụ tải mạng, giải mã media hoặc gọi AI song song trong Qt mà giao diện không bao giờ đứng hình.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Delegate `media_row_delegate.py` hiển thị ảnh bìa, thời lượng và nhận kéo thả danh sách tệp vào playlist
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Delegate `media_row_delegate.py` hiển thị ảnh bìa, thời lượng và nhận kéo thả danh sách tệp vào playlist; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vẽ thanh sao đánh giá/ảnh bìa nhỏ ngay trong bảng thư viện và hỗ trợ kéo thả thư mục phim/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tùy Biến Ô Hiển Thị (`QStyledItemDelegate`), Kéo Thả Tệp (`Drag & Drop`) & Clipboard Đa Định Dạng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vẽ thanh sao đánh giá/ảnh bìa nhỏ ngay trong bảng thư viện và hỗ trợ kéo thả thư mục phim/nhạc từ Explorer.
- Bài 2: Triển khai & kiểm chứng Delegate `media_row_delegate.py` hiển thị ảnh bìa, thời lượng và nhận kéo thả danh sách tệp vào playlist
- Sản phẩm đầu ra kiểm chứng: Delegate `media_row_delegate.py` hiển thị ảnh bìa, thời lượng và nhận kéo thả danh sách tệp vào playlist

**Tags:** #k4_apps_multimedia #day13 #qt_delegate #drag_and_drop #desktop_ux

---

## Day 14 — Đa Luồng Chuẩn Qt: `QThreadPool`, `QRunnable`, Worker Signals & Tích Hợp `qasync`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy tác vụ tải mạng, giải mã media hoặc gọi AI song song trong Qt mà giao diện không bao giờ đứng hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (`PySide6` Cốt Lõi — Phần 1/2: `QMainWindow`, Layout Linh Hoạt, Menu/Toolbar & Signal/Slot An Toàn Kiểu): Khởi tạo ứng dụng Qt6, nối tín hiệu tùy chỉnh (`Signal`) và quản lý trạng thái thanh công cụ/phím tắ; Day 11 (`PySide6` — Phần 2/2: Thiết Kế Giao Diện Hiện Đại Với `QSS`, `QIcon` SVG & Biến Đổi Dark/Light Theme): Viết bảng kiểu QSS gọn gàng, dùng biểu tượng vector sắc nét trên màn hình 4K và chuyển chủ đề tức th; Day 12 (Kiến Trúc `Model/View` (`QAbstractTableModel` + `QSortFilterProxyModel`)): Hiển thị và sắp xếp/lọc bảng 100.000 dòng dữ liệu tức thì mà chỉ render đúng các dòng đang hiện trên; Day 13 (Tùy Biến Ô Hiển Thị (`QStyledItemDelegate`), Kéo Thả Tệp (`Drag & Drop`) & Clipboard Đa Định Dạng): Vẽ thanh sao đánh giá/ảnh bìa nhỏ ngay trong bảng thư viện và hỗ trợ kéo thả thư mục phim/nhạc từ Ex
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Kiểm Thử Giao Diện Desktop Tự Động Với `pytest-qt` (`qtbot` Mô Phỏng Click, Phím & Chờ Signal) (Viết test tự động bấm nút, gõ tìm kiếm, xác nhận Signal phát đúng mà không phải bấm tay lại mỗi lần sửa code.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `qt_async_downloader.py` tải đồng thời 4 tệp có tạm dừng/tiếp tục/hủy và thanh tiến trình riêng từng dòng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `qt_async_downloader.py` tải đồng thời 4 tệp có tạm dừng/tiếp tục/hủy và thanh tiến trình riêng từng dòng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy tác vụ tải mạng, giải mã media hoặc gọi AI song song trong Qt mà giao diện không bao
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đa Luồng Chuẩn Qt: `QThreadPool`, `QRunnable`, Worker Signals & Tích Hợp `qasync`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy tác vụ tải mạng, giải mã media hoặc gọi AI song song trong Qt mà giao diện không bao giờ đứng hình.
- Bài 2: Triển khai & kiểm chứng Module `qt_async_downloader.py` tải đồng thời 4 tệp có tạm dừng/tiếp tục/hủy và thanh tiến trình riêng từng dòng
- Sản phẩm đầu ra kiểm chứng: Module `qt_async_downloader.py` tải đồng thời 4 tệp có tạm dừng/tiếp tục/hủy và thanh tiến trình riêng từng dòng

**Tags:** #k4_apps_multimedia #day14 #qthreadpool #qasync #qt_concurrency

---

## Day 15 — Kiểm Thử Giao Diện Desktop Tự Động Với `pytest-qt` (`qtbot` Mô Phỏng Click, Phím & Chờ Signal)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết test tự động bấm nút, gõ tìm kiếm, xác nhận Signal phát đúng mà không phải bấm tay lại mỗi lần sửa code.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (`PySide6` — Phần 2/2: Thiết Kế Giao Diện Hiện Đại Với `QSS`, `QIcon` SVG & Biến Đổi Dark/Light Theme): Viết bảng kiểu QSS gọn gàng, dùng biểu tượng vector sắc nét trên màn hình 4K và chuyển chủ đề tức th; Day 12 (Kiến Trúc `Model/View` (`QAbstractTableModel` + `QSortFilterProxyModel`)): Hiển thị và sắp xếp/lọc bảng 100.000 dòng dữ liệu tức thì mà chỉ render đúng các dòng đang hiện trên; Day 13 (Tùy Biến Ô Hiển Thị (`QStyledItemDelegate`), Kéo Thả Tệp (`Drag & Drop`) & Clipboard Đa Định Dạng): Vẽ thanh sao đánh giá/ảnh bìa nhỏ ngay trong bảng thư viện và hỗ trợ kéo thả thư mục phim/nhạc từ Ex; Day 14 (Đa Luồng Chuẩn Qt: `QThreadPool`, `QRunnable`, Worker Signals & Tích Hợp `qasync`): Chạy tác vụ tải mạng, giải mã media hoặc gọi AI song song trong Qt mà giao diện không bao giờ đứng h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Đồ Họa Tùy Chỉnh Với `QPainter` & `QGraphicsView` (Sóng Âm, Thanh Tua & Nút Chuyên Dụng) (Tự vẽ widget thanh tua video có xem trước thumbnail, thanh đo âm lượng VU-meter và biểu đồ sóng âm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test `test_qt_media_ui.py` chạy headless xác minh tìm kiếm, lọc và chuyển tab hoạt động không lỗi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test `test_qt_media_ui.py` chạy headless xác minh tìm kiếm, lọc và chuyển tab hoạt động không lỗi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết test tự động bấm nút, gõ tìm kiếm, xác nhận Signal phát đúng mà không phải bấm tay lạ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Thử Giao Diện Desktop Tự Động Với `pytest-qt` (`qtbot` Mô Phỏng Click, Phím & Chờ Signal)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết test tự động bấm nút, gõ tìm kiếm, xác nhận Signal phát đúng mà không phải bấm tay lại mỗi lần sửa code.
- Bài 2: Triển khai & kiểm chứng Bộ test `test_qt_media_ui.py` chạy headless xác minh tìm kiếm, lọc và chuyển tab hoạt động không lỗi
- Sản phẩm đầu ra kiểm chứng: Bộ test `test_qt_media_ui.py` chạy headless xác minh tìm kiếm, lọc và chuyển tab hoạt động không lỗi

**Tags:** #k4_apps_multimedia #day15 #pytest_qt #gui_testing #qtbot

---

## Day 16 — Đồ Họa Tùy Chỉnh Với `QPainter` & `QGraphicsView` (Sóng Âm, Thanh Tua & Nút Chuyên Dụng)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự vẽ widget thanh tua video có xem trước thumbnail, thanh đo âm lượng VU-meter và biểu đồ sóng âm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 12 (Kiến Trúc `Model/View` (`QAbstractTableModel` + `QSortFilterProxyModel`)): Hiển thị và sắp xếp/lọc bảng 100.000 dòng dữ liệu tức thì mà chỉ render đúng các dòng đang hiện trên; Day 13 (Tùy Biến Ô Hiển Thị (`QStyledItemDelegate`), Kéo Thả Tệp (`Drag & Drop`) & Clipboard Đa Định Dạng): Vẽ thanh sao đánh giá/ảnh bìa nhỏ ngay trong bảng thư viện và hỗ trợ kéo thả thư mục phim/nhạc từ Ex; Day 14 (Đa Luồng Chuẩn Qt: `QThreadPool`, `QRunnable`, Worker Signals & Tích Hợp `qasync`): Chạy tác vụ tải mạng, giải mã media hoặc gọi AI song song trong Qt mà giao diện không bao giờ đứng h; Day 15 (Kiểm Thử Giao Diện Desktop Tự Động Với `pytest-qt` (`qtbot` Mô Phỏng Click, Phím & Chờ Signal)): Viết test tự động bấm nút, gõ tìm kiếm, xác nhận Signal phát đúng mà không phải bấm tay lại mỗi lần 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Giao Diện Mượt Kiểu Ứng Dụng Hiện Đại Với `Qt Quick / QML` + Python Backend (Tách giao diện hoạt ảnh 60fps viết bằng QML khỏi logic Python bằng `QObject`/`@Property`/`@Slot`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Widget tùy chỉnh `waveform_seekbar.py` vẽ sóng âm thanh mượt, kéo chuột tua chính xác từng mili-giây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Widget tùy chỉnh `waveform_seekbar.py` vẽ sóng âm thanh mượt, kéo chuột tua chính xác từng mili-giây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự vẽ widget thanh tua video có xem trước thumbnail, thanh đo âm lượng VU-meter và biểu đồ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đồ Họa Tùy Chỉnh Với `QPainter` & `QGraphicsView` (Sóng Âm, Thanh Tua & Nút Chuyên Dụng)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự vẽ widget thanh tua video có xem trước thumbnail, thanh đo âm lượng VU-meter và biểu đồ sóng âm.
- Bài 2: Triển khai & kiểm chứng Widget tùy chỉnh `waveform_seekbar.py` vẽ sóng âm thanh mượt, kéo chuột tua chính xác từng mili-giây
- Sản phẩm đầu ra kiểm chứng: Widget tùy chỉnh `waveform_seekbar.py` vẽ sóng âm thanh mượt, kéo chuột tua chính xác từng mili-giây

**Tags:** #k4_apps_multimedia #day16 #qpainter #custom_widget #waveform

---

## Day 17 — Giao Diện Mượt Kiểu Ứng Dụng Hiện Đại Với `Qt Quick / QML` + Python Backend
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách giao diện hoạt ảnh 60fps viết bằng QML khỏi logic Python bằng `QObject`/`@Property`/`@Slot`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Tùy Biến Ô Hiển Thị (`QStyledItemDelegate`), Kéo Thả Tệp (`Drag & Drop`) & Clipboard Đa Định Dạng): Vẽ thanh sao đánh giá/ảnh bìa nhỏ ngay trong bảng thư viện và hỗ trợ kéo thả thư mục phim/nhạc từ Ex; Day 14 (Đa Luồng Chuẩn Qt: `QThreadPool`, `QRunnable`, Worker Signals & Tích Hợp `qasync`): Chạy tác vụ tải mạng, giải mã media hoặc gọi AI song song trong Qt mà giao diện không bao giờ đứng h; Day 15 (Kiểm Thử Giao Diện Desktop Tự Động Với `pytest-qt` (`qtbot` Mô Phỏng Click, Phím & Chờ Signal)): Viết test tự động bấm nút, gõ tìm kiếm, xác nhận Signal phát đúng mà không phải bấm tay lại mỗi lần ; Day 16 (Đồ Họa Tùy Chỉnh Với `QPainter` & `QGraphicsView` (Sóng Âm, Thanh Tua & Nút Chuyên Dụng)): Tự vẽ widget thanh tua video có xem trước thumbnail, thanh đo âm lượng VU-meter và biểu đồ sóng âm.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Nhúng Giao Diện Web Vào App Desktop (`QWebEngineView` / `pywebview` + `QWebChannel`) (Kết hợp HTML/CSS/Canvas/SVG hiện đại với toàn quyền truy cập hệ thống tệp Python cục bộ không cần trình duyệt ngoài.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `qml_music_deck/` gồm thẻ bìa album có hiệu ứng chuyển mượt điều khiển logic Python phía sau
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `qml_music_deck/` gồm thẻ bìa album có hiệu ứng chuyển mượt điều khiển logic Python phía sau; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách giao diện hoạt ảnh 60fps viết bằng QML khỏi logic Python bằng `QObject`/`@Property`/`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Diện Mượt Kiểu Ứng Dụng Hiện Đại Với `Qt Quick / QML` + Python Backend
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách giao diện hoạt ảnh 60fps viết bằng QML khỏi logic Python bằng `QObject`/`@Property`/`@Slot`.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `qml_music_deck/` gồm thẻ bìa album có hiệu ứng chuyển mượt điều khiển logic Python phía sau
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `qml_music_deck/` gồm thẻ bìa album có hiệu ứng chuyển mượt điều khiển logic Python phía sau

**Tags:** #k4_apps_multimedia #day17 #qml #qt_quick #pyside6

---

## Day 18 — Nhúng Giao Diện Web Vào App Desktop (`QWebEngineView` / `pywebview` + `QWebChannel`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp HTML/CSS/Canvas/SVG hiện đại với toàn quyền truy cập hệ thống tệp Python cục bộ không cần trình duyệt ngoài.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Đa Luồng Chuẩn Qt: `QThreadPool`, `QRunnable`, Worker Signals & Tích Hợp `qasync`): Chạy tác vụ tải mạng, giải mã media hoặc gọi AI song song trong Qt mà giao diện không bao giờ đứng h; Day 15 (Kiểm Thử Giao Diện Desktop Tự Động Với `pytest-qt` (`qtbot` Mô Phỏng Click, Phím & Chờ Signal)): Viết test tự động bấm nút, gõ tìm kiếm, xác nhận Signal phát đúng mà không phải bấm tay lại mỗi lần ; Day 16 (Đồ Họa Tùy Chỉnh Với `QPainter` & `QGraphicsView` (Sóng Âm, Thanh Tua & Nút Chuyên Dụng)): Tự vẽ widget thanh tua video có xem trước thumbnail, thanh đo âm lượng VU-meter và biểu đồ sóng âm.; Day 17 (Giao Diện Mượt Kiểu Ứng Dụng Hiện Đại Với `Qt Quick / QML` + Python Backend): Tách giao diện hoạt ảnh 60fps viết bằng QML khỏi logic Python bằng `QObject`/`@Property`/`@Slot`.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** App `hybrid_studio_shell.py` nhúng `Offline Knowledge Studio` vào cửa sổ desktop có cầu gọi lưu tệp trực tiếp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: App `hybrid_studio_shell.py` nhúng `Offline Knowledge Studio` vào cửa sổ desktop có cầu gọi lưu tệp trực tiếp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết hợp HTML/CSS/Canvas/SVG hiện đại với toàn quyền truy cập hệ thống tệp Python cục bộ kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nhúng Giao Diện Web Vào App Desktop (`QWebEngineView` / `pywebview` + `QWebChannel`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp HTML/CSS/Canvas/SVG hiện đại với toàn quyền truy cập hệ thống tệp Python cục bộ không cần trình duyệt ngoài.
- Bài 2: Triển khai & kiểm chứng App `hybrid_studio_shell.py` nhúng `Offline Knowledge Studio` vào cửa sổ desktop có cầu gọi lưu tệp trực tiếp
- Sản phẩm đầu ra kiểm chứng: App `hybrid_studio_shell.py` nhúng `Offline Knowledge Studio` vào cửa sổ desktop có cầu gọi lưu tệp trực tiếp

**Tags:** #k4_apps_multimedia #day18 #qwebengine #pywebview #hybrid_desktop

---

## Day 19 — `Flet` (Flutter Bằng Python) — Phần 1/2: Controls, Navigation, Responsive Mobile/Desktop/Web
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: Ứng Dụng Đa Nền Tảng Mobile/Desktop (`Flet`/`Kivy`) & Đóng Gói `.exe`/`.apk` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây ứng dụng Material Design 3 siêu đẹp chạy được cả Desktop, Web lẫn điện thoại mà không cần biết Dart.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: `Flet` — Phần 2/2: Quản Lý Trạng Thái, Lưu Trữ Cục Bộ, FilePicker & Đóng Gói `flet build` (Xử lý bộ nhớ cục bộ (`client_storage`), tải tệp không đồng bộ và quy trình build app độc lập.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** App `flet_podcast_app.py` gồm thanh điều hướng dưới (mobile) / trái (desktop), danh sách tập và trình phát nhỏ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: App `flet_podcast_app.py` gồm thanh điều hướng dưới (mobile) / trái (desktop), danh sách tập và trình phát nhỏ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây ứng dụng Material Design 3 siêu đẹp chạy được cả Desktop, Web lẫn điện thoại mà không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Flet` (Flutter Bằng Python) — Phần 1/2: Controls, Navigation, Responsive Mobile/Desktop/Web
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây ứng dụng Material Design 3 siêu đẹp chạy được cả Desktop, Web lẫn điện thoại mà không cần biết Dart.
- Bài 2: Triển khai & kiểm chứng App `flet_podcast_app.py` gồm thanh điều hướng dưới (mobile) / trái (desktop), danh sách tập và trình phát nhỏ
- Sản phẩm đầu ra kiểm chứng: App `flet_podcast_app.py` gồm thanh điều hướng dưới (mobile) / trái (desktop), danh sách tập và trình phát nhỏ

**Tags:** #k4_apps_multimedia #day19 #flet #flutter_python #cross_platform

---

## Day 20 — `Flet` — Phần 2/2: Quản Lý Trạng Thái, Lưu Trữ Cục Bộ, FilePicker & Đóng Gói `flet build`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: Ứng Dụng Đa Nền Tảng Mobile/Desktop (`Flet`/`Kivy`) & Đóng Gói `.exe`/`.apk` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý bộ nhớ cục bộ (`client_storage`), tải tệp không đồng bộ và quy trình build app độc lập.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (`Flet` (Flutter Bằng Python) — Phần 1/2: Controls, Navigation, Responsive Mobile/Desktop/Web): Xây ứng dụng Material Design 3 siêu đẹp chạy được cả Desktop, Web lẫn điện thoại mà không cần biết D
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: `Kivy` & `KivyMD`: KV Language, Cảm Ứng Đa Điểm (Multi-Touch) & Quy Trình `Buildozer` APK (Thiết kế giao diện cảm ứng, xử lý cử chỉ vuốt/phóng to và hiểu cấu hình `buildozer.spec` xuất APK Android.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hoàn thiện `flet_podcast_app` hỗ trợ đánh dấu yêu thích, tìm kiếm và lưu vị trí đang nghe
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hoàn thiện `flet_podcast_app` hỗ trợ đánh dấu yêu thích, tìm kiếm và lưu vị trí đang nghe; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý bộ nhớ cục bộ (`client_storage`), tải tệp không đồng bộ và quy trình build app độc l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Flet` — Phần 2/2: Quản Lý Trạng Thái, Lưu Trữ Cục Bộ, FilePicker & Đóng Gói `flet build`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý bộ nhớ cục bộ (`client_storage`), tải tệp không đồng bộ và quy trình build app độc lập.
- Bài 2: Triển khai & kiểm chứng Hoàn thiện `flet_podcast_app` hỗ trợ đánh dấu yêu thích, tìm kiếm và lưu vị trí đang nghe
- Sản phẩm đầu ra kiểm chứng: Hoàn thiện `flet_podcast_app` hỗ trợ đánh dấu yêu thích, tìm kiếm và lưu vị trí đang nghe

**Tags:** #k4_apps_multimedia #day20 #flet #mobile_app #client_storage

---

## Day 21 — `Kivy` & `KivyMD`: KV Language, Cảm Ứng Đa Điểm (Multi-Touch) & Quy Trình `Buildozer` APK
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: Ứng Dụng Đa Nền Tảng Mobile/Desktop (`Flet`/`Kivy`) & Đóng Gói `.exe`/`.apk` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế giao diện cảm ứng, xử lý cử chỉ vuốt/phóng to và hiểu cấu hình `buildozer.spec` xuất APK Android.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (`Flet` (Flutter Bằng Python) — Phần 1/2: Controls, Navigation, Responsive Mobile/Desktop/Web): Xây ứng dụng Material Design 3 siêu đẹp chạy được cả Desktop, Web lẫn điện thoại mà không cần biết D; Day 20 (`Flet` — Phần 2/2: Quản Lý Trạng Thái, Lưu Trữ Cục Bộ, FilePicker & Đóng Gói `flet build`): Xử lý bộ nhớ cục bộ (`client_storage`), tải tệp không đồng bộ và quy trình build app độc lập.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Đóng Gói Chuyên Nghiệp: `PyInstaller`, `Nuitka` (Biên Dịch C++), Asset Path & Giảm Nhận Nhầm Antivirus (Xử lý đường dẫn tài nguyên khi đóng gói 1 file (`sys._MEIPASS`), ẩn cửa sổ console, gắn icon và tạo bộ cài Inno Setup.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** App `kivy_touch_gallery/` hỗ trợ vuốt chuyển ảnh, phóng to 2 ngón và tệp `buildozer.spec` chuẩn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: App `kivy_touch_gallery/` hỗ trợ vuốt chuyển ảnh, phóng to 2 ngón và tệp `buildozer.spec` chuẩn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế giao diện cảm ứng, xử lý cử chỉ vuốt/phóng to và hiểu cấu hình `buildozer.spec` x
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Kivy` & `KivyMD`: KV Language, Cảm Ứng Đa Điểm (Multi-Touch) & Quy Trình `Buildozer` APK
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế giao diện cảm ứng, xử lý cử chỉ vuốt/phóng to và hiểu cấu hình `buildozer.spec` xuất APK Android.
- Bài 2: Triển khai & kiểm chứng App `kivy_touch_gallery/` hỗ trợ vuốt chuyển ảnh, phóng to 2 ngón và tệp `buildozer.spec` chuẩn
- Sản phẩm đầu ra kiểm chứng: App `kivy_touch_gallery/` hỗ trợ vuốt chuyển ảnh, phóng to 2 ngón và tệp `buildozer.spec` chuẩn

**Tags:** #k4_apps_multimedia #day21 #kivy #kivymd #android_apk #buildozer

---

## Day 22 — Đóng Gói Chuyên Nghiệp: `PyInstaller`, `Nuitka` (Biên Dịch C++), Asset Path & Giảm Nhận Nhầm Antivirus
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: Ứng Dụng Đa Nền Tảng Mobile/Desktop (`Flet`/`Kivy`) & Đóng Gói `.exe`/`.apk` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý đường dẫn tài nguyên khi đóng gói 1 file (`sys._MEIPASS`), ẩn cửa sổ console, gắn icon và tạo bộ cài Inno Setup.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (`Flet` (Flutter Bằng Python) — Phần 1/2: Controls, Navigation, Responsive Mobile/Desktop/Web): Xây ứng dụng Material Design 3 siêu đẹp chạy được cả Desktop, Web lẫn điện thoại mà không cần biết D; Day 20 (`Flet` — Phần 2/2: Quản Lý Trạng Thái, Lưu Trữ Cục Bộ, FilePicker & Đóng Gói `flet build`): Xử lý bộ nhớ cục bộ (`client_storage`), tải tệp không đồng bộ và quy trình build app độc lập.; Day 21 (`Kivy` & `KivyMD`: KV Language, Cảm Ứng Đa Điểm (Multi-Touch) & Quy Trình `Buildozer` APK): Thiết kế giao diện cảm ứng, xử lý cử chỉ vuốt/phóng to và hiểu cấu hình `buildozer.spec` xuất APK An
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Tự Động Cập Nhật Ứng Dụng Desktop, Quản Lý Cấu Hình Người Dùng & Crash Reporter Cục Bộ (Kiểm tra phiên bản mới từ GitHub Releases có xác minh SHA-256 checksum và lưu file log crash thân thiện.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ script `build_release.py` + `app.spec` đóng gói ứng dụng PySide6/CTk kèm tệp cấu hình ngoài chạy độc lập
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ script `build_release.py` + `app.spec` đóng gói ứng dụng PySide6/CTk kèm tệp cấu hình ngoài chạy độc lập; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý đường dẫn tài nguyên khi đóng gói 1 file (`sys._MEIPASS`), ẩn cửa sổ console, gắn ic
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đóng Gói Chuyên Nghiệp: `PyInstaller`, `Nuitka` (Biên Dịch C++), Asset Path & Giảm Nhận Nhầm Antivirus
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý đường dẫn tài nguyên khi đóng gói 1 file (`sys._MEIPASS`), ẩn cửa sổ console, gắn icon và tạo bộ cài Inno Setup.
- Bài 2: Triển khai & kiểm chứng Bộ script `build_release.py` + `app.spec` đóng gói ứng dụng PySide6/CTk kèm tệp cấu hình ngoài chạy độc lập
- Sản phẩm đầu ra kiểm chứng: Bộ script `build_release.py` + `app.spec` đóng gói ứng dụng PySide6/CTk kèm tệp cấu hình ngoài chạy độc lập

**Tags:** #k4_apps_multimedia #day22 #pyinstaller #nuitka #exe_packaging #inno_setup

---

## Day 23 — Tự Động Cập Nhật Ứng Dụng Desktop, Quản Lý Cấu Hình Người Dùng & Crash Reporter Cục Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: Ứng Dụng Đa Nền Tảng Mobile/Desktop (`Flet`/`Kivy`) & Đóng Gói `.exe`/`.apk` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kiểm tra phiên bản mới từ GitHub Releases có xác minh SHA-256 checksum và lưu file log crash thân thiện.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (`Flet` (Flutter Bằng Python) — Phần 1/2: Controls, Navigation, Responsive Mobile/Desktop/Web): Xây ứng dụng Material Design 3 siêu đẹp chạy được cả Desktop, Web lẫn điện thoại mà không cần biết D; Day 20 (`Flet` — Phần 2/2: Quản Lý Trạng Thái, Lưu Trữ Cục Bộ, FilePicker & Đóng Gói `flet build`): Xử lý bộ nhớ cục bộ (`client_storage`), tải tệp không đồng bộ và quy trình build app độc lập.; Day 21 (`Kivy` & `KivyMD`: KV Language, Cảm Ứng Đa Điểm (Multi-Touch) & Quy Trình `Buildozer` APK): Thiết kế giao diện cảm ứng, xử lý cử chỉ vuốt/phóng to và hiểu cấu hình `buildozer.spec` xuất APK An; Day 22 (Đóng Gói Chuyên Nghiệp: `PyInstaller`, `Nuitka` (Biên Dịch C++), Asset Path & Giảm Nhận Nhầm Antivirus): Xử lý đường dẫn tài nguyên khi đóng gói 1 file (`sys._MEIPASS`), ẩn cửa sổ console, gắn icon và tạo 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Ôn Tập Tích Lũy Chương 2: Chọn Framework App (CTk vs PySide6 vs Flet vs Kivy vs WebView) (Tổng hợp kiến trúc Desktop/Mobile/Packaging qua 15 câu hỏi chọn công nghệ thực chiến kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `app_updater.py` kiểm tra bản phát hành, xác minh mã băm tệp tải và lưu dữ liệu người dùng vào `platformdirs`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `app_updater.py` kiểm tra bản phát hành, xác minh mã băm tệp tải và lưu dữ liệu người dùng vào `platformdirs`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kiểm tra phiên bản mới từ GitHub Releases có xác minh SHA-256 checksum và lưu file log cra
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Động Cập Nhật Ứng Dụng Desktop, Quản Lý Cấu Hình Người Dùng & Crash Reporter Cục Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra phiên bản mới từ GitHub Releases có xác minh SHA-256 checksum và lưu file log crash thân thiện.
- Bài 2: Triển khai & kiểm chứng Module `app_updater.py` kiểm tra bản phát hành, xác minh mã băm tệp tải và lưu dữ liệu người dùng vào `platformdirs`
- Sản phẩm đầu ra kiểm chứng: Module `app_updater.py` kiểm tra bản phát hành, xác minh mã băm tệp tải và lưu dữ liệu người dùng vào `platformdirs`

**Tags:** #k4_apps_multimedia #day23 #auto_update #platformdirs #checksum

---

## Day 24 — Ôn Tập Tích Lũy Chương 2: Chọn Framework App (CTk vs PySide6 vs Flet vs Kivy vs WebView)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành | Unit: Ứng Dụng Đa Nền Tảng Mobile/Desktop (`Flet`/`Kivy`) & Đóng Gói `.exe`/`.apk` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp kiến trúc Desktop/Mobile/Packaging qua 15 câu hỏi chọn công nghệ thực chiến kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (`Flet` — Phần 2/2: Quản Lý Trạng Thái, Lưu Trữ Cục Bộ, FilePicker & Đóng Gói `flet build`): Xử lý bộ nhớ cục bộ (`client_storage`), tải tệp không đồng bộ và quy trình build app độc lập.; Day 21 (`Kivy` & `KivyMD`: KV Language, Cảm Ứng Đa Điểm (Multi-Touch) & Quy Trình `Buildozer` APK): Thiết kế giao diện cảm ứng, xử lý cử chỉ vuốt/phóng to và hiểu cấu hình `buildozer.spec` xuất APK An; Day 22 (Đóng Gói Chuyên Nghiệp: `PyInstaller`, `Nuitka` (Biên Dịch C++), Asset Path & Giảm Nhận Nhầm Antivirus): Xử lý đường dẫn tài nguyên khi đóng gói 1 file (`sys._MEIPASS`), ẩn cửa sổ console, gắn icon và tạo ; Day 23 (Tự Động Cập Nhật Ứng Dụng Desktop, Quản Lý Cấu Hình Người Dùng & Crash Reporter Cục Bộ): Kiểm tra phiên bản mới từ GitHub Releases có xác minh SHA-256 checksum và lưu file log crash thân th
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng đánh giá 5 framework GUI + kiểm tra đóng gói chạy thử sạch trên thư mục độc lập
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng đánh giá 5 framework GUI + kiểm tra đóng gói chạy thử sạch trên thư mục độc lập; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp kiến trúc Desktop/Mobile/Packaging qua 15 câu hỏi chọn công nghệ thực chiến kèm đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Chọn Framework App (CTk vs PySide6 vs Flet vs Kivy vs WebView)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp kiến trúc Desktop/Mobile/Packaging qua 15 câu hỏi chọn công nghệ thực chiến kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Bảng đánh giá 5 framework GUI + kiểm tra đóng gói chạy thử sạch trên thư mục độc lập
- Sản phẩm đầu ra kiểm chứng: Bảng đánh giá 5 framework GUI + kiểm tra đóng gói chạy thử sạch trên thư mục độc lập

**Tags:** #k4_apps_multimedia #day24 #review #pyside6 #flet #packaging

---

# Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP

## Day 25 — Cấu Trúc Phim/Nhạc Số: Container (`MP4/MKV/FLAC`), Codec (`H.264/H.265/AV1/Opus`) & `ffprobe`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân biệt vỏ chứa và bộ nén, đọc chính xác luồng video/audio/phụ đề, bitrate, FPS và màu sắc bằng `ffprobe`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: `FFmpeg` Filtergraph Nâng Cao: Chèn Logo/Watermark, Cắt Khung, Ghép Phụ Đề Cứng & Chuẩn Hóa Âm Lượng `loudnorm` (Viết chuỗi bộ lọc `-filter_complex` ghép ảnh bìa, cân bằng âm lượng chuẩn phát sóng EBU R128 và tạo video xem trước nhan)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `media_inspector.py` phân tích tệp video/nhạc bất kỳ xuất báo cáo JSON đầy đủ mọi stream & codec
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `media_inspector.py` phân tích tệp video/nhạc bất kỳ xuất báo cáo JSON đầy đủ mọi stream & codec; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân biệt vỏ chứa và bộ nén, đọc chính xác luồng video/audio/phụ đề, bitrate, FPS và màu s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cấu Trúc Phim/Nhạc Số: Container (`MP4/MKV/FLAC`), Codec (`H.264/H.265/AV1/Opus`) & `ffprobe`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt vỏ chứa và bộ nén, đọc chính xác luồng video/audio/phụ đề, bitrate, FPS và màu sắc bằng `ffprobe`.
- Bài 2: Triển khai & kiểm chứng Công cụ `media_inspector.py` phân tích tệp video/nhạc bất kỳ xuất báo cáo JSON đầy đủ mọi stream & codec
- Sản phẩm đầu ra kiểm chứng: Công cụ `media_inspector.py` phân tích tệp video/nhạc bất kỳ xuất báo cáo JSON đầy đủ mọi stream & codec

**Tags:** #k4_apps_multimedia #day25 #ffmpeg #ffprobe #codecs #containers

---

## Day 26 — `FFmpeg` Filtergraph Nâng Cao: Chèn Logo/Watermark, Cắt Khung, Ghép Phụ Đề Cứng & Chuẩn Hóa Âm Lượng `loudnorm`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết chuỗi bộ lọc `-filter_complex` ghép ảnh bìa, cân bằng âm lượng chuẩn phát sóng EBU R128 và tạo video xem trước nhanh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (Cấu Trúc Phim/Nhạc Số: Container (`MP4/MKV/FLAC`), Codec (`H.264/H.265/AV1/Opus`) & `ffprobe`): Phân biệt vỏ chứa và bộ nén, đọc chính xác luồng video/audio/phụ đề, bitrate, FPS và màu sắc bằng `f
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Chuyển Mã, Cắt Ghép Không Giảm Chất Lượng (`-c copy`) & Tăng Tốc GPU (`NVENC`/`QSV`/`VAAPI`) (Điều khiển FFmpeg từ Python `subprocess` có phân tích tiến độ phần trăm thời gian thực và fallback CPU `libx264`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `ffmpeg_filter_studio.py` tự động gắn watermark, cân bằng âm lượng -14 LUFS và cắt đoạn trích giới thiệu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `ffmpeg_filter_studio.py` tự động gắn watermark, cân bằng âm lượng -14 LUFS và cắt đoạn trích giới thiệu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết chuỗi bộ lọc `-filter_complex` ghép ảnh bìa, cân bằng âm lượng chuẩn phát sóng EBU R1
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `FFmpeg` Filtergraph Nâng Cao: Chèn Logo/Watermark, Cắt Khung, Ghép Phụ Đề Cứng & Chuẩn Hóa Âm Lượng `loudnorm`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết chuỗi bộ lọc `-filter_complex` ghép ảnh bìa, cân bằng âm lượng chuẩn phát sóng EBU R128 và tạo video xem trước nhanh.
- Bài 2: Triển khai & kiểm chứng Script `ffmpeg_filter_studio.py` tự động gắn watermark, cân bằng âm lượng -14 LUFS và cắt đoạn trích giới thiệu
- Sản phẩm đầu ra kiểm chứng: Script `ffmpeg_filter_studio.py` tự động gắn watermark, cân bằng âm lượng -14 LUFS và cắt đoạn trích giới thiệu

**Tags:** #k4_apps_multimedia #day26 #ffmpeg_filters #loudnorm #watermark

---

## Day 27 — Chuyển Mã, Cắt Ghép Không Giảm Chất Lượng (`-c copy`) & Tăng Tốc GPU (`NVENC`/`QSV`/`VAAPI`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Điều khiển FFmpeg từ Python `subprocess` có phân tích tiến độ phần trăm thời gian thực và fallback CPU `libx264`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (Cấu Trúc Phim/Nhạc Số: Container (`MP4/MKV/FLAC`), Codec (`H.264/H.265/AV1/Opus`) & `ffprobe`): Phân biệt vỏ chứa và bộ nén, đọc chính xác luồng video/audio/phụ đề, bitrate, FPS và màu sắc bằng `f; Day 26 (`FFmpeg` Filtergraph Nâng Cao: Chèn Logo/Watermark, Cắt Khung, Ghép Phụ Đề Cứng & Chuẩn Hóa Âm Lượng `loudnorm`): Viết chuỗi bộ lọc `-filter_complex` ghép ảnh bìa, cân bằng âm lượng chuẩn phát sóng EBU R128 và tạo 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Giải Mã Từng Khung Hình & Gói Âm Thanh Ở Tầng Thấp Với `PyAV` (Binding Của libav) (Đọc từng `VideoFrame`/`AudioFrame` sang mảng NumPy siêu nhanh, trích ảnh đại diện (thumbnail strip) theo mốc thời gian.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `smart_transcoder.py` chuyển đổi video kèm thanh tiến độ %, tự dò bộ mã hóa phần cứng khả dụng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `smart_transcoder.py` chuyển đổi video kèm thanh tiến độ %, tự dò bộ mã hóa phần cứng khả dụng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Điều khiển FFmpeg từ Python `subprocess` có phân tích tiến độ phần trăm thời gian thực và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chuyển Mã, Cắt Ghép Không Giảm Chất Lượng (`-c copy`) & Tăng Tốc GPU (`NVENC`/`QSV`/`VAAPI`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Điều khiển FFmpeg từ Python `subprocess` có phân tích tiến độ phần trăm thời gian thực và fallback CPU `libx264`.
- Bài 2: Triển khai & kiểm chứng Công cụ `smart_transcoder.py` chuyển đổi video kèm thanh tiến độ %, tự dò bộ mã hóa phần cứng khả dụng
- Sản phẩm đầu ra kiểm chứng: Công cụ `smart_transcoder.py` chuyển đổi video kèm thanh tiến độ %, tự dò bộ mã hóa phần cứng khả dụng

**Tags:** #k4_apps_multimedia #day27 #ffmpeg #nvenc #transcoding #subprocess

---

## Day 28 — Giải Mã Từng Khung Hình & Gói Âm Thanh Ở Tầng Thấp Với `PyAV` (Binding Của libav)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc từng `VideoFrame`/`AudioFrame` sang mảng NumPy siêu nhanh, trích ảnh đại diện (thumbnail strip) theo mốc thời gian.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (Cấu Trúc Phim/Nhạc Số: Container (`MP4/MKV/FLAC`), Codec (`H.264/H.265/AV1/Opus`) & `ffprobe`): Phân biệt vỏ chứa và bộ nén, đọc chính xác luồng video/audio/phụ đề, bitrate, FPS và màu sắc bằng `f; Day 26 (`FFmpeg` Filtergraph Nâng Cao: Chèn Logo/Watermark, Cắt Khung, Ghép Phụ Đề Cứng & Chuẩn Hóa Âm Lượng `loudnorm`): Viết chuỗi bộ lọc `-filter_complex` ghép ảnh bìa, cân bằng âm lượng chuẩn phát sóng EBU R128 và tạo ; Day 27 (Chuyển Mã, Cắt Ghép Không Giảm Chất Lượng (`-c copy`) & Tăng Tốc GPU (`NVENC`/`QSV`/`VAAPI`)): Điều khiển FFmpeg từ Python `subprocess` có phân tích tiến độ phần trăm thời gian thực và fallback C
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Đóng Gói Lại (Remux) & Tự Mã Hóa Khung Hình NumPy/OpenCV Thành Video MP4 Có Tiếng Bằng `PyAV` (Tạo luồng video H.264 + âm thanh AAC đồng bộ từ mảng hình vẽ thời gian thực mà không cần ghi ảnh tạm ra ổ đĩa.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `video_thumbnail_sheet.py` dùng `PyAV` seek theo keyframe tạo lưới ảnh xem trước 4×4 trong < 1 giây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `video_thumbnail_sheet.py` dùng `PyAV` seek theo keyframe tạo lưới ảnh xem trước 4×4 trong < 1 giây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc từng `VideoFrame`/`AudioFrame` sang mảng NumPy siêu nhanh, trích ảnh đại diện (thumbna
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giải Mã Từng Khung Hình & Gói Âm Thanh Ở Tầng Thấp Với `PyAV` (Binding Của libav)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc từng `VideoFrame`/`AudioFrame` sang mảng NumPy siêu nhanh, trích ảnh đại diện (thumbnail strip) theo mốc thời gian.
- Bài 2: Triển khai & kiểm chứng Script `video_thumbnail_sheet.py` dùng `PyAV` seek theo keyframe tạo lưới ảnh xem trước 4×4 trong < 1 giây
- Sản phẩm đầu ra kiểm chứng: Script `video_thumbnail_sheet.py` dùng `PyAV` seek theo keyframe tạo lưới ảnh xem trước 4×4 trong < 1 giây

**Tags:** #k4_apps_multimedia #day28 #pyav #keyframes #video_frames

---

## Day 29 — Đóng Gói Lại (Remux) & Tự Mã Hóa Khung Hình NumPy/OpenCV Thành Video MP4 Có Tiếng Bằng `PyAV`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo luồng video H.264 + âm thanh AAC đồng bộ từ mảng hình vẽ thời gian thực mà không cần ghi ảnh tạm ra ổ đĩa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (Cấu Trúc Phim/Nhạc Số: Container (`MP4/MKV/FLAC`), Codec (`H.264/H.265/AV1/Opus`) & `ffprobe`): Phân biệt vỏ chứa và bộ nén, đọc chính xác luồng video/audio/phụ đề, bitrate, FPS và màu sắc bằng `f; Day 26 (`FFmpeg` Filtergraph Nâng Cao: Chèn Logo/Watermark, Cắt Khung, Ghép Phụ Đề Cứng & Chuẩn Hóa Âm Lượng `loudnorm`): Viết chuỗi bộ lọc `-filter_complex` ghép ảnh bìa, cân bằng âm lượng chuẩn phát sóng EBU R128 và tạo ; Day 27 (Chuyển Mã, Cắt Ghép Không Giảm Chất Lượng (`-c copy`) & Tăng Tốc GPU (`NVENC`/`QSV`/`VAAPI`)): Điều khiển FFmpeg từ Python `subprocess` có phân tích tiến độ phần trăm thời gian thực và fallback C; Day 28 (Giải Mã Từng Khung Hình & Gói Âm Thanh Ở Tầng Thấp Với `PyAV` (Binding Của libav)): Đọc từng `VideoFrame`/`AudioFrame` sang mảng NumPy siêu nhanh, trích ảnh đại diện (thumbnail strip) 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Đồng Bộ Hóa Hình & Tiếng (`PTS`/`DTS`, Timebase & Audio Master Clock) (Giải mã bí mật vì sao xem phim hay bị lệch tiếng và cách đồng bộ khung hình video theo đồng hồ âm thanh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pyav_video_writer.py` kết xuất hoạt ảnh NumPy + âm thanh nền thành tệp MP4 chuẩn phát trên mọi thiết bị
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pyav_video_writer.py` kết xuất hoạt ảnh NumPy + âm thanh nền thành tệp MP4 chuẩn phát trên mọi thiết bị; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo luồng video H.264 + âm thanh AAC đồng bộ từ mảng hình vẽ thời gian thực mà không cần g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đóng Gói Lại (Remux) & Tự Mã Hóa Khung Hình NumPy/OpenCV Thành Video MP4 Có Tiếng Bằng `PyAV`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo luồng video H.264 + âm thanh AAC đồng bộ từ mảng hình vẽ thời gian thực mà không cần ghi ảnh tạm ra ổ đĩa.
- Bài 2: Triển khai & kiểm chứng Module `pyav_video_writer.py` kết xuất hoạt ảnh NumPy + âm thanh nền thành tệp MP4 chuẩn phát trên mọi thiết bị
- Sản phẩm đầu ra kiểm chứng: Module `pyav_video_writer.py` kết xuất hoạt ảnh NumPy + âm thanh nền thành tệp MP4 chuẩn phát trên mọi thiết bị

**Tags:** #k4_apps_multimedia #day29 #pyav #remux #video_encoding

---

## Day 30 — Đồng Bộ Hóa Hình & Tiếng (`PTS`/`DTS`, Timebase & Audio Master Clock)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giải mã bí mật vì sao xem phim hay bị lệch tiếng và cách đồng bộ khung hình video theo đồng hồ âm thanh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 26 (`FFmpeg` Filtergraph Nâng Cao: Chèn Logo/Watermark, Cắt Khung, Ghép Phụ Đề Cứng & Chuẩn Hóa Âm Lượng `loudnorm`): Viết chuỗi bộ lọc `-filter_complex` ghép ảnh bìa, cân bằng âm lượng chuẩn phát sóng EBU R128 và tạo ; Day 27 (Chuyển Mã, Cắt Ghép Không Giảm Chất Lượng (`-c copy`) & Tăng Tốc GPU (`NVENC`/`QSV`/`VAAPI`)): Điều khiển FFmpeg từ Python `subprocess` có phân tích tiến độ phần trăm thời gian thực và fallback C; Day 28 (Giải Mã Từng Khung Hình & Gói Âm Thanh Ở Tầng Thấp Với `PyAV` (Binding Của libav)): Đọc từng `VideoFrame`/`AudioFrame` sang mảng NumPy siêu nhanh, trích ảnh đại diện (thumbnail strip) ; Day 29 (Đóng Gói Lại (Remux) & Tự Mã Hóa Khung Hình NumPy/OpenCV Thành Video MP4 Có Tiếng Bằng `PyAV`): Tạo luồng video H.264 + âm thanh AAC đồng bộ từ mảng hình vẽ thời gian thực mà không cần ghi ảnh tạm
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Quản Lý Siêu Dữ Liệu Nhạc/Phim (`mutagen`: ID3v2, Vorbis, MP4) & Ảnh Bìa Album Nhúng (Đọc/ghi tên bài hát, nghệ sĩ, album, lời bài hát đồng bộ (LRC) và trích xuất ảnh bìa nhúng cho thư viện nhạc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ mô phỏng `av_sync_clock.py` cài cơ chế drop/repeat khung hình giữ độ lệch hình-tiếng trong khoảng ±20ms
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ mô phỏng `av_sync_clock.py` cài cơ chế drop/repeat khung hình giữ độ lệch hình-tiếng trong khoảng ±20ms; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giải mã bí mật vì sao xem phim hay bị lệch tiếng và cách đồng bộ khung hình video theo đồn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đồng Bộ Hóa Hình & Tiếng (`PTS`/`DTS`, Timebase & Audio Master Clock)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải mã bí mật vì sao xem phim hay bị lệch tiếng và cách đồng bộ khung hình video theo đồng hồ âm thanh.
- Bài 2: Triển khai & kiểm chứng Bộ mô phỏng `av_sync_clock.py` cài cơ chế drop/repeat khung hình giữ độ lệch hình-tiếng trong khoảng ±20ms
- Sản phẩm đầu ra kiểm chứng: Bộ mô phỏng `av_sync_clock.py` cài cơ chế drop/repeat khung hình giữ độ lệch hình-tiếng trong khoảng ±20ms

**Tags:** #k4_apps_multimedia #day30 #av_sync #pts_dts #media_clock

---

## Day 31 — Quản Lý Siêu Dữ Liệu Nhạc/Phim (`mutagen`: ID3v2, Vorbis, MP4) & Ảnh Bìa Album Nhúng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc/ghi tên bài hát, nghệ sĩ, album, lời bài hát đồng bộ (LRC) và trích xuất ảnh bìa nhúng cho thư viện nhạc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 27 (Chuyển Mã, Cắt Ghép Không Giảm Chất Lượng (`-c copy`) & Tăng Tốc GPU (`NVENC`/`QSV`/`VAAPI`)): Điều khiển FFmpeg từ Python `subprocess` có phân tích tiến độ phần trăm thời gian thực và fallback C; Day 28 (Giải Mã Từng Khung Hình & Gói Âm Thanh Ở Tầng Thấp Với `PyAV` (Binding Của libav)): Đọc từng `VideoFrame`/`AudioFrame` sang mảng NumPy siêu nhanh, trích ảnh đại diện (thumbnail strip) ; Day 29 (Đóng Gói Lại (Remux) & Tự Mã Hóa Khung Hình NumPy/OpenCV Thành Video MP4 Có Tiếng Bằng `PyAV`): Tạo luồng video H.264 + âm thanh AAC đồng bộ từ mảng hình vẽ thời gian thực mà không cần ghi ảnh tạm; Day 30 (Đồng Bộ Hóa Hình & Tiếng (`PTS`/`DTS`, Timebase & Audio Master Clock)): Giải mã bí mật vì sao xem phim hay bị lệch tiếng và cách đồng bộ khung hình video theo đồng hồ âm th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Cân Bằng Độ Lớn Giữa Các Bài Nhạc (`ReplayGain`) & Nhận Diện Dấu Vân Tay Âm Thanh (`Audio Fingerprinting`) (Tính độ lớn từng bài hát tránh bài to bài nhỏ khi nghe shuffle và hiểu cách thuật toán kiểu Shazam tìm bài theo đỉnh phổ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `music_library_indexer.py` quét thư mục MP3/FLAC/M4A trích toàn bộ thẻ ID3 + ảnh bìa vào SQLite
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `music_library_indexer.py` quét thư mục MP3/FLAC/M4A trích toàn bộ thẻ ID3 + ảnh bìa vào SQLite; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc/ghi tên bài hát, nghệ sĩ, album, lời bài hát đồng bộ (LRC) và trích xuất ảnh bìa nhúng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quản Lý Siêu Dữ Liệu Nhạc/Phim (`mutagen`: ID3v2, Vorbis, MP4) & Ảnh Bìa Album Nhúng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc/ghi tên bài hát, nghệ sĩ, album, lời bài hát đồng bộ (LRC) và trích xuất ảnh bìa nhúng cho thư viện nhạc.
- Bài 2: Triển khai & kiểm chứng Module `music_library_indexer.py` quét thư mục MP3/FLAC/M4A trích toàn bộ thẻ ID3 + ảnh bìa vào SQLite
- Sản phẩm đầu ra kiểm chứng: Module `music_library_indexer.py` quét thư mục MP3/FLAC/M4A trích toàn bộ thẻ ID3 + ảnh bìa vào SQLite

**Tags:** #k4_apps_multimedia #day31 #mutagen #id3_tags #lrc_lyrics

---

## Day 32 — Cân Bằng Độ Lớn Giữa Các Bài Nhạc (`ReplayGain`) & Nhận Diện Dấu Vân Tay Âm Thanh (`Audio Fingerprinting`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính độ lớn từng bài hát tránh bài to bài nhỏ khi nghe shuffle và hiểu cách thuật toán kiểu Shazam tìm bài theo đỉnh phổ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Giải Mã Từng Khung Hình & Gói Âm Thanh Ở Tầng Thấp Với `PyAV` (Binding Của libav)): Đọc từng `VideoFrame`/`AudioFrame` sang mảng NumPy siêu nhanh, trích ảnh đại diện (thumbnail strip) ; Day 29 (Đóng Gói Lại (Remux) & Tự Mã Hóa Khung Hình NumPy/OpenCV Thành Video MP4 Có Tiếng Bằng `PyAV`): Tạo luồng video H.264 + âm thanh AAC đồng bộ từ mảng hình vẽ thời gian thực mà không cần ghi ảnh tạm; Day 30 (Đồng Bộ Hóa Hình & Tiếng (`PTS`/`DTS`, Timebase & Audio Master Clock)): Giải mã bí mật vì sao xem phim hay bị lệch tiếng và cách đồng bộ khung hình video theo đồng hồ âm th; Day 31 (Quản Lý Siêu Dữ Liệu Nhạc/Phim (`mutagen`: ID3v2, Vorbis, MP4) & Ảnh Bìa Album Nhúng): Đọc/ghi tên bài hát, nghệ sĩ, album, lời bài hát đồng bộ (LRC) và trích xuất ảnh bìa nhúng cho thư v
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `mini_audio_fingerprint.py` tạo chữ ký đỉnh phổ FFT và nhận diện đúng đoạn trích 5 giây trong kho nhạc mẫu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `mini_audio_fingerprint.py` tạo chữ ký đỉnh phổ FFT và nhận diện đúng đoạn trích 5 giây trong kho nhạc mẫu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính độ lớn từng bài hát tránh bài to bài nhỏ khi nghe shuffle và hiểu cách thuật toán kiể
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cân Bằng Độ Lớn Giữa Các Bài Nhạc (`ReplayGain`) & Nhận Diện Dấu Vân Tay Âm Thanh (`Audio Fingerprinting`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính độ lớn từng bài hát tránh bài to bài nhỏ khi nghe shuffle và hiểu cách thuật toán kiểu Shazam tìm bài theo đỉnh phổ.
- Bài 2: Triển khai & kiểm chứng Công cụ `mini_audio_fingerprint.py` tạo chữ ký đỉnh phổ FFT và nhận diện đúng đoạn trích 5 giây trong kho nhạc mẫu
- Sản phẩm đầu ra kiểm chứng: Công cụ `mini_audio_fingerprint.py` tạo chữ ký đỉnh phổ FFT và nhận diện đúng đoạn trích 5 giây trong kho nhạc mẫu

**Tags:** #k4_apps_multimedia #day32 #replaygain #audio_fingerprint #dsp

---

## Day 33 — Phát & Thu Âm Thanh Độ Trễ Thấp Với `sounddevice` + `soundfile` (Ring Buffer Callback)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Xử Lý Tín Hiệu Âm Thanh Số (Audio DSP), FFT Visualizer, Equalizer & MIDI | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu sample rate (44.1/48kHz), bit depth, kích thước buffer và viết callback phát âm thanh không bị rè/giật (xrun).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Biến Đổi Fourier Nhanh (`FFT`), Cửa Sổ Hann & Dựng Thanh Phổ Nhạc 60fps (Spectrum Visualizer) (Chia dải tần số thành 32 cột theo thang logarit (tai người nghe theo log) và làm mượt đỉnh rơi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình phát lõi `pcm_audio_engine.py` phát tệp WAV/FLAC có điều chỉnh âm lượng mượt (anti-click ramp) và tạm dừng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình phát lõi `pcm_audio_engine.py` phát tệp WAV/FLAC có điều chỉnh âm lượng mượt (anti-click ramp) và tạm dừng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu sample rate (44.1/48kHz), bit depth, kích thước buffer và viết callback phát âm thanh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phát & Thu Âm Thanh Độ Trễ Thấp Với `sounddevice` + `soundfile` (Ring Buffer Callback)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu sample rate (44.1/48kHz), bit depth, kích thước buffer và viết callback phát âm thanh không bị rè/giật (xrun).
- Bài 2: Triển khai & kiểm chứng Trình phát lõi `pcm_audio_engine.py` phát tệp WAV/FLAC có điều chỉnh âm lượng mượt (anti-click ramp) và tạm dừng
- Sản phẩm đầu ra kiểm chứng: Trình phát lõi `pcm_audio_engine.py` phát tệp WAV/FLAC có điều chỉnh âm lượng mượt (anti-click ramp) và tạm dừng

**Tags:** #k4_apps_multimedia #day33 #sounddevice #pcm #audio_callback

---

## Day 34 — Biến Đổi Fourier Nhanh (`FFT`), Cửa Sổ Hann & Dựng Thanh Phổ Nhạc 60fps (Spectrum Visualizer)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Xử Lý Tín Hiệu Âm Thanh Số (Audio DSP), FFT Visualizer, Equalizer & MIDI | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chia dải tần số thành 32 cột theo thang logarit (tai người nghe theo log) và làm mượt đỉnh rơi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Phát & Thu Âm Thanh Độ Trễ Thấp Với `sounddevice` + `soundfile` (Ring Buffer Callback)): Hiểu sample rate (44.1/48kHz), bit depth, kích thước buffer và viết callback phát âm thanh không bị 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Tự Cài Bộ Lọc Âm Thanh Biquad IIR & Equalizer 10 Băng Tần (Bass/Mid/Treble) (Áp dụng bộ lọc thông thấp/thông cao/Peaking EQ bằng `scipy.signal` và cân bằng độ lớn âm lượng (Loudness LUFS).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Widget `spectrum_analyzer.py` tính phổ FFT thời gian thực từ luồng âm thanh và vẽ 32 cột nhảy theo nhạc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Widget `spectrum_analyzer.py` tính phổ FFT thời gian thực từ luồng âm thanh và vẽ 32 cột nhảy theo nhạc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chia dải tần số thành 32 cột theo thang logarit (tai người nghe theo log) và làm mượt đỉnh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biến Đổi Fourier Nhanh (`FFT`), Cửa Sổ Hann & Dựng Thanh Phổ Nhạc 60fps (Spectrum Visualizer)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chia dải tần số thành 32 cột theo thang logarit (tai người nghe theo log) và làm mượt đỉnh rơi.
- Bài 2: Triển khai & kiểm chứng Widget `spectrum_analyzer.py` tính phổ FFT thời gian thực từ luồng âm thanh và vẽ 32 cột nhảy theo nhạc
- Sản phẩm đầu ra kiểm chứng: Widget `spectrum_analyzer.py` tính phổ FFT thời gian thực từ luồng âm thanh và vẽ 32 cột nhảy theo nhạc

**Tags:** #k4_apps_multimedia #day34 #fft #spectrum_visualizer #dsp

---

## Day 35 — Tự Cài Bộ Lọc Âm Thanh Biquad IIR & Equalizer 10 Băng Tần (Bass/Mid/Treble)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Xử Lý Tín Hiệu Âm Thanh Số (Audio DSP), FFT Visualizer, Equalizer & MIDI | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Áp dụng bộ lọc thông thấp/thông cao/Peaking EQ bằng `scipy.signal` và cân bằng độ lớn âm lượng (Loudness LUFS).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Phát & Thu Âm Thanh Độ Trễ Thấp Với `sounddevice` + `soundfile` (Ring Buffer Callback)): Hiểu sample rate (44.1/48kHz), bit depth, kích thước buffer và viết callback phát âm thanh không bị ; Day 34 (Biến Đổi Fourier Nhanh (`FFT`), Cửa Sổ Hann & Dựng Thanh Phổ Nhạc 60fps (Spectrum Visualizer)): Chia dải tần số thành 32 cột theo thang logarit (tai người nghe theo log) và làm mượt đỉnh rơi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Phân Tích Nhạc Với `librosa`: Dò Nhịp BPM, Hợp Âm, Đổi Tốc Độ Không Méo Giọng (Time-Stretch) (Phân tích đặc trưng âm nhạc để tự động phân loại tâm trạng playlist và tăng tốc độ nghe podcast không bị giọng sóc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `ten_band_eq.py` áp dụng preset Rock/Jazz/Vocal/BassBoost lên luồng âm thanh không bị vỡ tiếng (clipping)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `ten_band_eq.py` áp dụng preset Rock/Jazz/Vocal/BassBoost lên luồng âm thanh không bị vỡ tiếng (clipping); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Áp dụng bộ lọc thông thấp/thông cao/Peaking EQ bằng `scipy.signal` và cân bằng độ lớn âm l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Cài Bộ Lọc Âm Thanh Biquad IIR & Equalizer 10 Băng Tần (Bass/Mid/Treble)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng bộ lọc thông thấp/thông cao/Peaking EQ bằng `scipy.signal` và cân bằng độ lớn âm lượng (Loudness LUFS).
- Bài 2: Triển khai & kiểm chứng Module `ten_band_eq.py` áp dụng preset Rock/Jazz/Vocal/BassBoost lên luồng âm thanh không bị vỡ tiếng (clipping)
- Sản phẩm đầu ra kiểm chứng: Module `ten_band_eq.py` áp dụng preset Rock/Jazz/Vocal/BassBoost lên luồng âm thanh không bị vỡ tiếng (clipping)

**Tags:** #k4_apps_multimedia #day35 #equalizer #biquad_filter #scipy_signal

---

## Day 36 — Phân Tích Nhạc Với `librosa`: Dò Nhịp BPM, Hợp Âm, Đổi Tốc Độ Không Méo Giọng (Time-Stretch)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Xử Lý Tín Hiệu Âm Thanh Số (Audio DSP), FFT Visualizer, Equalizer & MIDI | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tích đặc trưng âm nhạc để tự động phân loại tâm trạng playlist và tăng tốc độ nghe podcast không bị giọng sóc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Phát & Thu Âm Thanh Độ Trễ Thấp Với `sounddevice` + `soundfile` (Ring Buffer Callback)): Hiểu sample rate (44.1/48kHz), bit depth, kích thước buffer và viết callback phát âm thanh không bị ; Day 34 (Biến Đổi Fourier Nhanh (`FFT`), Cửa Sổ Hann & Dựng Thanh Phổ Nhạc 60fps (Spectrum Visualizer)): Chia dải tần số thành 32 cột theo thang logarit (tai người nghe theo log) và làm mượt đỉnh rơi.; Day 35 (Tự Cài Bộ Lọc Âm Thanh Biquad IIR & Equalizer 10 Băng Tần (Bass/Mid/Treble)): Áp dụng bộ lọc thông thấp/thông cao/Peaking EQ bằng `scipy.signal` và cân bằng độ lớn âm lượng (Loud
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Tổng Hợp Âm Thanh Số (Sine/Saw/Square + ADSR Envelope), `MIDI` (`mido`) & Tách Nhạc AI (Tự tạo đàn synthesizer đơn giản phát nốt theo tệp MIDI và tìm hiểu mô hình tách giọng hát/nhạc cụ (`Demucs`).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `track_analyzer.py` tự động đo BPM, tông nhạc ước lượng và tạo bản nghe tốc độ 1.25× giữ nguyên cao độ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `track_analyzer.py` tự động đo BPM, tông nhạc ước lượng và tạo bản nghe tốc độ 1.25× giữ nguyên cao độ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân tích đặc trưng âm nhạc để tự động phân loại tâm trạng playlist và tăng tốc độ nghe po
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phân Tích Nhạc Với `librosa`: Dò Nhịp BPM, Hợp Âm, Đổi Tốc Độ Không Méo Giọng (Time-Stretch)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích đặc trưng âm nhạc để tự động phân loại tâm trạng playlist và tăng tốc độ nghe podcast không bị giọng sóc.
- Bài 2: Triển khai & kiểm chứng Công cụ `track_analyzer.py` tự động đo BPM, tông nhạc ước lượng và tạo bản nghe tốc độ 1.25× giữ nguyên cao độ
- Sản phẩm đầu ra kiểm chứng: Công cụ `track_analyzer.py` tự động đo BPM, tông nhạc ước lượng và tạo bản nghe tốc độ 1.25× giữ nguyên cao độ

**Tags:** #k4_apps_multimedia #day36 #librosa #bpm_detection #time_stretch

---

## Day 37 — Tổng Hợp Âm Thanh Số (Sine/Saw/Square + ADSR Envelope), `MIDI` (`mido`) & Tách Nhạc AI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Xử Lý Tín Hiệu Âm Thanh Số (Audio DSP), FFT Visualizer, Equalizer & MIDI | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự tạo đàn synthesizer đơn giản phát nốt theo tệp MIDI và tìm hiểu mô hình tách giọng hát/nhạc cụ (`Demucs`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Phát & Thu Âm Thanh Độ Trễ Thấp Với `sounddevice` + `soundfile` (Ring Buffer Callback)): Hiểu sample rate (44.1/48kHz), bit depth, kích thước buffer và viết callback phát âm thanh không bị ; Day 34 (Biến Đổi Fourier Nhanh (`FFT`), Cửa Sổ Hann & Dựng Thanh Phổ Nhạc 60fps (Spectrum Visualizer)): Chia dải tần số thành 32 cột theo thang logarit (tai người nghe theo log) và làm mượt đỉnh rơi.; Day 35 (Tự Cài Bộ Lọc Âm Thanh Biquad IIR & Equalizer 10 Băng Tần (Bass/Mid/Treble)): Áp dụng bộ lọc thông thấp/thông cao/Peaking EQ bằng `scipy.signal` và cân bằng độ lớn âm lượng (Loud; Day 36 (Phân Tích Nhạc Với `librosa`: Dò Nhịp BPM, Hợp Âm, Đổi Tốc Độ Không Méo Giọng (Time-Stretch)): Phân tích đặc trưng âm nhạc để tự động phân loại tâm trạng playlist và tăng tốc độ nghe podcast khôn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Ôn Tập Tích Lũy Chương 3: Toàn Cảnh Chuỗi Xử Lý Media & Audio DSP (Tổng hợp FFmpeg/PyAV, đồng bộ A/V, mutagen, FFT Visualizer và Equalizer qua 15 câu hỏi kỹ thuật kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ tổng hợp `mini_poly_synth.py` đọc tệp MIDI và kết xuất giai điệu WAV có bao biên độ ADSR mượt mà
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ tổng hợp `mini_poly_synth.py` đọc tệp MIDI và kết xuất giai điệu WAV có bao biên độ ADSR mượt mà; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự tạo đàn synthesizer đơn giản phát nốt theo tệp MIDI và tìm hiểu mô hình tách giọng hát/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tổng Hợp Âm Thanh Số (Sine/Saw/Square + ADSR Envelope), `MIDI` (`mido`) & Tách Nhạc AI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự tạo đàn synthesizer đơn giản phát nốt theo tệp MIDI và tìm hiểu mô hình tách giọng hát/nhạc cụ (`Demucs`).
- Bài 2: Triển khai & kiểm chứng Bộ tổng hợp `mini_poly_synth.py` đọc tệp MIDI và kết xuất giai điệu WAV có bao biên độ ADSR mượt mà
- Sản phẩm đầu ra kiểm chứng: Bộ tổng hợp `mini_poly_synth.py` đọc tệp MIDI và kết xuất giai điệu WAV có bao biên độ ADSR mượt mà

**Tags:** #k4_apps_multimedia #day37 #synthesizer #midi #adsr #demucs

---

## Day 38 — Ôn Tập Tích Lũy Chương 3: Toàn Cảnh Chuỗi Xử Lý Media & Audio DSP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP | Unit: Xử Lý Tín Hiệu Âm Thanh Số (Audio DSP), FFT Visualizer, Equalizer & MIDI | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp FFmpeg/PyAV, đồng bộ A/V, mutagen, FFT Visualizer và Equalizer qua 15 câu hỏi kỹ thuật kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (Biến Đổi Fourier Nhanh (`FFT`), Cửa Sổ Hann & Dựng Thanh Phổ Nhạc 60fps (Spectrum Visualizer)): Chia dải tần số thành 32 cột theo thang logarit (tai người nghe theo log) và làm mượt đỉnh rơi.; Day 35 (Tự Cài Bộ Lọc Âm Thanh Biquad IIR & Equalizer 10 Băng Tần (Bass/Mid/Treble)): Áp dụng bộ lọc thông thấp/thông cao/Peaking EQ bằng `scipy.signal` và cân bằng độ lớn âm lượng (Loud; Day 36 (Phân Tích Nhạc Với `librosa`: Dò Nhịp BPM, Hợp Âm, Đổi Tốc Độ Không Méo Giọng (Time-Stretch)): Phân tích đặc trưng âm nhạc để tự động phân loại tâm trạng playlist và tăng tốc độ nghe podcast khôn; Day 37 (Tổng Hợp Âm Thanh Số (Sine/Saw/Square + ADSR Envelope), `MIDI` (`mido`) & Tách Nhạc AI): Tự tạo đàn synthesizer đơn giản phát nốt theo tệp MIDI và tìm hiểu mô hình tách giọng hát/nhạc cụ (`
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kiểm chứng tích hợp bộ giải mã + phân tích phổ FFT + bộ lọc EQ chạy sạch không rò bộ nhớ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kiểm chứng tích hợp bộ giải mã + phân tích phổ FFT + bộ lọc EQ chạy sạch không rò bộ nhớ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp FFmpeg/PyAV, đồng bộ A/V, mutagen, FFT Visualizer và Equalizer qua 15 câu hỏi kỹ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Toàn Cảnh Chuỗi Xử Lý Media & Audio DSP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp FFmpeg/PyAV, đồng bộ A/V, mutagen, FFT Visualizer và Equalizer qua 15 câu hỏi kỹ thuật kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Kiểm chứng tích hợp bộ giải mã + phân tích phổ FFT + bộ lọc EQ chạy sạch không rò bộ nhớ
- Sản phẩm đầu ra kiểm chứng: Kiểm chứng tích hợp bộ giải mã + phân tích phổ FFT + bộ lọc EQ chạy sạch không rò bộ nhớ

**Tags:** #k4_apps_multimedia #day38 #review #ffmpeg #audio_dsp

---

# Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng)

## Day 39 — App Nghe Nhạc — Phần 1/5: Kiến Trúc MVC, Quét Thư Viện SQLite & Danh Sách Phát (Playlist/Queue)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Nghe Nhạc Desktop Hoàn Chỉnh (`PyTune Player`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quét hàng nghìn bài hát ở luồng nền, hỗ trợ Shuffle thông minh (Fisher-Yates), Repeat One/All và lịch sử nghe.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: App Nghe Nhạc — Phần 2/5: Lõi Phát Đa Định Dạng (MP3/FLAC/OGG), Phát Liền Mạch (Gapless) & Crossfade (Giải mã luồng âm thanh mượt, chuyển bài không bị khựng và tạo hiệu ứng mờ dần giữa 2 bài (crossfade 3 giây).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lõi dữ liệu `pytune/library_store.py` quản lý Track, Album, Artist, Playlist và hàng đợi phát chuẩn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lõi dữ liệu `pytune/library_store.py` quản lý Track, Album, Artist, Playlist và hàng đợi phát chuẩn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quét hàng nghìn bài hát ở luồng nền, hỗ trợ Shuffle thông minh (Fisher-Yates), Repeat One/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Nghe Nhạc — Phần 1/5: Kiến Trúc MVC, Quét Thư Viện SQLite & Danh Sách Phát (Playlist/Queue)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quét hàng nghìn bài hát ở luồng nền, hỗ trợ Shuffle thông minh (Fisher-Yates), Repeat One/All và lịch sử nghe.
- Bài 2: Triển khai & kiểm chứng Lõi dữ liệu `pytune/library_store.py` quản lý Track, Album, Artist, Playlist và hàng đợi phát chuẩn
- Sản phẩm đầu ra kiểm chứng: Lõi dữ liệu `pytune/library_store.py` quản lý Track, Album, Artist, Playlist và hàng đợi phát chuẩn

**Tags:** #k4_apps_multimedia #day39 #music_player #playlist_queue #sqlite

---

## Day 40 — App Nghe Nhạc — Phần 2/5: Lõi Phát Đa Định Dạng (MP3/FLAC/OGG), Phát Liền Mạch (Gapless) & Crossfade
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Nghe Nhạc Desktop Hoàn Chỉnh (`PyTune Player`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giải mã luồng âm thanh mượt, chuyển bài không bị khựng và tạo hiệu ứng mờ dần giữa 2 bài (crossfade 3 giây).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (App Nghe Nhạc — Phần 1/5: Kiến Trúc MVC, Quét Thư Viện SQLite & Danh Sách Phát (Playlist/Queue)): Quét hàng nghìn bài hát ở luồng nền, hỗ trợ Shuffle thông minh (Fisher-Yates), Repeat One/All và lịc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: App Nghe Nhạc — Phần 3/5: Giao Diện PySide6, Bìa Album, Sóng Âm & Thanh Trượt Equalizer 10 Băng (Thiết kế giao diện nghe nhạc tối sang trọng, hiển thị phổ FFT trực tiếp và bảng chỉnh EQ tác dụng tức thì.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pytune/audio_deck.py` cài đặt chuyển bài crossfade và tua chính xác theo thời gian
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pytune/audio_deck.py` cài đặt chuyển bài crossfade và tua chính xác theo thời gian; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giải mã luồng âm thanh mượt, chuyển bài không bị khựng và tạo hiệu ứng mờ dần giữa 2 bài (
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Nghe Nhạc — Phần 2/5: Lõi Phát Đa Định Dạng (MP3/FLAC/OGG), Phát Liền Mạch (Gapless) & Crossfade
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải mã luồng âm thanh mượt, chuyển bài không bị khựng và tạo hiệu ứng mờ dần giữa 2 bài (crossfade 3 giây).
- Bài 2: Triển khai & kiểm chứng Module `pytune/audio_deck.py` cài đặt chuyển bài crossfade và tua chính xác theo thời gian
- Sản phẩm đầu ra kiểm chứng: Module `pytune/audio_deck.py` cài đặt chuyển bài crossfade và tua chính xác theo thời gian

**Tags:** #k4_apps_multimedia #day40 #gapless_playback #crossfade #audio_engine

---

## Day 41 — App Nghe Nhạc — Phần 3/5: Giao Diện PySide6, Bìa Album, Sóng Âm & Thanh Trượt Equalizer 10 Băng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Nghe Nhạc Desktop Hoàn Chỉnh (`PyTune Player`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế giao diện nghe nhạc tối sang trọng, hiển thị phổ FFT trực tiếp và bảng chỉnh EQ tác dụng tức thì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (App Nghe Nhạc — Phần 1/5: Kiến Trúc MVC, Quét Thư Viện SQLite & Danh Sách Phát (Playlist/Queue)): Quét hàng nghìn bài hát ở luồng nền, hỗ trợ Shuffle thông minh (Fisher-Yates), Repeat One/All và lịc; Day 40 (App Nghe Nhạc — Phần 2/5: Lõi Phát Đa Định Dạng (MP3/FLAC/OGG), Phát Liền Mạch (Gapless) & Crossfade): Giải mã luồng âm thanh mượt, chuyển bài không bị khựng và tạo hiệu ứng mờ dần giữa 2 bài (crossfade 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: App Nghe Nhạc — Phần 4/5: Phân Tích Lời Bài Hát Đồng Bộ `.lrc` & Tự Cuộn Karaoke Theo Nhạc (Parse định dạng `[mm:ss.xx]`, tìm dòng lời hiện tại bằng `bisect` $O(\log n)$ và làm nổi bật câu đang hát.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cửa sổ `pytune/main_window.py` ghép bảng nhạc ảo hóa + thanh phát đáy + cửa sổ Equalizer nổi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cửa sổ `pytune/main_window.py` ghép bảng nhạc ảo hóa + thanh phát đáy + cửa sổ Equalizer nổi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế giao diện nghe nhạc tối sang trọng, hiển thị phổ FFT trực tiếp và bảng chỉnh EQ t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Nghe Nhạc — Phần 3/5: Giao Diện PySide6, Bìa Album, Sóng Âm & Thanh Trượt Equalizer 10 Băng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế giao diện nghe nhạc tối sang trọng, hiển thị phổ FFT trực tiếp và bảng chỉnh EQ tác dụng tức thì.
- Bài 2: Triển khai & kiểm chứng Cửa sổ `pytune/main_window.py` ghép bảng nhạc ảo hóa + thanh phát đáy + cửa sổ Equalizer nổi
- Sản phẩm đầu ra kiểm chứng: Cửa sổ `pytune/main_window.py` ghép bảng nhạc ảo hóa + thanh phát đáy + cửa sổ Equalizer nổi

**Tags:** #k4_apps_multimedia #day41 #music_ui #pyside6 #visualizer

---

## Day 42 — App Nghe Nhạc — Phần 4/5: Phân Tích Lời Bài Hát Đồng Bộ `.lrc` & Tự Cuộn Karaoke Theo Nhạc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Nghe Nhạc Desktop Hoàn Chỉnh (`PyTune Player`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Parse định dạng `[mm:ss.xx]`, tìm dòng lời hiện tại bằng `bisect` $O(\log n)$ và làm nổi bật câu đang hát.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (App Nghe Nhạc — Phần 1/5: Kiến Trúc MVC, Quét Thư Viện SQLite & Danh Sách Phát (Playlist/Queue)): Quét hàng nghìn bài hát ở luồng nền, hỗ trợ Shuffle thông minh (Fisher-Yates), Repeat One/All và lịc; Day 40 (App Nghe Nhạc — Phần 2/5: Lõi Phát Đa Định Dạng (MP3/FLAC/OGG), Phát Liền Mạch (Gapless) & Crossfade): Giải mã luồng âm thanh mượt, chuyển bài không bị khựng và tạo hiệu ứng mờ dần giữa 2 bài (crossfade ; Day 41 (App Nghe Nhạc — Phần 3/5: Giao Diện PySide6, Bìa Album, Sóng Âm & Thanh Trượt Equalizer 10 Băng): Thiết kế giao diện nghe nhạc tối sang trọng, hiển thị phổ FFT trực tiếp và bảng chỉnh EQ tác dụng tứ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: App Nghe Nhạc — Phần 5/5: Thu Nhỏ Khay Hệ Thống (System Tray), Phím Media & Mini-Player (Hỗ trợ điều khiển Play/Pause/Next từ khay hệ thống, lưu trạng thái phiên nghe trước khi thoát.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Widget `pytune/lyrics_panel.py` hiển thị lời đồng bộ tự cuộn mượt và click vào câu để nhảy đến đúng giây đó
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Widget `pytune/lyrics_panel.py` hiển thị lời đồng bộ tự cuộn mượt và click vào câu để nhảy đến đúng giây đó; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Parse định dạng `[mm:ss.xx]`, tìm dòng lời hiện tại bằng `bisect` $O(\log n)$ và làm nổi b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Nghe Nhạc — Phần 4/5: Phân Tích Lời Bài Hát Đồng Bộ `.lrc` & Tự Cuộn Karaoke Theo Nhạc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Parse định dạng `[mm:ss.xx]`, tìm dòng lời hiện tại bằng `bisect` $O(\log n)$ và làm nổi bật câu đang hát.
- Bài 2: Triển khai & kiểm chứng Widget `pytune/lyrics_panel.py` hiển thị lời đồng bộ tự cuộn mượt và click vào câu để nhảy đến đúng giây đó
- Sản phẩm đầu ra kiểm chứng: Widget `pytune/lyrics_panel.py` hiển thị lời đồng bộ tự cuộn mượt và click vào câu để nhảy đến đúng giây đó

**Tags:** #k4_apps_multimedia #day42 #lrc_parser #synced_lyrics #karaoke_ui

---

## Day 43 — App Nghe Nhạc — Phần 5/5: Thu Nhỏ Khay Hệ Thống (System Tray), Phím Media & Mini-Player
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Nghe Nhạc Desktop Hoàn Chỉnh (`PyTune Player`) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hỗ trợ điều khiển Play/Pause/Next từ khay hệ thống, lưu trạng thái phiên nghe trước khi thoát.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (App Nghe Nhạc — Phần 1/5: Kiến Trúc MVC, Quét Thư Viện SQLite & Danh Sách Phát (Playlist/Queue)): Quét hàng nghìn bài hát ở luồng nền, hỗ trợ Shuffle thông minh (Fisher-Yates), Repeat One/All và lịc; Day 40 (App Nghe Nhạc — Phần 2/5: Lõi Phát Đa Định Dạng (MP3/FLAC/OGG), Phát Liền Mạch (Gapless) & Crossfade): Giải mã luồng âm thanh mượt, chuyển bài không bị khựng và tạo hiệu ứng mờ dần giữa 2 bài (crossfade ; Day 41 (App Nghe Nhạc — Phần 3/5: Giao Diện PySide6, Bìa Album, Sóng Âm & Thanh Trượt Equalizer 10 Băng): Thiết kế giao diện nghe nhạc tối sang trọng, hiển thị phổ FFT trực tiếp và bảng chỉnh EQ tác dụng tứ; Day 42 (App Nghe Nhạc — Phần 4/5: Phân Tích Lời Bài Hát Đồng Bộ `.lrc` & Tự Cuộn Karaoke Theo Nhạc): Parse định dạng `[mm:ss.xx]`, tìm dòng lời hiện tại bằng `bisect` $O(\log n)$ và làm nổi bật câu đan
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hoàn thiện ứng dụng `PyTune Player` chạy độc lập với chế độ Mini-Player và lưu cài đặt người dùng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hoàn thiện ứng dụng `PyTune Player` chạy độc lập với chế độ Mini-Player và lưu cài đặt người dùng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hỗ trợ điều khiển Play/Pause/Next từ khay hệ thống, lưu trạng thái phiên nghe trước khi th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Nghe Nhạc — Phần 5/5: Thu Nhỏ Khay Hệ Thống (System Tray), Phím Media & Mini-Player
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hỗ trợ điều khiển Play/Pause/Next từ khay hệ thống, lưu trạng thái phiên nghe trước khi thoát.
- Bài 2: Triển khai & kiểm chứng Hoàn thiện ứng dụng `PyTune Player` chạy độc lập với chế độ Mini-Player và lưu cài đặt người dùng
- Sản phẩm đầu ra kiểm chứng: Hoàn thiện ứng dụng `PyTune Player` chạy độc lập với chế độ Mini-Player và lưu cài đặt người dùng

**Tags:** #k4_apps_multimedia #day43 #system_tray #mini_player #desktop_polish

---

## Day 44 — App Xem Phim — Phần 1/6: Nhúng Lõi Phát Phần Cứng `libmpv` / `python-vlc` Vào Cửa Sổ PySide6
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Xem Phim Chuyên Nghiệp (`PyCinema Player`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Truyền `winId()` để vẽ video trực tiếp bằng GPU (Hardware Decoding), phát mượt 4K MKV/MP4 mà CPU < 10%.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: App Xem Phim — Phần 2/6: Thanh Điều Khiển Tự Ẩn (OSD), Phím Tắt Tua ±5s & Xem Trước Thumbnail Khi Rê Chuột (Tự ẩn con trỏ & thanh điều khiển sau 3 giây xem toàn màn hình, rê chuột lên thanh thời gian hiện ảnh khung hình nhỏ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung trình phát `pycinema/video_surface.py` mở mọi tệp phim, chỉnh tỷ lệ khung hình, tốc độ 0.5×–2.0× và toàn màn hình
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Khung trình phát `pycinema/video_surface.py` mở mọi tệp phim, chỉnh tỷ lệ khung hình, tốc độ 0.5×–2.0× và toàn màn hình; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Truyền `winId()` để vẽ video trực tiếp bằng GPU (Hardware Decoding), phát mượt 4K MKV/MP4
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Xem Phim — Phần 1/6: Nhúng Lõi Phát Phần Cứng `libmpv` / `python-vlc` Vào Cửa Sổ PySide6
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền `winId()` để vẽ video trực tiếp bằng GPU (Hardware Decoding), phát mượt 4K MKV/MP4 mà CPU < 10%.
- Bài 2: Triển khai & kiểm chứng Khung trình phát `pycinema/video_surface.py` mở mọi tệp phim, chỉnh tỷ lệ khung hình, tốc độ 0.5×–2.0× và toàn màn hình
- Sản phẩm đầu ra kiểm chứng: Khung trình phát `pycinema/video_surface.py` mở mọi tệp phim, chỉnh tỷ lệ khung hình, tốc độ 0.5×–2.0× và toàn màn hình

**Tags:** #k4_apps_multimedia #day44 #libmpv #python_vlc #hardware_decode

---

## Day 45 — App Xem Phim — Phần 2/6: Thanh Điều Khiển Tự Ẩn (OSD), Phím Tắt Tua ±5s & Xem Trước Thumbnail Khi Rê Chuột
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Xem Phim Chuyên Nghiệp (`PyCinema Player`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự ẩn con trỏ & thanh điều khiển sau 3 giây xem toàn màn hình, rê chuột lên thanh thời gian hiện ảnh khung hình nhỏ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (App Xem Phim — Phần 1/6: Nhúng Lõi Phát Phần Cứng `libmpv` / `python-vlc` Vào Cửa Sổ PySide6): Truyền `winId()` để vẽ video trực tiếp bằng GPU (Hardware Decoding), phát mượt 4K MKV/MP4 mà CPU < 1
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: App Xem Phim — Phần 3/6: Bộ Xử Lý Phụ Đề `SRT`/`ASS`/`VTT`, Chỉnh Lệch Giờ (±ms) & Song Ngữ (Parse tệp phụ đề UTF-8 tiếng Việt, dịch chuyển thời gian phụ đề khi lệch tiếng và hiển thị đồng thời 2 dòng song ngữ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Widget `pycinema/osd_controls.py` kết hợp thanh tua mượt + khung xem trước thumbnail tạo sẵn bằng PyAV
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Widget `pycinema/osd_controls.py` kết hợp thanh tua mượt + khung xem trước thumbnail tạo sẵn bằng PyAV; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự ẩn con trỏ & thanh điều khiển sau 3 giây xem toàn màn hình, rê chuột lên thanh thời gia
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Xem Phim — Phần 2/6: Thanh Điều Khiển Tự Ẩn (OSD), Phím Tắt Tua ±5s & Xem Trước Thumbnail Khi Rê Chuột
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự ẩn con trỏ & thanh điều khiển sau 3 giây xem toàn màn hình, rê chuột lên thanh thời gian hiện ảnh khung hình nhỏ.
- Bài 2: Triển khai & kiểm chứng Widget `pycinema/osd_controls.py` kết hợp thanh tua mượt + khung xem trước thumbnail tạo sẵn bằng PyAV
- Sản phẩm đầu ra kiểm chứng: Widget `pycinema/osd_controls.py` kết hợp thanh tua mượt + khung xem trước thumbnail tạo sẵn bằng PyAV

**Tags:** #k4_apps_multimedia #day45 #video_osd #seek_preview #fullscreen

---

## Day 46 — App Xem Phim — Phần 3/6: Bộ Xử Lý Phụ Đề `SRT`/`ASS`/`VTT`, Chỉnh Lệch Giờ (±ms) & Song Ngữ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Xem Phim Chuyên Nghiệp (`PyCinema Player`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Parse tệp phụ đề UTF-8 tiếng Việt, dịch chuyển thời gian phụ đề khi lệch tiếng và hiển thị đồng thời 2 dòng song ngữ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (App Xem Phim — Phần 1/6: Nhúng Lõi Phát Phần Cứng `libmpv` / `python-vlc` Vào Cửa Sổ PySide6): Truyền `winId()` để vẽ video trực tiếp bằng GPU (Hardware Decoding), phát mượt 4K MKV/MP4 mà CPU < 1; Day 45 (App Xem Phim — Phần 2/6: Thanh Điều Khiển Tự Ẩn (OSD), Phím Tắt Tua ±5s & Xem Trước Thumbnail Khi Rê Chuột): Tự ẩn con trỏ & thanh điều khiển sau 3 giây xem toàn màn hình, rê chuột lên thanh thời gian hiện ảnh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: App Xem Phim — Phần 4/6: Tích Hợp Tự Động Tạo Phụ Đề Offline Bằng `faster-whisper` (Không Cần Mạng) (Tách luồng âm thanh bằng FFmpeg ở luồng nền, chạy Whisper tạo phụ đề `.srt` tự động và nạp thẳng vào phim đang xem.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pycinema/subtitle_engine.py` đọc/ghi SRT/VTT, chỉnh offset thời gian và ghép phụ đề song ngữ Anh–Việt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pycinema/subtitle_engine.py` đọc/ghi SRT/VTT, chỉnh offset thời gian và ghép phụ đề song ngữ Anh–Việt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Parse tệp phụ đề UTF-8 tiếng Việt, dịch chuyển thời gian phụ đề khi lệch tiếng và hiển thị
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Xem Phim — Phần 3/6: Bộ Xử Lý Phụ Đề `SRT`/`ASS`/`VTT`, Chỉnh Lệch Giờ (±ms) & Song Ngữ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Parse tệp phụ đề UTF-8 tiếng Việt, dịch chuyển thời gian phụ đề khi lệch tiếng và hiển thị đồng thời 2 dòng song ngữ.
- Bài 2: Triển khai & kiểm chứng Module `pycinema/subtitle_engine.py` đọc/ghi SRT/VTT, chỉnh offset thời gian và ghép phụ đề song ngữ Anh–Việt
- Sản phẩm đầu ra kiểm chứng: Module `pycinema/subtitle_engine.py` đọc/ghi SRT/VTT, chỉnh offset thời gian và ghép phụ đề song ngữ Anh–Việt

**Tags:** #k4_apps_multimedia #day46 #subtitles #srt #bilingual_sub

---

## Day 47 — App Xem Phim — Phần 4/6: Tích Hợp Tự Động Tạo Phụ Đề Offline Bằng `faster-whisper` (Không Cần Mạng)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Xem Phim Chuyên Nghiệp (`PyCinema Player`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách luồng âm thanh bằng FFmpeg ở luồng nền, chạy Whisper tạo phụ đề `.srt` tự động và nạp thẳng vào phim đang xem.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (App Xem Phim — Phần 1/6: Nhúng Lõi Phát Phần Cứng `libmpv` / `python-vlc` Vào Cửa Sổ PySide6): Truyền `winId()` để vẽ video trực tiếp bằng GPU (Hardware Decoding), phát mượt 4K MKV/MP4 mà CPU < 1; Day 45 (App Xem Phim — Phần 2/6: Thanh Điều Khiển Tự Ẩn (OSD), Phím Tắt Tua ±5s & Xem Trước Thumbnail Khi Rê Chuột): Tự ẩn con trỏ & thanh điều khiển sau 3 giây xem toàn màn hình, rê chuột lên thanh thời gian hiện ảnh; Day 46 (App Xem Phim — Phần 3/6: Bộ Xử Lý Phụ Đề `SRT`/`ASS`/`VTT`, Chỉnh Lệch Giờ (±ms) & Song Ngữ): Parse tệp phụ đề UTF-8 tiếng Việt, dịch chuyển thời gian phụ đề khi lệch tiếng và hiển thị đồng thời
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: App Xem Phim — Phần 5/6: Nhớ Đúng Giây Đang Xem, Đánh Dấu Cảnh Phim & Thư Viện Poster (Lưu tự động vị trí xem từng tập phim trong SQLite, tự chuyển tập kế tiếp trong thư mục và lọc phim theo thẻ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích `pycinema/ai_autosub_worker.py` tạo phụ đề tự động có thanh tiến độ % và không làm giật video đang phát
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tiện ích `pycinema/ai_autosub_worker.py` tạo phụ đề tự động có thanh tiến độ % và không làm giật video đang phát; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách luồng âm thanh bằng FFmpeg ở luồng nền, chạy Whisper tạo phụ đề `.srt` tự động và nạp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Xem Phim — Phần 4/6: Tích Hợp Tự Động Tạo Phụ Đề Offline Bằng `faster-whisper` (Không Cần Mạng)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách luồng âm thanh bằng FFmpeg ở luồng nền, chạy Whisper tạo phụ đề `.srt` tự động và nạp thẳng vào phim đang xem.
- Bài 2: Triển khai & kiểm chứng Tiện ích `pycinema/ai_autosub_worker.py` tạo phụ đề tự động có thanh tiến độ % và không làm giật video đang phát
- Sản phẩm đầu ra kiểm chứng: Tiện ích `pycinema/ai_autosub_worker.py` tạo phụ đề tự động có thanh tiến độ % và không làm giật video đang phát

**Tags:** #k4_apps_multimedia #day47 #whisper_subtitles #offline_ai_media #ffmpeg

---

## Day 48 — App Xem Phim — Phần 5/6: Nhớ Đúng Giây Đang Xem, Đánh Dấu Cảnh Phim & Thư Viện Poster
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Xem Phim Chuyên Nghiệp (`PyCinema Player`) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lưu tự động vị trí xem từng tập phim trong SQLite, tự chuyển tập kế tiếp trong thư mục và lọc phim theo thẻ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (App Xem Phim — Phần 1/6: Nhúng Lõi Phát Phần Cứng `libmpv` / `python-vlc` Vào Cửa Sổ PySide6): Truyền `winId()` để vẽ video trực tiếp bằng GPU (Hardware Decoding), phát mượt 4K MKV/MP4 mà CPU < 1; Day 45 (App Xem Phim — Phần 2/6: Thanh Điều Khiển Tự Ẩn (OSD), Phím Tắt Tua ±5s & Xem Trước Thumbnail Khi Rê Chuột): Tự ẩn con trỏ & thanh điều khiển sau 3 giây xem toàn màn hình, rê chuột lên thanh thời gian hiện ảnh; Day 46 (App Xem Phim — Phần 3/6: Bộ Xử Lý Phụ Đề `SRT`/`ASS`/`VTT`, Chỉnh Lệch Giờ (±ms) & Song Ngữ): Parse tệp phụ đề UTF-8 tiếng Việt, dịch chuyển thời gian phụ đề khi lệch tiếng và hiển thị đồng thời; Day 47 (App Xem Phim — Phần 4/6: Tích Hợp Tự Động Tạo Phụ Đề Offline Bằng `faster-whisper` (Không Cần Mạng)): Tách luồng âm thanh bằng FFmpeg ở luồng nền, chạy Whisper tạo phụ đề `.srt` tự động và nạp thẳng vào
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: App Xem Phim — Phần 6/6: Chuyển Kênh Âm Thanh (Thuyết Minh/Gốc), Khuyếch Đại Thoại & A-B Loop Học Ngoại Ngữ (Chọn nhiều track audio trong tệp MKV, cài vòng lặp đoạn A→B để luyện nghe phim và xuất clip ngắn bằng FFmpeg.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pycinema/watch_history.py` quản lý tiến độ xem theo tập, bookmark trích đoạn hay và chụp ảnh màn hình
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pycinema/watch_history.py` quản lý tiến độ xem theo tập, bookmark trích đoạn hay và chụp ảnh màn hình; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Lưu tự động vị trí xem từng tập phim trong SQLite, tự chuyển tập kế tiếp trong thư mục và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Xem Phim — Phần 5/6: Nhớ Đúng Giây Đang Xem, Đánh Dấu Cảnh Phim & Thư Viện Poster
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu tự động vị trí xem từng tập phim trong SQLite, tự chuyển tập kế tiếp trong thư mục và lọc phim theo thẻ.
- Bài 2: Triển khai & kiểm chứng Module `pycinema/watch_history.py` quản lý tiến độ xem theo tập, bookmark trích đoạn hay và chụp ảnh màn hình
- Sản phẩm đầu ra kiểm chứng: Module `pycinema/watch_history.py` quản lý tiến độ xem theo tập, bookmark trích đoạn hay và chụp ảnh màn hình

**Tags:** #k4_apps_multimedia #day48 #watch_history #media_library #bookmarks

---

## Day 49 — App Xem Phim — Phần 6/6: Chuyển Kênh Âm Thanh (Thuyết Minh/Gốc), Khuyếch Đại Thoại & A-B Loop Học Ngoại Ngữ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Xem Phim Chuyên Nghiệp (`PyCinema Player`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chọn nhiều track audio trong tệp MKV, cài vòng lặp đoạn A→B để luyện nghe phim và xuất clip ngắn bằng FFmpeg.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 45 (App Xem Phim — Phần 2/6: Thanh Điều Khiển Tự Ẩn (OSD), Phím Tắt Tua ±5s & Xem Trước Thumbnail Khi Rê Chuột): Tự ẩn con trỏ & thanh điều khiển sau 3 giây xem toàn màn hình, rê chuột lên thanh thời gian hiện ảnh; Day 46 (App Xem Phim — Phần 3/6: Bộ Xử Lý Phụ Đề `SRT`/`ASS`/`VTT`, Chỉnh Lệch Giờ (±ms) & Song Ngữ): Parse tệp phụ đề UTF-8 tiếng Việt, dịch chuyển thời gian phụ đề khi lệch tiếng và hiển thị đồng thời; Day 47 (App Xem Phim — Phần 4/6: Tích Hợp Tự Động Tạo Phụ Đề Offline Bằng `faster-whisper` (Không Cần Mạng)): Tách luồng âm thanh bằng FFmpeg ở luồng nền, chạy Whisper tạo phụ đề `.srt` tự động và nạp thẳng vào; Day 48 (App Xem Phim — Phần 5/6: Nhớ Đúng Giây Đang Xem, Đánh Dấu Cảnh Phim & Thư Viện Poster): Lưu tự động vị trí xem từng tập phim trong SQLite, tự chuyển tập kế tiếp trong thư mục và lọc phim t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Ôn Tập Tích Lũy Chương 4: Kiến Trúc Ứng Dụng Nghe Nhạc & Xem Phim Desktop (Tổng hợp giải mã phần cứng, quản lý thư viện media, phụ đề song ngữ, AI auto-sub và tối ưu trải nghiệm người dùng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hoàn thiện `PyCinema Player` với tính năng A-B Loop + nút cắt trích đoạn học ngoại ngữ ra MP4/MP3
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hoàn thiện `PyCinema Player` với tính năng A-B Loop + nút cắt trích đoạn học ngoại ngữ ra MP4/MP3; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chọn nhiều track audio trong tệp MKV, cài vòng lặp đoạn A→B để luyện nghe phim và xuất cli
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: App Xem Phim — Phần 6/6: Chuyển Kênh Âm Thanh (Thuyết Minh/Gốc), Khuyếch Đại Thoại & A-B Loop Học Ngoại Ngữ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chọn nhiều track audio trong tệp MKV, cài vòng lặp đoạn A→B để luyện nghe phim và xuất clip ngắn bằng FFmpeg.
- Bài 2: Triển khai & kiểm chứng Hoàn thiện `PyCinema Player` với tính năng A-B Loop + nút cắt trích đoạn học ngoại ngữ ra MP4/MP3
- Sản phẩm đầu ra kiểm chứng: Hoàn thiện `PyCinema Player` với tính năng A-B Loop + nút cắt trích đoạn học ngoại ngữ ra MP4/MP3

**Tags:** #k4_apps_multimedia #day49 #ab_loop #audio_tracks #clip_exporter

---

## Day 50 — Ôn Tập Tích Lũy Chương 4: Kiến Trúc Ứng Dụng Nghe Nhạc & Xem Phim Desktop
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) | Unit: Xây Ứng Dụng Xem Phim Chuyên Nghiệp (`PyCinema Player`) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp giải mã phần cứng, quản lý thư viện media, phụ đề song ngữ, AI auto-sub và tối ưu trải nghiệm người dùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (App Xem Phim — Phần 3/6: Bộ Xử Lý Phụ Đề `SRT`/`ASS`/`VTT`, Chỉnh Lệch Giờ (±ms) & Song Ngữ): Parse tệp phụ đề UTF-8 tiếng Việt, dịch chuyển thời gian phụ đề khi lệch tiếng và hiển thị đồng thời; Day 47 (App Xem Phim — Phần 4/6: Tích Hợp Tự Động Tạo Phụ Đề Offline Bằng `faster-whisper` (Không Cần Mạng)): Tách luồng âm thanh bằng FFmpeg ở luồng nền, chạy Whisper tạo phụ đề `.srt` tự động và nạp thẳng vào; Day 48 (App Xem Phim — Phần 5/6: Nhớ Đúng Giây Đang Xem, Đánh Dấu Cảnh Phim & Thư Viện Poster): Lưu tự động vị trí xem từng tập phim trong SQLite, tự chuyển tập kế tiếp trong thư mục và lọc phim t; Day 49 (App Xem Phim — Phần 6/6: Chuyển Kênh Âm Thanh (Thuyết Minh/Gốc), Khuyếch Đại Thoại & A-B Loop Học Ngoại Ngữ): Chọn nhiều track audio trong tệp MKV, cài vòng lặp đoạn A→B để luyện nghe phim và xuất clip ngắn bằn
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm thử 15 kịch bản giao diện + phụ đề + lịch sử xem cho `PyTune` và `PyCinema`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm thử 15 kịch bản giao diện + phụ đề + lịch sử xem cho `PyTune` và `PyCinema`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp giải mã phần cứng, quản lý thư viện media, phụ đề song ngữ, AI auto-sub và tối ưu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Kiến Trúc Ứng Dụng Nghe Nhạc & Xem Phim Desktop
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp giải mã phần cứng, quản lý thư viện media, phụ đề song ngữ, AI auto-sub và tối ưu trải nghiệm người dùng.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm thử 15 kịch bản giao diện + phụ đề + lịch sử xem cho `PyTune` và `PyCinema`
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm thử 15 kịch bản giao diện + phụ đề + lịch sử xem cho `PyTune` và `PyCinema`

**Tags:** #k4_apps_multimedia #day50 #review #music_player #video_player

---

# Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4

## Day 51 — Truyền Phát Video/Nhạc Chuẩn `HTTP 206 Partial Content` (Range Requests) Với `FastAPI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Máy Chủ Phát Phim & Nhạc Trực Tuyến (`HTTP Range`, `HLS`/`DASH` ABR & `WebRTC`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép trình duyệt và điện thoại tua ngay tới phút thứ 45 của bộ phim 4GB mà chỉ tải đúng mấy MB cần thiết.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Phát Phim Đa Độ Phân Giải `HLS` (`.m3u8` + `.ts`/fMP4) & Adaptive Bitrate (`360p/720p/1080p`) (Cắt video thành đoạn 4 giây nhiều mức bitrate bằng FFmpeg để mạng yếu tự hạ độ phân giải không bị đứng hình.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Server `range_media_server.py` xử lý chuẩn header `Range: bytes=start-end` kèm test kiểm chứng mã 206
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Server `range_media_server.py` xử lý chuẩn header `Range: bytes=start-end` kèm test kiểm chứng mã 206; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cho phép trình duyệt và điện thoại tua ngay tới phút thứ 45 của bộ phim 4GB mà chỉ tải đún
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Truyền Phát Video/Nhạc Chuẩn `HTTP 206 Partial Content` (Range Requests) Với `FastAPI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép trình duyệt và điện thoại tua ngay tới phút thứ 45 của bộ phim 4GB mà chỉ tải đúng mấy MB cần thiết.
- Bài 2: Triển khai & kiểm chứng Server `range_media_server.py` xử lý chuẩn header `Range: bytes=start-end` kèm test kiểm chứng mã 206
- Sản phẩm đầu ra kiểm chứng: Server `range_media_server.py` xử lý chuẩn header `Range: bytes=start-end` kèm test kiểm chứng mã 206

**Tags:** #k4_apps_multimedia #day51 #http_range #partial_content #video_streaming

---

## Day 52 — Phát Phim Đa Độ Phân Giải `HLS` (`.m3u8` + `.ts`/fMP4) & Adaptive Bitrate (`360p/720p/1080p`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Máy Chủ Phát Phim & Nhạc Trực Tuyến (`HTTP Range`, `HLS`/`DASH` ABR & `WebRTC`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cắt video thành đoạn 4 giây nhiều mức bitrate bằng FFmpeg để mạng yếu tự hạ độ phân giải không bị đứng hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Truyền Phát Video/Nhạc Chuẩn `HTTP 206 Partial Content` (Range Requests) Với `FastAPI`): Cho phép trình duyệt và điện thoại tua ngay tới phút thứ 45 của bộ phim 4GB mà chỉ tải đúng mấy MB c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Tự Tạo Kênh Livestream Cục Bộ (Low-Latency HLS / RTMP Ingest) & Quản Lý Băng Thông (Hiểu cơ chế sliding-window playlist cho phát trực tiếp, bảo vệ luồng bằng signed URL có hạn sử dụng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `hls_packager.py` sinh master playlist `.m3u8` 3 mức chất lượng kèm trình phát web cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `hls_packager.py` sinh master playlist `.m3u8` 3 mức chất lượng kèm trình phát web cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cắt video thành đoạn 4 giây nhiều mức bitrate bằng FFmpeg để mạng yếu tự hạ độ phân giải k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phát Phim Đa Độ Phân Giải `HLS` (`.m3u8` + `.ts`/fMP4) & Adaptive Bitrate (`360p/720p/1080p`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cắt video thành đoạn 4 giây nhiều mức bitrate bằng FFmpeg để mạng yếu tự hạ độ phân giải không bị đứng hình.
- Bài 2: Triển khai & kiểm chứng Pipeline `hls_packager.py` sinh master playlist `.m3u8` 3 mức chất lượng kèm trình phát web cục bộ
- Sản phẩm đầu ra kiểm chứng: Pipeline `hls_packager.py` sinh master playlist `.m3u8` 3 mức chất lượng kèm trình phát web cục bộ

**Tags:** #k4_apps_multimedia #day52 #hls #adaptive_bitrate #m3u8 #ffmpeg

---

## Day 53 — Tự Tạo Kênh Livestream Cục Bộ (Low-Latency HLS / RTMP Ingest) & Quản Lý Băng Thông
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Máy Chủ Phát Phim & Nhạc Trực Tuyến (`HTTP Range`, `HLS`/`DASH` ABR & `WebRTC`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cơ chế sliding-window playlist cho phát trực tiếp, bảo vệ luồng bằng signed URL có hạn sử dụng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Truyền Phát Video/Nhạc Chuẩn `HTTP 206 Partial Content` (Range Requests) Với `FastAPI`): Cho phép trình duyệt và điện thoại tua ngay tới phút thứ 45 của bộ phim 4GB mà chỉ tải đúng mấy MB c; Day 52 (Phát Phim Đa Độ Phân Giải `HLS` (`.m3u8` + `.ts`/fMP4) & Adaptive Bitrate (`360p/720p/1080p`)): Cắt video thành đoạn 4 giây nhiều mức bitrate bằng FFmpeg để mạng yếu tự hạ độ phân giải không bị đứ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Truyền Video/Âm Thanh Độ Trễ Siêu Thấp (< 200ms) Với `WebRTC` (`aiortc`) (Hiểu SDP Offer/Answer, ICE/STUN và xây luồng truyền camera/màn hình thời gian thực bằng Python async.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `signed_stream_auth.py` tạo token URL hết hạn sau 10 phút chống chia sẻ trái phép link phát phim
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `signed_stream_auth.py` tạo token URL hết hạn sau 10 phút chống chia sẻ trái phép link phát phim; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cơ chế sliding-window playlist cho phát trực tiếp, bảo vệ luồng bằng signed URL có hạ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Tạo Kênh Livestream Cục Bộ (Low-Latency HLS / RTMP Ingest) & Quản Lý Băng Thông
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cơ chế sliding-window playlist cho phát trực tiếp, bảo vệ luồng bằng signed URL có hạn sử dụng.
- Bài 2: Triển khai & kiểm chứng Module `signed_stream_auth.py` tạo token URL hết hạn sau 10 phút chống chia sẻ trái phép link phát phim
- Sản phẩm đầu ra kiểm chứng: Module `signed_stream_auth.py` tạo token URL hết hạn sau 10 phút chống chia sẻ trái phép link phát phim

**Tags:** #k4_apps_multimedia #day53 #live_streaming #signed_url #dash

---

## Day 54 — Truyền Video/Âm Thanh Độ Trễ Siêu Thấp (< 200ms) Với `WebRTC` (`aiortc`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Máy Chủ Phát Phim & Nhạc Trực Tuyến (`HTTP Range`, `HLS`/`DASH` ABR & `WebRTC`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu SDP Offer/Answer, ICE/STUN và xây luồng truyền camera/màn hình thời gian thực bằng Python async.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Truyền Phát Video/Nhạc Chuẩn `HTTP 206 Partial Content` (Range Requests) Với `FastAPI`): Cho phép trình duyệt và điện thoại tua ngay tới phút thứ 45 của bộ phim 4GB mà chỉ tải đúng mấy MB c; Day 52 (Phát Phim Đa Độ Phân Giải `HLS` (`.m3u8` + `.ts`/fMP4) & Adaptive Bitrate (`360p/720p/1080p`)): Cắt video thành đoạn 4 giây nhiều mức bitrate bằng FFmpeg để mạng yếu tự hạ độ phân giải không bị đứ; Day 53 (Tự Tạo Kênh Livestream Cục Bộ (Low-Latency HLS / RTMP Ingest) & Quản Lý Băng Thông): Hiểu cơ chế sliding-window playlist cho phát trực tiếp, bảo vệ luồng bằng signed URL có hạn sử dụng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Xem Phim Chung Đồng Bộ Nhiều Thiết Bị (Watch-Party WebSocket Sync) (Đồng bộ lệnh Play/Pause/Seek giữa nhiều trình duyệt/điện thoại trong mạng LAN với độ lệch < 300ms.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `webrtc_cam_stream/` truyền luồng camera (có bộ lọc OpenCV trực tiếp) tới trình duyệt qua `aiortc`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `webrtc_cam_stream/` truyền luồng camera (có bộ lọc OpenCV trực tiếp) tới trình duyệt qua `aiortc`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu SDP Offer/Answer, ICE/STUN và xây luồng truyền camera/màn hình thời gian thực bằng Py
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Truyền Video/Âm Thanh Độ Trễ Siêu Thấp (< 200ms) Với `WebRTC` (`aiortc`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu SDP Offer/Answer, ICE/STUN và xây luồng truyền camera/màn hình thời gian thực bằng Python async.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `webrtc_cam_stream/` truyền luồng camera (có bộ lọc OpenCV trực tiếp) tới trình duyệt qua `aiortc`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `webrtc_cam_stream/` truyền luồng camera (có bộ lọc OpenCV trực tiếp) tới trình duyệt qua `aiortc`

**Tags:** #k4_apps_multimedia #day54 #webrtc #aiortc #low_latency_video

---

## Day 55 — Xem Phim Chung Đồng Bộ Nhiều Thiết Bị (Watch-Party WebSocket Sync)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Máy Chủ Phát Phim & Nhạc Trực Tuyến (`HTTP Range`, `HLS`/`DASH` ABR & `WebRTC`) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đồng bộ lệnh Play/Pause/Seek giữa nhiều trình duyệt/điện thoại trong mạng LAN với độ lệch < 300ms.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Truyền Phát Video/Nhạc Chuẩn `HTTP 206 Partial Content` (Range Requests) Với `FastAPI`): Cho phép trình duyệt và điện thoại tua ngay tới phút thứ 45 của bộ phim 4GB mà chỉ tải đúng mấy MB c; Day 52 (Phát Phim Đa Độ Phân Giải `HLS` (`.m3u8` + `.ts`/fMP4) & Adaptive Bitrate (`360p/720p/1080p`)): Cắt video thành đoạn 4 giây nhiều mức bitrate bằng FFmpeg để mạng yếu tự hạ độ phân giải không bị đứ; Day 53 (Tự Tạo Kênh Livestream Cục Bộ (Low-Latency HLS / RTMP Ingest) & Quản Lý Băng Thông): Hiểu cơ chế sliding-window playlist cho phát trực tiếp, bảo vệ luồng bằng signed URL có hạn sử dụng.; Day 54 (Truyền Video/Âm Thanh Độ Trễ Siêu Thấp (< 200ms) Với `WebRTC` (`aiortc`)): Hiểu SDP Offer/Answer, ICE/STUN và xây luồng truyền camera/màn hình thời gian thực bằng Python async
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Server `watch_party_hub.py` đồng bộ trạng thái phòng xem phim chung kèm khung chat trực tiếp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Server `watch_party_hub.py` đồng bộ trạng thái phòng xem phim chung kèm khung chat trực tiếp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đồng bộ lệnh Play/Pause/Seek giữa nhiều trình duyệt/điện thoại trong mạng LAN với độ lệch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xem Phim Chung Đồng Bộ Nhiều Thiết Bị (Watch-Party WebSocket Sync)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đồng bộ lệnh Play/Pause/Seek giữa nhiều trình duyệt/điện thoại trong mạng LAN với độ lệch < 300ms.
- Bài 2: Triển khai & kiểm chứng Server `watch_party_hub.py` đồng bộ trạng thái phòng xem phim chung kèm khung chat trực tiếp
- Sản phẩm đầu ra kiểm chứng: Server `watch_party_hub.py` đồng bộ trạng thái phòng xem phim chung kèm khung chat trực tiếp

**Tags:** #k4_apps_multimedia #day55 #watch_party #ws_sync #lan_streaming

---

## Day 56 — Tạo Đồ Họa, Poster, Watermark & Thẻ Học Tự Động Với `Pillow` (`PIL`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Tạo Video, Hoạt Hình Toán Học & Đồ Họa 3D Bằng Code (`MoviePy`, `Manim`, `Blender bpy`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vẽ chữ tiếng Việt chuẩn font TrueType, tự ngắt dòng, bo góc, ghép bóng đổ và nén ảnh WebP siêu nhẹ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Dựng Video Tự Động Bằng Code Với `MoviePy` / `FFmpeg-python` (Ghép nhiều đoạn clip, chèn nhạc nền tự giảm âm lượng khi có lời nói (auto-ducking), phụ đề và hiệu ứng chuyển cảnh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `poster_card_generator.py` tự sinh bìa khóa học & thẻ tóm tắt HD 1920×1080 từ dữ liệu JSON
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `poster_card_generator.py` tự sinh bìa khóa học & thẻ tóm tắt HD 1920×1080 từ dữ liệu JSON; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vẽ chữ tiếng Việt chuẩn font TrueType, tự ngắt dòng, bo góc, ghép bóng đổ và nén ảnh WebP
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tạo Đồ Họa, Poster, Watermark & Thẻ Học Tự Động Với `Pillow` (`PIL`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vẽ chữ tiếng Việt chuẩn font TrueType, tự ngắt dòng, bo góc, ghép bóng đổ và nén ảnh WebP siêu nhẹ.
- Bài 2: Triển khai & kiểm chứng Công cụ `poster_card_generator.py` tự sinh bìa khóa học & thẻ tóm tắt HD 1920×1080 từ dữ liệu JSON
- Sản phẩm đầu ra kiểm chứng: Công cụ `poster_card_generator.py` tự sinh bìa khóa học & thẻ tóm tắt HD 1920×1080 từ dữ liệu JSON

**Tags:** #k4_apps_multimedia #day56 #pillow #image_generation #webp

---

## Day 57 — Dựng Video Tự Động Bằng Code Với `MoviePy` / `FFmpeg-python`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Tạo Video, Hoạt Hình Toán Học & Đồ Họa 3D Bằng Code (`MoviePy`, `Manim`, `Blender bpy`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghép nhiều đoạn clip, chèn nhạc nền tự giảm âm lượng khi có lời nói (auto-ducking), phụ đề và hiệu ứng chuyển cảnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Tạo Đồ Họa, Poster, Watermark & Thẻ Học Tự Động Với `Pillow` (`PIL`)): Vẽ chữ tiếng Việt chuẩn font TrueType, tự ngắt dòng, bo góc, ghép bóng đổ và nén ảnh WebP siêu nhẹ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Hoạt Hình Giải Thích Toán Học & AI (Kiểu 3Blue1Brown) Với `Manim` (Tạo cảnh hoạt hình biến đổi ma trận, đường cong hàm mất mát hoặc sơ đồ Transformer bằng code Python thuần.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `auto_video_editor.py` dựng tự động 1 video tóm tắt 60 giây từ danh sách ảnh + giọng đọc TTS + nhạc nền
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `auto_video_editor.py` dựng tự động 1 video tóm tắt 60 giây từ danh sách ảnh + giọng đọc TTS + nhạc nền; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ghép nhiều đoạn clip, chèn nhạc nền tự giảm âm lượng khi có lời nói (auto-ducking), phụ đề
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dựng Video Tự Động Bằng Code Với `MoviePy` / `FFmpeg-python`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép nhiều đoạn clip, chèn nhạc nền tự giảm âm lượng khi có lời nói (auto-ducking), phụ đề và hiệu ứng chuyển cảnh.
- Bài 2: Triển khai & kiểm chứng Script `auto_video_editor.py` dựng tự động 1 video tóm tắt 60 giây từ danh sách ảnh + giọng đọc TTS + nhạc nền
- Sản phẩm đầu ra kiểm chứng: Script `auto_video_editor.py` dựng tự động 1 video tóm tắt 60 giây từ danh sách ảnh + giọng đọc TTS + nhạc nền

**Tags:** #k4_apps_multimedia #day57 #moviepy #video_automation #auto_ducking

---

## Day 58 — Hoạt Hình Giải Thích Toán Học & AI (Kiểu 3Blue1Brown) Với `Manim`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Tạo Video, Hoạt Hình Toán Học & Đồ Họa 3D Bằng Code (`MoviePy`, `Manim`, `Blender bpy`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo cảnh hoạt hình biến đổi ma trận, đường cong hàm mất mát hoặc sơ đồ Transformer bằng code Python thuần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Tạo Đồ Họa, Poster, Watermark & Thẻ Học Tự Động Với `Pillow` (`PIL`)): Vẽ chữ tiếng Việt chuẩn font TrueType, tự ngắt dòng, bo góc, ghép bóng đổ và nén ảnh WebP siêu nhẹ.; Day 57 (Dựng Video Tự Động Bằng Code Với `MoviePy` / `FFmpeg-python`): Ghép nhiều đoạn clip, chèn nhạc nền tự giảm âm lượng khi có lời nói (auto-ducking), phụ đề và hiệu ứ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Điều Khiển Đồ Họa 3D Chuyên Nghiệp Với `Blender Python API` (`bpy`) (Tạo lưới 3D theo tham số (procedural modeling), gắn vật liệu, đặt ánh sáng/camera và render hàng loạt không mở giao diện)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Scene `manim_attention_scene.py` kết xuất video MP4 minh họa phép nhân ma trận $Q K^T$ trực quan
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Scene `manim_attention_scene.py` kết xuất video MP4 minh họa phép nhân ma trận $Q K^T$ trực quan; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo cảnh hoạt hình biến đổi ma trận, đường cong hàm mất mát hoặc sơ đồ Transformer bằng co
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hoạt Hình Giải Thích Toán Học & AI (Kiểu 3Blue1Brown) Với `Manim`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo cảnh hoạt hình biến đổi ma trận, đường cong hàm mất mát hoặc sơ đồ Transformer bằng code Python thuần.
- Bài 2: Triển khai & kiểm chứng Scene `manim_attention_scene.py` kết xuất video MP4 minh họa phép nhân ma trận $Q K^T$ trực quan
- Sản phẩm đầu ra kiểm chứng: Scene `manim_attention_scene.py` kết xuất video MP4 minh họa phép nhân ma trận $Q K^T$ trực quan

**Tags:** #k4_apps_multimedia #day58 #manim #math_animation #educational_video

---

## Day 59 — Điều Khiển Đồ Họa 3D Chuyên Nghiệp Với `Blender Python API` (`bpy`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Tạo Video, Hoạt Hình Toán Học & Đồ Họa 3D Bằng Code (`MoviePy`, `Manim`, `Blender bpy`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo lưới 3D theo tham số (procedural modeling), gắn vật liệu, đặt ánh sáng/camera và render hàng loạt không mở giao diện.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Tạo Đồ Họa, Poster, Watermark & Thẻ Học Tự Động Với `Pillow` (`PIL`)): Vẽ chữ tiếng Việt chuẩn font TrueType, tự ngắt dòng, bo góc, ghép bóng đổ và nén ảnh WebP siêu nhẹ.; Day 57 (Dựng Video Tự Động Bằng Code Với `MoviePy` / `FFmpeg-python`): Ghép nhiều đoạn clip, chèn nhạc nền tự giảm âm lượng khi có lời nói (auto-ducking), phụ đề và hiệu ứ; Day 58 (Hoạt Hình Giải Thích Toán Học & AI (Kiểu 3Blue1Brown) Với `Manim`): Tạo cảnh hoạt hình biến đổi ma trận, đường cong hàm mất mát hoặc sơ đồ Transformer bằng code Python 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `blender_procedural_scene.py` tự dựng mô hình khối 3D có hoạt ảnh xoay và render ảnh PNG headless
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `blender_procedural_scene.py` tự dựng mô hình khối 3D có hoạt ảnh xoay và render ảnh PNG headless; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo lưới 3D theo tham số (procedural modeling), gắn vật liệu, đặt ánh sáng/camera và rende
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Điều Khiển Đồ Họa 3D Chuyên Nghiệp Với `Blender Python API` (`bpy`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo lưới 3D theo tham số (procedural modeling), gắn vật liệu, đặt ánh sáng/camera và render hàng loạt không mở giao diện.
- Bài 2: Triển khai & kiểm chứng Script `blender_procedural_scene.py` tự dựng mô hình khối 3D có hoạt ảnh xoay và render ảnh PNG headless
- Sản phẩm đầu ra kiểm chứng: Script `blender_procedural_scene.py` tự dựng mô hình khối 3D có hoạt ảnh xoay và render ảnh PNG headless

**Tags:** #k4_apps_multimedia #day59 #blender #bpy #procedural_3d

---

## Day 60 — Capstone Khóa 4 — Ngày 1/10: Thiết Kế Kiến Trúc `HomeStream Studio` (Server + Desktop + Web Mobile)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế CSDL thư viện phim/nhạc, API streaming và phân chia module dùng chung giữa Desktop & Web.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Capstone Khóa 4 — Ngày 2/10: Bộ Quét Thư Mục Media Tự Động (`ffprobe` + `mutagen` + Thumbnail PyAV) (Tự nhận diện phim/nhạc mới thêm vào ổ cứng, trích thông số codec, ảnh bìa album và ảnh đại diện phim.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Sơ đồ kiến trúc Mermaid + lược đồ SQLite quản lý Phim, Tập, Nhạc, Playlist và Tiến độ xem
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Sơ đồ kiến trúc Mermaid + lược đồ SQLite quản lý Phim, Tập, Nhạc, Playlist và Tiến độ xem; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế CSDL thư viện phim/nhạc, API streaming và phân chia module dùng chung giữa Deskto
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 1/10: Thiết Kế Kiến Trúc `HomeStream Studio` (Server + Desktop + Web Mobile)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế CSDL thư viện phim/nhạc, API streaming và phân chia module dùng chung giữa Desktop & Web.
- Bài 2: Triển khai & kiểm chứng Sơ đồ kiến trúc Mermaid + lược đồ SQLite quản lý Phim, Tập, Nhạc, Playlist và Tiến độ xem
- Sản phẩm đầu ra kiểm chứng: Sơ đồ kiến trúc Mermaid + lược đồ SQLite quản lý Phim, Tập, Nhạc, Playlist và Tiến độ xem

**Tags:** #k4_apps_multimedia #day60 #capstone #homestream #media_architecture

---

## Day 61 — Capstone Khóa 4 — Ngày 2/10: Bộ Quét Thư Mục Media Tự Động (`ffprobe` + `mutagen` + Thumbnail PyAV)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự nhận diện phim/nhạc mới thêm vào ổ cứng, trích thông số codec, ảnh bìa album và ảnh đại diện phim.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 60 (Capstone Khóa 4 — Ngày 1/10: Thiết Kế Kiến Trúc `HomeStream Studio` (Server + Desktop + Web Mobile)): Thiết kế CSDL thư viện phim/nhạc, API streaming và phân chia module dùng chung giữa Desktop & Web.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Capstone Khóa 4 — Ngày 3/10: Máy Chủ Streaming `FastAPI` (HTTP 206 Range + HLS ABR + Signed Token) (Phục vụ phát trực tiếp MP4/FLAC qua HTTP Range và tự chuyển mã HLS cho tệp codec không hỗ trợ trên trình duyệt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `homestream/media_scanner.py` lập chỉ mục tự động thư mục đa phương tiện có phát hiện thay đổi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `homestream/media_scanner.py` lập chỉ mục tự động thư mục đa phương tiện có phát hiện thay đổi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự nhận diện phim/nhạc mới thêm vào ổ cứng, trích thông số codec, ảnh bìa album và ảnh đại
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 2/10: Bộ Quét Thư Mục Media Tự Động (`ffprobe` + `mutagen` + Thumbnail PyAV)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự nhận diện phim/nhạc mới thêm vào ổ cứng, trích thông số codec, ảnh bìa album và ảnh đại diện phim.
- Bài 2: Triển khai & kiểm chứng Module `homestream/media_scanner.py` lập chỉ mục tự động thư mục đa phương tiện có phát hiện thay đổi
- Sản phẩm đầu ra kiểm chứng: Module `homestream/media_scanner.py` lập chỉ mục tự động thư mục đa phương tiện có phát hiện thay đổi

**Tags:** #k4_apps_multimedia #day61 #capstone #media_scanner #ffprobe #mutagen

---

## Day 62 — Capstone Khóa 4 — Ngày 3/10: Máy Chủ Streaming `FastAPI` (HTTP 206 Range + HLS ABR + Signed Token)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phục vụ phát trực tiếp MP4/FLAC qua HTTP Range và tự chuyển mã HLS cho tệp codec không hỗ trợ trên trình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 60 (Capstone Khóa 4 — Ngày 1/10: Thiết Kế Kiến Trúc `HomeStream Studio` (Server + Desktop + Web Mobile)): Thiết kế CSDL thư viện phim/nhạc, API streaming và phân chia module dùng chung giữa Desktop & Web.; Day 61 (Capstone Khóa 4 — Ngày 2/10: Bộ Quét Thư Mục Media Tự Động (`ffprobe` + `mutagen` + Thumbnail PyAV)): Tự nhận diện phim/nhạc mới thêm vào ổ cứng, trích thông số codec, ảnh bìa album và ảnh đại diện phim
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Capstone Khóa 4 — Ngày 4/10: Ứng Dụng Desktop `PySide6` — Giao Diện Thư Viện Phim & Nhạc 60fps (Dựng giao diện poster phim + danh sách nhạc ảo hóa (Model/View) có tìm kiếm, lọc thể loại và chế độ tối.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Server `homestream/server.py` phát mượt video/nhạc lên trình duyệt máy tính & điện thoại trong mạng LAN
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Server `homestream/server.py` phát mượt video/nhạc lên trình duyệt máy tính & điện thoại trong mạng LAN; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phục vụ phát trực tiếp MP4/FLAC qua HTTP Range và tự chuyển mã HLS cho tệp codec không hỗ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 3/10: Máy Chủ Streaming `FastAPI` (HTTP 206 Range + HLS ABR + Signed Token)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phục vụ phát trực tiếp MP4/FLAC qua HTTP Range và tự chuyển mã HLS cho tệp codec không hỗ trợ trên trình duyệt.
- Bài 2: Triển khai & kiểm chứng Server `homestream/server.py` phát mượt video/nhạc lên trình duyệt máy tính & điện thoại trong mạng LAN
- Sản phẩm đầu ra kiểm chứng: Server `homestream/server.py` phát mượt video/nhạc lên trình duyệt máy tính & điện thoại trong mạng LAN

**Tags:** #k4_apps_multimedia #day62 #capstone #hls #range_server

---

## Day 63 — Capstone Khóa 4 — Ngày 4/10: Ứng Dụng Desktop `PySide6` — Giao Diện Thư Viện Phim & Nhạc 60fps
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dựng giao diện poster phim + danh sách nhạc ảo hóa (Model/View) có tìm kiếm, lọc thể loại và chế độ tối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 60 (Capstone Khóa 4 — Ngày 1/10: Thiết Kế Kiến Trúc `HomeStream Studio` (Server + Desktop + Web Mobile)): Thiết kế CSDL thư viện phim/nhạc, API streaming và phân chia module dùng chung giữa Desktop & Web.; Day 61 (Capstone Khóa 4 — Ngày 2/10: Bộ Quét Thư Mục Media Tự Động (`ffprobe` + `mutagen` + Thumbnail PyAV)): Tự nhận diện phim/nhạc mới thêm vào ổ cứng, trích thông số codec, ảnh bìa album và ảnh đại diện phim; Day 62 (Capstone Khóa 4 — Ngày 3/10: Máy Chủ Streaming `FastAPI` (HTTP 206 Range + HLS ABR + Signed Token)): Phục vụ phát trực tiếp MP4/FLAC qua HTTP Range và tự chuyển mã HLS cho tệp codec không hỗ trợ trên t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Capstone Khóa 4 — Ngày 5/10: Tích Hợp Trình Phát Phim (`libmpv`/`VLC`) + Trình Nghe Nhạc (EQ + FFT + LRC) (Ghép trình xem phim tăng tốc phần cứng và trình nghe nhạc có phổ FFT + lời đồng bộ trong cùng 1 ứng dụng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Giao diện duyệt thư viện `homestream_desktop/` mượt mà, nạp ảnh bìa bất đồng bộ không giật lag
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Giao diện duyệt thư viện `homestream_desktop/` mượt mà, nạp ảnh bìa bất đồng bộ không giật lag; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dựng giao diện poster phim + danh sách nhạc ảo hóa (Model/View) có tìm kiếm, lọc thể loại
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 4/10: Ứng Dụng Desktop `PySide6` — Giao Diện Thư Viện Phim & Nhạc 60fps
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dựng giao diện poster phim + danh sách nhạc ảo hóa (Model/View) có tìm kiếm, lọc thể loại và chế độ tối.
- Bài 2: Triển khai & kiểm chứng Giao diện duyệt thư viện `homestream_desktop/` mượt mà, nạp ảnh bìa bất đồng bộ không giật lag
- Sản phẩm đầu ra kiểm chứng: Giao diện duyệt thư viện `homestream_desktop/` mượt mà, nạp ảnh bìa bất đồng bộ không giật lag

**Tags:** #k4_apps_multimedia #day63 #capstone #pyside6 #media_library_ui

---

## Day 64 — Capstone Khóa 4 — Ngày 5/10: Tích Hợp Trình Phát Phim (`libmpv`/`VLC`) + Trình Nghe Nhạc (EQ + FFT + LRC)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghép trình xem phim tăng tốc phần cứng và trình nghe nhạc có phổ FFT + lời đồng bộ trong cùng 1 ứng dụng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 60 (Capstone Khóa 4 — Ngày 1/10: Thiết Kế Kiến Trúc `HomeStream Studio` (Server + Desktop + Web Mobile)): Thiết kế CSDL thư viện phim/nhạc, API streaming và phân chia module dùng chung giữa Desktop & Web.; Day 61 (Capstone Khóa 4 — Ngày 2/10: Bộ Quét Thư Mục Media Tự Động (`ffprobe` + `mutagen` + Thumbnail PyAV)): Tự nhận diện phim/nhạc mới thêm vào ổ cứng, trích thông số codec, ảnh bìa album và ảnh đại diện phim; Day 62 (Capstone Khóa 4 — Ngày 3/10: Máy Chủ Streaming `FastAPI` (HTTP 206 Range + HLS ABR + Signed Token)): Phục vụ phát trực tiếp MP4/FLAC qua HTTP Range và tự chuyển mã HLS cho tệp codec không hỗ trợ trên t; Day 63 (Capstone Khóa 4 — Ngày 4/10: Ứng Dụng Desktop `PySide6` — Giao Diện Thư Viện Phim & Nhạc 60fps): Dựng giao diện poster phim + danh sách nhạc ảo hóa (Model/View) có tìm kiếm, lọc thể loại và chế độ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 65: Capstone Khóa 4 — Ngày 6/10: Tích Hợp Tự Tạo Phụ Đề AI Offline (`Whisper`) & Phụ Đề Song Ngữ (Bấm 1 nút trên phim chưa có sub để chạy worker nền tạo `.srt` tiếng Việt/Anh và hiển thị ngay lên màn hình.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phát hoàn chỉnh cả video HD và nhạc lossless ngay trong `HomeStream Desktop`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Phát hoàn chỉnh cả video HD và nhạc lossless ngay trong `HomeStream Desktop`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ghép trình xem phim tăng tốc phần cứng và trình nghe nhạc có phổ FFT + lời đồng bộ trong c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 5/10: Tích Hợp Trình Phát Phim (`libmpv`/`VLC`) + Trình Nghe Nhạc (EQ + FFT + LRC)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép trình xem phim tăng tốc phần cứng và trình nghe nhạc có phổ FFT + lời đồng bộ trong cùng 1 ứng dụng.
- Bài 2: Triển khai & kiểm chứng Phát hoàn chỉnh cả video HD và nhạc lossless ngay trong `HomeStream Desktop`
- Sản phẩm đầu ra kiểm chứng: Phát hoàn chỉnh cả video HD và nhạc lossless ngay trong `HomeStream Desktop`

**Tags:** #k4_apps_multimedia #day64 #capstone #video_player #music_player

---

## Day 65 — Capstone Khóa 4 — Ngày 6/10: Tích Hợp Tự Tạo Phụ Đề AI Offline (`Whisper`) & Phụ Đề Song Ngữ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bấm 1 nút trên phim chưa có sub để chạy worker nền tạo `.srt` tiếng Việt/Anh và hiển thị ngay lên màn hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Capstone Khóa 4 — Ngày 2/10: Bộ Quét Thư Mục Media Tự Động (`ffprobe` + `mutagen` + Thumbnail PyAV)): Tự nhận diện phim/nhạc mới thêm vào ổ cứng, trích thông số codec, ảnh bìa album và ảnh đại diện phim; Day 62 (Capstone Khóa 4 — Ngày 3/10: Máy Chủ Streaming `FastAPI` (HTTP 206 Range + HLS ABR + Signed Token)): Phục vụ phát trực tiếp MP4/FLAC qua HTTP Range và tự chuyển mã HLS cho tệp codec không hỗ trợ trên t; Day 63 (Capstone Khóa 4 — Ngày 4/10: Ứng Dụng Desktop `PySide6` — Giao Diện Thư Viện Phim & Nhạc 60fps): Dựng giao diện poster phim + danh sách nhạc ảo hóa (Model/View) có tìm kiếm, lọc thể loại và chế độ ; Day 64 (Capstone Khóa 4 — Ngày 5/10: Tích Hợp Trình Phát Phim (`libmpv`/`VLC`) + Trình Nghe Nhạc (EQ + FFT + LRC)): Ghép trình xem phim tăng tốc phần cứng và trình nghe nhạc có phổ FFT + lời đồng bộ trong cùng 1 ứng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 66: Capstone Khóa 4 — Ngày 7/10: Giao Diện Web/Mobile Responsive (`Flet` Hoặc HTML5+HTMX) + Watch-Party (Cho phép mở điện thoại trong cùng Wi-Fi để xem kho phim/nhạc và đồng bộ xem chung giữa 2 máy.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Luồng tạo phụ đề AI offline hoàn chỉnh có thanh tiến độ và chỉnh lệch thời gian ±ms
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Luồng tạo phụ đề AI offline hoàn chỉnh có thanh tiến độ và chỉnh lệch thời gian ±ms; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Bấm 1 nút trên phim chưa có sub để chạy worker nền tạo `.srt` tiếng Việt/Anh và hiển thị n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 6/10: Tích Hợp Tự Tạo Phụ Đề AI Offline (`Whisper`) & Phụ Đề Song Ngữ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bấm 1 nút trên phim chưa có sub để chạy worker nền tạo `.srt` tiếng Việt/Anh và hiển thị ngay lên màn hình.
- Bài 2: Triển khai & kiểm chứng Luồng tạo phụ đề AI offline hoàn chỉnh có thanh tiến độ và chỉnh lệch thời gian ±ms
- Sản phẩm đầu ra kiểm chứng: Luồng tạo phụ đề AI offline hoàn chỉnh có thanh tiến độ và chỉnh lệch thời gian ±ms

**Tags:** #k4_apps_multimedia #day65 #capstone #whisper #subtitles

---

## Day 66 — Capstone Khóa 4 — Ngày 7/10: Giao Diện Web/Mobile Responsive (`Flet` Hoặc HTML5+HTMX) + Watch-Party
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép mở điện thoại trong cùng Wi-Fi để xem kho phim/nhạc và đồng bộ xem chung giữa 2 máy.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 62 (Capstone Khóa 4 — Ngày 3/10: Máy Chủ Streaming `FastAPI` (HTTP 206 Range + HLS ABR + Signed Token)): Phục vụ phát trực tiếp MP4/FLAC qua HTTP Range và tự chuyển mã HLS cho tệp codec không hỗ trợ trên t; Day 63 (Capstone Khóa 4 — Ngày 4/10: Ứng Dụng Desktop `PySide6` — Giao Diện Thư Viện Phim & Nhạc 60fps): Dựng giao diện poster phim + danh sách nhạc ảo hóa (Model/View) có tìm kiếm, lọc thể loại và chế độ ; Day 64 (Capstone Khóa 4 — Ngày 5/10: Tích Hợp Trình Phát Phim (`libmpv`/`VLC`) + Trình Nghe Nhạc (EQ + FFT + LRC)): Ghép trình xem phim tăng tốc phần cứng và trình nghe nhạc có phổ FFT + lời đồng bộ trong cùng 1 ứng ; Day 65 (Capstone Khóa 4 — Ngày 6/10: Tích Hợp Tự Tạo Phụ Đề AI Offline (`Whisper`) & Phụ Đề Song Ngữ): Bấm 1 nút trên phim chưa có sub để chạy worker nền tạo `.srt` tiếng Việt/Anh và hiển thị ngay lên mà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 67: Capstone Khóa 4 — Ngày 8/10: Đồng Bộ Vị Trí Đang Xem Giữa Desktop & Điện Thoại + Playlist Thông Minh (Xem dở trên máy tính, mở điện thoại xem tiếp đúng giây đó nhờ lưu mốc thời gian tập trung qua API.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng web di động truy cập qua IP LAN hỗ trợ phát phim, nghe nhạc và phòng xem chung
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng web di động truy cập qua IP LAN hỗ trợ phát phim, nghe nhạc và phòng xem chung; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cho phép mở điện thoại trong cùng Wi-Fi để xem kho phim/nhạc và đồng bộ xem chung giữa 2 m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 7/10: Giao Diện Web/Mobile Responsive (`Flet` Hoặc HTML5+HTMX) + Watch-Party
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép mở điện thoại trong cùng Wi-Fi để xem kho phim/nhạc và đồng bộ xem chung giữa 2 máy.
- Bài 2: Triển khai & kiểm chứng Ứng dụng web di động truy cập qua IP LAN hỗ trợ phát phim, nghe nhạc và phòng xem chung
- Sản phẩm đầu ra kiểm chứng: Ứng dụng web di động truy cập qua IP LAN hỗ trợ phát phim, nghe nhạc và phòng xem chung

**Tags:** #k4_apps_multimedia #day66 #capstone #mobile_web #watch_party

---

## Day 67 — Capstone Khóa 4 — Ngày 8/10: Đồng Bộ Vị Trí Đang Xem Giữa Desktop & Điện Thoại + Playlist Thông Minh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xem dở trên máy tính, mở điện thoại xem tiếp đúng giây đó nhờ lưu mốc thời gian tập trung qua API.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 63 (Capstone Khóa 4 — Ngày 4/10: Ứng Dụng Desktop `PySide6` — Giao Diện Thư Viện Phim & Nhạc 60fps): Dựng giao diện poster phim + danh sách nhạc ảo hóa (Model/View) có tìm kiếm, lọc thể loại và chế độ ; Day 64 (Capstone Khóa 4 — Ngày 5/10: Tích Hợp Trình Phát Phim (`libmpv`/`VLC`) + Trình Nghe Nhạc (EQ + FFT + LRC)): Ghép trình xem phim tăng tốc phần cứng và trình nghe nhạc có phổ FFT + lời đồng bộ trong cùng 1 ứng ; Day 65 (Capstone Khóa 4 — Ngày 6/10: Tích Hợp Tự Tạo Phụ Đề AI Offline (`Whisper`) & Phụ Đề Song Ngữ): Bấm 1 nút trên phim chưa có sub để chạy worker nền tạo `.srt` tiếng Việt/Anh và hiển thị ngay lên mà; Day 66 (Capstone Khóa 4 — Ngày 7/10: Giao Diện Web/Mobile Responsive (`Flet` Hoặc HTML5+HTMX) + Watch-Party): Cho phép mở điện thoại trong cùng Wi-Fi để xem kho phim/nhạc và đồng bộ xem chung giữa 2 máy.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 68: Capstone Khóa 4 — Ngày 9/10: Kiểm Thử Toàn Diện (API Range, Subtitles, LRC, UI) & Tối Ưu RAM (Viết bộ test tự động kiểm tra HTTP 206, parse SRT/LRC, EQ và đo bộ nhớ khi chạy liên tục.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tính năng Continue Watching đồng bộ đa thiết bị kèm kiểm thử tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tính năng Continue Watching đồng bộ đa thiết bị kèm kiểm thử tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xem dở trên máy tính, mở điện thoại xem tiếp đúng giây đó nhờ lưu mốc thời gian tập trung
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 8/10: Đồng Bộ Vị Trí Đang Xem Giữa Desktop & Điện Thoại + Playlist Thông Minh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xem dở trên máy tính, mở điện thoại xem tiếp đúng giây đó nhờ lưu mốc thời gian tập trung qua API.
- Bài 2: Triển khai & kiểm chứng Tính năng Continue Watching đồng bộ đa thiết bị kèm kiểm thử tự động
- Sản phẩm đầu ra kiểm chứng: Tính năng Continue Watching đồng bộ đa thiết bị kèm kiểm thử tự động

**Tags:** #k4_apps_multimedia #day67 #capstone #cross_device_sync

---

## Day 68 — Capstone Khóa 4 — Ngày 9/10: Kiểm Thử Toàn Diện (API Range, Subtitles, LRC, UI) & Tối Ưu RAM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết bộ test tự động kiểm tra HTTP 206, parse SRT/LRC, EQ và đo bộ nhớ khi chạy liên tục.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 64 (Capstone Khóa 4 — Ngày 5/10: Tích Hợp Trình Phát Phim (`libmpv`/`VLC`) + Trình Nghe Nhạc (EQ + FFT + LRC)): Ghép trình xem phim tăng tốc phần cứng và trình nghe nhạc có phổ FFT + lời đồng bộ trong cùng 1 ứng ; Day 65 (Capstone Khóa 4 — Ngày 6/10: Tích Hợp Tự Tạo Phụ Đề AI Offline (`Whisper`) & Phụ Đề Song Ngữ): Bấm 1 nút trên phim chưa có sub để chạy worker nền tạo `.srt` tiếng Việt/Anh và hiển thị ngay lên mà; Day 66 (Capstone Khóa 4 — Ngày 7/10: Giao Diện Web/Mobile Responsive (`Flet` Hoặc HTML5+HTMX) + Watch-Party): Cho phép mở điện thoại trong cùng Wi-Fi để xem kho phim/nhạc và đồng bộ xem chung giữa 2 máy.; Day 67 (Capstone Khóa 4 — Ngày 8/10: Đồng Bộ Vị Trí Đang Xem Giữa Desktop & Điện Thoại + Playlist Thông Minh): Xem dở trên máy tính, mở điện thoại xem tiếp đúng giây đó nhờ lưu mốc thời gian tập trung qua API.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 69: Capstone Khóa 4 — Ngày 10/10: Đóng Gói Thành Ứng Dụng `.exe` Độc Lập & Tổng Kết Khóa 4 (Đóng gói `HomeStream Studio` bằng PyInstaller/Nuitka kèm hướng dẫn cài FFmpeg/MPV và hoàn tất Khóa 4.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test xanh toàn bộ + báo cáo đo CPU/RAM dưới ngưỡng mượt mà
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test xanh toàn bộ + báo cáo đo CPU/RAM dưới ngưỡng mượt mà; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết bộ test tự động kiểm tra HTTP 206, parse SRT/LRC, EQ và đo bộ nhớ khi chạy liên tục.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 9/10: Kiểm Thử Toàn Diện (API Range, Subtitles, LRC, UI) & Tối Ưu RAM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết bộ test tự động kiểm tra HTTP 206, parse SRT/LRC, EQ và đo bộ nhớ khi chạy liên tục.
- Bài 2: Triển khai & kiểm chứng Bộ test xanh toàn bộ + báo cáo đo CPU/RAM dưới ngưỡng mượt mà
- Sản phẩm đầu ra kiểm chứng: Bộ test xanh toàn bộ + báo cáo đo CPU/RAM dưới ngưỡng mượt mà

**Tags:** #k4_apps_multimedia #day68 #capstone #testing #performance

---

## Day 69 — Capstone Khóa 4 — Ngày 10/10: Đóng Gói Thành Ứng Dụng `.exe` Độc Lập & Tổng Kết Khóa 4
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video | Chương: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 | Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đóng gói `HomeStream Studio` bằng PyInstaller/Nuitka kèm hướng dẫn cài FFmpeg/MPV và hoàn tất Khóa 4.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 65 (Capstone Khóa 4 — Ngày 6/10: Tích Hợp Tự Tạo Phụ Đề AI Offline (`Whisper`) & Phụ Đề Song Ngữ): Bấm 1 nút trên phim chưa có sub để chạy worker nền tạo `.srt` tiếng Việt/Anh và hiển thị ngay lên mà; Day 66 (Capstone Khóa 4 — Ngày 7/10: Giao Diện Web/Mobile Responsive (`Flet` Hoặc HTML5+HTMX) + Watch-Party): Cho phép mở điện thoại trong cùng Wi-Fi để xem kho phim/nhạc và đồng bộ xem chung giữa 2 máy.; Day 67 (Capstone Khóa 4 — Ngày 8/10: Đồng Bộ Vị Trí Đang Xem Giữa Desktop & Điện Thoại + Playlist Thông Minh): Xem dở trên máy tính, mở điện thoại xem tiếp đúng giây đó nhờ lưu mốc thời gian tập trung qua API.; Day 68 (Capstone Khóa 4 — Ngày 9/10: Kiểm Thử Toàn Diện (API Range, Subtitles, LRC, UI) & Tối Ưu RAM): Viết bộ test tự động kiểm tra HTTP 206, parse SRT/LRC, EQ và đo bộ nhớ khi chạy liên tục.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản phát hành đóng gói hoàn chỉnh `HomeStreamStudio` sẵn sàng sử dụng hằng ngày tại nhà
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bản phát hành đóng gói hoàn chỉnh `HomeStreamStudio` sẵn sàng sử dụng hằng ngày tại nhà; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đóng gói `HomeStream Studio` bằng PyInstaller/Nuitka kèm hướng dẫn cài FFmpeg/MPV và hoàn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 4 — Ngày 10/10: Đóng Gói Thành Ứng Dụng `.exe` Độc Lập & Tổng Kết Khóa 4
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói `HomeStream Studio` bằng PyInstaller/Nuitka kèm hướng dẫn cài FFmpeg/MPV và hoàn tất Khóa 4.
- Bài 2: Triển khai & kiểm chứng Bản phát hành đóng gói hoàn chỉnh `HomeStreamStudio` sẵn sàng sử dụng hằng ngày tại nhà
- Sản phẩm đầu ra kiểm chứng: Bản phát hành đóng gói hoàn chỉnh `HomeStreamStudio` sẵn sàng sử dụng hằng ngày tại nhà

**Tags:** #k4_apps_multimedia #day69 #capstone #pyinstaller #release

---
