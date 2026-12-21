# Chương 3 — Cách Show Dữ Liệu Lên Màn Hình Dashboard (WebSocket & REST API)

Sau khi dữ liệu đã nằm gọn trong `mfadb_main`, làm sao để trình duyệt vẽ ra được đồng hồ OEE, biểu đồ cột sản lượng theo giờ, Top 10 lỗi, hay bảng phân tích đa ngày? Dự án đang sử dụng **2 kỹ thuật hiển thị phổ biến nhất hiện nay** ở 2 project.

---

## 1. Mô hình 1: `MFAServer` (`:8000`) — WebSocket Push 2 giây + ECharts

Phù hợp cho **TV treo tường tại xưởng** (chỉ mở trình duyệt để đó, số tự nhảy mỗi 2 giây).

```mermaid
sequenceDiagram
    participant TV as Trình duyệt TV (HTML + JS + ECharts)
    participant URL as Django urls.py & views.py
    participant WS as Daphne ASGI + consumers.py
    participant Cache as Single-Flight Cache (TTL 2s)
    participant DB as MySQL Stored Procedures

    TV->>URL: GET /vfa_dashboard/vfa_maindashboard/line/a20/vn/
    URL-->>TV: Trả khung HTML rỗng + nhãn đa ngôn ngữ + JS ECharts
    TV->>WS: Kết nối WebSocket ws://<host>:8000/ws/dashboard/
    TV->>WS: Gửi 1 gói duy nhất: {"type":"init","sReportType":"line","sLineCd":"A20","sLanguageCd":"vn"}
    loop Mỗi 2 giây (vòng lặp send_data_loop)
        WS->>Cache: Kiểm tra khóa ("line", "line", "A20", "vn")
        alt Chưa có cache hoặc quá 2 giây
            Cache->>DB: Gọi _01_oee_ext1, _09_oee, _10_oee, _02_oee_ext1, _05_oee...
            DB-->>Cache: Kết quả tính OEE & thiết bị
            Cache->>Cache: Đóng gói 1 chuỗi JSON (~18 KB) lưu trong 2 giây
        end
        Cache-->>WS: Trả chung 1 chuỗi JSON cho mọi TV cùng xem Line A20
        WS-->>TV: Đẩy JSON {"type":"dashboard_data", "data":{...}}
        TV->>TV: Gọi chart.setOption(...) cập nhật tất cả biểu đồ trên màn hình
    end
```

### Bí mật giúp 100 TV mở cùng lúc không làm sập MySQL (`consumers.py`)
Trong [consumers.py](file:///D:/MFA_IOT_DASHBOARD-main/mfa_iot_dashboard/MFAServer/vfa_dashboard/consumers.py#L24-L51), nhóm phát triển sử dụng kỹ thuật **Single-Flight Cache (TTL = 2 giây)**:
- Khóa cache gồm `(cache_prefix, report_type, line_cd, language_cd)`.
- Nếu 50 màn hình cùng mở xem Line `A20` tiếng Việt, chỉ có **1 luồng duy nhất** giữ `asyncio.Lock` đi gọi Stored Procedure MySQL; 49 màn hình còn lại chờ rồi dùng chung đúng chuỗi JSON đã serialize đó.
- Nhờ vậy tải DB tăng theo **số lượng Line**, không tăng theo **số lượng màn hình TV**!

---

## 2. Mô hình 2: `MFAWeb` (`:3000` & `:8001`) — API-First REST + React SPA

Phù hợp cho **quản lý / kỹ sư phân tích** (bấm lọc ngày, ca, phòng ban, drill-down 3 cấp, xuất Excel).

```mermaid
flowchart LR
    UI["1. Trình duyệt mở :3000<br/>React 18 + TypeScript + MUI v7<br/>(File tĩnh dist/ từ serve_frontend.mjs)"]
    CFG["2. Đọc config.ts (VITE_API_URL=auto)<br/>Tự ghép URL: http://&lt;hostname&gt;:8001"]
    API["3. FastAPI Backend (:8001)<br/>api/routes/productions.py<br/>api/routes/measurements.py"]
    REPO["4. Repository Layer<br/>repositories/productions.py<br/>Truy vấn SQLModel / SQLAlchemy"]
    DB[("MySQL mfadb_main")]
    CHART["5. Trả JSON theo chuẩn OpenAPI<br/>React vẽ ApexCharts + DataGrid"]

    UI --> CFG --> API --> REPO --> DB
    REPO --> CHART --> UI
```

**Vì sao kiến trúc này sạch và dễ bảo trì?**
- **Tách hoàn toàn Giao diện (Frontend) và Dữ liệu (Backend):** Frontend không bao giờ chạm thẳng vào MySQL; mọi số liệu đi qua REST API `/api/v1/...` có tài liệu tự động tại `http://127.0.0.1:8001/docs`.
- **Sinh code tự động (`openapi-ts`):** Khi Backend đổi tên cột JSON, chỉ cần chạy `npm run generate-client`, toàn bộ TypeScript types ở `frontend/src/client/` tự cập nhật theo — tránh lỗi gõ sai tên trường.
- **Drill-down 3 cấp:** Trên trang `/dashboard/production`, một API trả về tổng hợp theo Phòng (`62000` → `62100`, `62200`); khi click vào 1 phòng thì gọi API `/summary/line`; click vào 1 line lại gọi `/summary/equipment`.

---

## 3. Khi muốn thêm máy / line / biểu đồ mới thì làm ở đâu?

| Nhu cầu mở rộng | Nơi thao tác |
|---|---|
| **Thêm 1 máy mới vào Line `A20`** | Thêm dòng trong `list_equipment` (nhớ đặt `equipment_plc_cd = equipment_id` và `is_active = 1`), cấu hình PC đầu line gửi thêm phần tử cho máy đó trong khóa `"1"` của JSON. |
| **Thêm 1 Line mới (VD: `C01`)** | Thêm dòng trong `list_line` (`line_type='M', is_active=1`), tạo thiết bị cho line đó, tạo `vfa_work_plan` (`is_active=1`), rồi mở `http://127.0.0.1:8000/vfa_dashboard/vfa_maindashboard/line/c01/vn/`. |
| **Thêm biểu đồ mới trên `MFAServer`** | 1) Trả thêm mảng dữ liệu trong `vnm_dashboard_utils.py` → 2) Khai báo `<div id="myChart">` và gọi `echarts.init(...)` trong `vfa_db_maindashboard_debug.html`. |
| **Thêm màn hình/biểu đồ mới trên `MFAWeb`** | 1) Thêm hàm query ở `backend/app/repositories/` → 2) Mở endpoint ở `backend/app/api/routes/` → 3) Tạo component React ở `frontend/src/pages/` dùng ApexCharts. |
