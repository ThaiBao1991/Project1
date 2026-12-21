# MFA IoT Dashboard — Hướng Dẫn Triển Khai & Vận Hành Local / LAN

Thư mục này lưu giữ gọn nhẹ toàn bộ **script vận hành, sinh dữ liệu demo, kiểm chứng, tài liệu & mẫu cấu hình** cho cả 2 hệ thống Dashboard độc lập thuộc dự án `MFA_IOT_DASHBOARD` (chạy hoàn toàn bằng Portable MySQL + Portable Node.js + Python venv trên ổ `D:\MFA_IOT_DASHBOARD-main\`, không cần quyền Administrator để chạy xem trên máy này).

---

## 1. Tổng Quan 2 Hệ Thống Dashboard

| Hệ thống | Công nghệ (Framework) | Cổng (Port) | Chức năng chính |
|---|---|---|---|
| **1. `MFAServer`** *(Dashboard Realtime TV & Vận hành)* | **Python 3.10**, **Django 5.1.6**, **Channels 4.2.2**, **Daphne 4.2.0** (ASGI/WebSocket), `mysqlclient`, `django-apscheduler`, `openpyxl`. Frontend: **CoreUI**, **jQuery**, **Apache ECharts**, **ReconnectingWebSocket**. | **`8000`** | • Dashboard Realtime theo **Line** (`A20`, `A21`, `A37`, `B10`) đẩy dữ liệu 2 giây/lần<br>• Dashboard Realtime theo **Phòng ban** (`62100`, `62200`) & **Sơ đồ xưởng**<br>• Tổng hợp sản xuất toàn nhà máy (**AllProd** tree-table)<br>• Báo cáo **Downtime M05** (+ xuất Excel) & **Đổi hàng M04** |
| **2. `MFAWeb`** *(OEE Insight Dashboard)* | **Backend:** **FastAPI 0.135**, **Uvicorn**, **SQLModel**, **SQLAlchemy 2.0**, **PyMySQL**, `openpyxl`.<br>**Frontend:** **React 18**, **TypeScript 5.5**, **Vite 8**, **MUI v7**, **Redux Toolkit**, **React Router v6**, **ApexCharts**, **OpenAPI Client**. | API: **`8001`**<br>UI: **`3000`** | • **Dữ liệu sản xuất (`/dashboard/production`):** Drill-down Phòng ban → Line → Thiết bị, OEE Comparison, Heatmap, Pareto, phân loại thiết bị<br>• **Dữ liệu sự cố (`/dashboard/error-history`):** Top lỗi, xu hướng theo thời gian, bảng sự kiện + xuất Excel<br>• **Dữ liệu đo đạc (`/dashboard/measurement-data`):** Biểu đồ trị đo theo min/max & xuất Excel |

Cả 2 hệ thống dùng chung **1 cơ sở dữ liệu MySQL 8.4 Portable** (`127.0.0.1:3306`, DB `mfadb_main` + `mfadb_data`), trong đó toàn bộ logic cộng dồn realtime nằm tại Trigger & Stored Procedure trong [data/MFADBDump.sql](data/MFADBDump.sql).

---

## 2. Cấu Trúc Thư Mục Sau Khi Sắp Xếp Gọn

1. **Workspace quản lý & tài liệu trên `C:` (`GravityCode\MBC\DashBoard\`, nhẹ < 1 MB):**
   - `README.md` — Tài liệu hướng dẫn chi tiết này
   - `projectLog.md` — Nhật ký thay đổi, kiến trúc, vá lỗi và kết quả kiểm chứng thực tế
   - `scripts\`
     - `start_all_host.bat` — Khởi động cả 4 tiến trình (MySQL + `MFAServer` + `MFAWeb API` + `MFAWeb UI`)
     - `stop_all_host.bat` — Dừng sạch toàn bộ dịch vụ
     - `refresh_demo_today.bat` — Nạp lại dữ liệu demo khớp với ngày/ca hiện tại
     - `open_firewall_admin.bat` — Mở Inbound Firewall TCP `8000`, `8001`, `3000` (chạy quyền Admin khi muốn chia sẻ cho mạng LAN)
     - `seed_demo_data.py` — Script Python sinh dữ liệu demo đầy đủ cho cả `MFAServer` và `MFAWeb`
     - `serve_frontend.mjs` — Web server Node.js tĩnh cho bản build `MFAWeb/frontend/dist` (hỗ trợ SPA fallback)
     - `verify_host.py` — Script tự kiểm chứng 25 đầu mục HTTP / WebSocket / API / Excel Export
     - `init_users.sql` — Script khởi tạo user MySQL (`root@%`, `tannhat`)
   - `data\`
     - `MFADBDump.sql` — Schema + Trigger + Stored Procedure gốc
     - `env_templates\` — Các file mẫu `.env` và `my.ini`
   - `docs\` — **Bộ giáo trình "Từ 0 đến Làm chủ" & 2 bài Lab thực hành:**
     - [00_TONG_QUAN_TU_0.md](docs/00_TONG_QUAN_TU_0.md) — Khái niệm nền tảng, từ điển thuật ngữ, bản đồ 4 tầng
     - [01_THU_THAP_DU_LIEU_MAY_PLC.md](docs/01_THU_THAP_DU_LIEU_MAY_PLC.md) — Giải phẫu `:6969` (JSON 6 khóa / 25 cột) + code Python đọc PLC thật (Mitsubishi MC Protocol, Modbus TCP, OPC-UA, Serial RS232/485)
     - [02_DATABASE_TRIGGER_OEE.md](docs/02_DATABASE_TRIGGER_OEE.md) — Luồng `mfadb_data -> Trigger -> mfadb_main`, gate `VfaWorkPlan` & công thức OEE (`A × P × Q`)
     - [03_HIEN_THI_DASHBOARD_WEBSOCKET_API.md](docs/03_HIEN_THI_DASHBOARD_WEBSOCKET_API.md) — Cơ chế show dữ liệu lên Web (`MFAServer` WebSocket/ECharts vs `MFAWeb` REST/React)
     - [04_THUC_HANH_LAB1_MINI_DASHBOARD.md](docs/04_THUC_HANH_LAB1_MINI_DASHBOARD.md) + [lab1_mini_dashboard/run_lab1.bat](docs/lab1_mini_dashboard/run_lab1.bat) (Mini Dashboard port `8090` từ con số 0)
     - [05_THUC_HANH_LAB2_PLC_REALTIME.md](docs/05_THUC_HANH_LAB2_PLC_REALTIME.md) + [lab2_plc_simulator/](docs/lab2_plc_simulator/) (Chạy `MFACollectorService :6969` + giả lập PLC bắn vào `MFAServer :8000` thật)

2. **Mã nguồn chạy thật & Runtime trên `D:\MFA_IOT_DASHBOARD-main\`:**
   - `mfa_iot_dashboard\` — Giữ nguyên cấu trúc 2 project gốc (`MFAServer/`, `MFAWeb/`, `MFACollectorService/`, `database/`), chỉ vá tương thích Python 3.10, gắn link động theo hostname, thêm 2 file `.env` và bản build tĩnh `MFAWeb/frontend/dist/` (~4.6 MB, không chứa `node_modules`).
   - `_runtime\` — Chứa môi trường chạy độc lập (`mysql/`, `mysql_data/`, `node/`, `venvs/`, `logs/`).
     > **Lưu ý:** Lý do `mysql_data/` chiếm ~608 MB là vì bảng trong `MFADBDump.sql` chia sẵn **Partition 22 năm (2025–2046) × 12 tháng**, tạo hàng nghìn file `.ibd` InnoDB rỗng theo thiết kế gốc — không phải do dữ liệu demo nặng.

---

## 3. Hướng Dẫn Sử Dụng Hàng Ngày

### A. Khởi động & Xem ngay trên máy này (không cần quyền Admin)

1. Nháy đúp file **`scripts\start_all_host.bat`** (đợi ~5–8 giây để MySQL và 3 server khởi động xong).
2. Mở trình duyệt Chrome/Edge và truy cập:
   - **`MFAServer` — Line A20 (chính):** http://127.0.0.1:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/ *(đổi `a20` thành `a21`, `a37`, `b10` để xem line khác)*
   - **`MFAServer` — Phòng ban:** http://127.0.0.1:8000/vfa_dashboard/vfa_maindashboard/dept/62100/vn/
   - **`MFAServer` — Toàn nhà máy:** http://127.0.0.1:8000/vfa_dashboard/vfa_allproduction/rt_mfa/mfa/vn/
   - **`MFAWeb` — OEE Insight Dashboard:** http://127.0.0.1:3000/
   - **`MFAWeb` — API Swagger Docs:** http://127.0.0.1:8001/docs
   - **Tài khoản Admin / Đăng nhập `MFAServer` (`/admin/`):** `admin` / `admin123`
3. Khi không dùng nữa hoặc trước khi tắt máy đột ngột, chạy **`scripts\stop_all_host.bat`** để tắt MySQL an toàn (`mysqladmin shutdown`).

### B. Cho các máy khác trong mạng nội bộ (LAN) truy cập

Vì Profile **Domain** của Windows Firewall trên máy đang bật mặc định chặn kết nối từ bên ngoài vào:
1. Chuột phải vào **`scripts\open_firewall_admin.bat`** → chọn **Run as administrator** (làm 1 lần duy nhất).
2. Sau đó, các máy khác trong cùng mạng công ty mở trực tiếp qua **IP** hoặc **Tên máy Domain** (khuyên dùng tên máy Domain để không bị ảnh hưởng nếu DHCP đổi IP):
   - **Qua Tên máy Domain:**
     - `MFAServer`: `http://D13610926.vdm.mabuchi-motor.co.jp:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/`
     - `MFAWeb`: `http://D13610926.vdm.mabuchi-motor.co.jp:3000/`
   - **Qua IPv4 hiện tại:**
     - `MFAServer`: `http://192.168.43.172:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/`
     - `MFAWeb`: `http://192.168.43.172:3000/`
   *(Frontend & menu liên kết chéo giữa 2 app đã được chỉnh sang chế độ tự nhận `window.location.hostname`, nên vào từ `127.0.0.1`, IP LAN hay tên máy Domain đều gọi đúng API tương ứng).*

### C. Làm mới dữ liệu demo khi sang ngày/ca mới

Dữ liệu realtime của `MFAServer` kiểm tra khung giờ ca hiện tại (`D`: 06:00–17:59, `N`: 18:00–05:59) và `mtr_mst_last_activity_date`. Khi mở lại vào ngày/ca khác:
- Nháy đúp **`scripts\refresh_demo_today.bat`** để cập nhật lại toàn bộ mốc thời gian 7 ngày qua + ca hiện tại.

### D. Kiểm tra sức khỏe toàn bộ hệ thống (tự động)

Chạy lệnh sau trong PowerShell để kiểm tra tự động tất cả trang HTML, WebSocket realtime, API và xuất Excel:
```powershell
D:\MFA_IOT_DASHBOARD-main\_runtime\venvs\mfaweb\Scripts\python.exe -X utf8 ".\scripts\verify_host.py"
```

---

## 4. Xử Lý Sự Cố & Lưu Ý Kỹ Thuật

| Vấn đề | Nguyên nhân & Cách xử lý |
|---|---|
| Vào màn hình Realtime thấy báo "Ngoài giờ sản xuất" hoặc "Không nhận được dữ liệu PLC" | Thời điểm mở đã sang ca/ngày mới. Chạy `scripts\refresh_demo_today.bat` (trong khi MySQL đang bật). |
| Không chạy được file `.exe` trong `venvs\*\Scripts\` (ví dụ `daphne.exe` báo sai đường dẫn) | Do Python venv trên Windows gắn đường dẫn cũ vào file shim `.exe`. Luôn gọi thông qua `python.exe -m daphne` / `python.exe -m app` (đã cấu hình sẵn trong `start_all_host.bat`). |
| Máy khác trong LAN không vào được dù `127.0.0.1` trên máy này mở bình thường | Chưa mở Inbound Firewall (cần chạy `open_firewall_admin.bat` với quyền Admin) hoặc mạng công ty chặn kết nối trực tiếp giữa các máy trạm trong VLAN (cần nhờ IT). |
| Muốn chỉnh sửa code giao diện React `MFAWeb/frontend` | Vì `node_modules` đã dọn bỏ để tiết kiệm dung lượng (~437 MB), cần thêm `D:\MFA_IOT_DASHBOARD-main\_runtime\node` vào `PATH`, chạy `npm install` và `npm run build` tại `D:\MFA_IOT_DASHBOARD-main\mfa_iot_dashboard\MFAWeb\frontend\`. |
| Cú pháp Python 3.10 vs 3.12 | Máy hiện dùng Python 3.10; 4 dòng f-string lồng ngoặc kép kiểu Python 3.12 ở `MFAServer` & `MFAWeb` đã được sửa sang ngoặc đơn trong `D:\MFA_IOT_DASHBOARD-main\mfa_iot_dashboard\`. |
