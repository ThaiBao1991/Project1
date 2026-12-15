# Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM

> **Mã khóa:** `k7_auto_iot_compiler` · **Tổng số ngày:** 58 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** k1_core_library
> **Mục tiêu:** Làm chủ các mảng ứng dụng cực mạnh của Python trong doanh nghiệp và kỹ thuật hệ thống: tự động hóa Office/PDF/OCR/RPA, thu thập dữ liệu Scrapy/Playwright, mạng cấp thấp & bảo mật phòng thủ OWASP, IoT an toàn (MicroPython/MQTT/ROS 2/LeRobot VLA), tự viết ngôn ngữ lập trình + Compiler/Stack VM từ 0 và Python WebAssembly (Pyodide/marimo).

> **Lưu ý phần cứng / môi trường:** 100% bài học IoT & Robotics có chế độ mô phỏng trên máy tính (Wokwi, Gazebo/2D Sim, Gym/MuJoCo) — không bắt buộc mua phần cứng ngay. | Cảnh báo an toàn: Mọi thực hành phần cứng vật lý chỉ dùng điện áp thấp DC 3.3V/5V (tuyệt đối không đấu nối điện lưới 220V); mọi bài bảo mật mạng 100% phòng thủ trên lab cục bộ.

# Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop

## Day 1 — Tự Động Hóa Tệp Tin Với `pathlib`, `shutil` & Giám Sát Thư Mục Thời Gian Thực (`watchdog`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Tự Động Hóa Tệp Tin, Excel Chuyên Sâu, Word/PowerPoint & PDF Chính Xác Từng Điểm Ảnh | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động phân loại tệp mới tải về theo quy tắc nội dung/đuôi mở rộng, khử trùng lặp bằng SHA-256 và ghi log hoàn tác.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Báo Cáo Excel Doanh Nghiệp Với `openpyxl` & `xlsxwriter`: Công Thức Động, Biểu Đồ, Định Dạng Có Điều Kiện (Tạo báo cáo nhiều sheet có gộp ô, viền, bảng màu chuẩn, công thức `SUMIFS/XLOOKUP` và tự co độ rộng cột.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ nền `smart_folder_watcher.py` giám sát thư mục tải xuống, gom tệp theo ngày/loại và chống ghi đè
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ nền `smart_folder_watcher.py` giám sát thư mục tải xuống, gom tệp theo ngày/loại và chống ghi đè; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự động phân loại tệp mới tải về theo quy tắc nội dung/đuôi mở rộng, khử trùng lặp bằng SH
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Động Hóa Tệp Tin Với `pathlib`, `shutil` & Giám Sát Thư Mục Thời Gian Thực (`watchdog`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động phân loại tệp mới tải về theo quy tắc nội dung/đuôi mở rộng, khử trùng lặp bằng SHA-256 và ghi log hoàn tác.
- Bài 2: Triển khai & kiểm chứng Dịch vụ nền `smart_folder_watcher.py` giám sát thư mục tải xuống, gom tệp theo ngày/loại và chống ghi đè
- Sản phẩm đầu ra kiểm chứng: Dịch vụ nền `smart_folder_watcher.py` giám sát thư mục tải xuống, gom tệp theo ngày/loại và chống ghi đè

**Tags:** #k7_auto_iot_compiler #day1 #watchdog #file_automation #pathlib

---

## Day 2 — Báo Cáo Excel Doanh Nghiệp Với `openpyxl` & `xlsxwriter`: Công Thức Động, Biểu Đồ, Định Dạng Có Điều Kiện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Tự Động Hóa Tệp Tin, Excel Chuyên Sâu, Word/PowerPoint & PDF Chính Xác Từng Điểm Ảnh | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo báo cáo nhiều sheet có gộp ô, viền, bảng màu chuẩn, công thức `SUMIFS/XLOOKUP` và tự co độ rộng cột.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Tự Động Hóa Tệp Tin Với `pathlib`, `shutil` & Giám Sát Thư Mục Thời Gian Thực (`watchdog`)): Tự động phân loại tệp mới tải về theo quy tắc nội dung/đuôi mở rộng, khử trùng lặp bằng SHA-256 và g
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Tự Động Sinh Hợp Đồng Word (`python-docx`) & Bản Trình Chiếu (`python-pptx`) Từ Dữ Liệu Mẫu (Điền tự động trường thông tin, bảng biểu và hình ảnh vào mẫu `.docx`/`.pptx` mà vẫn giữ nguyên font chữ và căn lề.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `kpi_excel_generator.py` tổng hợp 12 tệp doanh số CSV thành 1 báo cáo Excel có biểu đồ và cảnh báo màu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `kpi_excel_generator.py` tổng hợp 12 tệp doanh số CSV thành 1 báo cáo Excel có biểu đồ và cảnh báo màu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo báo cáo nhiều sheet có gộp ô, viền, bảng màu chuẩn, công thức `SUMIFS/XLOOKUP` và tự c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Báo Cáo Excel Doanh Nghiệp Với `openpyxl` & `xlsxwriter`: Công Thức Động, Biểu Đồ, Định Dạng Có Điều Kiện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo báo cáo nhiều sheet có gộp ô, viền, bảng màu chuẩn, công thức `SUMIFS/XLOOKUP` và tự co độ rộng cột.
- Bài 2: Triển khai & kiểm chứng Công cụ `kpi_excel_generator.py` tổng hợp 12 tệp doanh số CSV thành 1 báo cáo Excel có biểu đồ và cảnh báo màu
- Sản phẩm đầu ra kiểm chứng: Công cụ `kpi_excel_generator.py` tổng hợp 12 tệp doanh số CSV thành 1 báo cáo Excel có biểu đồ và cảnh báo màu

**Tags:** #k7_auto_iot_compiler #day2 #openpyxl #xlsxwriter #excel_automation

---

## Day 3 — Tự Động Sinh Hợp Đồng Word (`python-docx`) & Bản Trình Chiếu (`python-pptx`) Từ Dữ Liệu Mẫu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Tự Động Hóa Tệp Tin, Excel Chuyên Sâu, Word/PowerPoint & PDF Chính Xác Từng Điểm Ảnh | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Điền tự động trường thông tin, bảng biểu và hình ảnh vào mẫu `.docx`/`.pptx` mà vẫn giữ nguyên font chữ và căn lề.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Tự Động Hóa Tệp Tin Với `pathlib`, `shutil` & Giám Sát Thư Mục Thời Gian Thực (`watchdog`)): Tự động phân loại tệp mới tải về theo quy tắc nội dung/đuôi mở rộng, khử trùng lặp bằng SHA-256 và g; Day 2 (Báo Cáo Excel Doanh Nghiệp Với `openpyxl` & `xlsxwriter`: Công Thức Động, Biểu Đồ, Định Dạng Có Điều Kiện): Tạo báo cáo nhiều sheet có gộp ô, viền, bảng màu chuẩn, công thức `SUMIFS/XLOOKUP` và tự co độ rộng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Xử Lý PDF — Phần 1/2: Trích Văn Bản, Bảng Biểu, Ảnh & Tách/Ghép Hàng Loạt Với `PyMuPDF` (`fitz`) (Đọc chính xác bố cục nhiều cột không bị xáo chữ, tách trang theo mục lục và nén giảm dung lượng tệp PDF.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `doc_template_factory.py` xuất hàng loạt 50 phiếu báo giá Word và slide tổng kết PowerPoint từ JSON
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `doc_template_factory.py` xuất hàng loạt 50 phiếu báo giá Word và slide tổng kết PowerPoint từ JSON; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Điền tự động trường thông tin, bảng biểu và hình ảnh vào mẫu `.docx`/`.pptx` mà vẫn giữ ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Động Sinh Hợp Đồng Word (`python-docx`) & Bản Trình Chiếu (`python-pptx`) Từ Dữ Liệu Mẫu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Điền tự động trường thông tin, bảng biểu và hình ảnh vào mẫu `.docx`/`.pptx` mà vẫn giữ nguyên font chữ và căn lề.
- Bài 2: Triển khai & kiểm chứng Hệ thống `doc_template_factory.py` xuất hàng loạt 50 phiếu báo giá Word và slide tổng kết PowerPoint từ JSON
- Sản phẩm đầu ra kiểm chứng: Hệ thống `doc_template_factory.py` xuất hàng loạt 50 phiếu báo giá Word và slide tổng kết PowerPoint từ JSON

**Tags:** #k7_auto_iot_compiler #day3 #python_docx #python_pptx #document_generation

---

## Day 4 — Xử Lý PDF — Phần 1/2: Trích Văn Bản, Bảng Biểu, Ảnh & Tách/Ghép Hàng Loạt Với `PyMuPDF` (`fitz`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Tự Động Hóa Tệp Tin, Excel Chuyên Sâu, Word/PowerPoint & PDF Chính Xác Từng Điểm Ảnh | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc chính xác bố cục nhiều cột không bị xáo chữ, tách trang theo mục lục và nén giảm dung lượng tệp PDF.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Tự Động Hóa Tệp Tin Với `pathlib`, `shutil` & Giám Sát Thư Mục Thời Gian Thực (`watchdog`)): Tự động phân loại tệp mới tải về theo quy tắc nội dung/đuôi mở rộng, khử trùng lặp bằng SHA-256 và g; Day 2 (Báo Cáo Excel Doanh Nghiệp Với `openpyxl` & `xlsxwriter`: Công Thức Động, Biểu Đồ, Định Dạng Có Điều Kiện): Tạo báo cáo nhiều sheet có gộp ô, viền, bảng màu chuẩn, công thức `SUMIFS/XLOOKUP` và tự co độ rộng ; Day 3 (Tự Động Sinh Hợp Đồng Word (`python-docx`) & Bản Trình Chiếu (`python-pptx`) Từ Dữ Liệu Mẫu): Điền tự động trường thông tin, bảng biểu và hình ảnh vào mẫu `.docx`/`.pptx` mà vẫn giữ nguyên font 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Xử Lý PDF — Phần 2/2: Hệ Tọa Độ Vector (72 DPI Points) & Đóng Dấu/Chèn Chữ Ký Chính Xác Từng Pixel (Chuyển đổi chuẩn xác tọa độ khung hình GUI sang điểm vector PDF để đóng dấu/chữ ký/watermark không bị lệch khi in.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích `pdf_batch_processor.py` gộp hồ sơ, trích bảng sang CSV và đánh chỉ mục tìm kiếm trên 100 tệp PDF
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tiện ích `pdf_batch_processor.py` gộp hồ sơ, trích bảng sang CSV và đánh chỉ mục tìm kiếm trên 100 tệp PDF; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc chính xác bố cục nhiều cột không bị xáo chữ, tách trang theo mục lục và nén giảm dung
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xử Lý PDF — Phần 1/2: Trích Văn Bản, Bảng Biểu, Ảnh & Tách/Ghép Hàng Loạt Với `PyMuPDF` (`fitz`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc chính xác bố cục nhiều cột không bị xáo chữ, tách trang theo mục lục và nén giảm dung lượng tệp PDF.
- Bài 2: Triển khai & kiểm chứng Tiện ích `pdf_batch_processor.py` gộp hồ sơ, trích bảng sang CSV và đánh chỉ mục tìm kiếm trên 100 tệp PDF
- Sản phẩm đầu ra kiểm chứng: Tiện ích `pdf_batch_processor.py` gộp hồ sơ, trích bảng sang CSV và đánh chỉ mục tìm kiếm trên 100 tệp PDF

**Tags:** #k7_auto_iot_compiler #day4 #pymupdf #pdf_extraction #pdf_automation

---

## Day 5 — Xử Lý PDF — Phần 2/2: Hệ Tọa Độ Vector (72 DPI Points) & Đóng Dấu/Chèn Chữ Ký Chính Xác Từng Pixel
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Tự Động Hóa Tệp Tin, Excel Chuyên Sâu, Word/PowerPoint & PDF Chính Xác Từng Điểm Ảnh | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển đổi chuẩn xác tọa độ khung hình GUI sang điểm vector PDF để đóng dấu/chữ ký/watermark không bị lệch khi in.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Tự Động Hóa Tệp Tin Với `pathlib`, `shutil` & Giám Sát Thư Mục Thời Gian Thực (`watchdog`)): Tự động phân loại tệp mới tải về theo quy tắc nội dung/đuôi mở rộng, khử trùng lặp bằng SHA-256 và g; Day 2 (Báo Cáo Excel Doanh Nghiệp Với `openpyxl` & `xlsxwriter`: Công Thức Động, Biểu Đồ, Định Dạng Có Điều Kiện): Tạo báo cáo nhiều sheet có gộp ô, viền, bảng màu chuẩn, công thức `SUMIFS/XLOOKUP` và tự co độ rộng ; Day 3 (Tự Động Sinh Hợp Đồng Word (`python-docx`) & Bản Trình Chiếu (`python-pptx`) Từ Dữ Liệu Mẫu): Điền tự động trường thông tin, bảng biểu và hình ảnh vào mẫu `.docx`/`.pptx` mà vẫn giữ nguyên font ; Day 4 (Xử Lý PDF — Phần 1/2: Trích Văn Bản, Bảng Biểu, Ảnh & Tách/Ghép Hàng Loạt Với `PyMuPDF` (`fitz`)): Đọc chính xác bố cục nhiều cột không bị xáo chữ, tách trang theo mục lục và nén giảm dung lượng tệp 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Nhận Dạng Ký Tự Tiếng Việt (OCR) Trên Ảnh Scan/Hóa Đơn Với `PaddleOCR`/`Tesseract` & Trích Xuất Có Cấu Trúc (Tiền xử lý ảnh nghiêng/mờ bằng OpenCV, chạy OCR tiếng Việt có dấu và chuẩn hóa kết quả ra bảng JSON/Excel.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `pdf_stamp_toolkit.py` chèn con dấu/chữ ký chính xác theo tọa độ hộp giới hạn và kiểm chứng bằng ảnh render
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `pdf_stamp_toolkit.py` chèn con dấu/chữ ký chính xác theo tọa độ hộp giới hạn và kiểm chứng bằng ảnh render; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuyển đổi chuẩn xác tọa độ khung hình GUI sang điểm vector PDF để đóng dấu/chữ ký/waterma
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xử Lý PDF — Phần 2/2: Hệ Tọa Độ Vector (72 DPI Points) & Đóng Dấu/Chèn Chữ Ký Chính Xác Từng Pixel
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển đổi chuẩn xác tọa độ khung hình GUI sang điểm vector PDF để đóng dấu/chữ ký/watermark không bị lệch khi in.
- Bài 2: Triển khai & kiểm chứng Công cụ `pdf_stamp_toolkit.py` chèn con dấu/chữ ký chính xác theo tọa độ hộp giới hạn và kiểm chứng bằng ảnh render
- Sản phẩm đầu ra kiểm chứng: Công cụ `pdf_stamp_toolkit.py` chèn con dấu/chữ ký chính xác theo tọa độ hộp giới hạn và kiểm chứng bằng ảnh render

**Tags:** #k7_auto_iot_compiler #day5 #pdf_coordinates #pdf_stamping #fitz

---

## Day 6 — Nhận Dạng Ký Tự Tiếng Việt (OCR) Trên Ảnh Scan/Hóa Đơn Với `PaddleOCR`/`Tesseract` & Trích Xuất Có Cấu Trúc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Tự Động Hóa Tệp Tin, Excel Chuyên Sâu, Word/PowerPoint & PDF Chính Xác Từng Điểm Ảnh | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tiền xử lý ảnh nghiêng/mờ bằng OpenCV, chạy OCR tiếng Việt có dấu và chuẩn hóa kết quả ra bảng JSON/Excel.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 2 (Báo Cáo Excel Doanh Nghiệp Với `openpyxl` & `xlsxwriter`: Công Thức Động, Biểu Đồ, Định Dạng Có Điều Kiện): Tạo báo cáo nhiều sheet có gộp ô, viền, bảng màu chuẩn, công thức `SUMIFS/XLOOKUP` và tự co độ rộng ; Day 3 (Tự Động Sinh Hợp Đồng Word (`python-docx`) & Bản Trình Chiếu (`python-pptx`) Từ Dữ Liệu Mẫu): Điền tự động trường thông tin, bảng biểu và hình ảnh vào mẫu `.docx`/`.pptx` mà vẫn giữ nguyên font ; Day 4 (Xử Lý PDF — Phần 1/2: Trích Văn Bản, Bảng Biểu, Ảnh & Tách/Ghép Hàng Loạt Với `PyMuPDF` (`fitz`)): Đọc chính xác bố cục nhiều cột không bị xáo chữ, tách trang theo mục lục và nén giảm dung lượng tệp ; Day 5 (Xử Lý PDF — Phần 2/2: Hệ Tọa Độ Vector (72 DPI Points) & Đóng Dấu/Chèn Chữ Ký Chính Xác Từng Pixel): Chuyển đổi chuẩn xác tọa độ khung hình GUI sang điểm vector PDF để đóng dấu/chữ ký/watermark không b
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `invoice_ocr_extractor.py` đọc ảnh hóa đơn mẫu tiếng Việt, tách ngày/tổng tiền/mã số và kiểm tra tổng cộng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `invoice_ocr_extractor.py` đọc ảnh hóa đơn mẫu tiếng Việt, tách ngày/tổng tiền/mã số và kiểm tra tổng cộng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tiền xử lý ảnh nghiêng/mờ bằng OpenCV, chạy OCR tiếng Việt có dấu và chuẩn hóa kết quả ra
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nhận Dạng Ký Tự Tiếng Việt (OCR) Trên Ảnh Scan/Hóa Đơn Với `PaddleOCR`/`Tesseract` & Trích Xuất Có Cấu Trúc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tiền xử lý ảnh nghiêng/mờ bằng OpenCV, chạy OCR tiếng Việt có dấu và chuẩn hóa kết quả ra bảng JSON/Excel.
- Bài 2: Triển khai & kiểm chứng Pipeline `invoice_ocr_extractor.py` đọc ảnh hóa đơn mẫu tiếng Việt, tách ngày/tổng tiền/mã số và kiểm tra tổng cộng
- Sản phẩm đầu ra kiểm chứng: Pipeline `invoice_ocr_extractor.py` đọc ảnh hóa đơn mẫu tiếng Việt, tách ngày/tổng tiền/mã số và kiểm tra tổng cộng

**Tags:** #k7_auto_iot_compiler #day6 #ocr #paddleocr #invoice_parsing

---

## Day 7 — Tự Động Hóa Email (`smtplib`/`imaplib`) & Xây Bot `Telegram`/`Discord` Bất Đồng Bộ Gửi Báo Cáo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Bot Thông Báo, Tự Động Hóa GUI Desktop (RPA) & Lập Lịch Chạy Bền Bỉ | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc tệp đính kèm từ hộp thư theo bộ lọc an toàn, gửi báo cáo kèm biểu đồ và nhận lệnh điều khiển qua Bot Telegram.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: RPA Desktop Với `PyAutoGUI` & `pywinauto`: Điều Khiển Cửa Sổ, Nhận Diện Nút Ảnh & Chốt Dừng Khẩn Cấp (`FAILSAFE`) (Ưu tiên truy cập cây điều khiển UI Automation (`pywinauto`) ổn định hơn click tọa độ; luôn cài chốt dừng khi đưa chuột v)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bot `ops_notify_bot.py` hỗ trợ lệnh kiểm tra trạng thái hệ thống, gửi tệp báo cáo và giới hạn danh sách ID được phép
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bot `ops_notify_bot.py` hỗ trợ lệnh kiểm tra trạng thái hệ thống, gửi tệp báo cáo và giới hạn danh sách ID được phép; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc tệp đính kèm từ hộp thư theo bộ lọc an toàn, gửi báo cáo kèm biểu đồ và nhận lệnh điều
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Động Hóa Email (`smtplib`/`imaplib`) & Xây Bot `Telegram`/`Discord` Bất Đồng Bộ Gửi Báo Cáo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc tệp đính kèm từ hộp thư theo bộ lọc an toàn, gửi báo cáo kèm biểu đồ và nhận lệnh điều khiển qua Bot Telegram.
- Bài 2: Triển khai & kiểm chứng Bot `ops_notify_bot.py` hỗ trợ lệnh kiểm tra trạng thái hệ thống, gửi tệp báo cáo và giới hạn danh sách ID được phép
- Sản phẩm đầu ra kiểm chứng: Bot `ops_notify_bot.py` hỗ trợ lệnh kiểm tra trạng thái hệ thống, gửi tệp báo cáo và giới hạn danh sách ID được phép

**Tags:** #k7_auto_iot_compiler #day7 #telegram_bot #email_automation #imap

---

## Day 8 — RPA Desktop Với `PyAutoGUI` & `pywinauto`: Điều Khiển Cửa Sổ, Nhận Diện Nút Ảnh & Chốt Dừng Khẩn Cấp (`FAILSAFE`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Bot Thông Báo, Tự Động Hóa GUI Desktop (RPA) & Lập Lịch Chạy Bền Bỉ | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ưu tiên truy cập cây điều khiển UI Automation (`pywinauto`) ổn định hơn click tọa độ; luôn cài chốt dừng khi đưa chuột vào góc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Tự Động Hóa Email (`smtplib`/`imaplib`) & Xây Bot `Telegram`/`Discord` Bất Đồng Bộ Gửi Báo Cáo): Đọc tệp đính kèm từ hộp thư theo bộ lọc an toàn, gửi báo cáo kèm biểu đồ và nhận lệnh điều khiển qua
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Lập Lịch Tác Vụ Bền Bỉ (`APScheduler`, Windows Task Scheduler/`cron`), Khóa Chống Chạy Trùng & Cảnh Báo Lỗi (Ngăn hai tiến trình trùng lịch giẫm lên nhau bằng lockfile, thử lại với backoff và gửi thông báo ngay khi lỗi xảy ra.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `desktop_form_rpa.py` tự động nhập liệu vào ứng dụng Notepad/Calculator cục bộ kèm kiểm tra trạng thái cửa sổ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `desktop_form_rpa.py` tự động nhập liệu vào ứng dụng Notepad/Calculator cục bộ kèm kiểm tra trạng thái cửa sổ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ưu tiên truy cập cây điều khiển UI Automation (`pywinauto`) ổn định hơn click tọa độ; luôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: RPA Desktop Với `PyAutoGUI` & `pywinauto`: Điều Khiển Cửa Sổ, Nhận Diện Nút Ảnh & Chốt Dừng Khẩn Cấp (`FAILSAFE`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ưu tiên truy cập cây điều khiển UI Automation (`pywinauto`) ổn định hơn click tọa độ
- Bài 2: luôn cài chốt dừng khi đưa chuột vào góc.
- Sản phẩm đầu ra kiểm chứng: Script `desktop_form_rpa.py` tự động nhập liệu vào ứng dụng Notepad/Calculator cục bộ kèm kiểm tra trạng thái cửa sổ

**Tags:** #k7_auto_iot_compiler #day8 #rpa #pywinauto #pyautogui

---

## Day 9 — Lập Lịch Tác Vụ Bền Bỉ (`APScheduler`, Windows Task Scheduler/`cron`), Khóa Chống Chạy Trùng & Cảnh Báo Lỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Bot Thông Báo, Tự Động Hóa GUI Desktop (RPA) & Lập Lịch Chạy Bền Bỉ | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn hai tiến trình trùng lịch giẫm lên nhau bằng lockfile, thử lại với backoff và gửi thông báo ngay khi lỗi xảy ra.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Tự Động Hóa Email (`smtplib`/`imaplib`) & Xây Bot `Telegram`/`Discord` Bất Đồng Bộ Gửi Báo Cáo): Đọc tệp đính kèm từ hộp thư theo bộ lọc an toàn, gửi báo cáo kèm biểu đồ và nhận lệnh điều khiển qua; Day 8 (RPA Desktop Với `PyAutoGUI` & `pywinauto`: Điều Khiển Cửa Sổ, Nhận Diện Nút Ảnh & Chốt Dừng Khẩn Cấp (`FAILSAFE`)): Ưu tiên truy cập cây điều khiển UI Automation (`pywinauto`) ổn định hơn click tọa độ; luôn cài chốt 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Ôn Tập Tích Lũy Chương 1: Thiết Kế Dây Chuyền Tự Động Hóa Văn Phòng Không Vỡ Khi Dữ Liệu Lạ (Tổng hợp kỹ thuật xử lý encoding tiếng Việt, tọa độ PDF, OCR và chống lỗi RPA qua 15 tình huống kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung `resilient_job_runner.py` chạy tác vụ định kỳ, ghi nhật ký xoay vòng và tự phục hồi sau mất mạng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Khung `resilient_job_runner.py` chạy tác vụ định kỳ, ghi nhật ký xoay vòng và tự phục hồi sau mất mạng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn hai tiến trình trùng lịch giẫm lên nhau bằng lockfile, thử lại với backoff và gửi thô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lập Lịch Tác Vụ Bền Bỉ (`APScheduler`, Windows Task Scheduler/`cron`), Khóa Chống Chạy Trùng & Cảnh Báo Lỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn hai tiến trình trùng lịch giẫm lên nhau bằng lockfile, thử lại với backoff và gửi thông báo ngay khi lỗi xảy ra.
- Bài 2: Triển khai & kiểm chứng Khung `resilient_job_runner.py` chạy tác vụ định kỳ, ghi nhật ký xoay vòng và tự phục hồi sau mất mạng
- Sản phẩm đầu ra kiểm chứng: Khung `resilient_job_runner.py` chạy tác vụ định kỳ, ghi nhật ký xoay vòng và tự phục hồi sau mất mạng

**Tags:** #k7_auto_iot_compiler #day9 #apscheduler #cron #job_resilience

---

## Day 10 — Ôn Tập Tích Lũy Chương 1: Thiết Kế Dây Chuyền Tự Động Hóa Văn Phòng Không Vỡ Khi Dữ Liệu Lạ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop | Unit: Bot Thông Báo, Tự Động Hóa GUI Desktop (RPA) & Lập Lịch Chạy Bền Bỉ | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp kỹ thuật xử lý encoding tiếng Việt, tọa độ PDF, OCR và chống lỗi RPA qua 15 tình huống kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Tự Động Hóa Email (`smtplib`/`imaplib`) & Xây Bot `Telegram`/`Discord` Bất Đồng Bộ Gửi Báo Cáo): Đọc tệp đính kèm từ hộp thư theo bộ lọc an toàn, gửi báo cáo kèm biểu đồ và nhận lệnh điều khiển qua; Day 8 (RPA Desktop Với `PyAutoGUI` & `pywinauto`: Điều Khiển Cửa Sổ, Nhận Diện Nút Ảnh & Chốt Dừng Khẩn Cấp (`FAILSAFE`)): Ưu tiên truy cập cây điều khiển UI Automation (`pywinauto`) ổn định hơn click tọa độ; luôn cài chốt ; Day 9 (Lập Lịch Tác Vụ Bền Bỉ (`APScheduler`, Windows Task Scheduler/`cron`), Khóa Chống Chạy Trùng & Cảnh Báo Lỗi): Ngăn hai tiến trình trùng lịch giẫm lên nhau bằng lockfile, thử lại với backoff và gửi thông báo nga
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Checklist triển khai bot tự động hóa nội bộ + kiểm thử end-to-end dây chuyền đọc hóa đơn → xuất Excel
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Checklist triển khai bot tự động hóa nội bộ + kiểm thử end-to-end dây chuyền đọc hóa đơn → xuất Excel; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp kỹ thuật xử lý encoding tiếng Việt, tọa độ PDF, OCR và chống lỗi RPA qua 15 tình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Thiết Kế Dây Chuyền Tự Động Hóa Văn Phòng Không Vỡ Khi Dữ Liệu Lạ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp kỹ thuật xử lý encoding tiếng Việt, tọa độ PDF, OCR và chống lỗi RPA qua 15 tình huống kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Checklist triển khai bot tự động hóa nội bộ + kiểm thử end-to-end dây chuyền đọc hóa đơn → xuất Excel
- Sản phẩm đầu ra kiểm chứng: Checklist triển khai bot tự động hóa nội bộ + kiểm thử end-to-end dây chuyền đọc hóa đơn → xuất Excel

**Tags:** #k7_auto_iot_compiler #day10 #review #office_automation #rpa

---

# Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`)

## Day 11 — Phân Tích Trang Web Tĩnh Với `httpx`, `BeautifulSoup4` & `selectolax`: CSS Selector, XPath & Làm Sạch HTML
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) | Unit: Phân Tích HTML Siêu Nhanh & Framework `Scrapy` Quy Mô Lớn | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh tốc độ phân tích cây DOM cực nhanh của `selectolax` vs BS4; chuẩn hóa giá tiền, ngày tháng và Unicode.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Nguyên Tắc Thu Thập Dữ Liệu Hợp Pháp: `robots.txt`, Giới Hạn Tốc Độ (`Rate Limiting`), `ETag` & Cache Cục Bộ (Đọc `urllib.robotparser`, đặt User-Agent minh bạch, lưu đệm phản hồi HTTP để không gửi lại yêu cầu thừa lên máy chủ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ thu thập `catalog_html_parser.py` phân tích bộ trang HTML mẫu cục bộ xuất bảng CSV/Parquet chuẩn hóa
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ thu thập `catalog_html_parser.py` phân tích bộ trang HTML mẫu cục bộ xuất bảng CSV/Parquet chuẩn hóa; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh tốc độ phân tích cây DOM cực nhanh của `selectolax` vs BS4; chuẩn hóa giá tiền, ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phân Tích Trang Web Tĩnh Với `httpx`, `BeautifulSoup4` & `selectolax`: CSS Selector, XPath & Làm Sạch HTML
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh tốc độ phân tích cây DOM cực nhanh của `selectolax` vs BS4
- Bài 2: chuẩn hóa giá tiền, ngày tháng và Unicode.
- Sản phẩm đầu ra kiểm chứng: Bộ thu thập `catalog_html_parser.py` phân tích bộ trang HTML mẫu cục bộ xuất bảng CSV/Parquet chuẩn hóa

**Tags:** #k7_auto_iot_compiler #day11 #beautifulsoup4 #selectolax #html_parsing

---

## Day 12 — Nguyên Tắc Thu Thập Dữ Liệu Hợp Pháp: `robots.txt`, Giới Hạn Tốc Độ (`Rate Limiting`), `ETag` & Cache Cục Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) | Unit: Phân Tích HTML Siêu Nhanh & Framework `Scrapy` Quy Mô Lớn | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc `urllib.robotparser`, đặt User-Agent minh bạch, lưu đệm phản hồi HTTP để không gửi lại yêu cầu thừa lên máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (Phân Tích Trang Web Tĩnh Với `httpx`, `BeautifulSoup4` & `selectolax`: CSS Selector, XPath & Làm Sạch HTML): So sánh tốc độ phân tích cây DOM cực nhanh của `selectolax` vs BS4; chuẩn hóa giá tiền, ngày tháng v
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: `Scrapy` — Phần 1/2: Spider, `ItemLoader`, Pipeline Làm Sạch & Khử Trùng Lặp Tự Động (Tận dụng kiến trúc bất đồng bộ của Scrapy thu thập có kiểm soát nhiều danh mục song song và xuất định dạng JSONL.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `polite_http_fetcher.py` tự kiểm tra `robots.txt`, tôn trọng `Retry-After` và đệm SQLite tránh tải trùng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `polite_http_fetcher.py` tự kiểm tra `robots.txt`, tôn trọng `Retry-After` và đệm SQLite tránh tải trùng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc `urllib.robotparser`, đặt User-Agent minh bạch, lưu đệm phản hồi HTTP để không gửi lại
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nguyên Tắc Thu Thập Dữ Liệu Hợp Pháp: `robots.txt`, Giới Hạn Tốc Độ (`Rate Limiting`), `ETag` & Cache Cục Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc `urllib.robotparser`, đặt User-Agent minh bạch, lưu đệm phản hồi HTTP để không gửi lại yêu cầu thừa lên máy chủ.
- Bài 2: Triển khai & kiểm chứng Thư viện `polite_http_fetcher.py` tự kiểm tra `robots.txt`, tôn trọng `Retry-After` và đệm SQLite tránh tải trùng
- Sản phẩm đầu ra kiểm chứng: Thư viện `polite_http_fetcher.py` tự kiểm tra `robots.txt`, tôn trọng `Retry-After` và đệm SQLite tránh tải trùng

**Tags:** #k7_auto_iot_compiler #day12 #ethical_scraping #robots_txt #http_caching

---

## Day 13 — `Scrapy` — Phần 1/2: Spider, `ItemLoader`, Pipeline Làm Sạch & Khử Trùng Lặp Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) | Unit: Phân Tích HTML Siêu Nhanh & Framework `Scrapy` Quy Mô Lớn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tận dụng kiến trúc bất đồng bộ của Scrapy thu thập có kiểm soát nhiều danh mục song song và xuất định dạng JSONL.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (Phân Tích Trang Web Tĩnh Với `httpx`, `BeautifulSoup4` & `selectolax`: CSS Selector, XPath & Làm Sạch HTML): So sánh tốc độ phân tích cây DOM cực nhanh của `selectolax` vs BS4; chuẩn hóa giá tiền, ngày tháng v; Day 12 (Nguyên Tắc Thu Thập Dữ Liệu Hợp Pháp: `robots.txt`, Giới Hạn Tốc Độ (`Rate Limiting`), `ETag` & Cache Cục Bộ): Đọc `urllib.robotparser`, đặt User-Agent minh bạch, lưu đệm phản hồi HTTP để không gửi lại yêu cầu t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: `Scrapy` — Phần 2/2: Crawl Gia Tăng (`Delta Crawl`), Lưu Con Trỏ Tiếp Tục (`JOBDIR`) & Xuất Thẳng Parquet (Chỉ tải các bản ghi mới thay đổi so với lần chạy trước và tiếp tục chính xác điểm dừng nếu máy tắt giữa chừng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dự án `local_books_spider/` chạy thu thập trên máy chủ mô phỏng cục bộ với AutoThrottle và kiểm định schema
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dự án `local_books_spider/` chạy thu thập trên máy chủ mô phỏng cục bộ với AutoThrottle và kiểm định schema; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tận dụng kiến trúc bất đồng bộ của Scrapy thu thập có kiểm soát nhiều danh mục song song v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Scrapy` — Phần 1/2: Spider, `ItemLoader`, Pipeline Làm Sạch & Khử Trùng Lặp Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tận dụng kiến trúc bất đồng bộ của Scrapy thu thập có kiểm soát nhiều danh mục song song và xuất định dạng JSONL.
- Bài 2: Triển khai & kiểm chứng Dự án `local_books_spider/` chạy thu thập trên máy chủ mô phỏng cục bộ với AutoThrottle và kiểm định schema
- Sản phẩm đầu ra kiểm chứng: Dự án `local_books_spider/` chạy thu thập trên máy chủ mô phỏng cục bộ với AutoThrottle và kiểm định schema

**Tags:** #k7_auto_iot_compiler #day13 #scrapy #item_pipeline #autothrottle

---

## Day 14 — `Scrapy` — Phần 2/2: Crawl Gia Tăng (`Delta Crawl`), Lưu Con Trỏ Tiếp Tục (`JOBDIR`) & Xuất Thẳng Parquet
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) | Unit: Phân Tích HTML Siêu Nhanh & Framework `Scrapy` Quy Mô Lớn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chỉ tải các bản ghi mới thay đổi so với lần chạy trước và tiếp tục chính xác điểm dừng nếu máy tắt giữa chừng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (Phân Tích Trang Web Tĩnh Với `httpx`, `BeautifulSoup4` & `selectolax`: CSS Selector, XPath & Làm Sạch HTML): So sánh tốc độ phân tích cây DOM cực nhanh của `selectolax` vs BS4; chuẩn hóa giá tiền, ngày tháng v; Day 12 (Nguyên Tắc Thu Thập Dữ Liệu Hợp Pháp: `robots.txt`, Giới Hạn Tốc Độ (`Rate Limiting`), `ETag` & Cache Cục Bộ): Đọc `urllib.robotparser`, đặt User-Agent minh bạch, lưu đệm phản hồi HTTP để không gửi lại yêu cầu t; Day 13 (`Scrapy` — Phần 1/2: Spider, `ItemLoader`, Pipeline Làm Sạch & Khử Trùng Lặp Tự Động): Tận dụng kiến trúc bất đồng bộ của Scrapy thu thập có kiểm soát nhiều danh mục song song và xuất địn
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `delta_crawl_pipeline.py` theo dõi mã băm nội dung trang và chỉ xuất phần dữ liệu mới cập nhật
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `delta_crawl_pipeline.py` theo dõi mã băm nội dung trang và chỉ xuất phần dữ liệu mới cập nhật; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chỉ tải các bản ghi mới thay đổi so với lần chạy trước và tiếp tục chính xác điểm dừng nếu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Scrapy` — Phần 2/2: Crawl Gia Tăng (`Delta Crawl`), Lưu Con Trỏ Tiếp Tục (`JOBDIR`) & Xuất Thẳng Parquet
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ tải các bản ghi mới thay đổi so với lần chạy trước và tiếp tục chính xác điểm dừng nếu máy tắt giữa chừng.
- Bài 2: Triển khai & kiểm chứng Pipeline `delta_crawl_pipeline.py` theo dõi mã băm nội dung trang và chỉ xuất phần dữ liệu mới cập nhật
- Sản phẩm đầu ra kiểm chứng: Pipeline `delta_crawl_pipeline.py` theo dõi mã băm nội dung trang và chỉ xuất phần dữ liệu mới cập nhật

**Tags:** #k7_auto_iot_compiler #day14 #scrapy_jobdir #delta_crawl #jsonl_parquet

---

## Day 15 — `Playwright` — Phần 1/3: Tự Động Chờ (`Auto-Wait`), `Locator` Bền Vững Theo Vai Trò (`get_by_role`) & Chụp Ảnh/PDF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) | Unit: Tự Động Hóa Trình Duyệt Hiện Đại Với `Playwright` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh tuyệt đối `time.sleep` mong manh; dùng bộ định vị ngữ nghĩa chịu được thay đổi class CSS và xuất trang thành PDF.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: `Playwright` — Phần 2/3: Tái Sử Dụng Phiên (`storage_state`), Chặn Tài Nguyên Nặng & Bắt Thẳng JSON Từ Network (Chặn ảnh/font thừa để tăng tốc gấp 3x và đọc trực tiếp phản hồi XHR/Fetch JSON thay vì cào DOM dễ gãy.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kịch bản `pw_spa_automator.py` tương tác trang web SPA cục bộ (cuộn vô hạn, lọc, xuất hóa đơn PDF)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kịch bản `pw_spa_automator.py` tương tác trang web SPA cục bộ (cuộn vô hạn, lọc, xuất hóa đơn PDF); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh tuyệt đối `time.sleep` mong manh; dùng bộ định vị ngữ nghĩa chịu được thay đổi class
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Playwright` — Phần 1/3: Tự Động Chờ (`Auto-Wait`), `Locator` Bền Vững Theo Vai Trò (`get_by_role`) & Chụp Ảnh/PDF
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh tuyệt đối `time.sleep` mong manh
- Bài 2: dùng bộ định vị ngữ nghĩa chịu được thay đổi class CSS và xuất trang thành PDF.
- Sản phẩm đầu ra kiểm chứng: Kịch bản `pw_spa_automator.py` tương tác trang web SPA cục bộ (cuộn vô hạn, lọc, xuất hóa đơn PDF)

**Tags:** #k7_auto_iot_compiler #day15 #playwright #auto_wait #browser_automation

---

## Day 16 — `Playwright` — Phần 2/3: Tái Sử Dụng Phiên (`storage_state`), Chặn Tài Nguyên Nặng & Bắt Thẳng JSON Từ Network
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) | Unit: Tự Động Hóa Trình Duyệt Hiện Đại Với `Playwright` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chặn ảnh/font thừa để tăng tốc gấp 3x và đọc trực tiếp phản hồi XHR/Fetch JSON thay vì cào DOM dễ gãy.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (`Playwright` — Phần 1/3: Tự Động Chờ (`Auto-Wait`), `Locator` Bền Vững Theo Vai Trò (`get_by_role`) & Chụp Ảnh/PDF): Tránh tuyệt đối `time.sleep` mong manh; dùng bộ định vị ngữ nghĩa chịu được thay đổi class CSS và xu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: `Playwright` — Phần 3/3: Kiểm Thử Giao Diện E2E Với `pytest-playwright`, `Trace Viewer` & So Sánh Hình Ảnh (Tự động kiểm tra luồng đăng nhập/đặt hàng trên ứng dụng web của chính bạn và xem lại từng bước lỗi bằng Trace Viewer.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pw_network_sniffer.py` bắt dữ liệu JSON sạch từ API trang mẫu cục bộ và quản lý tải tệp tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pw_network_sniffer.py` bắt dữ liệu JSON sạch từ API trang mẫu cục bộ và quản lý tải tệp tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chặn ảnh/font thừa để tăng tốc gấp 3x và đọc trực tiếp phản hồi XHR/Fetch JSON thay vì cào
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Playwright` — Phần 2/3: Tái Sử Dụng Phiên (`storage_state`), Chặn Tài Nguyên Nặng & Bắt Thẳng JSON Từ Network
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chặn ảnh/font thừa để tăng tốc gấp 3x và đọc trực tiếp phản hồi XHR/Fetch JSON thay vì cào DOM dễ gãy.
- Bài 2: Triển khai & kiểm chứng Module `pw_network_sniffer.py` bắt dữ liệu JSON sạch từ API trang mẫu cục bộ và quản lý tải tệp tự động
- Sản phẩm đầu ra kiểm chứng: Module `pw_network_sniffer.py` bắt dữ liệu JSON sạch từ API trang mẫu cục bộ và quản lý tải tệp tự động

**Tags:** #k7_auto_iot_compiler #day16 #playwright_network #storage_state #xhr_capture

---

## Day 17 — `Playwright` — Phần 3/3: Kiểm Thử Giao Diện E2E Với `pytest-playwright`, `Trace Viewer` & So Sánh Hình Ảnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) | Unit: Tự Động Hóa Trình Duyệt Hiện Đại Với `Playwright` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động kiểm tra luồng đăng nhập/đặt hàng trên ứng dụng web của chính bạn và xem lại từng bước lỗi bằng Trace Viewer.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (`Playwright` — Phần 1/3: Tự Động Chờ (`Auto-Wait`), `Locator` Bền Vững Theo Vai Trò (`get_by_role`) & Chụp Ảnh/PDF): Tránh tuyệt đối `time.sleep` mong manh; dùng bộ định vị ngữ nghĩa chịu được thay đổi class CSS và xu; Day 16 (`Playwright` — Phần 2/3: Tái Sử Dụng Phiên (`storage_state`), Chặn Tài Nguyên Nặng & Bắt Thẳng JSON Từ Network): Chặn ảnh/font thừa để tăng tốc gấp 3x và đọc trực tiếp phản hồi XHR/Fetch JSON thay vì cào DOM dễ gã
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Ôn Tập Tích Lũy Chương 2: Chọn Đúng Công Cụ (`httpx` API vs `Scrapy` vs `Playwright`) (Hệ thống hóa chiến lược bảo trì scraper, kiểm thử bằng mock server cục bộ và 12 câu hỏi gỡ lỗi DOM/network kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test E2E `test_webapp_e2e.py` tự kiểm tra giao diện Offline Studio/FastAPI cục bộ trên cả desktop lẫn mobile viewport
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test E2E `test_webapp_e2e.py` tự kiểm tra giao diện Offline Studio/FastAPI cục bộ trên cả desktop lẫn mobile viewport; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự động kiểm tra luồng đăng nhập/đặt hàng trên ứng dụng web của chính bạn và xem lại từng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Playwright` — Phần 3/3: Kiểm Thử Giao Diện E2E Với `pytest-playwright`, `Trace Viewer` & So Sánh Hình Ảnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động kiểm tra luồng đăng nhập/đặt hàng trên ứng dụng web của chính bạn và xem lại từng bước lỗi bằng Trace Viewer.
- Bài 2: Triển khai & kiểm chứng Bộ test E2E `test_webapp_e2e.py` tự kiểm tra giao diện Offline Studio/FastAPI cục bộ trên cả desktop lẫn mobile viewport
- Sản phẩm đầu ra kiểm chứng: Bộ test E2E `test_webapp_e2e.py` tự kiểm tra giao diện Offline Studio/FastAPI cục bộ trên cả desktop lẫn mobile viewport

**Tags:** #k7_auto_iot_compiler #day17 #pytest_playwright #e2e_testing #trace_viewer

---

## Day 18 — Ôn Tập Tích Lũy Chương 2: Chọn Đúng Công Cụ (`httpx` API vs `Scrapy` vs `Playwright`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) | Unit: Tự Động Hóa Trình Duyệt Hiện Đại Với `Playwright` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa chiến lược bảo trì scraper, kiểm thử bằng mock server cục bộ và 12 câu hỏi gỡ lỗi DOM/network kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (`Playwright` — Phần 1/3: Tự Động Chờ (`Auto-Wait`), `Locator` Bền Vững Theo Vai Trò (`get_by_role`) & Chụp Ảnh/PDF): Tránh tuyệt đối `time.sleep` mong manh; dùng bộ định vị ngữ nghĩa chịu được thay đổi class CSS và xu; Day 16 (`Playwright` — Phần 2/3: Tái Sử Dụng Phiên (`storage_state`), Chặn Tài Nguyên Nặng & Bắt Thẳng JSON Từ Network): Chặn ảnh/font thừa để tăng tốc gấp 3x và đọc trực tiếp phản hồi XHR/Fetch JSON thay vì cào DOM dễ gã; Day 17 (`Playwright` — Phần 3/3: Kiểm Thử Giao Diện E2E Với `pytest-playwright`, `Trace Viewer` & So Sánh Hình Ảnh): Tự động kiểm tra luồng đăng nhập/đặt hàng trên ứng dụng web của chính bạn và xem lại từng bước lỗi b
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ Mock HTTP Server kiểm thử tự động đồng thời cả `selectolax`, `Scrapy` và `Playwright` không cần Internet
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ Mock HTTP Server kiểm thử tự động đồng thời cả `selectolax`, `Scrapy` và `Playwright` không cần Internet; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa chiến lược bảo trì scraper, kiểm thử bằng mock server cục bộ và 12 câu hỏi gỡ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Chọn Đúng Công Cụ (`httpx` API vs `Scrapy` vs `Playwright`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa chiến lược bảo trì scraper, kiểm thử bằng mock server cục bộ và 12 câu hỏi gỡ lỗi DOM/network kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Bộ Mock HTTP Server kiểm thử tự động đồng thời cả `selectolax`, `Scrapy` và `Playwright` không cần Internet
- Sản phẩm đầu ra kiểm chứng: Bộ Mock HTTP Server kiểm thử tự động đồng thời cả `selectolax`, `Scrapy` và `Playwright` không cần Internet

**Tags:** #k7_auto_iot_compiler #day18 #review #web_scraping #playwright

---

# Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ)

## Day 19 — Lập Trình `socket` TCP Từ Con Số 0: Giải Quyết Lỗi Dính/Cắt Gói (`Length-Prefixed Framing`) & Timeout
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) | Unit: Lập Trình Mạng Cấp Thấp (`socket`, `ssl`, `asyncio` Streams & `Scapy` Lab Cục Bộ) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu bản chất dòng byte TCP không có ranh giới tin nhắn; tự cài đặt bộ đóng khung độ dài 4 byte và đa kết nối `selectors`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Bảo Mật Kênh Truyền `TLS 1.3` Với Module `ssl` & Kiểm Tra Hạn Chứng Chỉ `X.509` (Tạo chứng chỉ tự ký thử nghiệm cục bộ, cấu hình xác thực hai chiều (mTLS) và viết công cụ cảnh báo chứng chỉ sắp hết hạn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `framed_tcp_chat.py` truyền tin nhắn/tệp tin ổn định qua TCP trên `127.0.0.1` không bao giờ vỡ khung
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `framed_tcp_chat.py` truyền tin nhắn/tệp tin ổn định qua TCP trên `127.0.0.1` không bao giờ vỡ khung; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu bản chất dòng byte TCP không có ranh giới tin nhắn; tự cài đặt bộ đóng khung độ dài 4
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lập Trình `socket` TCP Từ Con Số 0: Giải Quyết Lỗi Dính/Cắt Gói (`Length-Prefixed Framing`) & Timeout
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu bản chất dòng byte TCP không có ranh giới tin nhắn
- Bài 2: tự cài đặt bộ đóng khung độ dài 4 byte và đa kết nối `selectors`.
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `framed_tcp_chat.py` truyền tin nhắn/tệp tin ổn định qua TCP trên `127.0.0.1` không bao giờ vỡ khung

**Tags:** #k7_auto_iot_compiler #day19 #tcp_socket #packet_framing #networking

---

## Day 20 — Bảo Mật Kênh Truyền `TLS 1.3` Với Module `ssl` & Kiểm Tra Hạn Chứng Chỉ `X.509`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) | Unit: Lập Trình Mạng Cấp Thấp (`socket`, `ssl`, `asyncio` Streams & `Scapy` Lab Cục Bộ) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo chứng chỉ tự ký thử nghiệm cục bộ, cấu hình xác thực hai chiều (mTLS) và viết công cụ cảnh báo chứng chỉ sắp hết hạn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (Lập Trình `socket` TCP Từ Con Số 0: Giải Quyết Lỗi Dính/Cắt Gói (`Length-Prefixed Framing`) & Timeout): Hiểu bản chất dòng byte TCP không có ranh giới tin nhắn; tự cài đặt bộ đóng khung độ dài 4 byte và đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Xây Dựng Máy Chủ Proxy Ngược (`Reverse Proxy`) & Bộ Cân Bằng Tải Vòng Tròn Bằng `asyncio` Streams (Chuyển tiếp luồng TCP/HTTP tốc độ cao, kiểm tra sức khỏe (health check) máy chủ đích và tự động bỏ qua nút chết.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích `tls_cert_monitor.py` kiểm tra chuỗi chứng chỉ, thuật toán mã hóa và đếm ngày còn lại cho dịch vụ nội bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tiện ích `tls_cert_monitor.py` kiểm tra chuỗi chứng chỉ, thuật toán mã hóa và đếm ngày còn lại cho dịch vụ nội bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo chứng chỉ tự ký thử nghiệm cục bộ, cấu hình xác thực hai chiều (mTLS) và viết công cụ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bảo Mật Kênh Truyền `TLS 1.3` Với Module `ssl` & Kiểm Tra Hạn Chứng Chỉ `X.509`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo chứng chỉ tự ký thử nghiệm cục bộ, cấu hình xác thực hai chiều (mTLS) và viết công cụ cảnh báo chứng chỉ sắp hết hạn.
- Bài 2: Triển khai & kiểm chứng Tiện ích `tls_cert_monitor.py` kiểm tra chuỗi chứng chỉ, thuật toán mã hóa và đếm ngày còn lại cho dịch vụ nội bộ
- Sản phẩm đầu ra kiểm chứng: Tiện ích `tls_cert_monitor.py` kiểm tra chuỗi chứng chỉ, thuật toán mã hóa và đếm ngày còn lại cho dịch vụ nội bộ

**Tags:** #k7_auto_iot_compiler #day20 #tls #x509 #mtls #python_ssl

---

## Day 21 — Xây Dựng Máy Chủ Proxy Ngược (`Reverse Proxy`) & Bộ Cân Bằng Tải Vòng Tròn Bằng `asyncio` Streams
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) | Unit: Lập Trình Mạng Cấp Thấp (`socket`, `ssl`, `asyncio` Streams & `Scapy` Lab Cục Bộ) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển tiếp luồng TCP/HTTP tốc độ cao, kiểm tra sức khỏe (health check) máy chủ đích và tự động bỏ qua nút chết.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (Lập Trình `socket` TCP Từ Con Số 0: Giải Quyết Lỗi Dính/Cắt Gói (`Length-Prefixed Framing`) & Timeout): Hiểu bản chất dòng byte TCP không có ranh giới tin nhắn; tự cài đặt bộ đóng khung độ dài 4 byte và đ; Day 20 (Bảo Mật Kênh Truyền `TLS 1.3` Với Module `ssl` & Kiểm Tra Hạn Chứng Chỉ `X.509`): Tạo chứng chỉ tự ký thử nghiệm cục bộ, cấu hình xác thực hai chiều (mTLS) và viết công cụ cảnh báo c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Phân Tích Gói Tin Mạng Phòng Thủ Trên Tệp `.pcap` / Giao Diện Cục Bộ Với `Scapy` (Đọc và phân tích tầng Ethernet/IP/TCP/DNS từ tệp ghi lưu lượng `.pcap` mẫu để chẩn đoán lỗi rớt gói và bất thường DNS.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Proxy `mini_async_lb.py` cân bằng tải giữa 3 dịch vụ cục bộ kèm thống kê độ trễ và tự ngắt khi quá tải
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Proxy `mini_async_lb.py` cân bằng tải giữa 3 dịch vụ cục bộ kèm thống kê độ trễ và tự ngắt khi quá tải; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuyển tiếp luồng TCP/HTTP tốc độ cao, kiểm tra sức khỏe (health check) máy chủ đích và tự
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xây Dựng Máy Chủ Proxy Ngược (`Reverse Proxy`) & Bộ Cân Bằng Tải Vòng Tròn Bằng `asyncio` Streams
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển tiếp luồng TCP/HTTP tốc độ cao, kiểm tra sức khỏe (health check) máy chủ đích và tự động bỏ qua nút chết.
- Bài 2: Triển khai & kiểm chứng Proxy `mini_async_lb.py` cân bằng tải giữa 3 dịch vụ cục bộ kèm thống kê độ trễ và tự ngắt khi quá tải
- Sản phẩm đầu ra kiểm chứng: Proxy `mini_async_lb.py` cân bằng tải giữa 3 dịch vụ cục bộ kèm thống kê độ trễ và tự ngắt khi quá tải

**Tags:** #k7_auto_iot_compiler #day21 #reverse_proxy #load_balancer #asyncio_streams

---

## Day 22 — Phân Tích Gói Tin Mạng Phòng Thủ Trên Tệp `.pcap` / Giao Diện Cục Bộ Với `Scapy`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) | Unit: Lập Trình Mạng Cấp Thấp (`socket`, `ssl`, `asyncio` Streams & `Scapy` Lab Cục Bộ) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc và phân tích tầng Ethernet/IP/TCP/DNS từ tệp ghi lưu lượng `.pcap` mẫu để chẩn đoán lỗi rớt gói và bất thường DNS.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (Lập Trình `socket` TCP Từ Con Số 0: Giải Quyết Lỗi Dính/Cắt Gói (`Length-Prefixed Framing`) & Timeout): Hiểu bản chất dòng byte TCP không có ranh giới tin nhắn; tự cài đặt bộ đóng khung độ dài 4 byte và đ; Day 20 (Bảo Mật Kênh Truyền `TLS 1.3` Với Module `ssl` & Kiểm Tra Hạn Chứng Chỉ `X.509`): Tạo chứng chỉ tự ký thử nghiệm cục bộ, cấu hình xác thực hai chiều (mTLS) và viết công cụ cảnh báo c; Day 21 (Xây Dựng Máy Chủ Proxy Ngược (`Reverse Proxy`) & Bộ Cân Bằng Tải Vòng Tròn Bằng `asyncio` Streams): Chuyển tiếp luồng TCP/HTTP tốc độ cao, kiểm tra sức khỏe (health check) máy chủ đích và tự động bỏ q
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `pcap_forensic_viewer.py` đọc tệp `.pcap` cục bộ, thống kê kết nối, phát hiện retransmissions và xuất báo cáo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `pcap_forensic_viewer.py` đọc tệp `.pcap` cục bộ, thống kê kết nối, phát hiện retransmissions và xuất báo cáo; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc và phân tích tầng Ethernet/IP/TCP/DNS từ tệp ghi lưu lượng `.pcap` mẫu để chẩn đoán lỗ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phân Tích Gói Tin Mạng Phòng Thủ Trên Tệp `.pcap` / Giao Diện Cục Bộ Với `Scapy`
- **Cảnh báo / Lưu ý đặc thù:** 100% lab cục bộ / phân tích phòng thủ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc và phân tích tầng Ethernet/IP/TCP/DNS từ tệp ghi lưu lượng `.pcap` mẫu để chẩn đoán lỗi rớt gói và bất thường DNS.
- Bài 2: Triển khai & kiểm chứng Công cụ `pcap_forensic_viewer.py` đọc tệp `.pcap` cục bộ, thống kê kết nối, phát hiện retransmissions và xuất báo cáo
- Sản phẩm đầu ra kiểm chứng: Công cụ `pcap_forensic_viewer.py` đọc tệp `.pcap` cục bộ, thống kê kết nối, phát hiện retransmissions và xuất báo cáo

**Tags:** #k7_auto_iot_compiler #day22 #scapy #pcap_analysis #network_diagnostics

---

## Day 23 — Phòng Thủ `OWASP` Trong Python — Phần 1/2: Chặn SQL Injection, Command Injection (`subprocess` List) & SSRF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) | Unit: Lập Trình Phòng Thủ `OWASP Top 10`, Quản Lý Bí Mật & Giám Sát An Ninh (`SIEM` Mini) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh tuyệt đối `shell=True`, `eval`, ghép chuỗi SQL và chặn máy chủ gọi vào dải IP nội bộ `127.0.0.0/8`, `169.254.169.254`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Phòng Thủ `OWASP` Trong Python — Phần 2/2: Rủi Ro `pickle`/`yaml.load`, Chặn `Path Traversal` & Xác Thực Tệp Tải Lên (Dùng JSON/`safetensors` thay `pickle` cho dữ liệu không tin cậy, chuẩn hóa đường dẫn `Path.resolve()` kiểm tra nằm trong)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện phòng thủ `safe_url_sql_guards.py` kèm bộ unit test chứng minh chặn toàn bộ chuỗi đầu vào độc hại mẫu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện phòng thủ `safe_url_sql_guards.py` kèm bộ unit test chứng minh chặn toàn bộ chuỗi đầu vào độc hại mẫu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh tuyệt đối `shell=True`, `eval`, ghép chuỗi SQL và chặn máy chủ gọi vào dải IP nội bộ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phòng Thủ `OWASP` Trong Python — Phần 1/2: Chặn SQL Injection, Command Injection (`subprocess` List) & SSRF
- **Cảnh báo / Lưu ý đặc thù:** phòng thủ ứng dụng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh tuyệt đối `shell=True`, `eval`, ghép chuỗi SQL và chặn máy chủ gọi vào dải IP nội bộ `127.0.0.0/8`, `169.254.169.254`.
- Bài 2: Triển khai & kiểm chứng Thư viện phòng thủ `safe_url_sql_guards.py` kèm bộ unit test chứng minh chặn toàn bộ chuỗi đầu vào độc hại mẫu
- Sản phẩm đầu ra kiểm chứng: Thư viện phòng thủ `safe_url_sql_guards.py` kèm bộ unit test chứng minh chặn toàn bộ chuỗi đầu vào độc hại mẫu

**Tags:** #k7_auto_iot_compiler #day23 #owasp #ssrf_defense #secure_coding

---

## Day 24 — Phòng Thủ `OWASP` Trong Python — Phần 2/2: Rủi Ro `pickle`/`yaml.load`, Chặn `Path Traversal` & Xác Thực Tệp Tải Lên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) | Unit: Lập Trình Phòng Thủ `OWASP Top 10`, Quản Lý Bí Mật & Giám Sát An Ninh (`SIEM` Mini) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng JSON/`safetensors` thay `pickle` cho dữ liệu không tin cậy, chuẩn hóa đường dẫn `Path.resolve()` kiểm tra nằm trong thư mục gốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Phòng Thủ `OWASP` Trong Python — Phần 1/2: Chặn SQL Injection, Command Injection (`subprocess` List) & SSRF): Tránh tuyệt đối `shell=True`, `eval`, ghép chuỗi SQL và chặn máy chủ gọi vào dải IP nội bộ `127.0.0.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Quản Lý Bí Mật An Toàn, Quét Rò Rỉ API Key & Kiểm Tra Lỗ Hổng Chuỗi Cung Ứng (`pip-audit`, `bandit`, SBOM) (Tích hợp kiểm tra tĩnh `bandit`, rà CVE thư viện bằng `pip-audit` và chặn commit vô tình chứa khóa bí mật ngay trên máy.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `safe_upload_validator.py` kiểm tra magic bytes tệp, giới hạn dung lượng, chống giải nén Zip-Bomb và Path Traversal
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `safe_upload_validator.py` kiểm tra magic bytes tệp, giới hạn dung lượng, chống giải nén Zip-Bomb và Path Traversal; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng JSON/`safetensors` thay `pickle` cho dữ liệu không tin cậy, chuẩn hóa đường dẫn `Path
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phòng Thủ `OWASP` Trong Python — Phần 2/2: Rủi Ro `pickle`/`yaml.load`, Chặn `Path Traversal` & Xác Thực Tệp Tải Lên
- **Cảnh báo / Lưu ý đặc thù:** phòng thủ ứng dụng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng JSON/`safetensors` thay `pickle` cho dữ liệu không tin cậy, chuẩn hóa đường dẫn `Path.resolve()` kiểm tra nằm trong thư mục gốc.
- Bài 2: Triển khai & kiểm chứng Module `safe_upload_validator.py` kiểm tra magic bytes tệp, giới hạn dung lượng, chống giải nén Zip-Bomb và Path Traversal
- Sản phẩm đầu ra kiểm chứng: Module `safe_upload_validator.py` kiểm tra magic bytes tệp, giới hạn dung lượng, chống giải nén Zip-Bomb và Path Traversal

**Tags:** #k7_auto_iot_compiler #day24 #zip_bomb_defense #path_traversal #safe_deserialization

---

## Day 25 — Quản Lý Bí Mật An Toàn, Quét Rò Rỉ API Key & Kiểm Tra Lỗ Hổng Chuỗi Cung Ứng (`pip-audit`, `bandit`, SBOM)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) | Unit: Lập Trình Phòng Thủ `OWASP Top 10`, Quản Lý Bí Mật & Giám Sát An Ninh (`SIEM` Mini) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tích hợp kiểm tra tĩnh `bandit`, rà CVE thư viện bằng `pip-audit` và chặn commit vô tình chứa khóa bí mật ngay trên máy.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Phòng Thủ `OWASP` Trong Python — Phần 1/2: Chặn SQL Injection, Command Injection (`subprocess` List) & SSRF): Tránh tuyệt đối `shell=True`, `eval`, ghép chuỗi SQL và chặn máy chủ gọi vào dải IP nội bộ `127.0.0.; Day 24 (Phòng Thủ `OWASP` Trong Python — Phần 2/2: Rủi Ro `pickle`/`yaml.load`, Chặn `Path Traversal` & Xác Thực Tệp Tải Lên): Dùng JSON/`safetensors` thay `pickle` cho dữ liệu không tin cậy, chuẩn hóa đường dẫn `Path.resolve()
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Bộ Phân Tích Nhật Ký An Ninh (`Mini-SIEM`): Phát Hiện Đăng Nhập Bất Thường & Cảnh Báo Ngưỡng Tự Động (Phân tích nhật ký truy cập mẫu theo cửa sổ trượt thời gian để phát hiện lỗi đăng nhập tăng đột biến hoặc truy cập giờ lạ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline kiểm toán `security_gate_cli.py` quét mã nguồn, phát hiện khóa lộ và xuất danh mục thành phần phần mềm SBOM
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline kiểm toán `security_gate_cli.py` quét mã nguồn, phát hiện khóa lộ và xuất danh mục thành phần phần mềm SBOM; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tích hợp kiểm tra tĩnh `bandit`, rà CVE thư viện bằng `pip-audit` và chặn commit vô tình c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quản Lý Bí Mật An Toàn, Quét Rò Rỉ API Key & Kiểm Tra Lỗ Hổng Chuỗi Cung Ứng (`pip-audit`, `bandit`, SBOM)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp kiểm tra tĩnh `bandit`, rà CVE thư viện bằng `pip-audit` và chặn commit vô tình chứa khóa bí mật ngay trên máy.
- Bài 2: Triển khai & kiểm chứng Pipeline kiểm toán `security_gate_cli.py` quét mã nguồn, phát hiện khóa lộ và xuất danh mục thành phần phần mềm SBOM
- Sản phẩm đầu ra kiểm chứng: Pipeline kiểm toán `security_gate_cli.py` quét mã nguồn, phát hiện khóa lộ và xuất danh mục thành phần phần mềm SBOM

**Tags:** #k7_auto_iot_compiler #day25 #bandit #pip_audit #sbom #secrets_management

---

## Day 26 — Bộ Phân Tích Nhật Ký An Ninh (`Mini-SIEM`): Phát Hiện Đăng Nhập Bất Thường & Cảnh Báo Ngưỡng Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) | Unit: Lập Trình Phòng Thủ `OWASP Top 10`, Quản Lý Bí Mật & Giám Sát An Ninh (`SIEM` Mini) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tích nhật ký truy cập mẫu theo cửa sổ trượt thời gian để phát hiện lỗi đăng nhập tăng đột biến hoặc truy cập giờ lạ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Phòng Thủ `OWASP` Trong Python — Phần 1/2: Chặn SQL Injection, Command Injection (`subprocess` List) & SSRF): Tránh tuyệt đối `shell=True`, `eval`, ghép chuỗi SQL và chặn máy chủ gọi vào dải IP nội bộ `127.0.0.; Day 24 (Phòng Thủ `OWASP` Trong Python — Phần 2/2: Rủi Ro `pickle`/`yaml.load`, Chặn `Path Traversal` & Xác Thực Tệp Tải Lên): Dùng JSON/`safetensors` thay `pickle` cho dữ liệu không tin cậy, chuẩn hóa đường dẫn `Path.resolve(); Day 25 (Quản Lý Bí Mật An Toàn, Quét Rò Rỉ API Key & Kiểm Tra Lỗ Hổng Chuỗi Cung Ứng (`pip-audit`, `bandit`, SBOM)): Tích hợp kiểm tra tĩnh `bandit`, rà CVE thư viện bằng `pip-audit` và chặn commit vô tình chứa khóa b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Ôn Tập Tích Lũy Chương 3: Kiến Trúc Mạng Bền Vững & Checklist Bảo Mật Phòng Thủ Python (Rà soát 15 mẫu mã dễ lỗi phổ biến trong dự án Python thực tế và cách tái cấu trúc an toàn kèm đáp án chi tiết.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `mini_siem_detector.py` đọc tệp log chuẩn JSONL mẫu, tính điểm bất thường và phát báo cáo cảnh báo phòng thủ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `mini_siem_detector.py` đọc tệp log chuẩn JSONL mẫu, tính điểm bất thường và phát báo cáo cảnh báo phòng thủ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân tích nhật ký truy cập mẫu theo cửa sổ trượt thời gian để phát hiện lỗi đăng nhập tăng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bộ Phân Tích Nhật Ký An Ninh (`Mini-SIEM`): Phát Hiện Đăng Nhập Bất Thường & Cảnh Báo Ngưỡng Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích nhật ký truy cập mẫu theo cửa sổ trượt thời gian để phát hiện lỗi đăng nhập tăng đột biến hoặc truy cập giờ lạ.
- Bài 2: Triển khai & kiểm chứng Công cụ `mini_siem_detector.py` đọc tệp log chuẩn JSONL mẫu, tính điểm bất thường và phát báo cáo cảnh báo phòng thủ
- Sản phẩm đầu ra kiểm chứng: Công cụ `mini_siem_detector.py` đọc tệp log chuẩn JSONL mẫu, tính điểm bất thường và phát báo cáo cảnh báo phòng thủ

**Tags:** #k7_auto_iot_compiler #day26 #siem #log_analysis #anomaly_detection

---

## Day 27 — Ôn Tập Tích Lũy Chương 3: Kiến Trúc Mạng Bền Vững & Checklist Bảo Mật Phòng Thủ Python
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) | Unit: Lập Trình Phòng Thủ `OWASP Top 10`, Quản Lý Bí Mật & Giám Sát An Ninh (`SIEM` Mini) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Rà soát 15 mẫu mã dễ lỗi phổ biến trong dự án Python thực tế và cách tái cấu trúc an toàn kèm đáp án chi tiết.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Phòng Thủ `OWASP` Trong Python — Phần 1/2: Chặn SQL Injection, Command Injection (`subprocess` List) & SSRF): Tránh tuyệt đối `shell=True`, `eval`, ghép chuỗi SQL và chặn máy chủ gọi vào dải IP nội bộ `127.0.0.; Day 24 (Phòng Thủ `OWASP` Trong Python — Phần 2/2: Rủi Ro `pickle`/`yaml.load`, Chặn `Path Traversal` & Xác Thực Tệp Tải Lên): Dùng JSON/`safetensors` thay `pickle` cho dữ liệu không tin cậy, chuẩn hóa đường dẫn `Path.resolve(); Day 25 (Quản Lý Bí Mật An Toàn, Quét Rò Rỉ API Key & Kiểm Tra Lỗ Hổng Chuỗi Cung Ứng (`pip-audit`, `bandit`, SBOM)): Tích hợp kiểm tra tĩnh `bandit`, rà CVE thư viện bằng `pip-audit` và chặn commit vô tình chứa khóa b; Day 26 (Bộ Phân Tích Nhật Ký An Ninh (`Mini-SIEM`): Phát Hiện Đăng Nhập Bất Thường & Cảnh Báo Ngưỡng Tự Động): Phân tích nhật ký truy cập mẫu theo cửa sổ trượt thời gian để phát hiện lỗi đăng nhập tăng đột biến 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng đánh giá bảo mật 20 tiêu chí phòng thủ áp dụng kiểm định cho dịch vụ mạng viết trong Chương 3
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng đánh giá bảo mật 20 tiêu chí phòng thủ áp dụng kiểm định cho dịch vụ mạng viết trong Chương 3; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Rà soát 15 mẫu mã dễ lỗi phổ biến trong dự án Python thực tế và cách tái cấu trúc an toàn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiến Trúc Mạng Bền Vững & Checklist Bảo Mật Phòng Thủ Python
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát 15 mẫu mã dễ lỗi phổ biến trong dự án Python thực tế và cách tái cấu trúc an toàn kèm đáp án chi tiết.
- Bài 2: Triển khai & kiểm chứng Bảng đánh giá bảo mật 20 tiêu chí phòng thủ áp dụng kiểm định cho dịch vụ mạng viết trong Chương 3
- Sản phẩm đầu ra kiểm chứng: Bảng đánh giá bảo mật 20 tiêu chí phòng thủ áp dụng kiểm định cho dịch vụ mạng viết trong Chương 3

**Tags:** #k7_auto_iot_compiler #day27 #review #defensive_security #networking

---

# Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA)

## Day 28 — An Toàn Điện Áp Thấp (3.3V/5V), Chống Ngắn Mạch & Lập Trình `MicroPython` ESP32 (Có Giả Lập `Wokwi`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: IoT Thực Hành An Toàn Với `MicroPython` (ESP32 / Giả Lập Wokwi), `MQTT` & `Raspberry Pi` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tuân thủ nguyên tắc bảo vệ an toàn chỉ thao tác mạch DC 3.3V/5V (không đấu nối điện lưới 220V), tính điện trở hạn dòng LED và lập trình GPIO/PWM trên Wokwi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Giao Tiếp Bus `I2C` Trong `MicroPython`: Quét Địa Chỉ Thiết Bị, Đọc Cảm Biến Nhiệt-Ẩm & Màn Hình OLED (Hiểu dây xung nhịp/dữ liệu I2C (SDA/SCL), điện trở kéo lên và hiển thị thông số thời gian thực trên màn hình OLED SSD130)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mạch & mã `esp32_pwm_dimmer.py` chạy trực tiếp trên trình giả lập Wokwi hoặc bo ESP32 điều khiển LED/nút bấm chống dội
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mạch & mã `esp32_pwm_dimmer.py` chạy trực tiếp trên trình giả lập Wokwi hoặc bo ESP32 điều khiển LED/nút bấm chống dội; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tuân thủ nguyên tắc bảo vệ an toàn chỉ thao tác mạch DC 3.3V/5V (không đấu nối điện lưới 2
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: An Toàn Điện Áp Thấp (3.3V/5V), Chống Ngắn Mạch & Lập Trình `MicroPython` ESP32 (Có Giả Lập `Wokwi`)
- **Cảnh báo / Lưu ý đặc thù:** cảnh báo an toàn điện áp thấp 3.3V/5V, không đấu điện lưới
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tuân thủ nguyên tắc bảo vệ an toàn chỉ thao tác mạch DC 3.3V/5V (không đấu nối điện lưới 220V), tính điện trở hạn dòng LED và lập trình GPIO/PWM trên Wokwi.
- Bài 2: Triển khai & kiểm chứng Mạch & mã `esp32_pwm_dimmer.py` chạy trực tiếp trên trình giả lập Wokwi hoặc bo ESP32 điều khiển LED/nút bấm chống dội
- Sản phẩm đầu ra kiểm chứng: Mạch & mã `esp32_pwm_dimmer.py` chạy trực tiếp trên trình giả lập Wokwi hoặc bo ESP32 điều khiển LED/nút bấm chống dội

**Tags:** #k7_auto_iot_compiler #day28 #micropython #esp32 #low_voltage_safety #wokwi

---

## Day 29 — Giao Tiếp Bus `I2C` Trong `MicroPython`: Quét Địa Chỉ Thiết Bị, Đọc Cảm Biến Nhiệt-Ẩm & Màn Hình OLED
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: IoT Thực Hành An Toàn Với `MicroPython` (ESP32 / Giả Lập Wokwi), `MQTT` & `Raspberry Pi` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu dây xung nhịp/dữ liệu I2C (SDA/SCL), điện trở kéo lên và hiển thị thông số thời gian thực trên màn hình OLED SSD1306 mô phỏng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (An Toàn Điện Áp Thấp (3.3V/5V), Chống Ngắn Mạch & Lập Trình `MicroPython` ESP32 (Có Giả Lập `Wokwi`)): Tuân thủ nguyên tắc bảo vệ an toàn chỉ thao tác mạch DC 3.3V/5V (không đấu nối điện lưới 220V), tính
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Giao Tiếp Tốc Độ Cao `SPI`, Đọc Tín Hiệu Tương Tự `ADC` & Bộ Lọc Nhiễu Trung Bình Trượt/Kalman 1D (Đọc giá trị điện áp biến trở/cảm biến ánh sáng qua ADC 12-bit và lọc nhiễu mượt để điều khiển thiết bị chính xác.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Driver `i2c_oled_weather_mpy.py` đọc cảm biến môi trường qua I2C trên Wokwi và hiển thị đồ thị mini lên OLED
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Driver `i2c_oled_weather_mpy.py` đọc cảm biến môi trường qua I2C trên Wokwi và hiển thị đồ thị mini lên OLED; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu dây xung nhịp/dữ liệu I2C (SDA/SCL), điện trở kéo lên và hiển thị thông số thời gian
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Tiếp Bus `I2C` Trong `MicroPython`: Quét Địa Chỉ Thiết Bị, Đọc Cảm Biến Nhiệt-Ẩm & Màn Hình OLED
- **Cảnh báo / Lưu ý đặc thù:** an toàn điện áp thấp 3.3V, kiểm tra cực nguồn trước khi cấp điện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu dây xung nhịp/dữ liệu I2C (SDA/SCL), điện trở kéo lên và hiển thị thông số thời gian thực trên màn hình OLED SSD1306 mô phỏng.
- Bài 2: Triển khai & kiểm chứng Driver `i2c_oled_weather_mpy.py` đọc cảm biến môi trường qua I2C trên Wokwi và hiển thị đồ thị mini lên OLED
- Sản phẩm đầu ra kiểm chứng: Driver `i2c_oled_weather_mpy.py` đọc cảm biến môi trường qua I2C trên Wokwi và hiển thị đồ thị mini lên OLED

**Tags:** #k7_auto_iot_compiler #day29 #i2c #oled_ssd1306 #micropython

---

## Day 30 — Giao Tiếp Tốc Độ Cao `SPI`, Đọc Tín Hiệu Tương Tự `ADC` & Bộ Lọc Nhiễu Trung Bình Trượt/Kalman 1D
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: IoT Thực Hành An Toàn Với `MicroPython` (ESP32 / Giả Lập Wokwi), `MQTT` & `Raspberry Pi` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc giá trị điện áp biến trở/cảm biến ánh sáng qua ADC 12-bit và lọc nhiễu mượt để điều khiển thiết bị chính xác.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (An Toàn Điện Áp Thấp (3.3V/5V), Chống Ngắn Mạch & Lập Trình `MicroPython` ESP32 (Có Giả Lập `Wokwi`)): Tuân thủ nguyên tắc bảo vệ an toàn chỉ thao tác mạch DC 3.3V/5V (không đấu nối điện lưới 220V), tính; Day 29 (Giao Tiếp Bus `I2C` Trong `MicroPython`: Quét Địa Chỉ Thiết Bị, Đọc Cảm Biến Nhiệt-Ẩm & Màn Hình OLED): Hiểu dây xung nhịp/dữ liệu I2C (SDA/SCL), điện trở kéo lên và hiển thị thông số thời gian thực trên 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Giao Thức `MQTT` Cho Mạng IoT (`paho-mqtt` + Broker Cục Bộ): Topic, QoS 0/1/2, Retained & Last Will (Kết nối nhiều nút cảm biến gửi dữ liệu nhẹ qua mạng Wi-Fi nội bộ về máy chủ trung tâm có cảnh báo mất kết nối thiết bị.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `adc_kalman_filter_mpy.py` lọc nhiễu tín hiệu ADC mô phỏng và xuất đồ thị trước/sau lọc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `adc_kalman_filter_mpy.py` lọc nhiễu tín hiệu ADC mô phỏng và xuất đồ thị trước/sau lọc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc giá trị điện áp biến trở/cảm biến ánh sáng qua ADC 12-bit và lọc nhiễu mượt để điều kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Tiếp Tốc Độ Cao `SPI`, Đọc Tín Hiệu Tương Tự `ADC` & Bộ Lọc Nhiễu Trung Bình Trượt/Kalman 1D
- **Cảnh báo / Lưu ý đặc thù:** an toàn điện áp thấp 3.3V, không cấp quá ngưỡng chân ADC
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc giá trị điện áp biến trở/cảm biến ánh sáng qua ADC 12-bit và lọc nhiễu mượt để điều khiển thiết bị chính xác.
- Bài 2: Triển khai & kiểm chứng Module `adc_kalman_filter_mpy.py` lọc nhiễu tín hiệu ADC mô phỏng và xuất đồ thị trước/sau lọc
- Sản phẩm đầu ra kiểm chứng: Module `adc_kalman_filter_mpy.py` lọc nhiễu tín hiệu ADC mô phỏng và xuất đồ thị trước/sau lọc

**Tags:** #k7_auto_iot_compiler #day30 #spi #adc #kalman_1d #micropython

---

## Day 31 — Giao Thức `MQTT` Cho Mạng IoT (`paho-mqtt` + Broker Cục Bộ): Topic, QoS 0/1/2, Retained & Last Will
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: IoT Thực Hành An Toàn Với `MicroPython` (ESP32 / Giả Lập Wokwi), `MQTT` & `Raspberry Pi` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối nhiều nút cảm biến gửi dữ liệu nhẹ qua mạng Wi-Fi nội bộ về máy chủ trung tâm có cảnh báo mất kết nối thiết bị.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (An Toàn Điện Áp Thấp (3.3V/5V), Chống Ngắn Mạch & Lập Trình `MicroPython` ESP32 (Có Giả Lập `Wokwi`)): Tuân thủ nguyên tắc bảo vệ an toàn chỉ thao tác mạch DC 3.3V/5V (không đấu nối điện lưới 220V), tính; Day 29 (Giao Tiếp Bus `I2C` Trong `MicroPython`: Quét Địa Chỉ Thiết Bị, Đọc Cảm Biến Nhiệt-Ẩm & Màn Hình OLED): Hiểu dây xung nhịp/dữ liệu I2C (SDA/SCL), điện trở kéo lên và hiển thị thông số thời gian thực trên ; Day 30 (Giao Tiếp Tốc Độ Cao `SPI`, Đọc Tín Hiệu Tương Tự `ADC` & Bộ Lọc Nhiễu Trung Bình Trượt/Kalman 1D): Đọc giá trị điện áp biến trở/cảm biến ánh sáng qua ADC 12-bit và lọc nhiễu mượt để điều khiển thiết 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Quản Lý Đội Thiết Bị IoT: Trạng Thái `Device Shadow`, Cập Nhật Từ Xa `OTA` Có Kiểm Tra Chữ Ký & Tiết Kiệm Pin `Deep Sleep` (Xác minh gói firmware trước khi nạp bằng SHA-256/Ed25519 và cấu hình chế độ ngủ sâu kéo dài tuổi thọ pin cảm biến.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `local_iot_mqtt_hub.py` thu thập dữ liệu từ 3 nút cảm biến giả lập, lưu SQLite và cảnh báo khi vượt ngưỡng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `local_iot_mqtt_hub.py` thu thập dữ liệu từ 3 nút cảm biến giả lập, lưu SQLite và cảnh báo khi vượt ngưỡng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết nối nhiều nút cảm biến gửi dữ liệu nhẹ qua mạng Wi-Fi nội bộ về máy chủ trung tâm có c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Thức `MQTT` Cho Mạng IoT (`paho-mqtt` + Broker Cục Bộ): Topic, QoS 0/1/2, Retained & Last Will
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối nhiều nút cảm biến gửi dữ liệu nhẹ qua mạng Wi-Fi nội bộ về máy chủ trung tâm có cảnh báo mất kết nối thiết bị.
- Bài 2: Triển khai & kiểm chứng Hệ thống `local_iot_mqtt_hub.py` thu thập dữ liệu từ 3 nút cảm biến giả lập, lưu SQLite và cảnh báo khi vượt ngưỡng
- Sản phẩm đầu ra kiểm chứng: Hệ thống `local_iot_mqtt_hub.py` thu thập dữ liệu từ 3 nút cảm biến giả lập, lưu SQLite và cảnh báo khi vượt ngưỡng

**Tags:** #k7_auto_iot_compiler #day31 #mqtt #paho_mqtt #iot_telemetry

---

## Day 32 — Quản Lý Đội Thiết Bị IoT: Trạng Thái `Device Shadow`, Cập Nhật Từ Xa `OTA` Có Kiểm Tra Chữ Ký & Tiết Kiệm Pin `Deep Sleep`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: IoT Thực Hành An Toàn Với `MicroPython` (ESP32 / Giả Lập Wokwi), `MQTT` & `Raspberry Pi` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xác minh gói firmware trước khi nạp bằng SHA-256/Ed25519 và cấu hình chế độ ngủ sâu kéo dài tuổi thọ pin cảm biến.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (An Toàn Điện Áp Thấp (3.3V/5V), Chống Ngắn Mạch & Lập Trình `MicroPython` ESP32 (Có Giả Lập `Wokwi`)): Tuân thủ nguyên tắc bảo vệ an toàn chỉ thao tác mạch DC 3.3V/5V (không đấu nối điện lưới 220V), tính; Day 29 (Giao Tiếp Bus `I2C` Trong `MicroPython`: Quét Địa Chỉ Thiết Bị, Đọc Cảm Biến Nhiệt-Ẩm & Màn Hình OLED): Hiểu dây xung nhịp/dữ liệu I2C (SDA/SCL), điện trở kéo lên và hiển thị thông số thời gian thực trên ; Day 30 (Giao Tiếp Tốc Độ Cao `SPI`, Đọc Tín Hiệu Tương Tự `ADC` & Bộ Lọc Nhiễu Trung Bình Trượt/Kalman 1D): Đọc giá trị điện áp biến trở/cảm biến ánh sáng qua ADC 12-bit và lọc nhiễu mượt để điều khiển thiết ; Day 31 (Giao Thức `MQTT` Cho Mạng IoT (`paho-mqtt` + Broker Cục Bộ): Topic, QoS 0/1/2, Retained & Last Will): Kết nối nhiều nút cảm biến gửi dữ liệu nhẹ qua mạng Wi-Fi nội bộ về máy chủ trung tâm có cảnh báo mấ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Thị Giác Máy Tính Biên (Edge AI) Trên `Raspberry Pi` / Webcam PC Với `OpenCV` & `ONNX Runtime` (Chạy mô hình nhận diện vật thể nhẹ trên CPU ARM/PC đạt tốc độ thời gian thực, tối ưu khung hình và ghi cảnh báo chuyển đ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `iot_ota_manager.py` phát hành bản cập nhật có xác minh chữ ký cho 5 nút thiết bị giả lập
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `iot_ota_manager.py` phát hành bản cập nhật có xác minh chữ ký cho 5 nút thiết bị giả lập; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xác minh gói firmware trước khi nạp bằng SHA-256/Ed25519 và cấu hình chế độ ngủ sâu kéo dà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quản Lý Đội Thiết Bị IoT: Trạng Thái `Device Shadow`, Cập Nhật Từ Xa `OTA` Có Kiểm Tra Chữ Ký & Tiết Kiệm Pin `Deep Sleep`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh gói firmware trước khi nạp bằng SHA-256/Ed25519 và cấu hình chế độ ngủ sâu kéo dài tuổi thọ pin cảm biến.
- Bài 2: Triển khai & kiểm chứng Mô phỏng `iot_ota_manager.py` phát hành bản cập nhật có xác minh chữ ký cho 5 nút thiết bị giả lập
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `iot_ota_manager.py` phát hành bản cập nhật có xác minh chữ ký cho 5 nút thiết bị giả lập

**Tags:** #k7_auto_iot_compiler #day32 #iot_ota #device_shadow #deep_sleep

---

## Day 33 — Thị Giác Máy Tính Biên (Edge AI) Trên `Raspberry Pi` / Webcam PC Với `OpenCV` & `ONNX Runtime`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: IoT Thực Hành An Toàn Với `MicroPython` (ESP32 / Giả Lập Wokwi), `MQTT` & `Raspberry Pi` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy mô hình nhận diện vật thể nhẹ trên CPU ARM/PC đạt tốc độ thời gian thực, tối ưu khung hình và ghi cảnh báo chuyển động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Giao Tiếp Bus `I2C` Trong `MicroPython`: Quét Địa Chỉ Thiết Bị, Đọc Cảm Biến Nhiệt-Ẩm & Màn Hình OLED): Hiểu dây xung nhịp/dữ liệu I2C (SDA/SCL), điện trở kéo lên và hiển thị thông số thời gian thực trên ; Day 30 (Giao Tiếp Tốc Độ Cao `SPI`, Đọc Tín Hiệu Tương Tự `ADC` & Bộ Lọc Nhiễu Trung Bình Trượt/Kalman 1D): Đọc giá trị điện áp biến trở/cảm biến ánh sáng qua ADC 12-bit và lọc nhiễu mượt để điều khiển thiết ; Day 31 (Giao Thức `MQTT` Cho Mạng IoT (`paho-mqtt` + Broker Cục Bộ): Topic, QoS 0/1/2, Retained & Last Will): Kết nối nhiều nút cảm biến gửi dữ liệu nhẹ qua mạng Wi-Fi nội bộ về máy chủ trung tâm có cảnh báo mấ; Day 32 (Quản Lý Đội Thiết Bị IoT: Trạng Thái `Device Shadow`, Cập Nhật Từ Xa `OTA` Có Kiểm Tra Chữ Ký & Tiết Kiệm Pin `Deep Sleep`): Xác minh gói firmware trước khi nạp bằng SHA-256/Ed25519 và cấu hình chế độ ngủ sâu kéo dài tuổi thọ
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `edge_camera_detector.py` phát hiện chuyển động và đếm vật thể theo vùng ROI từ webcam hoặc tệp video cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `edge_camera_detector.py` phát hiện chuyển động và đếm vật thể theo vùng ROI từ webcam hoặc tệp video cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy mô hình nhận diện vật thể nhẹ trên CPU ARM/PC đạt tốc độ thời gian thực, tối ưu khung
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thị Giác Máy Tính Biên (Edge AI) Trên `Raspberry Pi` / Webcam PC Với `OpenCV` & `ONNX Runtime`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy mô hình nhận diện vật thể nhẹ trên CPU ARM/PC đạt tốc độ thời gian thực, tối ưu khung hình và ghi cảnh báo chuyển động.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `edge_camera_detector.py` phát hiện chuyển động và đếm vật thể theo vùng ROI từ webcam hoặc tệp video cục bộ
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `edge_camera_detector.py` phát hiện chuyển động và đếm vật thể theo vùng ROI từ webcam hoặc tệp video cục bộ

**Tags:** #k7_auto_iot_compiler #day33 #edge_ai #raspberry_pi #opencv_onnx

---

## Day 34 — `ROS 2` (`rclpy`) — Phần 1/3: Kiến Trúc DDS Phân Tán, `Node`, `Topic` Pub/Sub & Giả Lập Robot Không Cần Phần Cứng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: Robotics Hiện Đại: `ROS 2` (`rclpy`) & AI Điều Khiển Robot (`LeRobot` + VLA 2025–2026) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài đặt nút điều khiển và nút đọc trạng thái giao tiếp qua Topic có độ tin cậy QoS, kiểm chứng trên bộ giả lập 2D.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: `ROS 2` (`rclpy`) — Phần 2/3: `Service/Action`, Hệ Quy Chiếu `TF2` & Bộ Điều Khiển Vòng Kín PID (Hiểu cách chuyển đổi tọa độ giữa cảm biến và thân xe (TF2) và viết bộ điều khiển PID giữ robot bám đường mượt không lắc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói ROS 2 (hoặc mô phỏng tương thích API) `ros2_turtle_patrol.py` điều khiển robot chạy tuần tra theo đa giác khép kín
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói ROS 2 (hoặc mô phỏng tương thích API) `ros2_turtle_patrol.py` điều khiển robot chạy tuần tra theo đa giác khép kín; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài đặt nút điều khiển và nút đọc trạng thái giao tiếp qua Topic có độ tin cậy QoS, kiểm c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `ROS 2` (`rclpy`) — Phần 1/3: Kiến Trúc DDS Phân Tán, `Node`, `Topic` Pub/Sub & Giả Lập Robot Không Cần Phần Cứng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài đặt nút điều khiển và nút đọc trạng thái giao tiếp qua Topic có độ tin cậy QoS, kiểm chứng trên bộ giả lập 2D.
- Bài 2: Triển khai & kiểm chứng Gói ROS 2 (hoặc mô phỏng tương thích API) `ros2_turtle_patrol.py` điều khiển robot chạy tuần tra theo đa giác khép kín
- Sản phẩm đầu ra kiểm chứng: Gói ROS 2 (hoặc mô phỏng tương thích API) `ros2_turtle_patrol.py` điều khiển robot chạy tuần tra theo đa giác khép kín

**Tags:** #k7_auto_iot_compiler #day34 #ros2 #rclpy #robotics_pub_sub

---

## Day 35 — `ROS 2` (`rclpy`) — Phần 2/3: `Service/Action`, Hệ Quy Chiếu `TF2` & Bộ Điều Khiển Vòng Kín PID
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: Robotics Hiện Đại: `ROS 2` (`rclpy`) & AI Điều Khiển Robot (`LeRobot` + VLA 2025–2026) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách chuyển đổi tọa độ giữa cảm biến và thân xe (TF2) và viết bộ điều khiển PID giữ robot bám đường mượt không lắc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (`ROS 2` (`rclpy`) — Phần 1/3: Kiến Trúc DDS Phân Tán, `Node`, `Topic` Pub/Sub & Giả Lập Robot Không Cần Phần Cứng): Cài đặt nút điều khiển và nút đọc trạng thái giao tiếp qua Topic có độ tin cậy QoS, kiểm chứng trên 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: `ROS 2` (`rclpy`) — Phần 3/3: Cảm Biến Quét Tia `Lidar` 2D, Bản Đồ Lưới Chiếm Dụng & Lập Kế Hoạch `Nav2` (Chuyển dữ liệu tia quét khoảng cách giả lập thành bản đồ 2D phòng ốc và dẫn đường robot tránh vật cản động an toàn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ mô phỏng `pid_robot_controller.py` điều khiển robot vi sai bám quỹ đạo cong mượt và vẽ đồ thị sai số đáp ứng PID
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ mô phỏng `pid_robot_controller.py` điều khiển robot vi sai bám quỹ đạo cong mượt và vẽ đồ thị sai số đáp ứng PID; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách chuyển đổi tọa độ giữa cảm biến và thân xe (TF2) và viết bộ điều khiển PID giữ r
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `ROS 2` (`rclpy`) — Phần 2/3: `Service/Action`, Hệ Quy Chiếu `TF2` & Bộ Điều Khiển Vòng Kín PID
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách chuyển đổi tọa độ giữa cảm biến và thân xe (TF2) và viết bộ điều khiển PID giữ robot bám đường mượt không lắc.
- Bài 2: Triển khai & kiểm chứng Bộ mô phỏng `pid_robot_controller.py` điều khiển robot vi sai bám quỹ đạo cong mượt và vẽ đồ thị sai số đáp ứng PID
- Sản phẩm đầu ra kiểm chứng: Bộ mô phỏng `pid_robot_controller.py` điều khiển robot vi sai bám quỹ đạo cong mượt và vẽ đồ thị sai số đáp ứng PID

**Tags:** #k7_auto_iot_compiler #day35 #ros2_action #tf2 #pid_control

---

## Day 36 — `ROS 2` (`rclpy`) — Phần 3/3: Cảm Biến Quét Tia `Lidar` 2D, Bản Đồ Lưới Chiếm Dụng & Lập Kế Hoạch `Nav2`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: Robotics Hiện Đại: `ROS 2` (`rclpy`) & AI Điều Khiển Robot (`LeRobot` + VLA 2025–2026) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển dữ liệu tia quét khoảng cách giả lập thành bản đồ 2D phòng ốc và dẫn đường robot tránh vật cản động an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (`ROS 2` (`rclpy`) — Phần 1/3: Kiến Trúc DDS Phân Tán, `Node`, `Topic` Pub/Sub & Giả Lập Robot Không Cần Phần Cứng): Cài đặt nút điều khiển và nút đọc trạng thái giao tiếp qua Topic có độ tin cậy QoS, kiểm chứng trên ; Day 35 (`ROS 2` (`rclpy`) — Phần 2/3: `Service/Action`, Hệ Quy Chiếu `TF2` & Bộ Điều Khiển Vòng Kín PID): Hiểu cách chuyển đổi tọa độ giữa cảm biến và thân xe (TF2) và viết bộ điều khiển PID giữ robot bám đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Robotics AI 2025–2026 Với `LeRobot` (Hugging Face) — Phần 1/2: Dữ Liệu Quỹ Đạo, Giả Lập `Gym/MuJoCo` & `ACT/Diffusion Policy` (Hiểu cấu trúc tập dữ liệu `LeRobotDataset` (video + góc khớp + hành động) và cách robot học bắt chước thao tác gắp vật t)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `mini_lidar_slam_2d.py` dựng bản đồ phòng từ tia quét giả lập và dẫn đường robot tự tránh vật cản
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `mini_lidar_slam_2d.py` dựng bản đồ phòng từ tia quét giả lập và dẫn đường robot tự tránh vật cản; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuyển dữ liệu tia quét khoảng cách giả lập thành bản đồ 2D phòng ốc và dẫn đường robot tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `ROS 2` (`rclpy`) — Phần 3/3: Cảm Biến Quét Tia `Lidar` 2D, Bản Đồ Lưới Chiếm Dụng & Lập Kế Hoạch `Nav2`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển dữ liệu tia quét khoảng cách giả lập thành bản đồ 2D phòng ốc và dẫn đường robot tránh vật cản động an toàn.
- Bài 2: Triển khai & kiểm chứng Mô phỏng `mini_lidar_slam_2d.py` dựng bản đồ phòng từ tia quét giả lập và dẫn đường robot tự tránh vật cản
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `mini_lidar_slam_2d.py` dựng bản đồ phòng từ tia quét giả lập và dẫn đường robot tự tránh vật cản

**Tags:** #k7_auto_iot_compiler #day36 #lidar #occupancy_grid #slam #nav2

---

## Day 37 — Robotics AI 2025–2026 Với `LeRobot` (Hugging Face) — Phần 1/2: Dữ Liệu Quỹ Đạo, Giả Lập `Gym/MuJoCo` & `ACT/Diffusion Policy`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: Robotics Hiện Đại: `ROS 2` (`rclpy`) & AI Điều Khiển Robot (`LeRobot` + VLA 2025–2026) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cấu trúc tập dữ liệu `LeRobotDataset` (video + góc khớp + hành động) và cách robot học bắt chước thao tác gắp vật từ ví dụ người làm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (`ROS 2` (`rclpy`) — Phần 1/3: Kiến Trúc DDS Phân Tán, `Node`, `Topic` Pub/Sub & Giả Lập Robot Không Cần Phần Cứng): Cài đặt nút điều khiển và nút đọc trạng thái giao tiếp qua Topic có độ tin cậy QoS, kiểm chứng trên ; Day 35 (`ROS 2` (`rclpy`) — Phần 2/3: `Service/Action`, Hệ Quy Chiếu `TF2` & Bộ Điều Khiển Vòng Kín PID): Hiểu cách chuyển đổi tọa độ giữa cảm biến và thân xe (TF2) và viết bộ điều khiển PID giữ robot bám đ; Day 36 (`ROS 2` (`rclpy`) — Phần 3/3: Cảm Biến Quét Tia `Lidar` 2D, Bản Đồ Lưới Chiếm Dụng & Lập Kế Hoạch `Nav2`): Chuyển dữ liệu tia quét khoảng cách giả lập thành bản đồ 2D phòng ốc và dẫn đường robot tránh vật cả
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: `LeRobot` & `VLA` (Vision-Language-Action) — Phần 2/2: Kiến Trúc `SmolVLA`/`OpenVLA`, Ra Lệnh Ngôn Ngữ Tự Nhiên & Chốt An Toàn E-Stop (Hiểu cách nối mô hình Thị giác-Ngôn ngữ (VLM) với đầu dự đoán chuỗi hành động liên tục (Action Chunking) và giới hạn an )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Notebook/script `lerobot_sim_policy.py` tải tập mẫu cánh tay robot mô phỏng, trực quan quỹ đạo khớp và đánh giá chính sách điều khiển
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Notebook/script `lerobot_sim_policy.py` tải tập mẫu cánh tay robot mô phỏng, trực quan quỹ đạo khớp và đánh giá chính sách điều khiển; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cấu trúc tập dữ liệu `LeRobotDataset` (video + góc khớp + hành động) và cách robot họ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Robotics AI 2025–2026 Với `LeRobot` (Hugging Face) — Phần 1/2: Dữ Liệu Quỹ Đạo, Giả Lập `Gym/MuJoCo` & `ACT/Diffusion Policy`
- **Cảnh báo / Lưu ý đặc thù:** an toàn robot: luôn kiểm thử trên trình giả lập trước, cài giới hạn vận tốc và nút dừng khẩn cấp E-Stop
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cấu trúc tập dữ liệu `LeRobotDataset` (video + góc khớp + hành động) và cách robot học bắt chước thao tác gắp vật từ ví dụ người làm.
- Bài 2: Triển khai & kiểm chứng Notebook/script `lerobot_sim_policy.py` tải tập mẫu cánh tay robot mô phỏng, trực quan quỹ đạo khớp và đánh giá chính sách điều khiển
- Sản phẩm đầu ra kiểm chứng: Notebook/script `lerobot_sim_policy.py` tải tập mẫu cánh tay robot mô phỏng, trực quan quỹ đạo khớp và đánh giá chính sách điều khiển

**Tags:** #k7_auto_iot_compiler #day37 #lerobot #imitation_learning #diffusion_policy

---

## Day 38 — `LeRobot` & `VLA` (Vision-Language-Action) — Phần 2/2: Kiến Trúc `SmolVLA`/`OpenVLA`, Ra Lệnh Ngôn Ngữ Tự Nhiên & Chốt An Toàn E-Stop
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: Robotics Hiện Đại: `ROS 2` (`rclpy`) & AI Điều Khiển Robot (`LeRobot` + VLA 2025–2026) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách nối mô hình Thị giác-Ngôn ngữ (VLM) với đầu dự đoán chuỗi hành động liên tục (Action Chunking) và giới hạn an toàn không gian làm việc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (`ROS 2` (`rclpy`) — Phần 1/3: Kiến Trúc DDS Phân Tán, `Node`, `Topic` Pub/Sub & Giả Lập Robot Không Cần Phần Cứng): Cài đặt nút điều khiển và nút đọc trạng thái giao tiếp qua Topic có độ tin cậy QoS, kiểm chứng trên ; Day 35 (`ROS 2` (`rclpy`) — Phần 2/3: `Service/Action`, Hệ Quy Chiếu `TF2` & Bộ Điều Khiển Vòng Kín PID): Hiểu cách chuyển đổi tọa độ giữa cảm biến và thân xe (TF2) và viết bộ điều khiển PID giữ robot bám đ; Day 36 (`ROS 2` (`rclpy`) — Phần 3/3: Cảm Biến Quét Tia `Lidar` 2D, Bản Đồ Lưới Chiếm Dụng & Lập Kế Hoạch `Nav2`): Chuyển dữ liệu tia quét khoảng cách giả lập thành bản đồ 2D phòng ốc và dẫn đường robot tránh vật cả; Day 37 (Robotics AI 2025–2026 Với `LeRobot` (Hugging Face) — Phần 1/2: Dữ Liệu Quỹ Đạo, Giả Lập `Gym/MuJoCo` & `ACT/Diffusion Policy`): Hiểu cấu trúc tập dữ liệu `LeRobotDataset` (video + góc khớp + hành động) và cách robot học bắt chướ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Ôn Tập Tích Lũy Chương 4: Từ Cảm Biến 3.3V Đến Robot Tự Hành ROS 2 & VLA (Tổng hợp quy tắc an toàn điện/cơ khí, lựa chọn MicroPython vs Raspberry Pi vs ROS 2 và 15 câu hỏi tình huống kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `vla_action_guard.py` kiểm tra bộ lọc an toàn (giới hạn góc khớp, vận tốc tối đa, vùng cấm va chạm, dừng khẩn cấp) cho lệnh VLA
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `vla_action_guard.py` kiểm tra bộ lọc an toàn (giới hạn góc khớp, vận tốc tối đa, vùng cấm va chạm, dừng khẩn cấp) cho lệnh VLA; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách nối mô hình Thị giác-Ngôn ngữ (VLM) với đầu dự đoán chuỗi hành động liên tục (Ac
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `LeRobot` & `VLA` (Vision-Language-Action) — Phần 2/2: Kiến Trúc `SmolVLA`/`OpenVLA`, Ra Lệnh Ngôn Ngữ Tự Nhiên & Chốt An Toàn E-Stop
- **Cảnh báo / Lưu ý đặc thù:** an toàn robot: cảnh báo rủi ro cơ khí, bắt buộc có giới hạn vùng làm việc và nút E-Stop vật lý nếu triển khai thật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách nối mô hình Thị giác-Ngôn ngữ (VLM) với đầu dự đoán chuỗi hành động liên tục (Action Chunking) và giới hạn an toàn không gian làm việc.
- Bài 2: Triển khai & kiểm chứng Mô phỏng `vla_action_guard.py` kiểm tra bộ lọc an toàn (giới hạn góc khớp, vận tốc tối đa, vùng cấm va chạm, dừng khẩn cấp) cho lệnh VLA
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `vla_action_guard.py` kiểm tra bộ lọc an toàn (giới hạn góc khớp, vận tốc tối đa, vùng cấm va chạm, dừng khẩn cấp) cho lệnh VLA

**Tags:** #k7_auto_iot_compiler #day38 #vla_robotics #smolvla #action_chunking #robot_safety

---

## Day 39 — Ôn Tập Tích Lũy Chương 4: Từ Cảm Biến 3.3V Đến Robot Tự Hành ROS 2 & VLA
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) | Unit: Robotics Hiện Đại: `ROS 2` (`rclpy`) & AI Điều Khiển Robot (`LeRobot` + VLA 2025–2026) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp quy tắc an toàn điện/cơ khí, lựa chọn MicroPython vs Raspberry Pi vs ROS 2 và 15 câu hỏi tình huống kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (`ROS 2` (`rclpy`) — Phần 2/3: `Service/Action`, Hệ Quy Chiếu `TF2` & Bộ Điều Khiển Vòng Kín PID): Hiểu cách chuyển đổi tọa độ giữa cảm biến và thân xe (TF2) và viết bộ điều khiển PID giữ robot bám đ; Day 36 (`ROS 2` (`rclpy`) — Phần 3/3: Cảm Biến Quét Tia `Lidar` 2D, Bản Đồ Lưới Chiếm Dụng & Lập Kế Hoạch `Nav2`): Chuyển dữ liệu tia quét khoảng cách giả lập thành bản đồ 2D phòng ốc và dẫn đường robot tránh vật cả; Day 37 (Robotics AI 2025–2026 Với `LeRobot` (Hugging Face) — Phần 1/2: Dữ Liệu Quỹ Đạo, Giả Lập `Gym/MuJoCo` & `ACT/Diffusion Policy`): Hiểu cấu trúc tập dữ liệu `LeRobotDataset` (video + góc khớp + hành động) và cách robot học bắt chướ; Day 38 (`LeRobot` & `VLA` (Vision-Language-Action) — Phần 2/2: Kiến Trúc `SmolVLA`/`OpenVLA`, Ra Lệnh Ngôn Ngữ Tự Nhiên & Chốt An Toàn E-Stop): Hiểu cách nối mô hình Thị giác-Ngôn ngữ (VLM) với đầu dự đoán chuỗi hành động liên tục (Action Chunk
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Sơ đồ kiến trúc hệ thống robot an toàn nhiều tầng (Cảm biến → ROS 2 → Chính sách VLA → Bộ lọc an toàn cứng)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Sơ đồ kiến trúc hệ thống robot an toàn nhiều tầng (Cảm biến → ROS 2 → Chính sách VLA → Bộ lọc an toàn cứng); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp quy tắc an toàn điện/cơ khí, lựa chọn MicroPython vs Raspberry Pi vs ROS 2 và 15
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Từ Cảm Biến 3.3V Đến Robot Tự Hành ROS 2 & VLA
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp quy tắc an toàn điện/cơ khí, lựa chọn MicroPython vs Raspberry Pi vs ROS 2 và 15 câu hỏi tình huống kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Sơ đồ kiến trúc hệ thống robot an toàn nhiều tầng (Cảm biến → ROS 2 → Chính sách VLA → Bộ lọc an toàn cứng)
- Sản phẩm đầu ra kiểm chứng: Sơ đồ kiến trúc hệ thống robot an toàn nhiều tầng (Cảm biến → ROS 2 → Chính sách VLA → Bộ lọc an toàn cứng)

**Tags:** #k7_auto_iot_compiler #day39 #review #iot_safety #ros2 #lerobot

---

# Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`)

## Day 40 — Tự Viết Trình Biên Dịch — Phần 1/7: Bộ Tách Từ (`Lexer / Tokenizer`) Có Theo Dõi Dòng-Cột & Báo Lỗi Đẹp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quét mã nguồn thành luồng Token (số, chuỗi escape, định danh, toán tử 2 ký tự, chú thích) kèm vị trí lỗi chuẩn xác.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Tự Viết Trình Biên Dịch — Phần 2/7: Bộ Phân Tích Cú Pháp `Recursive Descent` & `Pratt Parser` Xử Lý Ưu Tiên Toán Tử (Xây dựng cây biểu thức đúng thứ tự ưu tiên (`+`, `*`, ngoặc, gọi hàm, toán tử một ngôi) không bị đệ quy trái vô hạn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mylang/lexer.py` tách chính xác mã nguồn ngôn ngữ tự thiết kế kèm bộ test 30 trường hợp biên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mylang/lexer.py` tách chính xác mã nguồn ngôn ngữ tự thiết kế kèm bộ test 30 trường hợp biên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quét mã nguồn thành luồng Token (số, chuỗi escape, định danh, toán tử 2 ký tự, chú thích)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Trình Biên Dịch — Phần 1/7: Bộ Tách Từ (`Lexer / Tokenizer`) Có Theo Dõi Dòng-Cột & Báo Lỗi Đẹp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quét mã nguồn thành luồng Token (số, chuỗi escape, định danh, toán tử 2 ký tự, chú thích) kèm vị trí lỗi chuẩn xác.
- Bài 2: Triển khai & kiểm chứng Module `mylang/lexer.py` tách chính xác mã nguồn ngôn ngữ tự thiết kế kèm bộ test 30 trường hợp biên
- Sản phẩm đầu ra kiểm chứng: Module `mylang/lexer.py` tách chính xác mã nguồn ngôn ngữ tự thiết kế kèm bộ test 30 trường hợp biên

**Tags:** #k7_auto_iot_compiler #day40 #compiler #lexer #tokenizer

---

## Day 41 — Tự Viết Trình Biên Dịch — Phần 2/7: Bộ Phân Tích Cú Pháp `Recursive Descent` & `Pratt Parser` Xử Lý Ưu Tiên Toán Tử
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây dựng cây biểu thức đúng thứ tự ưu tiên (`+`, `*`, ngoặc, gọi hàm, toán tử một ngôi) không bị đệ quy trái vô hạn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Tự Viết Trình Biên Dịch — Phần 1/7: Bộ Tách Từ (`Lexer / Tokenizer`) Có Theo Dõi Dòng-Cột & Báo Lỗi Đẹp): Quét mã nguồn thành luồng Token (số, chuỗi escape, định danh, toán tử 2 ký tự, chú thích) kèm vị trí
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Tự Viết Trình Biên Dịch — Phần 3/7: Trình Thông Dịch `Tree-Walk Interpreter`, Môi Trường Biến (`Scope`) & `Closure` (Thực thi trực tiếp AST với câu lệnh rẽ nhánh `if/while`, hàm đệ quy và hàm bao đóng (closure) giữ trạng thái từ vựng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mylang/parser.py` biến luồng token thành cây cú pháp trừu tượng (AST) có phục hồi lỗi cú pháp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mylang/parser.py` biến luồng token thành cây cú pháp trừu tượng (AST) có phục hồi lỗi cú pháp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây dựng cây biểu thức đúng thứ tự ưu tiên (`+`, `*`, ngoặc, gọi hàm, toán tử một ngôi) kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Trình Biên Dịch — Phần 2/7: Bộ Phân Tích Cú Pháp `Recursive Descent` & `Pratt Parser` Xử Lý Ưu Tiên Toán Tử
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng cây biểu thức đúng thứ tự ưu tiên (`+`, `*`, ngoặc, gọi hàm, toán tử một ngôi) không bị đệ quy trái vô hạn.
- Bài 2: Triển khai & kiểm chứng Module `mylang/parser.py` biến luồng token thành cây cú pháp trừu tượng (AST) có phục hồi lỗi cú pháp
- Sản phẩm đầu ra kiểm chứng: Module `mylang/parser.py` biến luồng token thành cây cú pháp trừu tượng (AST) có phục hồi lỗi cú pháp

**Tags:** #k7_auto_iot_compiler #day41 #pratt_parser #recursive_descent #ast

---

## Day 42 — Tự Viết Trình Biên Dịch — Phần 3/7: Trình Thông Dịch `Tree-Walk Interpreter`, Môi Trường Biến (`Scope`) & `Closure`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thực thi trực tiếp AST với câu lệnh rẽ nhánh `if/while`, hàm đệ quy và hàm bao đóng (closure) giữ trạng thái từ vựng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Tự Viết Trình Biên Dịch — Phần 1/7: Bộ Tách Từ (`Lexer / Tokenizer`) Có Theo Dõi Dòng-Cột & Báo Lỗi Đẹp): Quét mã nguồn thành luồng Token (số, chuỗi escape, định danh, toán tử 2 ký tự, chú thích) kèm vị trí; Day 41 (Tự Viết Trình Biên Dịch — Phần 2/7: Bộ Phân Tích Cú Pháp `Recursive Descent` & `Pratt Parser` Xử Lý Ưu Tiên Toán Tử): Xây dựng cây biểu thức đúng thứ tự ưu tiên (`+`, `*`, ngoặc, gọi hàm, toán tử một ngôi) không bị đệ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Tự Viết Trình Biên Dịch — Phần 4/8: Bộ Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) & Suy Luận Kiểu Cơ Bản (Phát hiện lỗi cộng số với chuỗi, gọi sai số lượng tham số hoặc trả về sai kiểu NGAY TRƯỚC khi chạy chương trình.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mylang/evaluator.py` chạy được hàm đệ quy Fibonacci và hàm bộ đếm closure viết bằng ngôn ngữ của bạn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mylang/evaluator.py` chạy được hàm đệ quy Fibonacci và hàm bộ đếm closure viết bằng ngôn ngữ của bạn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thực thi trực tiếp AST với câu lệnh rẽ nhánh `if/while`, hàm đệ quy và hàm bao đóng (closu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Trình Biên Dịch — Phần 3/7: Trình Thông Dịch `Tree-Walk Interpreter`, Môi Trường Biến (`Scope`) & `Closure`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực thi trực tiếp AST với câu lệnh rẽ nhánh `if/while`, hàm đệ quy và hàm bao đóng (closure) giữ trạng thái từ vựng.
- Bài 2: Triển khai & kiểm chứng Module `mylang/evaluator.py` chạy được hàm đệ quy Fibonacci và hàm bộ đếm closure viết bằng ngôn ngữ của bạn
- Sản phẩm đầu ra kiểm chứng: Module `mylang/evaluator.py` chạy được hàm đệ quy Fibonacci và hàm bộ đếm closure viết bằng ngôn ngữ của bạn

**Tags:** #k7_auto_iot_compiler #day42 #interpreter #lexical_scope #closures

---

## Day 43 — Tự Viết Trình Biên Dịch — Phần 4/8: Bộ Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) & Suy Luận Kiểu Cơ Bản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phát hiện lỗi cộng số với chuỗi, gọi sai số lượng tham số hoặc trả về sai kiểu NGAY TRƯỚC khi chạy chương trình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Tự Viết Trình Biên Dịch — Phần 1/7: Bộ Tách Từ (`Lexer / Tokenizer`) Có Theo Dõi Dòng-Cột & Báo Lỗi Đẹp): Quét mã nguồn thành luồng Token (số, chuỗi escape, định danh, toán tử 2 ký tự, chú thích) kèm vị trí; Day 41 (Tự Viết Trình Biên Dịch — Phần 2/7: Bộ Phân Tích Cú Pháp `Recursive Descent` & `Pratt Parser` Xử Lý Ưu Tiên Toán Tử): Xây dựng cây biểu thức đúng thứ tự ưu tiên (`+`, `*`, ngoặc, gọi hàm, toán tử một ngôi) không bị đệ ; Day 42 (Tự Viết Trình Biên Dịch — Phần 3/7: Trình Thông Dịch `Tree-Walk Interpreter`, Môi Trường Biến (`Scope`) & `Closure`): Thực thi trực tiếp AST với câu lệnh rẽ nhánh `if/while`, hàm đệ quy và hàm bao đóng (closure) giữ tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Tự Viết Trình Biên Dịch — Phần 5/8: Biểu Diễn Trung Gian (`IR`) & Tối Ưu Hóa (`Constant Folding`, Loại Mã Chết `DCE`) (Hiểu cách trình biên dịch thật tự rút gọn `2 + 3 * 4` thành `14` lúc biên dịch và xóa nhánh lệnh không bao giờ chạy tới.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mylang/typechecker.py` báo lỗi kiểu chi tiết theo số dòng-cột trên mã nguồn ngôn ngữ tự xây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mylang/typechecker.py` báo lỗi kiểu chi tiết theo số dòng-cột trên mã nguồn ngôn ngữ tự xây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phát hiện lỗi cộng số với chuỗi, gọi sai số lượng tham số hoặc trả về sai kiểu NGAY TRƯỚC
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Trình Biên Dịch — Phần 4/8: Bộ Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) & Suy Luận Kiểu Cơ Bản
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện lỗi cộng số với chuỗi, gọi sai số lượng tham số hoặc trả về sai kiểu NGAY TRƯỚC khi chạy chương trình.
- Bài 2: Triển khai & kiểm chứng Module `mylang/typechecker.py` báo lỗi kiểu chi tiết theo số dòng-cột trên mã nguồn ngôn ngữ tự xây
- Sản phẩm đầu ra kiểm chứng: Module `mylang/typechecker.py` báo lỗi kiểu chi tiết theo số dòng-cột trên mã nguồn ngôn ngữ tự xây

**Tags:** #k7_auto_iot_compiler #day43 #type_checker #static_analysis #compiler

---

## Day 44 — Tự Viết Trình Biên Dịch — Phần 5/8: Biểu Diễn Trung Gian (`IR`) & Tối Ưu Hóa (`Constant Folding`, Loại Mã Chết `DCE`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách trình biên dịch thật tự rút gọn `2 + 3 * 4` thành `14` lúc biên dịch và xóa nhánh lệnh không bao giờ chạy tới.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Tự Viết Trình Biên Dịch — Phần 1/7: Bộ Tách Từ (`Lexer / Tokenizer`) Có Theo Dõi Dòng-Cột & Báo Lỗi Đẹp): Quét mã nguồn thành luồng Token (số, chuỗi escape, định danh, toán tử 2 ký tự, chú thích) kèm vị trí; Day 41 (Tự Viết Trình Biên Dịch — Phần 2/7: Bộ Phân Tích Cú Pháp `Recursive Descent` & `Pratt Parser` Xử Lý Ưu Tiên Toán Tử): Xây dựng cây biểu thức đúng thứ tự ưu tiên (`+`, `*`, ngoặc, gọi hàm, toán tử một ngôi) không bị đệ ; Day 42 (Tự Viết Trình Biên Dịch — Phần 3/7: Trình Thông Dịch `Tree-Walk Interpreter`, Môi Trường Biến (`Scope`) & `Closure`): Thực thi trực tiếp AST với câu lệnh rẽ nhánh `if/while`, hàm đệ quy và hàm bao đóng (closure) giữ tr; Day 43 (Tự Viết Trình Biên Dịch — Phần 4/8: Bộ Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) & Suy Luận Kiểu Cơ Bản): Phát hiện lỗi cộng số với chuỗi, gọi sai số lượng tham số hoặc trả về sai kiểu NGAY TRƯỚC khi chạy c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Tự Viết Trình Biên Dịch — Phần 6/8: Thiết Kế Tập Lệnh `Bytecode` & Biên Dịch AST/IR Sang Mã Máy Ảo (Thiết kế opcode (`LOAD_CONST`, `ADD`, `JUMP_IF_FALSE`, `CALL`), bảng hằng số và vá địa chỉ nhảy (backpatching).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mylang/optimizer.py` tối ưu hóa cây AST/IR giúp giảm 30–50% số lệnh thực thi trong benchmark mẫu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mylang/optimizer.py` tối ưu hóa cây AST/IR giúp giảm 30–50% số lệnh thực thi trong benchmark mẫu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách trình biên dịch thật tự rút gọn `2 + 3 * 4` thành `14` lúc biên dịch và xóa nhán
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Trình Biên Dịch — Phần 5/8: Biểu Diễn Trung Gian (`IR`) & Tối Ưu Hóa (`Constant Folding`, Loại Mã Chết `DCE`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách trình biên dịch thật tự rút gọn `2 + 3 * 4` thành `14` lúc biên dịch và xóa nhánh lệnh không bao giờ chạy tới.
- Bài 2: Triển khai & kiểm chứng Module `mylang/optimizer.py` tối ưu hóa cây AST/IR giúp giảm 30–50% số lệnh thực thi trong benchmark mẫu
- Sản phẩm đầu ra kiểm chứng: Module `mylang/optimizer.py` tối ưu hóa cây AST/IR giúp giảm 30–50% số lệnh thực thi trong benchmark mẫu

**Tags:** #k7_auto_iot_compiler #day44 #compiler_ir #constant_folding #dead_code_elimination

---

## Day 45 — Tự Viết Trình Biên Dịch — Phần 6/8: Thiết Kế Tập Lệnh `Bytecode` & Biên Dịch AST/IR Sang Mã Máy Ảo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế opcode (`LOAD_CONST`, `ADD`, `JUMP_IF_FALSE`, `CALL`), bảng hằng số và vá địa chỉ nhảy (backpatching).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Tự Viết Trình Biên Dịch — Phần 2/7: Bộ Phân Tích Cú Pháp `Recursive Descent` & `Pratt Parser` Xử Lý Ưu Tiên Toán Tử): Xây dựng cây biểu thức đúng thứ tự ưu tiên (`+`, `*`, ngoặc, gọi hàm, toán tử một ngôi) không bị đệ ; Day 42 (Tự Viết Trình Biên Dịch — Phần 3/7: Trình Thông Dịch `Tree-Walk Interpreter`, Môi Trường Biến (`Scope`) & `Closure`): Thực thi trực tiếp AST với câu lệnh rẽ nhánh `if/while`, hàm đệ quy và hàm bao đóng (closure) giữ tr; Day 43 (Tự Viết Trình Biên Dịch — Phần 4/8: Bộ Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) & Suy Luận Kiểu Cơ Bản): Phát hiện lỗi cộng số với chuỗi, gọi sai số lượng tham số hoặc trả về sai kiểu NGAY TRƯỚC khi chạy c; Day 44 (Tự Viết Trình Biên Dịch — Phần 5/8: Biểu Diễn Trung Gian (`IR`) & Tối Ưu Hóa (`Constant Folding`, Loại Mã Chết `DCE`)): Hiểu cách trình biên dịch thật tự rút gọn `2 + 3 * 4` thành `14` lúc biên dịch và xóa nhánh lệnh khô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Tự Viết Trình Biên Dịch — Phần 7/8: Máy Ảo Ngăn Xếp (`Stack VM`), Call Frame & Bộ Gom Rác `Mark-Sweep GC` (Thực thi bytecode nhanh hơn hẳn Tree-Walk, quản lý ngăn xếp khung lời gọi hàm và cài bộ gom rác đánh dấu-quét mô phỏng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mylang/compiler.py` biên dịch AST thành danh sách bytecode kèm trình dịch ngược `disassemble()` dễ đọc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mylang/compiler.py` biên dịch AST thành danh sách bytecode kèm trình dịch ngược `disassemble()` dễ đọc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế opcode (`LOAD_CONST`, `ADD`, `JUMP_IF_FALSE`, `CALL`), bảng hằng số và vá địa chỉ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Trình Biên Dịch — Phần 6/8: Thiết Kế Tập Lệnh `Bytecode` & Biên Dịch AST/IR Sang Mã Máy Ảo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế opcode (`LOAD_CONST`, `ADD`, `JUMP_IF_FALSE`, `CALL`), bảng hằng số và vá địa chỉ nhảy (backpatching).
- Bài 2: Triển khai & kiểm chứng Module `mylang/compiler.py` biên dịch AST thành danh sách bytecode kèm trình dịch ngược `disassemble()` dễ đọc
- Sản phẩm đầu ra kiểm chứng: Module `mylang/compiler.py` biên dịch AST thành danh sách bytecode kèm trình dịch ngược `disassemble()` dễ đọc

**Tags:** #k7_auto_iot_compiler #day45 #bytecode #compiler_codegen #disassembler

---

## Day 46 — Tự Viết Trình Biên Dịch — Phần 7/8: Máy Ảo Ngăn Xếp (`Stack VM`), Call Frame & Bộ Gom Rác `Mark-Sweep GC`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thực thi bytecode nhanh hơn hẳn Tree-Walk, quản lý ngăn xếp khung lời gọi hàm và cài bộ gom rác đánh dấu-quét mô phỏng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 42 (Tự Viết Trình Biên Dịch — Phần 3/7: Trình Thông Dịch `Tree-Walk Interpreter`, Môi Trường Biến (`Scope`) & `Closure`): Thực thi trực tiếp AST với câu lệnh rẽ nhánh `if/while`, hàm đệ quy và hàm bao đóng (closure) giữ tr; Day 43 (Tự Viết Trình Biên Dịch — Phần 4/8: Bộ Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) & Suy Luận Kiểu Cơ Bản): Phát hiện lỗi cộng số với chuỗi, gọi sai số lượng tham số hoặc trả về sai kiểu NGAY TRƯỚC khi chạy c; Day 44 (Tự Viết Trình Biên Dịch — Phần 5/8: Biểu Diễn Trung Gian (`IR`) & Tối Ưu Hóa (`Constant Folding`, Loại Mã Chết `DCE`)): Hiểu cách trình biên dịch thật tự rút gọn `2 + 3 * 4` thành `14` lúc biên dịch và xóa nhánh lệnh khô; Day 45 (Tự Viết Trình Biên Dịch — Phần 6/8: Thiết Kế Tập Lệnh `Bytecode` & Biên Dịch AST/IR Sang Mã Máy Ảo): Thiết kế opcode (`LOAD_CONST`, `ADD`, `JUMP_IF_FALSE`, `CALL`), bảng hằng số và vá địa chỉ nhảy (bac
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Tự Viết Trình Biên Dịch — Phần 8/8: Tạo Ngôn Ngữ Chuyên Biệt (`DSL`) Siêu Nhanh Với `Lark` (EBNF Grammar) (Biết khi nào nên tự viết tay vs dùng công cụ sinh parser `Lark` để xây nhanh DSL quy tắc kinh doanh hoặc lọc dữ liệu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mylang/vm.py` chạy chương trình bytecode với bộ giới hạn bước thực thi (sandbox) và mô phỏng Mark-Sweep GC
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mylang/vm.py` chạy chương trình bytecode với bộ giới hạn bước thực thi (sandbox) và mô phỏng Mark-Sweep GC; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thực thi bytecode nhanh hơn hẳn Tree-Walk, quản lý ngăn xếp khung lời gọi hàm và cài bộ go
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Trình Biên Dịch — Phần 7/8: Máy Ảo Ngăn Xếp (`Stack VM`), Call Frame & Bộ Gom Rác `Mark-Sweep GC`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực thi bytecode nhanh hơn hẳn Tree-Walk, quản lý ngăn xếp khung lời gọi hàm và cài bộ gom rác đánh dấu-quét mô phỏng.
- Bài 2: Triển khai & kiểm chứng Module `mylang/vm.py` chạy chương trình bytecode với bộ giới hạn bước thực thi (sandbox) và mô phỏng Mark-Sweep GC
- Sản phẩm đầu ra kiểm chứng: Module `mylang/vm.py` chạy chương trình bytecode với bộ giới hạn bước thực thi (sandbox) và mô phỏng Mark-Sweep GC

**Tags:** #k7_auto_iot_compiler #day46 #stack_vm #garbage_collection #mark_sweep

---

## Day 47 — Tự Viết Trình Biên Dịch — Phần 8/8: Tạo Ngôn Ngữ Chuyên Biệt (`DSL`) Siêu Nhanh Với `Lark` (EBNF Grammar)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biết khi nào nên tự viết tay vs dùng công cụ sinh parser `Lark` để xây nhanh DSL quy tắc kinh doanh hoặc lọc dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 43 (Tự Viết Trình Biên Dịch — Phần 4/8: Bộ Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) & Suy Luận Kiểu Cơ Bản): Phát hiện lỗi cộng số với chuỗi, gọi sai số lượng tham số hoặc trả về sai kiểu NGAY TRƯỚC khi chạy c; Day 44 (Tự Viết Trình Biên Dịch — Phần 5/8: Biểu Diễn Trung Gian (`IR`) & Tối Ưu Hóa (`Constant Folding`, Loại Mã Chết `DCE`)): Hiểu cách trình biên dịch thật tự rút gọn `2 + 3 * 4` thành `14` lúc biên dịch và xóa nhánh lệnh khô; Day 45 (Tự Viết Trình Biên Dịch — Phần 6/8: Thiết Kế Tập Lệnh `Bytecode` & Biên Dịch AST/IR Sang Mã Máy Ảo): Thiết kế opcode (`LOAD_CONST`, `ADD`, `JUMP_IF_FALSE`, `CALL`), bảng hằng số và vá địa chỉ nhảy (bac; Day 46 (Tự Viết Trình Biên Dịch — Phần 7/8: Máy Ảo Ngăn Xếp (`Stack VM`), Call Frame & Bộ Gom Rác `Mark-Sweep GC`): Thực thi bytecode nhanh hơn hẳn Tree-Walk, quản lý ngăn xếp khung lời gọi hàm và cài bộ gom rác đánh
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình lọc dữ liệu `query_dsl_lark.py` biên dịch biểu thức kiểu `price > 100 and (tag == 'ai' or rating >= 4.5)` theo whitelist toán tử
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình lọc dữ liệu `query_dsl_lark.py` biên dịch biểu thức kiểu `price > 100 and (tag == 'ai' or rating >= 4.5)` theo whitelist toán tử; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biết khi nào nên tự viết tay vs dùng công cụ sinh parser `Lark` để xây nhanh DSL quy tắc k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Trình Biên Dịch — Phần 8/8: Tạo Ngôn Ngữ Chuyên Biệt (`DSL`) Siêu Nhanh Với `Lark` (EBNF Grammar)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biết khi nào nên tự viết tay vs dùng công cụ sinh parser `Lark` để xây nhanh DSL quy tắc kinh doanh hoặc lọc dữ liệu.
- Bài 2: Triển khai & kiểm chứng Trình lọc dữ liệu `query_dsl_lark.py` biên dịch biểu thức kiểu `price > 100 and (tag == 'ai' or rating >= 4.5)` theo whitelist toán tử
- Sản phẩm đầu ra kiểm chứng: Trình lọc dữ liệu `query_dsl_lark.py` biên dịch biểu thức kiểu `price > 100 and (tag == 'ai' or rating >= 4.5)` theo whitelist toán tử

**Tags:** #k7_auto_iot_compiler #day47 #lark_parser #ebnf #dsl

---

## Day 48 — WebAssembly Python (`Pyodide`): Chạy Mã Python + `NumPy` Trực Tiếp Trong Trình Duyệt & Giao Tiếp DOM JS
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Python Trên Trình Duyệt (`Pyodide` WebAssembly) & Reactive Notebook (`marimo`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách CPython biên dịch sang `wasm32`, gọi hàm Python từ nút bấm HTML và xử lý tính toán khoa học hoàn toàn offline trên trình duyệt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Notebook Phản Ứng Thế Hệ Mới `marimo`: Tệp `.py` Thuần Thân Thiện Git, Đồ Thị Phụ Thuộc & Xuất Web App WASM (Khắc phục nỗi đau ô chạy sai thứ tự của Jupyter truyền thống bằng đồ thị DAG tự động cập nhật widget và xuất ứng dụng we)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng web tĩnh `pyodide_calculator_wasm/` chạy mã Python tính toán/vẽ biểu đồ ngay trong HTML không cần backend
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng web tĩnh `pyodide_calculator_wasm/` chạy mã Python tính toán/vẽ biểu đồ ngay trong HTML không cần backend; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách CPython biên dịch sang `wasm32`, gọi hàm Python từ nút bấm HTML và xử lý tính to
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: WebAssembly Python (`Pyodide`): Chạy Mã Python + `NumPy` Trực Tiếp Trong Trình Duyệt & Giao Tiếp DOM JS
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách CPython biên dịch sang `wasm32`, gọi hàm Python từ nút bấm HTML và xử lý tính toán khoa học hoàn toàn offline trên trình duyệt.
- Bài 2: Triển khai & kiểm chứng Ứng dụng web tĩnh `pyodide_calculator_wasm/` chạy mã Python tính toán/vẽ biểu đồ ngay trong HTML không cần backend
- Sản phẩm đầu ra kiểm chứng: Ứng dụng web tĩnh `pyodide_calculator_wasm/` chạy mã Python tính toán/vẽ biểu đồ ngay trong HTML không cần backend

**Tags:** #k7_auto_iot_compiler #day48 #pyodide #webassembly #wasm32

---

## Day 49 — Notebook Phản Ứng Thế Hệ Mới `marimo`: Tệp `.py` Thuần Thân Thiện Git, Đồ Thị Phụ Thuộc & Xuất Web App WASM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Python Trên Trình Duyệt (`Pyodide` WebAssembly) & Reactive Notebook (`marimo`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khắc phục nỗi đau ô chạy sai thứ tự của Jupyter truyền thống bằng đồ thị DAG tự động cập nhật widget và xuất ứng dụng web tĩnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (WebAssembly Python (`Pyodide`): Chạy Mã Python + `NumPy` Trực Tiếp Trong Trình Duyệt & Giao Tiếp DOM JS): Hiểu cách CPython biên dịch sang `wasm32`, gọi hàm Python từ nút bấm HTML và xử lý tính toán khoa họ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Ôn Tập Tích Lũy Chương 5: Trình Biên Dịch, Máy Ảo & Hệ Sinh Thái WebAssembly Python (Liên kết kiến thức vừa tự xây với chính cách hoạt động của CPython 3.14 và giải 12 bài tập phân tích bytecode/AST kèm đá)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng tương tác `interactive_sim_marimo.py` gồm thanh trượt điều chỉnh tham số cập nhật biểu đồ tức thì theo DAG
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng tương tác `interactive_sim_marimo.py` gồm thanh trượt điều chỉnh tham số cập nhật biểu đồ tức thì theo DAG; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khắc phục nỗi đau ô chạy sai thứ tự của Jupyter truyền thống bằng đồ thị DAG tự động cập n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Notebook Phản Ứng Thế Hệ Mới `marimo`: Tệp `.py` Thuần Thân Thiện Git, Đồ Thị Phụ Thuộc & Xuất Web App WASM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khắc phục nỗi đau ô chạy sai thứ tự của Jupyter truyền thống bằng đồ thị DAG tự động cập nhật widget và xuất ứng dụng web tĩnh.
- Bài 2: Triển khai & kiểm chứng Ứng dụng tương tác `interactive_sim_marimo.py` gồm thanh trượt điều chỉnh tham số cập nhật biểu đồ tức thì theo DAG
- Sản phẩm đầu ra kiểm chứng: Ứng dụng tương tác `interactive_sim_marimo.py` gồm thanh trượt điều chỉnh tham số cập nhật biểu đồ tức thì theo DAG

**Tags:** #k7_auto_iot_compiler #day49 #marimo #reactive_notebook #wasm_app

---

## Day 50 — Ôn Tập Tích Lũy Chương 5: Trình Biên Dịch, Máy Ảo & Hệ Sinh Thái WebAssembly Python
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) | Unit: Python Trên Trình Duyệt (`Pyodide` WebAssembly) & Reactive Notebook (`marimo`) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Liên kết kiến thức vừa tự xây với chính cách hoạt động của CPython 3.14 và giải 12 bài tập phân tích bytecode/AST kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (WebAssembly Python (`Pyodide`): Chạy Mã Python + `NumPy` Trực Tiếp Trong Trình Duyệt & Giao Tiếp DOM JS): Hiểu cách CPython biên dịch sang `wasm32`, gọi hàm Python từ nút bấm HTML và xử lý tính toán khoa họ; Day 49 (Notebook Phản Ứng Thế Hệ Mới `marimo`: Tệp `.py` Thuần Thân Thiện Git, Đồ Thị Phụ Thuộc & Xuất Web App WASM): Khắc phục nỗi đau ô chạy sai thứ tự của Jupyter truyền thống bằng đồ thị DAG tự động cập nhật widget
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** So sánh trực tiếp kết quả `dis.dis` của CPython với `disassemble()` của ngôn ngữ `mylang` bạn tự tạo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: So sánh trực tiếp kết quả `dis.dis` của CPython với `disassemble()` của ngôn ngữ `mylang` bạn tự tạo; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Liên kết kiến thức vừa tự xây với chính cách hoạt động của CPython 3.14 và giải 12 bài tập
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 5: Trình Biên Dịch, Máy Ảo & Hệ Sinh Thái WebAssembly Python
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Liên kết kiến thức vừa tự xây với chính cách hoạt động của CPython 3.14 và giải 12 bài tập phân tích bytecode/AST kèm đáp án.
- Bài 2: Triển khai & kiểm chứng So sánh trực tiếp kết quả `dis.dis` của CPython với `disassemble()` của ngôn ngữ `mylang` bạn tự tạo
- Sản phẩm đầu ra kiểm chứng: So sánh trực tiếp kết quả `dis.dis` của CPython với `disassemble()` của ngôn ngữ `mylang` bạn tự tạo

**Tags:** #k7_auto_iot_compiler #day50 #review #compiler #pyodide #marimo

---

# Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày)

## Day 51 — Capstone Ngày 1/8: Thiết Kế Cú Pháp `AutoFlowLang` & Cài Đặt `Lexer` + `Parser` Báo Lỗi Rõ Ràng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) | Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Định nghĩa các câu lệnh quy trình (`watch`, `parse_pdf`, `http_get`, `export_excel`, `mqtt_pub`, `if/retry`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Capstone Ngày 2/8: Kiểm Tra Kiểu Tĩnh & Biên Dịch Kịch Bản Sang Bytecode Nhỏ Gọn (Bắt lỗi sai tên tham số hoặc kiểu đường dẫn trước khi chạy và biên dịch thành tập lệnh bytecode có thể lưu trữ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói `autoflow/frontend/` phân tích kịch bản `.af` thành AST chuẩn kèm 25 test cú pháp hợp lệ và sai lỗi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói `autoflow/frontend/` phân tích kịch bản `.af` thành AST chuẩn kèm 25 test cú pháp hợp lệ và sai lỗi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Định nghĩa các câu lệnh quy trình (`watch`, `parse_pdf`, `http_get`, `export_excel`, `mqtt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 1/8: Thiết Kế Cú Pháp `AutoFlowLang` & Cài Đặt `Lexer` + `Parser` Báo Lỗi Rõ Ràng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Định nghĩa các câu lệnh quy trình (`watch`, `parse_pdf`, `http_get`, `export_excel`, `mqtt_pub`, `if/retry`).
- Bài 2: Triển khai & kiểm chứng Gói `autoflow/frontend/` phân tích kịch bản `.af` thành AST chuẩn kèm 25 test cú pháp hợp lệ và sai lỗi
- Sản phẩm đầu ra kiểm chứng: Gói `autoflow/frontend/` phân tích kịch bản `.af` thành AST chuẩn kèm 25 test cú pháp hợp lệ và sai lỗi

**Tags:** #k7_auto_iot_compiler #day51 #capstone #dsl #parser

---

## Day 52 — Capstone Ngày 2/8: Kiểm Tra Kiểu Tĩnh & Biên Dịch Kịch Bản Sang Bytecode Nhỏ Gọn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) | Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bắt lỗi sai tên tham số hoặc kiểu đường dẫn trước khi chạy và biên dịch thành tập lệnh bytecode có thể lưu trữ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Capstone Ngày 1/8: Thiết Kế Cú Pháp `AutoFlowLang` & Cài Đặt `Lexer` + `Parser` Báo Lỗi Rõ Ràng): Định nghĩa các câu lệnh quy trình (`watch`, `parse_pdf`, `http_get`, `export_excel`, `mqtt_pub`, `if
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Capstone Ngày 3/8: Máy Ảo `Sandbox VM` Có Giới Hạn Bước Chạy, Danh Sách Thư Mục Cho Phép & Chặn SSRF (Bảo đảm kịch bản người dùng viết không bao giờ thoát khỏi thư mục cho phép, không lặp vô hạn và không gọi IP nội bộ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `autoflow/compiler.py` kiểm tra kiểu tĩnh và xuất bytecode có bộ dịch ngược kiểm định
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `autoflow/compiler.py` kiểm tra kiểu tĩnh và xuất bytecode có bộ dịch ngược kiểm định; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Bắt lỗi sai tên tham số hoặc kiểu đường dẫn trước khi chạy và biên dịch thành tập lệnh byt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 2/8: Kiểm Tra Kiểu Tĩnh & Biên Dịch Kịch Bản Sang Bytecode Nhỏ Gọn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bắt lỗi sai tên tham số hoặc kiểu đường dẫn trước khi chạy và biên dịch thành tập lệnh bytecode có thể lưu trữ.
- Bài 2: Triển khai & kiểm chứng Module `autoflow/compiler.py` kiểm tra kiểu tĩnh và xuất bytecode có bộ dịch ngược kiểm định
- Sản phẩm đầu ra kiểm chứng: Module `autoflow/compiler.py` kiểm tra kiểu tĩnh và xuất bytecode có bộ dịch ngược kiểm định

**Tags:** #k7_auto_iot_compiler #day52 #capstone #typechecker #bytecode

---

## Day 53 — Capstone Ngày 3/8: Máy Ảo `Sandbox VM` Có Giới Hạn Bước Chạy, Danh Sách Thư Mục Cho Phép & Chặn SSRF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) | Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bảo đảm kịch bản người dùng viết không bao giờ thoát khỏi thư mục cho phép, không lặp vô hạn và không gọi IP nội bộ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Capstone Ngày 1/8: Thiết Kế Cú Pháp `AutoFlowLang` & Cài Đặt `Lexer` + `Parser` Báo Lỗi Rõ Ràng): Định nghĩa các câu lệnh quy trình (`watch`, `parse_pdf`, `http_get`, `export_excel`, `mqtt_pub`, `if; Day 52 (Capstone Ngày 2/8: Kiểm Tra Kiểu Tĩnh & Biên Dịch Kịch Bản Sang Bytecode Nhỏ Gọn): Bắt lỗi sai tên tham số hoặc kiểu đường dẫn trước khi chạy và biên dịch thành tập lệnh bytecode có t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Capstone Ngày 4/8: Tích Hợp Hành Động Văn Phòng (Excel `openpyxl`, PDF `PyMuPDF`, Giám Sát `watchdog`) (Nối các hàm chuẩn của máy ảo vào thao tác đọc hóa đơn/PDF, đóng dấu tọa độ và xuất báo cáo Excel tự động.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `autoflow/vm.py` thực thi kịch bản an toàn kèm bộ test phòng thủ chống Path Traversal và vòng lặp vô tận
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `autoflow/vm.py` thực thi kịch bản an toàn kèm bộ test phòng thủ chống Path Traversal và vòng lặp vô tận; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Bảo đảm kịch bản người dùng viết không bao giờ thoát khỏi thư mục cho phép, không lặp vô h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 3/8: Máy Ảo `Sandbox VM` Có Giới Hạn Bước Chạy, Danh Sách Thư Mục Cho Phép & Chặn SSRF
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bảo đảm kịch bản người dùng viết không bao giờ thoát khỏi thư mục cho phép, không lặp vô hạn và không gọi IP nội bộ.
- Bài 2: Triển khai & kiểm chứng Module `autoflow/vm.py` thực thi kịch bản an toàn kèm bộ test phòng thủ chống Path Traversal và vòng lặp vô tận
- Sản phẩm đầu ra kiểm chứng: Module `autoflow/vm.py` thực thi kịch bản an toàn kèm bộ test phòng thủ chống Path Traversal và vòng lặp vô tận

**Tags:** #k7_auto_iot_compiler #day53 #capstone #sandbox_vm #defensive_security

---

## Day 54 — Capstone Ngày 4/8: Tích Hợp Hành Động Văn Phòng (Excel `openpyxl`, PDF `PyMuPDF`, Giám Sát `watchdog`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) | Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nối các hàm chuẩn của máy ảo vào thao tác đọc hóa đơn/PDF, đóng dấu tọa độ và xuất báo cáo Excel tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Capstone Ngày 1/8: Thiết Kế Cú Pháp `AutoFlowLang` & Cài Đặt `Lexer` + `Parser` Báo Lỗi Rõ Ràng): Định nghĩa các câu lệnh quy trình (`watch`, `parse_pdf`, `http_get`, `export_excel`, `mqtt_pub`, `if; Day 52 (Capstone Ngày 2/8: Kiểm Tra Kiểu Tĩnh & Biên Dịch Kịch Bản Sang Bytecode Nhỏ Gọn): Bắt lỗi sai tên tham số hoặc kiểu đường dẫn trước khi chạy và biên dịch thành tập lệnh bytecode có t; Day 53 (Capstone Ngày 3/8: Máy Ảo `Sandbox VM` Có Giới Hạn Bước Chạy, Danh Sách Thư Mục Cho Phép & Chặn SSRF): Bảo đảm kịch bản người dùng viết không bao giờ thoát khỏi thư mục cho phép, không lặp vô hạn và khôn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Capstone Ngày 5/8: Tích Hợp Hành Động Trình Duyệt (`Playwright` Cục Bộ) & Cảnh Báo `MQTT`/Log (Mở rộng máy ảo chạy tác vụ trình duyệt trên trang mẫu cục bộ và phát sự kiện hoàn thành qua broker MQTT/nhật ký.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kịch bản mẫu `flows/daily_invoice_report.af` tự chạy đọc PDF mẫu và xuất báo cáo Excel hoàn chỉnh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kịch bản mẫu `flows/daily_invoice_report.af` tự chạy đọc PDF mẫu và xuất báo cáo Excel hoàn chỉnh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nối các hàm chuẩn của máy ảo vào thao tác đọc hóa đơn/PDF, đóng dấu tọa độ và xuất báo cáo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 4/8: Tích Hợp Hành Động Văn Phòng (Excel `openpyxl`, PDF `PyMuPDF`, Giám Sát `watchdog`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nối các hàm chuẩn của máy ảo vào thao tác đọc hóa đơn/PDF, đóng dấu tọa độ và xuất báo cáo Excel tự động.
- Bài 2: Triển khai & kiểm chứng Kịch bản mẫu `flows/daily_invoice_report.af` tự chạy đọc PDF mẫu và xuất báo cáo Excel hoàn chỉnh
- Sản phẩm đầu ra kiểm chứng: Kịch bản mẫu `flows/daily_invoice_report.af` tự chạy đọc PDF mẫu và xuất báo cáo Excel hoàn chỉnh

**Tags:** #k7_auto_iot_compiler #day54 #capstone #openpyxl #pymupdf

---

## Day 55 — Capstone Ngày 5/8: Tích Hợp Hành Động Trình Duyệt (`Playwright` Cục Bộ) & Cảnh Báo `MQTT`/Log
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) | Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mở rộng máy ảo chạy tác vụ trình duyệt trên trang mẫu cục bộ và phát sự kiện hoàn thành qua broker MQTT/nhật ký.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Capstone Ngày 1/8: Thiết Kế Cú Pháp `AutoFlowLang` & Cài Đặt `Lexer` + `Parser` Báo Lỗi Rõ Ràng): Định nghĩa các câu lệnh quy trình (`watch`, `parse_pdf`, `http_get`, `export_excel`, `mqtt_pub`, `if; Day 52 (Capstone Ngày 2/8: Kiểm Tra Kiểu Tĩnh & Biên Dịch Kịch Bản Sang Bytecode Nhỏ Gọn): Bắt lỗi sai tên tham số hoặc kiểu đường dẫn trước khi chạy và biên dịch thành tập lệnh bytecode có t; Day 53 (Capstone Ngày 3/8: Máy Ảo `Sandbox VM` Có Giới Hạn Bước Chạy, Danh Sách Thư Mục Cho Phép & Chặn SSRF): Bảo đảm kịch bản người dùng viết không bao giờ thoát khỏi thư mục cho phép, không lặp vô hạn và khôn; Day 54 (Capstone Ngày 4/8: Tích Hợp Hành Động Văn Phòng (Excel `openpyxl`, PDF `PyMuPDF`, Giám Sát `watchdog`)): Nối các hàm chuẩn của máy ảo vào thao tác đọc hóa đơn/PDF, đóng dấu tọa độ và xuất báo cáo Excel tự 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Capstone Ngày 6/8: Bảng Điều Khiển Tương Tác `marimo` Chỉnh Sửa, Chạy Thử & Xem Cây AST/Bytecode (Xây giao diện tương tác cho phép gõ kịch bản `AutoFlowLang`, xem tức thì AST/Bytecode và nhật ký thực thi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kịch bản mẫu `flows/web_check_and_alert.af` kiểm tra trang web cục bộ, chụp ảnh và gửi thông điệp trạng thái
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kịch bản mẫu `flows/web_check_and_alert.af` kiểm tra trang web cục bộ, chụp ảnh và gửi thông điệp trạng thái; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mở rộng máy ảo chạy tác vụ trình duyệt trên trang mẫu cục bộ và phát sự kiện hoàn thành qu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 5/8: Tích Hợp Hành Động Trình Duyệt (`Playwright` Cục Bộ) & Cảnh Báo `MQTT`/Log
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mở rộng máy ảo chạy tác vụ trình duyệt trên trang mẫu cục bộ và phát sự kiện hoàn thành qua broker MQTT/nhật ký.
- Bài 2: Triển khai & kiểm chứng Kịch bản mẫu `flows/web_check_and_alert.af` kiểm tra trang web cục bộ, chụp ảnh và gửi thông điệp trạng thái
- Sản phẩm đầu ra kiểm chứng: Kịch bản mẫu `flows/web_check_and_alert.af` kiểm tra trang web cục bộ, chụp ảnh và gửi thông điệp trạng thái

**Tags:** #k7_auto_iot_compiler #day55 #capstone #playwright #mqtt

---

## Day 56 — Capstone Ngày 6/8: Bảng Điều Khiển Tương Tác `marimo` Chỉnh Sửa, Chạy Thử & Xem Cây AST/Bytecode
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) | Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây giao diện tương tác cho phép gõ kịch bản `AutoFlowLang`, xem tức thì AST/Bytecode và nhật ký thực thi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Capstone Ngày 2/8: Kiểm Tra Kiểu Tĩnh & Biên Dịch Kịch Bản Sang Bytecode Nhỏ Gọn): Bắt lỗi sai tên tham số hoặc kiểu đường dẫn trước khi chạy và biên dịch thành tập lệnh bytecode có t; Day 53 (Capstone Ngày 3/8: Máy Ảo `Sandbox VM` Có Giới Hạn Bước Chạy, Danh Sách Thư Mục Cho Phép & Chặn SSRF): Bảo đảm kịch bản người dùng viết không bao giờ thoát khỏi thư mục cho phép, không lặp vô hạn và khôn; Day 54 (Capstone Ngày 4/8: Tích Hợp Hành Động Văn Phòng (Excel `openpyxl`, PDF `PyMuPDF`, Giám Sát `watchdog`)): Nối các hàm chuẩn của máy ảo vào thao tác đọc hóa đơn/PDF, đóng dấu tọa độ và xuất báo cáo Excel tự ; Day 55 (Capstone Ngày 5/8: Tích Hợp Hành Động Trình Duyệt (`Playwright` Cục Bộ) & Cảnh Báo `MQTT`/Log): Mở rộng máy ảo chạy tác vụ trình duyệt trên trang mẫu cục bộ và phát sự kiện hoàn thành qua broker M
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Capstone Ngày 7/8: Kiểm Định Bảo Mật Phòng Thủ (`bandit`/`pip-audit`) & Kiểm Thử Tải Liên Hoàn (Quét tĩnh toàn bộ mã nguồn, chạy 50 kịch bản hợp lệ và độc hại giả lập xác minh lớp bảo vệ sandbox không có kẽ hở.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `autoflow_studio_marimo.py` biên dịch và chạy kịch bản trực quan với thanh theo dõi từng bước
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `autoflow_studio_marimo.py` biên dịch và chạy kịch bản trực quan với thanh theo dõi từng bước; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây giao diện tương tác cho phép gõ kịch bản `AutoFlowLang`, xem tức thì AST/Bytecode và n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 6/8: Bảng Điều Khiển Tương Tác `marimo` Chỉnh Sửa, Chạy Thử & Xem Cây AST/Bytecode
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây giao diện tương tác cho phép gõ kịch bản `AutoFlowLang`, xem tức thì AST/Bytecode và nhật ký thực thi.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `autoflow_studio_marimo.py` biên dịch và chạy kịch bản trực quan với thanh theo dõi từng bước
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `autoflow_studio_marimo.py` biên dịch và chạy kịch bản trực quan với thanh theo dõi từng bước

**Tags:** #k7_auto_iot_compiler #day56 #capstone #marimo #developer_tool

---

## Day 57 — Capstone Ngày 7/8: Kiểm Định Bảo Mật Phòng Thủ (`bandit`/`pip-audit`) & Kiểm Thử Tải Liên Hoàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) | Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quét tĩnh toàn bộ mã nguồn, chạy 50 kịch bản hợp lệ và độc hại giả lập xác minh lớp bảo vệ sandbox không có kẽ hở.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Capstone Ngày 3/8: Máy Ảo `Sandbox VM` Có Giới Hạn Bước Chạy, Danh Sách Thư Mục Cho Phép & Chặn SSRF): Bảo đảm kịch bản người dùng viết không bao giờ thoát khỏi thư mục cho phép, không lặp vô hạn và khôn; Day 54 (Capstone Ngày 4/8: Tích Hợp Hành Động Văn Phòng (Excel `openpyxl`, PDF `PyMuPDF`, Giám Sát `watchdog`)): Nối các hàm chuẩn của máy ảo vào thao tác đọc hóa đơn/PDF, đóng dấu tọa độ và xuất báo cáo Excel tự ; Day 55 (Capstone Ngày 5/8: Tích Hợp Hành Động Trình Duyệt (`Playwright` Cục Bộ) & Cảnh Báo `MQTT`/Log): Mở rộng máy ảo chạy tác vụ trình duyệt trên trang mẫu cục bộ và phát sự kiện hoàn thành qua broker M; Day 56 (Capstone Ngày 6/8: Bảng Điều Khiển Tương Tác `marimo` Chỉnh Sửa, Chạy Thử & Xem Cây AST/Bytecode): Xây giao diện tương tác cho phép gõ kịch bản `AutoFlowLang`, xem tức thì AST/Bytecode và nhật ký thự
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Capstone Ngày 8/8: Đóng Gói CLI `autoflow`, Viết Tài Liệu Ngôn Ngữ & Tổng Kết Portfolio (Đóng gói công cụ thành lệnh cài đặt `uv tool` gọn gàng kèm sổ tay cú pháp và ví dụ thực chiến.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo kiểm toán an toàn + bộ test tích hợp toàn luồng đạt 100% PASS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo kiểm toán an toàn + bộ test tích hợp toàn luồng đạt 100% PASS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quét tĩnh toàn bộ mã nguồn, chạy 50 kịch bản hợp lệ và độc hại giả lập xác minh lớp bảo vệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 7/8: Kiểm Định Bảo Mật Phòng Thủ (`bandit`/`pip-audit`) & Kiểm Thử Tải Liên Hoàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quét tĩnh toàn bộ mã nguồn, chạy 50 kịch bản hợp lệ và độc hại giả lập xác minh lớp bảo vệ sandbox không có kẽ hở.
- Bài 2: Triển khai & kiểm chứng Báo cáo kiểm toán an toàn + bộ test tích hợp toàn luồng đạt 100% PASS
- Sản phẩm đầu ra kiểm chứng: Báo cáo kiểm toán an toàn + bộ test tích hợp toàn luồng đạt 100% PASS

**Tags:** #k7_auto_iot_compiler #day57 #capstone #bandit #integration_test

---

## Day 58 — Capstone Ngày 8/8: Đóng Gói CLI `autoflow`, Viết Tài Liệu Ngôn Ngữ & Tổng Kết Portfolio
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM | Chương: Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) | Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đóng gói công cụ thành lệnh cài đặt `uv tool` gọn gàng kèm sổ tay cú pháp và ví dụ thực chiến.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Capstone Ngày 4/8: Tích Hợp Hành Động Văn Phòng (Excel `openpyxl`, PDF `PyMuPDF`, Giám Sát `watchdog`)): Nối các hàm chuẩn của máy ảo vào thao tác đọc hóa đơn/PDF, đóng dấu tọa độ và xuất báo cáo Excel tự ; Day 55 (Capstone Ngày 5/8: Tích Hợp Hành Động Trình Duyệt (`Playwright` Cục Bộ) & Cảnh Báo `MQTT`/Log): Mở rộng máy ảo chạy tác vụ trình duyệt trên trang mẫu cục bộ và phát sự kiện hoàn thành qua broker M; Day 56 (Capstone Ngày 6/8: Bảng Điều Khiển Tương Tác `marimo` Chỉnh Sửa, Chạy Thử & Xem Cây AST/Bytecode): Xây giao diện tương tác cho phép gõ kịch bản `AutoFlowLang`, xem tức thì AST/Bytecode và nhật ký thự; Day 57 (Capstone Ngày 7/8: Kiểm Định Bảo Mật Phòng Thủ (`bandit`/`pip-audit`) & Kiểm Thử Tải Liên Hoàn): Quét tĩnh toàn bộ mã nguồn, chạy 50 kịch bản hợp lệ và độc hại giả lập xác minh lớp bảo vệ sandbox k
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói hoàn chỉnh `autoflow/` kèm `LANGUAGE_GUIDE.md` và demo chạy 1 lệnh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói hoàn chỉnh `autoflow/` kèm `LANGUAGE_GUIDE.md` và demo chạy 1 lệnh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đóng gói công cụ thành lệnh cài đặt `uv tool` gọn gàng kèm sổ tay cú pháp và ví dụ thực ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 8/8: Đóng Gói CLI `autoflow`, Viết Tài Liệu Ngôn Ngữ & Tổng Kết Portfolio
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói công cụ thành lệnh cài đặt `uv tool` gọn gàng kèm sổ tay cú pháp và ví dụ thực chiến.
- Bài 2: Triển khai & kiểm chứng Gói hoàn chỉnh `autoflow/` kèm `LANGUAGE_GUIDE.md` và demo chạy 1 lệnh
- Sản phẩm đầu ra kiểm chứng: Gói hoàn chỉnh `autoflow/` kèm `LANGUAGE_GUIDE.md` và demo chạy 1 lệnh

**Tags:** #k7_auto_iot_compiler #day58 #capstone #packaging #documentation

---
