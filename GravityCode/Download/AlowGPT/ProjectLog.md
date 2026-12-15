# ProjectLog - AlowGPT

## Thông Tin Dự Án
- **Tên dự án:** AlowGPT (DPI / SNI Bypass Proxy & OpenCode/VSCode Gateway)
- **Mục tiêu:** Ứng dụng Desktop GUI giúp vượt tường lửa Trend Micro chặn AI API và ChatGPT bằng thuần Python 100%, tích hợp cấu hình 1-chạm cho OpenCode và VSCode.
- **Vị trí:** `c:\Users\12953 bao\Desktop\desktop\work\Project\Python\BasicLearnPython\W3schools\Python Tutorial\GravityCode\Download\AlowGPT`

---

## Kiến Trúc & Tính Năng
1. **Core Engine (`core_engine.py`)**:
   - `AlowGPTProxyServer`: HTTP/HTTPS CONNECT Proxy đa luồng.
   - `VSCodeConfigHelper`: Tự động tìm và cập nhật `settings.json` của VSCode.
   - `SystemProxyManager`: Bật/Tắt System Proxy Windows Registry an toàn.
2. **Giao Diện Điều Khiển (`app_gui.py`)**:
   - **Tab 1: ⚡ OpenCode & VSCode**:
     - Nút 1-chạm: "⚡ Tự Động Áp Dụng Proxy Vào VSCode".
     - Nút "📋 Copy Base URL" cho OpenCode (`https://testconnectgpt.gamesvendn02.workers.dev/v1`).
     - Khung "🧪 Live API Test" kiểm tra kết nối API Key và model trực tiếp.
   - **Tab 2: ⚙️ Thiết Lập Chế Độ**: Chuyển đổi Phân mảnh SNI nội bộ hoặc Cloudflare Worker Relay + Copy mã Worker mẫu.
   - **Tab 3: 🌐 Danh Sách Tên Miền**: Quản lý các domain `api.openai.com`, `api.anthropic.com`, `api.deepseek.com`...
   - **Tab 4: 📜 Nhật Ký Hoạt Động**: Live log thời gian thực.
3. **Entry Point (`main.py`)**: Khởi chạy ứng dụng.

---

## Lịch Sử Cập Nhật
- **2026-11-26 — Sửa lỗi "bật proxy nhưng ChatGPT vẫn bị chặn":**
  - **Nguyên nhân gốc:** `chunk_size = 40` cắt ClientHello tại byte cố định 40, nhưng
    cấu trúc TLS là `5 (record) + 4 (handshake) + 2 (version) + 32 (random)` → byte 40
    nằm trong `client random`, **trước** trường SNI (thực tế SNI nằm ở byte ~130–141).
    Vì vậy mảnh thứ 2 vẫn chứa nguyên vẹn `chatgpt.com` → DPI của Trend Micro đọc được
    và chặn. Kỹ thuật đúng là phải chẻ **ngay giữa chuỗi tên miền SNI**.
  - `core_engine.py`:
    - Thêm `find_sni_split_offset()`: parse ClientHello (record → handshake → session_id
      → cipher_suites → compression → extensions → `server_name`) và trả về offset giữa
      tên miền. Không parse được mới dùng `chunk_size` làm dự phòng.
    - Thêm `_read_client_hello()`: đọc trọn TLS record đầu (trước đây `recv(8192)` có thể
      chỉ nhận một phần gói).
    - Viết lại `_pipe_sockets()` bằng 2 luồng blocking: bản cũ dùng `select` + socket
      non-blocking, `sendall` gặp `BlockingIOError` là **mất luôn phần dữ liệu còn lại**,
      và `select(timeout=30s)` **cắt mọi kết nối idle quá 30s** (làm treo stream SSE của
      ChatGPT).
    - `start()` dùng `SO_EXCLUSIVEADDRUSE` trên Windows để không "chiếm nhầm" cổng của
      một instance cũ; log lỗi kết nối rõ ràng thay vì nuốt exception.
    - Thêm cờ `fragment_all` (mặc định bật): chẻ SNI cho mọi tên miền, không phụ thuộc
      danh sách domain (trước đây thiếu domain nào là domain đó vẫn bị chặn).
  - `app_gui.py` / `config.json`: thêm checkbox "Chẻ SNI cho MỌI tên miền", truyền
    `fragment_all` xuống proxy, đổi nhãn ô byte thành "cắt dự phòng", cập nhật mô tả chế độ 1.
  - **Kiểm chứng thật:** ClientHello thật 1518 byte → offset SNI `[130,141)`, cắt tại
    byte 135; cả 2 mảnh đều không chứa `chatgpt.com` (cắt tại byte 40 thì mảnh 2 vẫn chứa).
    Qua proxy: `chatgpt.com` HTTP 200 (775 KB), tải 5.000.000 byte khớp đúng, checksum file
    tĩnh giống hệt tải trực tiếp, keep-alive sống sau 35s idle, GUI bật/tắt proxy 2 lần OK.

- **2026-08-24:**
  - Khởi tạo dự án và các tính năng cốt lõi.
  - Bổ sung Tab OpenCode & VSCode Helper với tính năng tự động cấu hình `settings.json` và Live API Tester.
