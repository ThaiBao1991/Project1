# VDM eSign Form & PDF Standardizer (`StampIntraFix`) — Hướng dẫn sử dụng v1.1

Ứng dụng Desktop Python (`tkinter` + `win32com` + `PyMuPDF`) chạy **100% offline**, an toàn với **Trend Micro Apex One** (không đóng gói `.exe`), giúp **chuẩn hóa file Excel / PDF / Word** trước khi trình ký **và căn chỉnh lại dấu đỏ / gạch chéo `/` trên PDF đã ký VDM eSign**.

> **Cam kết an toàn:** Ứng dụng **KHÔNG bao giờ ghi đè file gốc**. Mọi file kết quả đều được lưu thành file mới (mặc định trong `Output\`, hoặc cùng thư mục file gốc kèm hậu tố `_eSign_<MaForm>` / `_CanDau`).

---

## 1. Cách khởi chạy nhanh (1-click)
- Nhấn đúp file **[Mo_App_eSign.bat](./Mo_App_eSign.bat)**.
- (Hoặc chạy từ Terminal: `python -X utf8 app.py`).
- Trong giao diện App, bấm nút **`? Hướng dẫn`** ở góc trên bên phải hoặc các nút **`?`** nhỏ cạnh từng mục để xem hướng dẫn nhanh đúng chỗ bạn đang thao tác (rê chuột vào nút **`?`** để xem gợi ý tức thì).

### Yêu cầu môi trường
- Python 3.x kèm `pywin32` (`win32com`) và `PyMuPDF` (`fitz`).
- Microsoft Excel (và Word nếu xử lý `.docx`) để dùng Phương pháp A / xuất PDF từ Office.

---

## 2. Bảng chọn nhanh: Khi nào dùng Tab nào / Phương pháp nào?

| Tình huống thực tế | Nên chọn | Lý do |
|---|---|---|
| Có file **Excel** gốc, bảng vừa phải (≤ ~8 cột) | **Tab 1 — Phương pháp A** | Sửa triệt để file Excel (`Calibri 11`, khóa `Zoom 80%`, neo `A1`, `Print_Area` sạch) để các lần sau mở trên máy nào xuất PDF cũng chuẩn |
| File **Excel** bảng rất rộng (10–15 cột, VD: VDA6.3) hoặc đầu vào là **Word / PDF chưa ký** | **Tab 1 — Phương pháp B** | Giữ nguyên bố cục bảng gốc sắc nét, tự cắt/che khung ký cũ và vẽ khung ký vector mới khớp 100% tọa độ VDM |
| Cần chuẩn hóa **nhiều file / cả thư mục** cùng 1 loại biểu mẫu | **Tab 2 — Batch** | Tự động dùng cấu hình đang chọn ở Tab 1 để xử lý hàng loạt |
| Cần **thêm/sửa/xóa** mẫu đóng dấu hoặc cập nhật lại tọa độ từ SQL Server | **Tab 3 — Danh mục** | Quản lý `config\esign_catalog.json` và đồng bộ read-only từ `imdb_vdm` |
| File **PDF đã qua VDM eSign** bị đóng dấu lệch ô / đè tiêu đề (có dấu đỏ & gạch chéo `/`) | **Tab 4 — Căn chỉnh dấu PDF đã ký** | Dịch trực tiếp dấu tròn & gạch chéo `/` bằng vector (lossless), giữ nguyên font gốc, `SeqNo` và mã QR |

---

## 3. 6 nguyên nhân thực tế khiến xuất PDF đóng dấu lệch ô giữa 2 máy

Đối chiếu trực tiếp từ ruột XML của 2 file mẫu trong `reference\forms_sample\`:
- Chuẩn: `ESIGN_E114-005_Excel (A4-Doc).xlsx`
- Lệch giữa các máy: `LIST TONG HOP COMMENT VDA6.3.xlsx`

| # | Nguyên nhân | Hậu quả khi đổi máy | Cách App tự động sửa |
|---|---|---|---|
| 1 | Bật **`Fit to 1 page wide`** (`fitToPage="1"`) thay vì khóa `Adjust to: 80%` | Excel tự tính lại `% scale` khác nhau trên từng máy → dịch khung dấu 10–15 mm | Tắt `FitToPagesWide/Tall = False`, khóa cứng `Zoom = 80%` |
| 2 | Font mặc định `Normal` là font lạ (VD: **`Univers 10`**) | Máy thiếu font `Univers` quy đổi độ rộng cột A..K khác máy có font | Đổi `Normal` → **`Calibri 11`** (có sẵn trên 100% Windows) |
| 3 | Khung ký neo ở **Cột B** (`col=1`) và trải 4 hàng | Độ rộng Cột A lệch nhẹ là khung ký trượt ngang theo | Gỡ khung cũ, dán khung chuẩn neo **`A1` (`col=0, row=0`, `absolute`)** |
| 4 | Khổ giấy / máy in lưu kèm (VD: A3 trên `\\vdm-avs1\KENSA`) | Máy chỉ có driver A4 tự ép/cắt khổ giấy → đổi hệ tọa độ PDF | Chuẩn hóa đúng `PaperSize`, `Orientation`, `Margins` của mẫu đích |
| 5 | Thiếu `Print_Area` + `AutoFilter` kéo sang cột trống | Từng bản Excel tự tính vùng co giãn khác nhau | Khóa `Print_Area` sát dữ liệu thực, bỏ cột trống thừa |
| 6 | Không có ký tự tự dò La Mã (`Ⅰ, Ⅱ, Ⅲ`) | eSign đóng dấu bằng tọa độ cứng `(CoordinatesX, CoordinatesY)` | Vẽ & kiểm chứng trực quan vòng tròn dấu đỏ `r = 18 pt` đúng công thức server `EDPServlet.vdm_createSeal` |

---

## 4. Hướng dẫn chi tiết từng Tab

### Tab 1 — Chuẩn hóa 1 File & Xem trước dấu đỏ
1. **Chọn Chế độ mẫu (thanh phía trên):**
   - **Chế độ 1 (Theo File Gốc chuẩn):** chọn 1 file Excel chuẩn bất kỳ (VD: `ESIGN_E114-005_Excel (A4-Doc).xlsx`). App tự đọc khổ giấy, tỉ lệ, lề và tọa độ dấu.
   - **Chế độ 2 (Theo Danh mục VDM):** lọc nhóm hoặc gõ từ khóa tìm nhanh (VD: `A3 ngang`, `E114-008`, `RBA`) trong 28 loại chuẩn đã nạp sẵn **offline**.
2. **① File cần chỉnh:** chọn `.xlsx/.xlsm/.xls/.pdf/.docx` và chọn đúng **Sheet** (nếu là Excel).
3. **③ Chẩn đoán nguyên nhân lệch:** bảng so sánh `Hiện tại` vs `Chuẩn đích` đánh dấu `PASS` (xanh), `WARN` (vàng), `FAIL` (đỏ).
4. **④ Chọn Phương pháp A hoặc B:**
   - **Phương pháp A:** tạo file Excel mới chuẩn + xuất PDF. Trên Windows có driver `Microsoft Print to PDF` tự xuất nhầm **US Letter (`612×792 pt`)** dù Excel đặt A4, App **tự động phát hiện và chuẩn lại về đúng A4 `595×842 pt`** neo góc trái trên.
   - **Phương pháp B:** giữ nguyên nội dung bảng gốc, đặt dưới khung ký vector mới.
     - **Tự động xóa khung ký cũ / nét gạch thừa:** Khi ô `Cắt mép trên PDF cũ (pt)` để **`0`**, App tự dò cụm ô ký cũ ở đầu trang nguồn:
       - *Nếu không có logo/tiêu đề cùng hàng ngang:* tự động **cắt (`crop`)** ngay dưới đáy khung ký cũ để hết sạch nét gạch hình chữ U dưới ô ký.
       - *Nếu có logo/tiêu đề nằm bên cạnh:* tự động **che trắng (`redact`)** đúng vùng khung ký cũ để giữ nguyên logo/nội dung.
     - Nếu gặp file đặc biệt muốn cắt cố định, nhập tay số pt vào ô `Cắt mép trên PDF cũ (pt)` (VD: `80–90 pt`).
     - Mục `Đóng khung ký ở`: `first` (trang đầu), `last` (trang cuối), hoặc `all` (mọi trang).
5. **⑤ Tùy biến 8 ô ký:**
   - Bấm **`Đọc từ file nguồn`** để tự nhận diện ô đang hiện (hoặc chọn nhanh **`Chỉ bật 4 ô phải`** / **`Bật tất cả mặc định`**).
   - Bỏ tick ô không dùng: App **ẩn viền & chữ** nhưng **vẫn giữ nguyên vị trí khoảng trống** để các ô còn lại không xê dịch tọa độ.
   - Dùng dấu `|` để xuống dòng trong nhãn (VD: `Phụ trách | Creator`).
6. **Khung xem trước dấu đỏ bên phải:**
   - Bật **`Vòng tròn dấu đỏ VDM (r=18pt)`** và **`Mã đơn & QR`** để xác nhận mọi dấu nằm gọn trong ô trước khi tải lên hệ thống eSign.

### Tab 2 — Xử lý Hàng loạt (Batch)
- Thiết lập xong mẫu chuẩn, phương pháp (A/B), 8 ô ký và thư mục xuất ở **Tab 1**.
- Sang **Tab 2** → **`Thêm nhiều file...`** hoặc **`Thêm cả thư mục...`** → bấm **`▶ Chạy xử lý hàng loạt`**.
- Cột `Trạng thái` và khung log dưới cùng báo rõ `OK` hoặc nguyên nhân lỗi từng file.

### Tab 3 — Quản lý Danh mục Loại Đóng Dấu VDM
- Xem, tìm kiếm, thêm mới, chỉnh sửa hoặc xóa các loại biểu mẫu lưu tại `config\esign_catalog.json`.
- Nút **`🔄 Đồng bộ lại từ SQL imdb_vdm`** kết nối read-only tới máy chủ nội bộ `192.168.48.204` để cập nhật lại danh sách & tọa độ mới nhất.
- Cột `Lề (L,R,T,B,H,F)` gồm đúng 6 số cách nhau bằng dấu phẩy (đơn vị inch).

### Tab 4 — Căn chỉnh dấu PDF đã ký (Mới — v1.1)
Dùng cho file **PDF đã xuất từ VDM eSign** bị lệch dấu tròn đỏ hoặc gạch chéo `/` (VD: dấu trồi xuống đè dòng tiêu đề).

1. Bấm **`Chọn PDF...`** → App tự động phân tích và liệt kê từng phần tử tìm thấy trong bảng:
   - **`#`**: thứ tự phần tử từ trái sang phải.
   - **`Loại`**: `Dấu thường` (`r=18pt`), `Dấu ngày` (`r=20pt` có ngày tháng), hoặc `Gạch chéo /`.
   - **`Nội dung`**: chữ màu đỏ đọc được bên trong dấu tròn (tự lọc bỏ chữ đen tiêu đề bị đè).
   - **`Tâm (x,y)`**: tọa độ tâm hiện tại tính từ góc **dưới-trái** PDF (`pt`).
   - **`Ô đích`**: nhãn ô ký tương ứng được dò tự động.
   - **`Δx, Δy (pt)`**: độ dịch ngang (`+` sang phải, `-` sang trái) và dọc (`+` lên trên, `-` xuống dưới).
   - **`TT`**:
     - **`OK`** (xanh): nằm gọn và cân tâm ô ký.
     - **`LỆCH`** (vàng): lệch vị trí hoặc sát/tràn viền ô trước khi dịch.
     - **`TRÀN Ô`** (đỏ): ngay cả sau khi căn tâm vẫn rộng/cao hơn ô (hãy bỏ chọn *Giữ nguyên độ dài gạch chéo /* hoặc chỉnh tay).
     - **`CHƯA CÓ Ô`** (xám): không tự dò được khung ô đích → nhập tay `Δx/Δy`.
2. **Xem trước trực quan bên phải:**
   - Khung **xanh dương nét đứt** = ô đích.
   - Chấm **đỏ** = tâm hiện tại; đường/chấm **xanh lá** = hướng dịch tới tâm ô đích.
3. **Chỉnh tay (tùy chọn):** bấm chọn 1 dòng trong bảng → sửa `Δx`, `Δy` hoặc bỏ tick `Áp dụng dịch` → bấm **`Lưu chỉnh tay`**. Bấm **`Đặt lại tự động`** để quay về giá trị App tự tính.
4. **Tùy chọn `Giữ nguyên độ dài gạch chéo / gốc`:**
   - **Bật (mặc định):** giữ nguyên kích thước gốc (VD: `40×40 pt`).
   - **Bỏ chọn:** tự co gọn gạch chéo `/` vừa khít khi ô đích hẹp hơn độ dài gạch gốc.
5. Bấm **`🚀 Xuất PDF đã căn dấu`** → lưu thành `<ten>_CanDau.pdf` (lossless vector, giữ nguyên font gốc, `SeqNo` và mã QR).

> **Lưu ý quan trọng về pháp lý / chữ ký số:** Nếu file PDF có chữ ký số mật mã (`/Type /Sig` + `/ByteRange`), App sẽ hiện cảnh báo đỏ vì việc sửa stream PDF sẽ làm mất hiệu lực chữ ký số mật mã. Với file đã phát hành chính thức trên VDM eSign, bản `_CanDau.pdf` chỉ nên dùng xem/in nội bộ — để có bản gốc hoàn toàn chuẩn, hãy chuẩn hóa file nguồn bằng **Tab 1** trước rồi trình ký lại trên hệ thống.

---

## 5. Xử lý nhanh các sự cố thường gặp

| Hiện tượng | Cách khắc phục |
|---|---|
| Đã dùng Phương pháp B nhưng còn **nét gạch hình chữ U** dưới 4 ô ký | Dùng bản v1.1 (đã tự động `crop`/`redact` khung ký cũ khi `Cắt mép trên = 0`), hoặc nhập tay `80–90 pt` |
| Bảng Excel 11 cột dùng Phương pháp A ở **A4 Dọc** bị co quá nhỏ / `####` ở cột ngày | Đổi mẫu sang **A3 Ngang (`E114-008`)** hoặc chuyển sang **Phương pháp B** |
| Máy Windows xuất PDF A4 nhưng dấu đỏ bị nhảy vọt lên ~50 pt | Kiểm tra log Phương pháp A có dòng *tự chuẩn lại khổ PDF từ US Letter → A4*; nếu dùng PDF có sẵn, dùng Phương pháp B |
| Tab 4 báo `CẢNH BÁO: File có chữ ký số mã hóa` | Không ghi đè file gốc; cân nhắc chuẩn hóa từ file Excel nguồn bằng Tab 1 và trình ký lại |
| Excel chạy ngầm bị treo sau khi tắt đột ngột | Đóng bằng nút X bình thường của App; nếu lỗi COM do file Excel đang mở, đóng file nguồn rồi thử lại |

---

## 6. Cấu trúc thư mục dự án

```text
StampIntraFix\
├── Mo_App_eSign.bat                    # Launcher 1-click (an toàn Trend Micro)
├── app.py                              # Giao diện Desktop 4 Tab + nút ? & tooltip
├── README_HuongDan.md                  # Tài liệu hướng dẫn sử dụng này (v1.1)
├── ProjectLog.md                       # Nhật ký thay đổi & kết quả kiểm thử
├── FilesRegistry.md                    # Danh sách đăng ký toàn bộ file dự án
├── config\
│   └── esign_catalog.json              # 28 loại văn bản & tọa độ chuẩn VDM (offline)
├── core\
│   ├── __init__.py                     # Hằng số khổ giấy, nhãn chuẩn, helper
│   ├── catalog.py                      # Đọc/ghi JSON, tìm kiếm, đồng bộ SQL imdb_vdm
│   ├── excel_inspector.py              # Giải phẫu OOXML + chẩn đoán PASS/WARN/FAIL
│   ├── excel_fixer.py                  # Phương pháp A (Excel COM + khóa 80% + neo A1 + fix Letter→A4)
│   ├── pdf_engine.py                   # Phương pháp B (tự xóa khung cũ + vector box + Preview dấu đỏ)
│   └── stamp_realigner.py              # Tab 4: tự dò & dịch lossless dấu đỏ / gạch / trên PDF đã ký
├── templates\                          # 25 file form mẫu gốc copy từ C:\imart\doc\imart\reports\esign\
├── Output\                             # Thư mục mặc định lưu file kết quả (không ghi đè gốc)
└── reference\
    ├── forms_sample\                   # 2 file mẫu kiểm thử (E114-005 & VDA6.3)
    ├── sql\                            # TSV dump gốc từ imdb_vdm (DocumentList & Coordinates)
    └── imart_esign_src\
        ├── java\                       # ESignUtils.java, ESignServlet.java, EDPServlet.java
        └── vdmesignjsp\                # Toàn bộ 9 file JSP của module Ký điện tử IMVDM
```
