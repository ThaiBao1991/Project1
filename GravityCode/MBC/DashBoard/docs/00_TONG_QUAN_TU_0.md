# Chương 0 — Tổng Quan Từ Con Số 0: Bản Đồ Toàn Hệ Thống MFA IoT Dashboard

Tài liệu này dành cho người **bắt đầu từ con số 0** (kỹ sư dây chuyền, bảo trì, hoặc người mới làm quen với Web/IoT nhà máy) để hiểu toàn bộ chuỗi hoạt động: **làm thế nào dữ liệu từ một chiếc máy đang chạy ngoài xưởng đi tới được biểu đồ nhảy số realtime trên màn hình TV và báo cáo phân tích cho quản lý**.

---

## 1. Dashboard IoT nhà máy là gì? Khác gì Excel?

| Tiêu chí | Báo cáo Excel truyền thống | Hệ thống MFA IoT Dashboard |
|---|---|---|
| **Cách thu thập** | Công nhân ghi giấy rồi cuối ca nhập tay vào Excel. | Máy/PLC tự gửi số liệu lên máy chủ **mỗi 1–2 giây**. |
| **Độ trễ thông tin** | Cuối ca hoặc sáng hôm sau mới biết hôm qua chạy đạt hay không. | Biết **ngay lập tức** máy nào đang lỗi, tốc độ tụt, sản lượng lệch mục tiêu. |
| **Hiển thị** | Bảng tĩnh, tự mở file xem từng máy. | Treo màn hình TV đầu line tự động cập nhật + web phân tích nhiều ngày cho quản lý. |

---

## 2. Từ điển 10 thuật ngữ cốt lõi (Giải thích bình dân)

1. **PLC (Programmable Logic Controller):** Bộ não điều khiển đặt trong tủ điện của từng máy sản xuất (Mitsubishi, Siemens, Omron...). PLC đếm từng sản phẩm ra, biết máy đang chạy hay đang báo lỗi gì, lưu trong các ô nhớ gọi là **thanh ghi (Register / Data memory)** như `D100`, `D101` hoặc bit `M0`.
2. **Edge PC (PC đầu line / IPC):** Một máy tính công nghiệp nhỏ đặt ngay cạnh dây chuyền, có nhiệm vụ đọc thanh ghi từ PLC rồi gửi lên máy chủ trung tâm qua mạng nội bộ (LAN).
3. **HTTP POST & GET:** Hai cách trình duyệt hoặc chương trình nói chuyện với máy chủ:
   - **`GET`**: Xin lấy dữ liệu về để xem (ví dụ mở trang web, lấy danh sách phòng ban).
   - **`POST`**: Gửi gói dữ liệu lên để máy chủ lưu/xử lý (ví dụ PC đầu line gửi gói số liệu sản xuất lên Collector).
4. **JSON:** Định dạng văn bản gọn nhẹ dùng để gói dữ liệu truyền qua mạng, trông giống từ điển cặp khóa-giá trị: `{"line": "A20", "qty": 1500}`.
5. **REST API:** Quy ước địa chỉ URL chuẩn để frontend (giao diện) hỏi backend (máy chủ) lấy dữ liệu lịch sử, ví dụ `GET /api/v1/production/summary/line?line_cd=A20`.
6. **WebSocket (`ws://`):** Đường ống kết nối **mở liên tục 2 chiều** giữa trình duyệt và máy chủ. Khác với HTTP bình thường (phải bấm F5 hoặc hỏi đi hỏi lại), với WebSocket thì cứ **mỗi 2 giây** máy chủ tự động **đẩy thẳng** số liệu mới xuống trình duyệt — giúp TV treo tường tự nhảy số mượt mà.
7. **Database (MySQL) — Table, Trigger & Stored Procedure:**
   - **Table (Bảng):** Nơi chứa dữ liệu theo hàng và cột giống sheet Excel.
   - **Trigger (Cò súng tự động):** Đoạn code gắn vào bảng; hễ có 1 dòng dữ liệu thô mới chui vào (`INSERT`), Trigger tự động kích hoạt ngay lập tức mà chương trình Python bên ngoài không cần gọi thêm.
   - **Stored Procedure (Thủ tục lưu sẵn):** Hàm xử lý nghiệp vụ viết bằng SQL chạy ngay trong lòng MySQL (ví dụ: tính OEE, lọc Top 10 lỗi).
8. **Port (Cổng mạng):** Số "cửa" phân biệt các dịch vụ chạy trên cùng một máy tính:
   - `3306`: MySQL Database
   - `6969`: `MFACollectorService` (nhận dữ liệu từ PLC/PC đầu line)
   - `8000`: `MFAServer` (Dashboard Realtime TV)
   - `8001`: `MFAWeb` Backend API
   - `3000`: `MFAWeb` Frontend Giao diện React
9. **`127.0.0.1` vs IP LAN vs Tên máy Domain:**
   - `127.0.0.1` (hoặc `localhost`): luôn là **"chính máy đang ngồi"**, người khác không vào được.
   - `192.168.43.172`: **IP LAN** của máy này trong mạng công ty.
   - `D13610926.vdm.mabuchi-motor.co.jp`: **Tên máy Domain** cố định trong công ty (ưu điểm: lỡ DHCP đổi số IP thì tên này vẫn trỏ đúng về máy bạn).
10. **Windows Firewall:** "Bảo vệ cổng" mặc định của Windows. Cho phép chính máy mình xem `127.0.0.1`, nhưng chặn máy khác gọi vào cổng `8000`/`3000` cho tới khi bạn cho phép mở cổng (file `scripts/open_firewall_admin.bat`).

---

## 3. Bản đồ kiến trúc 4 tầng của dự án `MFA_IOT_DASHBOARD`

```mermaid
flowchart TB
    subgraph T1["Tầng 1: Hiện trường xưởng (Field / Edge)"]
        PLC["PLC & Cảm biến trên máy<br/>(Đếm sản phẩm, trạng thái, mã lỗi, trị đo)"]
        Edge["PC đầu line (Edge PC)<br/>Đọc PLC mỗi 1-2s -> Đóng gói JSON 6 khóa"]
        PLC --> Edge
    end

    subgraph T2["Tầng 2: Tiếp nhận (Ingestion — Port 6969)"]
        Col["MFACollectorService<br/>(Python + Flask + Waitress + Queue theo Line)<br/>Nhận POST /maindata_new02"]
    end

    subgraph T3["Tầng 3: Lưu trữ & Tính toán (MySQL 8.4 — Port 3306)"]
        Raw["DB mfadb_data (6 bảng thô)<br/>vfa_mtr_datamain, dataerror, datameasure..."]
        Trig["BEFORE & AFTER INSERT Trigger<br/>Kiểm tra Gate VfaWorkPlan.is_active=1<br/>Tính toán & chốt số liệu"]
        Main["DB mfadb_main (69 bảng + 51 Stored Proc)<br/>vfa_mtr_sum_master, _mainmax, _bymin, _dataerror..."]
        Raw --> Trig --> Main
    end

    subgraph T4["Tầng 4: Trình diễn (2 Hệ thống Web Dashboard)"]
        S1["Project 1: MFAServer (Port 8000)<br/>Django + Channels + Daphne + ECharts<br/>WebSocket đẩy mỗi 2s -> TV đầu line, Dept, M04/M05"]
        S2["Project 2: MFAWeb (API 8001 + UI 3000)<br/>FastAPI + SQLModel + React TS + ApexCharts<br/>REST API Drill-down -> Quản lý phân tích lịch sử"]
    end

    Edge -- "HTTP POST JSON" --> Col
    Col -- "INSERT batch" --> Raw
    Main -- "Stored Proc + Single-Flight Cache" --> S1
    Main -- "SQLModel Query + OpenAPI" --> S2
```

### Tại sao lại tách thành 2 project Web riêng?

| Tiêu chí | Project 1: `MFAServer` (`:8000`) | Project 2: `MFAWeb` (`:3000` + `:8001`) |
|---|---|---|
| **Đối tượng xem** | Công nhân, Tổ trưởng nhìn **TV treo tại line**. | Quản lý, KTV ngồi máy tính **phân tích đa ngày**. |
| **Đặc điểm dữ liệu** | **Realtime** (tự nhảy mỗi 2 giây, không cần thao tác). | **Lịch sử & Drill-down** (lọc từ ngày–đến ngày, Phòng → Line → Máy). |
| **Công nghệ** | Django + Channels WebSocket + HTML Template + ECharts. | FastAPI (OpenAPI) + React TypeScript + MUI v7 + ApexCharts. |

---

## 4. Lộ trình tự học & thực hành 5 bước (Từ 0 → Làm chủ)

1. **Bước 1 (Đọc Chương 1):** Hiểu cách dữ liệu từ máy/PLC đi vào `MFACollectorService` (`:6969`) và cách tự viết code Python đọc PLC thật (Mitsubishi, Modbus, OPC-UA, RS232).
2. **Bước 2 (Đọc Chương 2):** Hiểu cách MySQL tự động lọc ca làm việc (`VfaWorkPlan` gate), chuyển dữ liệu thô thành bảng tổng hợp và tính ra `A`, `P`, `Q`, `OEE`.
3. **Bước 3 (Đọc Chương 3):** Hiểu cơ chế lấy dữ liệu từ DB vẽ lên trình duyệt bằng **WebSocket + ECharts** (`MFAServer`) và **REST API + React** (`MFAWeb`).
4. **Bước 4 (Thực hành Lab 1 — Chương 4):** Chạy `docs/lab1_mini_dashboard/run_lab1.bat` (`:8090`) — một Mini Dashboard siêu gọn tự code từ 0 để hiểu tận gốc WebSocket + ECharts + nút bấm gây lỗi.
5. **Bước 5 (Thực hành Lab 2 — Chương 5):** Chạy `MFACollectorService (:6969)` + `plc_simulator_mfa.py` để bắn gói JSON giả lập PLC vào **đúng hệ thống MFA thật** và quan sát `MFAServer (:8000)` tự động nhảy số!
