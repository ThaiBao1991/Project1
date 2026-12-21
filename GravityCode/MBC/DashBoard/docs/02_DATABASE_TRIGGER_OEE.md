# Chương 2 — Database, Trigger Tự Động & Công Thức Tính OEE

Khi `MFACollectorService` vừa `INSERT` 1 dòng thô vào `mfadb_data.vfa_mtr_datamain`, chuyện gì xảy ra tiếp theo trong MySQL để biến các con số thô đó thành **OEE = 91.6%** trên màn hình? Chương này giải thích từng bước.

---

## 1. Kiến trúc 2 Database: `mfadb_data` vs `mfadb_main`

| Database | Vai trò | Các bảng tiêu biểu |
|---|---|---|
| **`mfadb_data`** *(Dữ liệu thô / Raw)* | Chỉ nhận `INSERT` thô từ `MFACollectorService` (:6969). Lưu vết toàn bộ gói tin gửi lên. | `vfa_mtr_datamain` (sản xuất), `vfa_mtr_dataerror` (lỗi), `vfa_mtr_datameasure` (đo đạc), `vfa_mtr_dataparameter`, `vfa_mtr_dataconnection`. |
| **`mfadb_main`** *(Danh mục & Tổng hợp)* | Chứa cấu hình danh mục (`list_*`), kế hoạch ca (`vfa_work_plan`), bảng tổng hợp nhanh cho Dashboard (`vfa_mtr_sum_*`) và 51 Stored Procedure. | `list_department`, `list_line`, `list_equipment`, `vfa_work_plan`, `vfa_mtr_sum_master`, `vfa_mtr_sum_mainmax`, `vfa_mtr_sum_main_bymin`, `vfa_mtr_sum_dataerror`, `vfa_mtr_sum_measure`. |

> **Tại sao `mysql_data/` nặng ~608 MB dù dữ liệu demo ít?**
> Các bảng lớn trong `MFADBDump.sql` được chia sẵn **Partition 22 năm (2025 → 2046) × 12 tháng = 264 phân vùng vật lý (`.ibd`) cho mỗi bảng**. Dù chưa có dòng nào, InnoDB vẫn tạo sẵn các tệp bảng rỗng theo thiết kế gốc của nhà máy để dữ liệu chạy nhiều năm không bị chậm khi truy vấn theo ngày/tháng.

---

## 2. Chuỗi phản ứng Trigger trong MySQL (Mỗi khi có 1 dòng từ PLC)

```mermaid
flowchart TD
    INS["MFACollectorService<br/>INSERT INTO mfadb_data.vfa_mtr_datamain"] --> T1
    T1["1. BEFORE INSERT Trigger<br/>Gọi usp_auto_vfa_work_plan_get()<br/>Tra list_shift theo giờ để gắn work_date & shift_cd"] --> T2
    T2["2. AFTER INSERT Trigger<br/>Gọi usp_auto_vfa_mtr_datamain_chksum()"] --> GATE
    GATE{"3. CỔNG GÁC (GATE)<br/>usp_auto_vfa_work_datatime_checknew<br/>Có vfa_work_plan.is_active=1 khớp giờ?"}
    GATE -- "KHÔNG CÓ" --> DROP["BỎ QUA HOÀN TOÀN (LEAVE lblSP)<br/>Không ghi vào mfadb_main!"]
    GATE -- "CÓ (Out = 1, 2, 3)" --> KEY["4. usp_auto_vfa_work_key_get()<br/>Lấy hoặc tạo 1 mtr_mst_id duy nhất<br/>cho (work_date, shift_cd, line_cd, equip_cd)<br/>+ cập nhật last_activity_date = NOW()"]
    KEY --> SUM["5. Cập nhật đồng thời các bảng summary:<br/>• vfa_mtr_sum_mainmax (lũy kế mới nhất)<br/>• vfa_mtr_sum_main_bymin (snapshot mỗi phút)<br/>• vfa_mtr_sum_main_byevent (trừ lỗi trong event)<br/>• vfa_mtr_sum_main_spm (tốc độ SPM tại giây = 00)"]
```

### ⚠️ Hai quy tắc sống còn hay gặp lỗi ngoài xưởng
1. **Cổng gác `vfa_work_plan.is_active = 1`:**
   - Nghiệp vụ nhà máy bắt buộc **line phải có kế hoạch ca + Work Order hợp lệ** mới được ghi nhận sản lượng.
   - Nếu quên mở/kích hoạt `vfa_work_plan` (`is_active = 1`) cho ngày & ca hiện tại, dữ liệu PLC gửi lên `mfadb_data` vẫn có nhưng **bị chặn hoàn toàn trước khi vào `mfadb_main`** — dashboard sẽ không nhảy số!
2. **Dấu hiệu nhận biết mất tín hiệu (`mtr_mst_last_activity_date`):**
   - Procedure `usp_dsblive_vfa_mtr_maindashboard_05_oee` kiểm tra `vfa_mtr_sum_master.mtr_mst_last_activity_date` có nằm trong **3 phút gần nhất** so với `NOW()` không.
   - Nếu quá 3 phút không có dòng mới từ Collector cập nhật `NOW()`, dashboard sẽ hiện cảnh báo *"Không nhận được dữ liệu PLC"*.

---

## 3. Công thức tính OEE chuẩn nhà máy (`OEE = A × P × Q`)

Toàn bộ công thức nằm trong `usp_dsblive_vfa_mtr_maindashboard_01_oee_ext1` và hàm `getOEEByLine()` ([vnm_dashboard_utils.py](file:///D:/MFA_IOT_DASHBOARD-main/mfa_iot_dashboard/MFAServer/vfa_dashboard/vnm_dashboard_utils.py)).

### Ý nghĩa 3 thành phần (ví dụ bằng con số thực tế)

Giả sử Line `A20` đang chạy Ca Ngày (`06:00` → hiện tại `10:00`, tức **240 phút mở ca**), công suất thiết kế `design_cap_qty = 2.200 pcs/giờ` (tương đương **36.67 pcs/phút**):

1. **A — Availability (Mức độ khả dụng — máy có chạy liên tục không?):**
   $$\text{A (\%)} = \frac{\text{Thời gian làm việc} - \text{Thời gian dừng lỗi}}{\text{Thời gian làm việc}} \times 100$$
   - Ví dụ: Trong 240 phút, tổng thời gian lỗi ngoài sự kiện là 7 phút → $A = (240 - 7) / 240 \times 100 = \mathbf{97.1\%}$.

2. **P — Performance (Hiệu suất tốc độ — máy chạy có đủ nhanh không?):**
   $$\text{P (\%)} = \frac{\text{Sản lượng thực tế}}{\frac{\text{Công suất thiết kế / giờ}}{60} \times \text{Thời gian làm việc}} \times 100$$
   - Ví dụ: Theo lý thuyết 240 phút phải làm được $36.67 \times 240 = 8.800\text{ pcs}$. Thực tế máy làm được $8.386\text{ pcs}$ → $P = 8.386 / 8.800 \times 100 = \mathbf{95.3\%}$.

3. **Q — Quality (Chất lượng — hàng làm ra có đạt chuẩn không?):**
   $$\text{Q (\%)} = \frac{\text{Sản lượng thực tế} - \text{Phế phẩm}}{\text{Sản lượng thực tế}} \times 100$$
   - Ví dụ: Trong $8.386\text{ pcs}$ có $109\text{ pcs}$ phế phẩm → $Q = (8.386 - 109) / 8.386 \times 100 = \mathbf{98.7\%}$.

4. **OEE Tổng hợp:**
   $$\text{OEE (\%)} = \frac{A \times P \times Q}{10.000} = \frac{97.1 \times 95.3 \times 98.7}{10.000} \approx \mathbf{91.3\%}$$

### Vai trò các cờ cấu hình trên từng máy (`list_equipment`)
- Một line có 10 máy nối tiếp nhau, **chỉ 1 máy cuối dây chuyền** bật `is_calculate_qty = 1` để chốt **sản lượng đầu ra chung của cả line** (tránh cộng 10 lần cùng 1 con motor).
- Các cờ `is_calculate_a`, `is_calculate_p`, `is_calculate_q` quy định máy nào được tham gia tính tổng A, P, Q của toàn line (được snapshot cố định vào `vfa_mtr_sum_master.mtr_mst_is_calc_*` từ lúc tạo ca để lịch sử không bị sai lệch nếu sau này sửa cấu hình).
- `is_calculate_motor / rotor / housing / endbell`: phân loại phế phẩm theo từng cụm chi tiết cho báo cáo tổng hợp & `MFAWeb`.
