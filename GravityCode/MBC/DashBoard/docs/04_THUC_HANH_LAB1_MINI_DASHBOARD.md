# Chương 4 — Thực Hành Lab 1: Tự Code Mini OEE Dashboard Từ Con Số 0

Trước khi đụng vào hệ thống lớn hàng chục nghìn dòng code (`MFAServer` + `MFAWeb`), bài Lab này giúp bạn **nhìn xuyên thấu toàn bộ cơ chế từ gốc đến ngọn** chỉ trong **2 file** (`mini_server.py` + `index.html`) chạy ở cổng **`8090`**, hoàn toàn độc lập với MySQL.

---

## 1. Kiến trúc của Lab 1

- [lab1_mini_dashboard/mini_server.py](lab1_mini_dashboard/mini_server.py):
  - Mô phỏng 3 máy đang chạy (`M01 - Máy Quấn Dây`, `M02 - Máy Ép Trục`, `M03 - Máy Kiểm Tra Cuối`).
  - Cứ **1 giây**, vòng lặp `simulator_loop()` cộng thêm sản lượng, tính `A`, `P`, `Q`, `OEE` bằng công thức chuẩn, rồi **đẩy gói JSON** xuống trình duyệt qua WebSocket `/ws/oee`.
  - Cung cấp API `POST /api/toggle-error/{machine_id}` để bạn bấm nút thử gây lỗi / sửa lỗi trực tiếp trên màn hình.
- [lab1_mini_dashboard/index.html](lab1_mini_dashboard/index.html):
  - Mở kết nối `new WebSocket("ws://.../ws/oee")`.
  - Mỗi khi có tin nhắn mới từ `ws.onmessage`, gọi hàm `render(data)` cập nhật 6 thẻ KPI, trạng thái 3 máy và **3 biểu đồ ECharts** (Gauge OEE, Bar sản lượng theo máy, Line xu hướng OEE).

---

## 2. Cách chạy & Tự thực hành (3 phút)

1. Nháy đúp vào file [lab1_mini_dashboard/run_lab1.bat](lab1_mini_dashboard/run_lab1.bat).
2. Mở trình duyệt Chrome/Edge vào: **`http://127.0.0.1:8090/`**.
3. **Thử nghiệm 1 — Quan sát nhảy số tự động:**
   - Nhìn góc trên phải: nhãn xanh **`WebSocket Live (1s/lần)`**.
   - Không cần bấm F5, bạn sẽ thấy `Sản lượng Line` tăng dần và biểu đồ đường OEE chạy liên tục mỗi giây.
4. **Thử nghiệm 2 — Gây lỗi máy & xem OEE tụt thật:**
   - Bấm nút đỏ **`Thử gây lỗi máy`** trên thẻ `M01 - Máy Quấn Dây`.
   - Quan sát ngay lập tức:
     - Thẻ `M01` chuyển viền đỏ **`ĐANG LỖI`**, cột `M01` trên biểu đồ chuyển màu đỏ, sản lượng `M01` đứng yên còn `Lỗi (s)` tăng lên.
     - Chỉ số **`Khả dụng (A)`** và **`OEE Tổng`** tự động giảm xuống!
   - Bấm **`Sửa xong -> Chạy lại`** để máy chạy bình thường trở lại, hoặc bấm **`Reset ca`** để về trạng thái ban đầu.

---

## 3. Tự đọc hiểu 4 đoạn code quan trọng trong Lab 1

| Bạn muốn hiểu phần nào? | Xem ở đâu trong Lab 1? | Nguyên lý cần nhớ |
|---|---|---|
| **Cách backend giữ số liệu & tính OEE** | Hàm `compute_oee_snapshot()` trong `mini_server.py` | Tách `run_sec`, `err_sec`, `qty`, `ng` cho từng máy rồi tính $A \times P \times Q / 10000$. |
| **Cách đẩy số realtime không cần F5** | `simulator_loop()` + `@app.websocket("/ws/oee")` | Server chủ động gọi `await ws.send_text(payload)` định kỳ mỗi 1 giây. |
| **Cách trình duyệt nhận và vẽ biểu đồ** | `connectWS()` + `render(data)` trong `index.html` | `echarts.init(...)` chỉ gọi **1 lần**, mỗi lần nhận JSON chỉ gọi `chart.setOption(...)` để cập nhật mượt không giật hình. |
| **Cách tương tác ngược từ Web về Server** | Hàm `toggleErr(id)` gọi `fetch("/api/toggle-error/...")` | Kết hợp **WebSocket** (Server → Browser nhận số realtime) và **HTTP POST** (Browser → Server gửi lệnh điều khiển). |

Sau khi chạy xong Lab 1 và thấy mọi thứ rất dễ hiểu, hãy chuyển sang **Chương 5 (Lab 2)** để thấy đúng nguyên lý này vận hành trên **hệ thống MFA thật với `MFACollectorService :6969` và Trigger MySQL**!
