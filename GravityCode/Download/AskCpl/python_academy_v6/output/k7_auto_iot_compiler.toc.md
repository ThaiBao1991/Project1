# Giáo trình: Khóa 7: Tự Động Hóa Văn Phòng/Browser, Mạng & Bảo Mật Phòng Thủ, IoT/Robotics (`ROS 2`+`LeRobot` VLA), Compiler Từ 0 & WASM

- **Lĩnh vực:** Python Automation RPA Scraping Defensive Security IoT ROS2 LeRobot Compiler WebAssembly
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 6 Chương · 58 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Tự động hóa trọn gói quy trình tệp tin, Excel, Word, PDF tọa độ chuẩn, OCR tiếng Việt, RPA và Playwright/Scrapy.
- Lập trình socket TCP/TLS/Reverse Proxy, phân tích PCAP phòng thủ và khóa chặt lỗ hổng OWASP Top 10 cho Python.
- Xây hệ thống IoT điện áp thấp an toàn (MicroPython/Wokwi/MQTT), điều khiển robot mô phỏng ROS 2 và tiếp cận LeRobot VLA.
- Tự tay viết được trọn bộ Lexer → Pratt Parser → Type Checker → Bytecode Compiler → Stack VM & chạy Python WASM trên trình duyệt.

## Chương 1: Chương 1: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop (Day 1–10 · Độ khó 2/5)
> **Mục tiêu:** Biến các công việc lặp lại hàng giờ trên máy tính, bảng tính Excel, tài liệu PDF và ứng dụng văn phòng thành quy trình tự chạy chính xác 100%.
### Unit: Tự Động Hóa Tệp Tin, Excel Chuyên Sâu, Word/PowerPoint & PDF Chính Xác Từng Điểm Ảnh (6 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Tệp Tin Với `pathlib`, `shutil` & Giám Sát Thư Mục Thời Gian Thực (`watchdog`)
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Báo Cáo Excel Doanh Nghiệp Với `openpyxl` & `xlsxwriter`: Công Thức Động, Biểu Đồ, Định Dạng Có Điều Kiện
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Sinh Hợp Đồng Word (`python-docx`) & Bản Trình Chiếu (`python-pptx`) Từ Dữ Liệu Mẫu
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý PDF — Phần 1/2: Trích Văn Bản, Bảng Biểu, Ảnh & Tách/Ghép Hàng Loạt Với `PyMuPDF` (`fitz`)
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Xử Lý PDF — Phần 2/2: Hệ Tọa Độ Vector (72 DPI Points) & Đóng Dấu/Chèn Chữ Ký Chính Xác Từng Pixel
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Nhận Dạng Ký Tự Tiếng Việt (OCR) Trên Ảnh Scan/Hóa Đơn Với `PaddleOCR`/`Tesseract` & Trích Xuất Có Cấu Trúc
### Unit: Bot Thông Báo, Tự Động Hóa GUI Desktop (RPA) & Lập Lịch Chạy Bền Bỉ (4 ngày · chiến lược `component`)
- **Day 7** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Email (`smtplib`/`imaplib`) & Xây Bot `Telegram`/`Discord` Bất Đồng Bộ Gửi Báo Cáo
- **Day 8** [worked_example · 60p · 🖼️ `diagram_mermaid`]: RPA Desktop Với `PyAutoGUI` & `pywinauto`: Điều Khiển Cửa Sổ, Nhận Diện Nút Ảnh & Chốt Dừng Khẩn Cấp (`FAILSAFE`)
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Lịch Tác Vụ Bền Bỉ (`APScheduler`, Windows Task Scheduler/`cron`), Khóa Chống Chạy Trùng & Cảnh Báo Lỗi
- **Day 10** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Thiết Kế Dây Chuyền Tự Động Hóa Văn Phòng Không Vỡ Khi Dữ Liệu Lạ

## Chương 2: Chương 2: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) (Day 11–18 · Độ khó 2/5)
> **Mục tiêu:** Xây hệ thống thu thập dữ liệu công khai có đạo đức, tôn trọng giới hạn máy chủ và tự động hóa mọi trang web động hiện đại.
### Unit: Phân Tích HTML Siêu Nhanh & Framework `Scrapy` Quy Mô Lớn (4 ngày · chiến lược `component`)
- **Day 11** [concept · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Trang Web Tĩnh Với `httpx`, `BeautifulSoup4` & `selectolax`: CSS Selector, XPath & Làm Sạch HTML
- **Day 12** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nguyên Tắc Thu Thập Dữ Liệu Hợp Pháp: `robots.txt`, Giới Hạn Tốc Độ (`Rate Limiting`), `ETag` & Cache Cục Bộ
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Scrapy` — Phần 1/2: Spider, `ItemLoader`, Pipeline Làm Sạch & Khử Trùng Lặp Tự Động
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Scrapy` — Phần 2/2: Crawl Gia Tăng (`Delta Crawl`), Lưu Con Trỏ Tiếp Tục (`JOBDIR`) & Xuất Thẳng Parquet
### Unit: Tự Động Hóa Trình Duyệt Hiện Đại Với `Playwright` (4 ngày · chiến lược `component`)
- **Day 15** [concept · 60p · 🖼️ `diagram_mermaid`]: `Playwright` — Phần 1/3: Tự Động Chờ (`Auto-Wait`), `Locator` Bền Vững Theo Vai Trò (`get_by_role`) & Chụp Ảnh/PDF
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Playwright` — Phần 2/3: Tái Sử Dụng Phiên (`storage_state`), Chặn Tài Nguyên Nặng & Bắt Thẳng JSON Từ Network
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Playwright` — Phần 3/3: Kiểm Thử Giao Diện E2E Với `pytest-playwright`, `Trace Viewer` & So Sánh Hình Ảnh
- **Day 18** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Chọn Đúng Công Cụ (`httpx` API vs `Scrapy` vs `Playwright`)

## Chương 3: Chương 3: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) (Day 19–27 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu cách dữ liệu di chuyển qua TCP/UDP/TLS và nắm vững kỹ thuật lập trình phòng thủ, phát hiện bất thường và bảo vệ hệ thống Python.
### Unit: Lập Trình Mạng Cấp Thấp (`socket`, `ssl`, `asyncio` Streams & `Scapy` Lab Cục Bộ) (4 ngày · chiến lược `component`)
- **Day 19** [concept · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `socket` TCP Từ Con Số 0: Giải Quyết Lỗi Dính/Cắt Gói (`Length-Prefixed Framing`) & Timeout
- **Day 20** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật Kênh Truyền `TLS 1.3` Với Module `ssl` & Kiểm Tra Hạn Chứng Chỉ `X.509`
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Máy Chủ Proxy Ngược (`Reverse Proxy`) & Bộ Cân Bằng Tải Vòng Tròn Bằng `asyncio` Streams
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Gói Tin Mạng Phòng Thủ Trên Tệp `.pcap` / Giao Diện Cục Bộ Với `Scapy`
### Unit: Lập Trình Phòng Thủ `OWASP Top 10`, Quản Lý Bí Mật & Giám Sát An Ninh (`SIEM` Mini) (5 ngày · chiến lược `component`)
- **Day 23** [concept · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ `OWASP` Trong Python — Phần 1/2: Chặn SQL Injection, Command Injection (`subprocess` List) & SSRF
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ `OWASP` Trong Python — Phần 2/2: Rủi Ro `pickle`/`yaml.load`, Chặn `Path Traversal` & Xác Thực Tệp Tải Lên
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Bí Mật An Toàn, Quét Rò Rỉ API Key & Kiểm Tra Lỗ Hổng Chuỗi Cung Ứng (`pip-audit`, `bandit`, SBOM)
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bộ Phân Tích Nhật Ký An Ninh (`Mini-SIEM`): Phát Hiện Đăng Nhập Bất Thường & Cảnh Báo Ngưỡng Tự Động
- **Day 27** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiến Trúc Mạng Bền Vững & Checklist Bảo Mật Phòng Thủ Python

## Chương 4: Chương 4: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) (Day 28–39 · Độ khó 2/5)
> **Mục tiêu:** Đưa Python ra thế giới vật lý một cách an toàn tuyệt đối (điện áp thấp 3.3V/5V + trình giả lập không cần phần cứng đắt tiền), đến tận robot thông minh VLA 2025–2026.
### Unit: IoT Thực Hành An Toàn Với `MicroPython` (ESP32 / Giả Lập Wokwi), `MQTT` & `Raspberry Pi` (6 ngày · chiến lược `component`)
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: An Toàn Điện Áp Thấp (3.3V/5V), Chống Ngắn Mạch & Lập Trình `MicroPython` ESP32 (Có Giả Lập `Wokwi`)
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Bus `I2C` Trong `MicroPython`: Quét Địa Chỉ Thiết Bị, Đọc Cảm Biến Nhiệt-Ẩm & Màn Hình OLED
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Tốc Độ Cao `SPI`, Đọc Tín Hiệu Tương Tự `ADC` & Bộ Lọc Nhiễu Trung Bình Trượt/Kalman 1D
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Thức `MQTT` Cho Mạng IoT (`paho-mqtt` + Broker Cục Bộ): Topic, QoS 0/1/2, Retained & Last Will
- **Day 32** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Đội Thiết Bị IoT: Trạng Thái `Device Shadow`, Cập Nhật Từ Xa `OTA` Có Kiểm Tra Chữ Ký & Tiết Kiệm Pin `Deep Sleep`
- **Day 33** [concept · 60p · 🖼️ `diagram_mermaid`]: Thị Giác Máy Tính Biên (Edge AI) Trên `Raspberry Pi` / Webcam PC Với `OpenCV` & `ONNX Runtime`
### Unit: Robotics Hiện Đại: `ROS 2` (`rclpy`) & AI Điều Khiển Robot (`LeRobot` + VLA 2025–2026) (6 ngày · chiến lược `component`)
- **Day 34** [concept · 60p · 🖼️ `diagram_mermaid`]: `ROS 2` (`rclpy`) — Phần 1/3: Kiến Trúc DDS Phân Tán, `Node`, `Topic` Pub/Sub & Giả Lập Robot Không Cần Phần Cứng
- **Day 35** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `ROS 2` (`rclpy`) — Phần 2/3: `Service/Action`, Hệ Quy Chiếu `TF2` & Bộ Điều Khiển Vòng Kín PID
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `ROS 2` (`rclpy`) — Phần 3/3: Cảm Biến Quét Tia `Lidar` 2D, Bản Đồ Lưới Chiếm Dụng & Lập Kế Hoạch `Nav2`
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Robotics AI 2025–2026 Với `LeRobot` (Hugging Face) — Phần 1/2: Dữ Liệu Quỹ Đạo, Giả Lập `Gym/MuJoCo` & `ACT/Diffusion Policy`
- **Day 38** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `LeRobot` & `VLA` (Vision-Language-Action) — Phần 2/2: Kiến Trúc `SmolVLA`/`OpenVLA`, Ra Lệnh Ngôn Ngữ Tự Nhiên & Chốt An Toàn E-Stop
- **Day 39** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Từ Cảm Biến 3.3V Đến Robot Tự Hành ROS 2 & VLA

## Chương 5: Chương 5: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) (Day 40–50 · Độ khó 2/5)
> **Mục tiêu:** Đạt đẳng cấp sâu về khoa học máy tính khi tự xây trình biên dịch và máy ảo của riêng bạn, đồng thời chạy Python trực tiếp trên trình duyệt không cần server.
### Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python (8 ngày · chiến lược `component`)
- **Day 40** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 1/7: Bộ Tách Từ (`Lexer / Tokenizer`) Có Theo Dõi Dòng-Cột & Báo Lỗi Đẹp
- **Day 41** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 2/7: Bộ Phân Tích Cú Pháp `Recursive Descent` & `Pratt Parser` Xử Lý Ưu Tiên Toán Tử
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 3/7: Trình Thông Dịch `Tree-Walk Interpreter`, Môi Trường Biến (`Scope`) & `Closure`
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 4/8: Bộ Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) & Suy Luận Kiểu Cơ Bản
- **Day 44** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 5/8: Biểu Diễn Trung Gian (`IR`) & Tối Ưu Hóa (`Constant Folding`, Loại Mã Chết `DCE`)
- **Day 45** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 6/8: Thiết Kế Tập Lệnh `Bytecode` & Biên Dịch AST/IR Sang Mã Máy Ảo
- **Day 46** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 7/8: Máy Ảo Ngăn Xếp (`Stack VM`), Call Frame & Bộ Gom Rác `Mark-Sweep GC`
- **Day 47** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 8/8: Tạo Ngôn Ngữ Chuyên Biệt (`DSL`) Siêu Nhanh Với `Lark` (EBNF Grammar)
### Unit: Python Trên Trình Duyệt (`Pyodide` WebAssembly) & Reactive Notebook (`marimo`) (3 ngày · chiến lược `component`)
- **Day 48** [concept · 60p · 🖼️ `diagram_mermaid`]: WebAssembly Python (`Pyodide`): Chạy Mã Python + `NumPy` Trực Tiếp Trong Trình Duyệt & Giao Tiếp DOM JS
- **Day 49** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Notebook Phản Ứng Thế Hệ Mới `marimo`: Tệp `.py` Thuần Thân Thiện Git, Đồ Thị Phụ Thuộc & Xuất Web App WASM
- **Day 50** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Trình Biên Dịch, Máy Ảo & Hệ Sinh Thái WebAssembly Python

## Chương 6: Chương 6: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) (Day 51–58 · Độ khó 2/5)
> **Mục tiêu:** Tự viết một ngôn ngữ kịch bản nhỏ chuyên để điều phối tự động hóa tệp/PDF/trình duyệt/IoT MQTT chạy trong máy ảo giới hạn tài nguyên an toàn.
### Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng (8 ngày · chiến lược `component`)
- **Day 51** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 1/8: Thiết Kế Cú Pháp `AutoFlowLang` & Cài Đặt `Lexer` + `Parser` Báo Lỗi Rõ Ràng
- **Day 52** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 2/8: Kiểm Tra Kiểu Tĩnh & Biên Dịch Kịch Bản Sang Bytecode Nhỏ Gọn
- **Day 53** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 3/8: Máy Ảo `Sandbox VM` Có Giới Hạn Bước Chạy, Danh Sách Thư Mục Cho Phép & Chặn SSRF
- **Day 54** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 4/8: Tích Hợp Hành Động Văn Phòng (Excel `openpyxl`, PDF `PyMuPDF`, Giám Sát `watchdog`)
- **Day 55** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 5/8: Tích Hợp Hành Động Trình Duyệt (`Playwright` Cục Bộ) & Cảnh Báo `MQTT`/Log
- **Day 56** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 6/8: Bảng Điều Khiển Tương Tác `marimo` Chỉnh Sửa, Chạy Thử & Xem Cây AST/Bytecode
- **Day 57** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 7/8: Kiểm Định Bảo Mật Phòng Thủ (`bandit`/`pip-audit`) & Kiểm Thử Tải Liên Hoàn
- **Day 58** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 8/8: Đóng Gói CLI `autoflow`, Viết Tài Liệu Ngôn Ngữ & Tổng Kết Portfolio
