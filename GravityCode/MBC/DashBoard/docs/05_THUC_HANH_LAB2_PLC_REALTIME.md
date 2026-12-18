# Chương 5 — Thực Hành Lab 2: Giả Lập PLC Bắn Vào Hệ Thống MFA Thật (`:6969` → MySQL → `:8000`)

Ở Lab 2, bạn sẽ không chạy mini server nữa mà **bắn gói JSON chuẩn nhà máy từ một script giả lập PC đầu line vào đúng dịch vụ thu thập `MFACollectorService (:6969)`**, để dữ liệu đi xuyên qua **Trigger MySQL thật** và làm **Dashboard `MFAServer (:8000)` nhảy số live**!

---

## 1. Chuỗi đường đi của dữ liệu trong Lab 2

```
[plc_simulator_mfa.py]  --(POST JSON 6 khóa mỗi 2s)-->  [MFACollectorService :6969]
                                                                  |
                                                 INSERT mfadb_data.vfa_mtr_datamain
                                                                  |
                                                Trigger AFTER INSERT + chksum MySQL
                                                                  |
                                                Cập nhật mfadb_main.vfa_mtr_sum_mainmax
                                                                  |
[Trình duyệt xem :8000] <--(WebSocket 2s/lần)--  [MFAServer :8000]
```

---

## 2. Các bước chạy Lab 2 từng bước

### Bước 1: Đảm bảo hệ thống host chính đang chạy
Nếu chưa bật, nháy đúp [scripts/start_all_host.bat](../../scripts/start_all_host.bat) (đợi MySQL `:3306` và `MFAServer :8000` chạy lên).
Nếu đã sang ngày/ca mới, chạy [scripts/refresh_demo_today.bat](../../scripts/refresh_demo_today.bat) để ca hiện tại (`VfaWorkPlan`) đang `is_active = 1`.

### Bước 2: Bật `MFACollectorService` (Cổng `6969`)
Nháy đúp file [lab2_plc_simulator/start_collector_6969.bat](lab2_plc_simulator/start_collector_6969.bat).
- Cửa sổ terminal sẽ chạy `mfaCollectorService.py` (dùng venv riêng `D:\MFA_IOT_DASHBOARD-main\_runtime\venvs\collector`).
- Kiểm tra nhanh bằng trình duyệt vào `http://127.0.0.1:6969/` → thấy chữ `Hello World!` là Collector đã sẵn sàng nhận dữ liệu.

### Bước 3: Mở sẵn màn hình `MFAServer` Line `A20` trên trình duyệt
Mở Chrome/Edge vào:
`http://127.0.0.1:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/`
Ghi nhớ con số **Sản lượng hiện tại** đang hiển thị trên màn hình (ví dụ `1.700` pcs).

### Bước 4: Chạy giả lập PLC Line `A20`
Nháy đúp file [lab2_plc_simulator/run_plc_simulator.bat](lab2_plc_simulator/run_plc_simulator.bat) (chạy [plc_simulator_mfa.py](lab2_plc_simulator/plc_simulator_mfa.py)).
- Script sẽ đọc sản lượng đang có của 10 máy line `A20` trong DB, sau đó cứ **2 giây** cộng thêm `+2..+4` sản phẩm/máy, đóng gói đúng 25 cột vào JSON 6 khóa và bắn `POST http://127.0.0.1:6969/maindata_new02`.
- Quan sát 3 chỗ cùng lúc:
  1. Cửa sổ `plc_simulator_mfa.py` in: `[Chu kỳ 001] ... | SL 110=1703 | HTTP 200: {"message":"Task queued for line A20",...}`.
  2. Cửa sổ `MFACollectorService` ghi log đã xử lý batch `A20, ... Qty:10|0|0|0|0`.
  3. **Trên trình duyệt `:8000`, con số Sản lượng, biểu đồ PQTY và OEE tự động tăng theo từng chu kỳ mà không cần bấm F5!** (Cứ mỗi chu kỳ thứ 10, máy số 4 còn giả lập chuyển sang màu đỏ báo lỗi `101` để bạn quan sát màu trạng thái thay đổi trên TV.)

---

## 3. Tự kiểm tra trực tiếp trong MySQL (tùy chọn nâng cao)

Mở PowerShell chạy lệnh sau để thấy rõ dữ liệu thô vừa chui vào `mfadb_data` và kết quả Trigger đã cập nhật sang `mfadb_main`:

```powershell
D:\MFA_IOT_DASHBOARD-main\_runtime\mysql\bin\mysql.exe -u tannhat -ptannhatamr -h 127.0.0.1 -e "SELECT COUNT(*) AS raw_rows, MAX(mtr_main_trans_date) AS last_raw FROM mfadb_data.vfa_mtr_datamain WHERE mtr_main_line_cd='A20'; SELECT ms.mtr_mst_equip_cd, mx.mtr_summx_pro_qty, mx.mtr_summx_equip_status, mx.mtr_summx_trans_date FROM mfadb_main.vfa_mtr_sum_master ms JOIN mfadb_main.vfa_mtr_sum_mainmax mx ON ms.mtr_mst_id=mx.mtr_mst_id AND ms.mtr_mst_work_date=mx.mtr_mst_work_date WHERE ms.mtr_mst_line_cd='A20' AND ms.mtr_mst_work_date=CURDATE() ORDER BY ms.mtr_mst_equip_cd;"
```

---

## 4. Các lỗi thường gặp khi thử nghiệm Lab 2

| Triệu chứng | Nguyên nhân & Cách xử lý |
|---|---|
| `plc_simulator_mfa.py` báo lỗi kết nối `127.0.0.1:6969` | Bạn chưa chạy bước 2 (`start_collector_6969.bat`). |
| `plc_simulator_mfa.py` báo chưa có dữ liệu ca hiện tại | Đã sang ngày/ca mới hoặc chưa chạy `seed_demo_data.py`. Hãy chạy `scripts/refresh_demo_today.bat`. |
| Collector nhận HTTP `200`, bảng `mfadb_data.vfa_mtr_datamain` có dòng mới nhưng `:8000` không nhảy số | Kiểm tra 2 điều kiện trong Chương 1 & 2: (1) `vfa_work_plan` có dòng `is_active=1` bao trùm giờ hiện tại chưa? (2) `list_equipment.equipment_plc_cd` có khớp `mtr_main_equip_cd` không? |
| Khi muốn dừng giả lập PLC | Nhấn `Ctrl + C` ở 2 cửa sổ Lab 2 (`run_plc_simulator.bat` và `start_collector_6969.bat`). Hệ thống web `:8000` và `:3000` vẫn chạy bình thường. |
