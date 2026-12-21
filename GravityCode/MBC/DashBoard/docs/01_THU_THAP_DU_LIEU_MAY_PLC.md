# Chương 1 — Thu Thập Dữ Liệu Thiết Bị Chạy Máy (Từ PLC Tới `:6969`)

Đây là chương trả lời trọn vẹn câu hỏi: **"Dữ liệu máy chạy ngoài xưởng đang được lấy bằng kiểu gì, định dạng ra sao, và nếu tự kết nối PLC công nghiệp mới bằng Python thì làm thế nào?"**

---

## Phần A: Giải phẫu cơ chế thu thập đang chạy thật trong dự án này

### 1. Luồng xử lý bên trong `MFACollectorService` (Port `6969`)

```mermaid
sequenceDiagram
    participant Edge as PC đầu line (Line A20)
    participant API as vfaCollectorServer.py (:6969)
    participant Q as Queue riêng từng Line
    participant DB as MySQL mfadb_data

    Edge->>API: HTTP POST /maindata_new02 (JSON 6 khóa)
    API-->>Edge: 200 OK {"message": "Task queued for line A20"}
    Note over API,Q: Tạo luồng worker_new() riêng cho mỗi Line<br/>Không bắt PC đầu line phải chờ DB ghi xong
    API->>Q: Đưa gói JSON vào hàng đợi của line
    Q->>Q: Gộp tối đa 500 dòng/lần (batching)
    Q->>DB: INSERT INTO vfa_mtr_datamain / dataerror / datameasure...
    Note over Q,DB: Nếu gặp Deadlock MySQL (1213): tự retry 5 lần<br/>Nếu vẫn lỗi: xuất backup_table_*.json vào backup/
```

**Những điểm kỹ thuật hay trong `MFACollectorService`:**
- **Hàng đợi tách theo từng Line (`line_queues[line_code]`):** Line `A20` và line `A37` có thread worker riêng nên không bị nghẽn chéo nhau ([vfaCollectorServer.py](file:///D:/MFA_IOT_DASHBOARD-main/mfa_iot_dashboard/MFACollectorService/vfaCollectorServer.py#L170-L283)).
- **Không hardcode câu SQL trong code Python:** Toàn bộ tên bảng và danh sách cột được đọc động từ file cấu hình [parameters0.txt](file:///D:/MFA_IOT_DASHBOARD-main/mfa_iot_dashboard/MFACollectorService/config/parameters0.txt) thông qua [vfaDataProcess.py](file:///D:/MFA_IOT_DASHBOARD-main/mfa_iot_dashboard/MFACollectorService/vfaDataProcess.py#L51-L194).
- **Chống mất dữ liệu khi Deadlock:** Khi nhiều thiết bị ghi đồng thời gây MySQL error `1213` (Deadlock), hệ thống tự ngủ `1s` và thử lại tối đa 5 lần; nếu vẫn thất bại sẽ dump ra thư mục `MFACollectorService/backup/`.

---

### 2. Cấu trúc gói JSON 6 khóa gửi lên `POST /maindata_new02`

Gói JSON do PC đầu line bắn lên **bắt buộc có đúng 6 khóa** (xem ví dụ thực tế trong [data.json](file:///D:/MFA_IOT_DASHBOARD-main/mfa_iot_dashboard/MFACollectorService/data.json)):

```json
{
  "1": [ [ ...25 cột dữ liệu sản xuất... ], [ ...máy 2... ] ],
  "2": [ [ ...13 cột chi tiết lỗi... ] ],
  "3": [ [ ...12 cột trị số đo... ] ],
  "4": [ [ ...9 cột thông số chương trình... ] ],
  "5": [ [ ...4 cột mất kết nối PLC... ] ],
  "line": "A20"
}
```

> **Quy tắc thứ tự khóa:** Code `vfaCollectorServer.py` lấy dữ liệu bằng `list(jsData.values())[0..5]`, nên **thứ tự 6 khóa phải giữ đúng `"1"`, `"2"`, `"3"`, `"4"`, `"5"`, `"line"`**. Nếu bảng nào ở chu kỳ đó không có dữ liệu thì gửi mảng rỗng `[]`.

#### Chi tiết 25 cột của khóa `"1"` → Bảng `mfadb_data.vfa_mtr_datamain` (quan trọng nhất)

| Vị trí | Tên cột trong `parameters0.txt` | Kiểu & Ví dụ thực tế | Ý nghĩa |
|---:|---|---|---|
| `0` | `mtr_main_trans_date` | `"2026-12-18 14:30:05.123000"` | Thời điểm PC đầu line chốt số liệu (rất quan trọng để chia ca & phút). |
| `1` | `mtr_main_line_cd` | `"A20"` | Mã dây chuyền (phải tồn tại trong `list_line`). |
| `2` | `mtr_main_dept_cd` | `"62100"` | Mã phòng ban (`list_department`). |
| `3` | `mtr_main_final_part_cd` | `"RS-555PH-22110"` | Mã thành phẩm cuối. |
| `4` | `mtr_main_equip_cd` | `"101"` | **Mã thiết bị phía PLC** — phải khớp cột `list_equipment.equipment_plc_cd`! |
| `5` | `mtr_main_serial_no` | `"SN101"` (hoặc `""`) | Số serial máy/PLC (nếu đổi serial giữa ca, DB hiểu là reset bộ đếm và cộng dồn). |
| `6` | `mtr_main_part_cd` | `"RS-555PH-22110"` | Mã bán thành phẩm đang chạy. |
| `7` | `mtr_main_pro_qty` | `3449` | **Tổng sản lượng lũy kế từ đầu ca** (số nguyên không âm, tăng dần). |
| `8` | `mtr_main_equip_status` | `1` / `2` / `3` | Trạng thái máy: `1` = Đang chạy, `2` = Đang lỗi, `3` = Đang chờ. |
| `9` | `mtr_main_reject_qty` | `12` | Tổng số phế phẩm lũy kế từ đầu ca. |
| `10` | `mtr_main_error_count` | `4` | Tổng số lần lỗi lũy kế từ đầu ca. |
| `11` | `mtr_main_online_time` | `28500` | Tổng thời gian bật/chạy máy (giây). |
| `12` | `mtr_main_errprocess_time` | `582` | Tổng thời gian máy dừng do lỗi (giây) — dùng tính **Availability (A)**. |
| `13` | `mtr_main_pause_time` | `120` | Tổng thời gian dừng không lỗi (giây). |
| `14` | `mtr_main_pre_wait_time` | `60` | Tổng thời gian chờ phôi công đoạn trước (giây). |
| `15` | `mtr_main_reject_lst` | `"1_12,0,0,...,0"` | Chi tiết số lượng từng loại phế phẩm cách nhau dấu phẩy. |
| `16` | `mtr_main_errworkprocess_time` | `450` | Thời gian công nhân thao tác xử lý lỗi (giây). |
| `17` | `mtr_main_online_time_spm` | `28500` | Thời gian chạy dùng tính tốc độ SPM (giây). |
| `18..22` | `mtr_main_wait_time_*` | `0` | Các loại thời gian chờ: `pre_process`, `next_process`, `assembly`, `rmv_scrap`, `clear`. |
| `23` | `mtr_main_prod_qty_lst` | `"0,410,980,1520,...,0"` | Chuỗi **13 mốc sản lượng lũy kế theo từng giờ** của ca (vẽ biểu đồ PQTY). |
| `24` | `mtr_main_errcode` | `-1` hoặc `101` | Mã lỗi hiện hành nếu máy đang lỗi (`-1`/`0` khi bình thường). |

#### Các khóa `"2"`, `"3"`, `"4"`, `"5"` tương ứng 4 bảng raw còn lại

| Khóa | Bảng MySQL (`mfadb_data`) | Số cột | Khi nào gửi? |
|---|---|---:|---|
| `"2"` | `vfa_mtr_dataerror` | 13 | Khi 1 lỗi vừa kết thúc (kèm `errcode`, `repair_time` giây, `hh/mm/ss`, `seqno`). |
| `"3"` | `vfa_mtr_datameasure` | 12 | Khi máy đo kiểm xong 1 mẫu (`type_id`, `real_val`, `min_val`, `max_val`, `prod_qty`). |
| `"4"` | `vfa_mtr_dataparameter` | 9 | Khi ghi nhận thay đổi thông số máy (`type_id`, `value`). |
| `"5"` | `vfa_mtr_dataconnection` | 4 | Khi PC đầu line mất kết nối tới PLC của 1 máy (`lost_trans_date`, `line_cd`, `equip_cd`, `status`). |

> **Cảnh báo cấu hình cực kỳ quan trọng (`equipment_plc_cd` vs `equipment_id`):**
> Trong `MFADBDump.sql`, trigger `vfa_mtr_datamain_AFTER_INSERT` tìm `equipment_id` từ `equipment_plc_cd = NEW.mtr_main_equip_cd`, sau đó truyền `equipment_id` đó vào `usp_auto_vfa_mtr_datamain_chksum` — mà bên trong procedure này lại truy vấn `WHERE equipment_plc_cd = ps_mtr_main_equip_cd`. Do đó trong thực tế và demo, **hãy đặt `equipment_plc_cd` trùng với `equipment_id`** (ví dụ đều là `"101"`, `"102"`...) để cả Trigger lẫn Stored Procedure khớp 100%.

---

## Phần B: Cách kết nối & đọc PLC công nghiệp thực tế bằng Python

Trong thực tế nhà máy, PC đầu line (Edge PC) cần nói chuyện trực tiếp với phần cứng máy thông qua **4 giao thức chuẩn** dưới đây rồi chuyển đổi về đúng gói JSON 6 khóa gửi lên `:6969`.

### 1. PLC Mitsubishi MELSEC (FX5U / Q / iQ-R) — MC Protocol (`pymcprotocol`)
Rất phổ biến trên các dây chuyền lắp ráp tự động Nhật Bản. Cài thư viện: `pip install pymcprotocol`.

```python
import pymcprotocol

# Bật sẵn MC Protocol (3E Binary) trên PLC cổng 5000
plc = pymcprotocol.Type3E()
plc.connect("192.168.10.50", 5000)

# Đọc liên tiếp 10 thanh ghi word từ D100..D109 (chứa sản lượng, phế phẩm, mã lỗi...)
d_regs = plc.batchread_wordunits(headdevice="D100", readsize=10)
qty_prod = d_regs[0]      # D100: Tổng sản lượng
qty_ng   = d_regs[1]      # D101: Phế phẩm
err_code = d_regs[2]      # D102: Mã lỗi hiện hành

# Đọc bit trạng thái từ M0..M2 (M0=Đang chạy, M1=Đang lỗi, M2=Đang chờ)
m_bits = plc.batchread_bitunits(headdevice="M0", readsize=3)
status = 2 if m_bits[1] else (1 if m_bits[0] else 3)

plc.close()
```

### 2. PLC đa hãng / Biến tần / Đồng hồ điện — Modbus TCP (`pymodbus`)
Dùng cho PLC Siemens S7-1200, Delta, Omron, đồng hồ công suất điện, bộ đếm xung Ethernet cổng `502`. Cài: `pip install pymodbus`.

```python
from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("192.168.10.60", port=502, timeout=3)
if client.connect():
    # Đọc 6 Holding Registers bắt đầu từ địa chỉ 0 (40001..40006)
    rr = client.read_holding_registers(address=0, count=6, slave=1)
    if not rr.isError():
        qty_prod = rr.registers[0]
        status   = rr.registers[1]  # 1=Run, 2=Error, 3=Wait
        err_code = rr.registers[2]
    client.close()
```

### 3. PLC hiện đại / Kepware / Siemens S7-1500 — OPC-UA (`asyncua`)
Đọc theo **tên Tag (NodeId)** thay vì phải nhớ địa chỉ thanh ghi D/register. Cài: `pip install asyncua`.

```python
import asyncio
from asyncua import Client

async def read_opcua():
    async with Client("opc.tcp://192.168.10.70:4840") as client:
        qty_node = client.get_node("ns=3;s=\"DB_OEE\".\"ProdQty\"")
        st_node  = client.get_node("ns=3;s=\"DB_OEE\".\"Status\"")
        qty_prod = await qty_node.read_value()
        status   = await st_node.read_value()
        return qty_prod, status

qty, st = asyncio.run(read_opcua())
```

### 4. Thiết bị đo kiểm cũ (Cân, Máy đo điện trở, Barcode) — Serial RS232 / RS485 (`pyserial`)
Cài: `pip install pyserial`.

```python
import serial

with serial.Serial(port="COM3", baudrate=9600, timeout=1) as ser:
    line_bytes = ser.readline()  # VD nhận: b"VAL:1.482,MIN:1.300,MAX:1.700\r\n"
    text = line_bytes.decode("ascii", errors="ignore").strip()
```

---

### 5. Mẫu vòng lặp chuẩn cho PC đầu line (Edge Agent)

Khi viết chương trình chạy trên PC đầu line ngoài xưởng, luôn áp dụng mẫu **3 lớp an toàn** sau:
1. **Đọc PLC mỗi 1–2 giây**: Nếu đọc lỗi (đứt cáp PLC), **không crash** mà gửi bản ghi vào khóa `"5"` (`vfa_mtr_dataconnection`) để Dashboard báo *"Mất kết nối thiết bị X"*.
2. **Đóng gói JSON 6 khóa** đúng thứ tự 25 cột của `parameters0.txt` và `POST` lên `http://<IP_Server>:6969/maindata_new02`.
3. **Bộ đệm offline (Local Buffer)**: Nếu mạng LAN tới server `:6969` bị gián đoạn tạm thời, ghi tạm gói JSON ra thư mục `pending_queue/*.json` trên ổ cứng PC đầu line; khi kết nối hồi phục thì tự động gửi bù theo thứ tự thời gian.
