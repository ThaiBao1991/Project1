# ProjectLog — MFA IoT Dashboard (Local & LAN Host)

> Nhật ký theo dõi các thay đổi, kiến trúc, vá lỗi và kết quả kiểm chứng thực tế cho dự án triển khai **2 hệ thống Dashboard (`MFAServer` + `MFAWeb`)** với MySQL local và dữ liệu demo.

---

## [2026-12-18] — Khởi tạo môi trường host độc lập, dữ liệu demo & sắp xếp gọn cấu trúc 2 thư mục

### 1. Mục tiêu & Kiến trúc
- Dựng môi trường chạy đầy đủ cho cả **2 project riêng biệt** (`MFAServer` + `MFAWeb`) với **MySQL 8.4 Portable** và dữ liệu demo để xem ngay trên máy hiện tại (`127.0.0.1`), đồng thời sẵn sàng chia sẻ qua mạng nội bộ (`192.168.43.172` / `D13610926.vdm.mabuchi-motor.co.jp`).
- Không cần quyền Administrator khi dựng MySQL/Node/Python venv; giữ sạch ổ `C:` (chỉ còn ~6 GB trống) bằng cách đặt toàn bộ runtime nặng trên `D:\MFA_IOT_DASHBOARD-main\_runtime\`.
- Phân định cổng chạy song song:
  - MySQL 8.4 Portable: `127.0.0.1:3306` (`mfadb_main` 69 bảng, `mfadb_data` 6 bảng, 51 stored procedure/function)
  - `MFAServer` (Django 5.1.6 + Channels + Daphne ASGI): `0.0.0.0:8000`
  - `MFAWeb` Backend (FastAPI 0.135 + Uvicorn + SQLModel): `0.0.0.0:8001` *(tách khỏi `8000` để không đụng `MFAServer`)*
  - `MFAWeb` Frontend (React 18 + TS + Vite 8 build tĩnh phục vụ bởi `serve_frontend.mjs`): `0.0.0.0:3000`

### 2. Các thay đổi đã thực hiện

#### A. Trong `D:\MFA_IOT_DASHBOARD-main\mfa_iot_dashboard\` *(chỉ sửa đúng các file cần thiết, giữ nguyên mọi file khác)*
1. **Vá tương thích Python 3.10** (gỡ f-string lồng cùng dấu ngoặc kép kiểu Python 3.12):
   - `MFAServer\list\models.py` (dòng 290, 416)
   - `MFAServer\vfa_dashboard\vnm_dashboard_utils.py` (dòng 2010)
   - `MFAWeb\backend\app\logging.py` (dòng 62)
2. **Hỗ trợ truy cập đa địa chỉ (`127.0.0.1`, IP LAN `192.168.43.172`, tên máy Domain `D13610926.vdm.mabuchi-motor.co.jp`):**
   - `MFAWeb\frontend\src\config.ts` — Hỗ trợ `VITE_API_URL=auto` / `VITE_WS_URL=auto` tự resolve theo `window.location.hostname`.
   - `MFAWeb\frontend\src\menu-items\lineMonitor.ts` — Thay IP cứng `192.168.42.93:8000` bằng `${window.location.protocol}//${window.location.hostname}:8000`.
   - `MFAServer\main\templates\layout\layout_simple.html` — Thay link cứng `192.168.42.93:3000` sang động theo `window.location.hostname`.
3. **Cấu hình & Build Frontend:**
   - Tạo `MFAWeb\backend\.env` (lưu ý `config.py` đọc `.env` ở `backend/.env`, 3 cấp cha từ `app/core/config.py`).
   - Tạo `MFAWeb\frontend\.env`.
   - Build production ra `MFAWeb\frontend\dist\` (4.6 MB) và không giữ `node_modules` (~437 MB) để tiết kiệm dung lượng.

#### B. Runtime tại `D:\MFA_IOT_DASHBOARD-main\_runtime\`
- `mysql\` (MySQL 8.4.0 Portable) + `mysql_data\` (nạp `MFADBDump.sql` + áp dụng 10 Django migration còn thiếu: `list.0010..0011`, `vfa_assembly_module.0009..0016` + seed dữ liệu demo).
  - Thiết lập `default-time-zone=+07:00` trong `my.ini` để `NOW()` của MySQL khớp múi giờ `Asia/Bangkok` của Django.
  - Lưu ý: `mysql_data\` nặng ~608 MB là do schema gốc `MFADBDump.sql` chia Partition 22 năm (2025–2046) × 12 tháng cho các bảng summary.
- `node\` (Node.js v20.20.2 Portable)
- `venvs\mfaserver\` & `venvs\mfaweb\` (Python 3.10 virtualenvs; gọi qua `python.exe -m ...` sau khi di chuyển từ `D:\MFA_Host\`).

#### C. Trong Workspace `GravityCode\MBC\DashBoard\`
- Tạo `README.md` (hướng dẫn chi tiết A–Z) và `projectLog.md`.
- Tạo bộ `scripts\`: `seed_demo_data.py`, `serve_frontend.mjs`, `verify_host.py`, `init_users.sql`, `start_all_host.bat`, `stop_all_host.bat`, `refresh_demo_today.bat`, `open_firewall_admin.bat`.
- Tạo `data\MFADBDump.sql` và `data\env_templates\` (`mfaweb_backend.env.example`, `mfaweb_frontend.env.example`, `mysql_my.ini.example`).
- Dọn xóa toàn bộ thư mục tạm `D:\MFA_Host\` sau khi di chuyển gọn sang `D:\MFA_IOT_DASHBOARD-main\_runtime\` (thu hồi ~625 MB từ bản copy `app\` và `node_modules`).

### 3. Phát hiện kỹ thuật quan trọng khi seed dữ liệu demo
- `MFAServer\vfa_dashboard\views.py:196` ép kiểu `int(x["mtr_mst_equip_cd"])` → `equipment_id` bắt buộc là chuỗi số (`'101'..'410'`).
- `usp_dsblive_vfa_mtr_maindashboard_05_oee` kiểm tra `vfa_mtr_sum_master.mtr_mst_last_activity_date` nằm trong 3 phút gần nhất so với `NOW()` → cần cập nhật mốc này khi chạy `seed_demo_data.py` để dashboard không hiện cảnh báo mất dữ liệu PLC.
- `getLineEmpInfo()` tra bảng `main_groupinfo` (`01`..`04` liên kết `auth_group`) và vai trò `'TL'`, `'LL'`, `'EL'`, `'ENG'`.
- Cột `mtr_mst_is_calc_a/p/q/qty` được thêm ở migration `vfa_assembly_module.0010` và được dùng bởi cả `MFAServer` lẫn `MFAWeb` (`coalesce`).

### 4. Kết quả kiểm chứng thực tế (2026-12-18)
- **Kiểm tra cú pháp (`py_compile`)**: `seed_demo_data.py`, `verify_host.py`, `list/models.py`, `vnm_dashboard_utils.py`, `app/logging.py` — **PASS (0 lỗi)**.
- **Kiểm tra End-to-End (`verify_host.py` chạy trực tiếp từ đường dẫn mới)**: **25/25 PASS**:
  - `MFAServer` (`0.0.0.0:8000`): HTTP `200` trên Line `A20` (cả `127.0.0.1` và `192.168.43.172`), Dept `62100`, AllProd, M05, M04, static `echarts.min.js` (1,030,855 bytes).
  - WebSocket realtime: `ws/dashboard/` (`A20`: `18,082` bytes, `OEE=91.6%`, `iIsCollectData=1`), `ws/dashboard_dept/` (`1,671` bytes), `ws/dashboard_allprod/` (`3,240` bytes).
  - `MFAWeb` API (`0.0.0.0:8001`): HTTP `200` trên `/docs`, `/api/v1/system/departments` (3 phòng ban), `/summary/department`, `/summary/line` (2 line), `/summary/equipment` (10 thiết bị), `/equipment_error_events` (415 bản ghi), `/pareto` (62 mục), `/heatmap`, `/measurement/measure-types` (5 loại), `/measurement/records` (30 bản ghi), `/export/error-events` (Excel `23,234` bytes).
  - `MFAWeb` Frontend (`0.0.0.0:3000`): HTTP `200` trên `/`, `/dashboard/production`, và `http://192.168.43.172:3000/`.
  - `django.log`: **0 lỗi** (chỉ 4 warning 404 ảnh đại diện demo `/static/emp_pic/E101..E104.jpg`).
- **Dung lượng sau khi dọn sạch `D:\MFA_Host\` (`Test-Path == False`):**
  - `GravityCode\MBC\DashBoard\` (ổ `C:`): **0.52 MB**
  - `D:\MFA_IOT_DASHBOARD-main\mfa_iot_dashboard\` (ổ `D:`): **187.7 MB**
  - `D:\MFA_IOT_DASHBOARD-main\_runtime\` (ổ `D:`): **2,208.8 MB** (`mysql` + `mysql_data` + `venvs` + `node`)
- **Chưa tự kiểm chứng được (cần user thực hiện):** mở Inbound Firewall trên profile `Domain` bằng quyền Admin (`scripts\open_firewall_admin.bat`) và truy cập thử từ một máy thứ 2 trong mạng LAN.

---

## [2026-12-18 (chiều)] — Xây dựng bộ tài liệu "Từ 0 đến Làm chủ" (6 chương) + 2 bài Lab thực hành chạy thật

### 1. Bộ tài liệu hướng dẫn tại `docs/`
- `docs/00_TONG_QUAN_TU_0.md` — Từ điển thuật ngữ IoT/Web cho người từ số 0, bản đồ kiến trúc 4 tầng & so sánh `MFAServer` vs `MFAWeb`.
- `docs/01_THU_THAP_DU_LIEU_MAY_PLC.md` — Giải phẫu cơ chế `MFACollectorService :6969/maindata_new02` (JSON 6 khóa, 25 cột `vfa_mtr_datamain`, ánh xạ `equipment_plc_cd`) + hướng dẫn đọc PLC công nghiệp thực tế bằng Python (Mitsubishi MC Protocol, Modbus TCP, OPC-UA, Serial RS232/485).
- `docs/02_DATABASE_TRIGGER_OEE.md` — Luồng `mfadb_data -> Trigger -> mfadb_main`, gate `VfaWorkPlan.is_active=1`, công thức OEE (`A × P × Q`) và cấu trúc Partition 22 năm.
- `docs/03_HIEN_THI_DASHBOARD_WEBSOCKET_API.md` — Cơ chế hiển thị dữ liệu (`MFAServer` WebSocket Single-Flight Cache 2s + ECharts vs `MFAWeb` REST API + React/ApexCharts) và hướng dẫn mở rộng.
- `docs/04_THUC_HANH_LAB1_MINI_DASHBOARD.md` — Hướng dẫn Lab 1.
- `docs/05_THUC_HANH_LAB2_PLC_REALTIME.md` — Hướng dẫn Lab 2.

### 2. Hai bài Lab thực hành & Venv `collector`
- **Lab 1 (`docs/lab1_mini_dashboard/`):** `mini_server.py` + `index.html` + `run_lab1.bat` (Mini OEE Dashboard port `8090`, offline `echarts.min.js`, nút gây lỗi / sửa lỗi trực quan).
- **Lab 2 (`docs/lab2_plc_simulator/`):** `plc_simulator_mfa.py` + `start_collector_6969.bat` + `run_plc_simulator.bat` + venv gọn `D:\MFA_IOT_DASHBOARD-main\_runtime\venvs\collector\` (7 gói cốt lõi cho `MFACollectorService`).
- **Phát hiện & đồng bộ:** Cập nhật `seed_demo_data.py` đặt `equipment_plc_cd = equipment_id` (`101`..`410`) để khớp cả `vfa_mtr_datamain_AFTER_INSERT` lẫn truy vấn trong `usp_auto_vfa_mtr_datamain_chksum`.
- Cập nhật mục lục `README.md` liên kết đủ 6 chương & 2 bài Lab.

### 3. Kết quả kiểm chứng thực tế
- **`py_compile`**: `mini_server.py`, `plc_simulator_mfa.py` — **PASS**.
- **Lab 1 (`:8090`)**: HTTP `200` trên `/` và `/echarts.min.js`, `POST /api/toggle-error/M01` chuyển `status=2`, WebSocket `/ws/oee` đẩy tick liên tiếp (`OEE=90.7% -> 89.8%`).
- **Lab 2 (`:6969 -> MySQL Trigger -> :8000`)**:
  - `GET :6969/` trả `200 (Hello World!)`.
  - Chạy `plc_simulator_mfa.py --line A20 --cycles 3 --interval 1`: cả 3 chu kỳ trả `HTTP 200 (Task queued for line A20)`.
  - `mfadb_data.vfa_mtr_datamain` ghi mới `30` dòng (`0 -> 30`).
  - Trigger MySQL tự động cập nhật `mfadb_main.vfa_mtr_sum_mainmax` máy `101`: `18238 -> 18250 (+12)`.
  - `ws://127.0.0.1:8000/ws/dashboard/` phản hồi `iIsCollectData=1`, `OEE=92.6%`; `service_error.log` trống (0 lỗi).
- **Regression Check (`scripts/verify_host.py`)**: **25/25 PASS**; 4 dịch vụ chính (`MySQL :3306`, `MFAServer :8000`, `MFAWeb API :8001`, `MFAWeb UI :3000`) đang chạy ổn định.
