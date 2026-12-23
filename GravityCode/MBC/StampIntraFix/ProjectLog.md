# ProjectLog — VDM eSign Form & PDF Standardizer (`D:\Bao\ChangePdfFile`)

> **Tách biệt hoàn toàn khỏi dự án `D:\Bao\Project KTXH`.** Mọi nguồn tham khảo (file mẫu, SQL dump, Java Servlet, JSP eSign) đều đã được sao chép vào `reference\` và `templates\` để dự án có thể phát triển độc lập về lâu dài. **Không bao giờ ghi đè file gốc.**

---

## 📅 Nhật ký công việc

### Ngày 2026-12-22 — Khởi tạo & Hoàn thiện phiên bản v1.0
- **Bối cảnh phát sinh:** So sánh 2 file Excel ký điện tử (`ESIGN_E114-005_Excel (A4-Doc).xlsx` và `LIST TONG HOP COMMENT VDA6.3.xlsx`) phát hiện 6 nguyên nhân kỹ thuật khiến xuất PDF từ 2 máy khác nhau đóng dấu eSign lệch ô (`fitToPage="1"`, font `Univers 10`, khung ký neo ở Cột B trải 4 hàng, khổ giấy/máy in A3 lưu kèm `\\vdm-avs1\KENSA`, thiếu `Print_Area` kèm `AutoFilter` cột L trống, không có ký tự tự dò La Mã `Ⅰ..Ⅹ`).
- **Tạo cấu trúc dự án độc lập tại `D:\Bao\ChangePdfFile\`:**
  - Sao chép 2 file mẫu gốc vào `reference\forms_sample\`.
  - Sao chép toàn bộ 25 file trong `C:\imart\doc\imart\reports\esign\` vào `templates\`.
  - Sao chép 3 file Java (`ESignUtils.java`, `ESignServlet.java`, `EDPServlet.java`) từ `IMVDM\src\vnm\imart\wf\addon\edp\` vào `reference\imart_esign_src\java\`.
  - Sao chép 9 file JSP (`vdmesignjsp\*.jsp`) từ `IMVDM\webapp\vdmesignjsp\` vào `reference\imart_esign_src\vdmesignjsp\`.
  - Xuất dữ liệu thật từ `192.168.48.204 / imdb_vdm` (`sqlcmd -f 65001`) ra `reference\sql\VDM_EDP_ESIGN_DocumentList.tsv` (28 dòng) và `VDM_EDP_ESIGN_Coordinates.tsv` (132 dòng).
  - Sinh `config\esign_catalog.json` (28 loại văn bản chuẩn, chạy 100% offline, giữ UTF-8 sạch BOM).
- **Xây dựng ứng dụng Python Desktop (`tkinter/ttk` + `win32com` + `PyMuPDF`, an toàn Trend Micro):**
  - `core\__init__.py`: Hằng số khổ giấy PT/inch, hằng số Excel COM, nhãn 8 ô ký chuẩn.
  - `core\catalog.py`: Quản lý CRUD JSON catalog, tự đoán mã `DocCode` từ tên file, đồng bộ lại từ SQL `imdb_vdm` (read-only, tự strip UTF-8 BOM `\ufeff`).
  - `core\excel_inspector.py`: Giải phẫu trực tiếp OOXML (`.xlsx/.xlsm`), đọc `PageSetup`, `fitToPage`, `Normal font`, `Print_Area`, `AutoFilter`, `DEVMODE printerSettings*.bin`, tọa độ từng ô ký, tự nhận diện các ô đang hiện/ẩn và xuất bảng chẩn đoán `PASS/WARN/FAIL`.
  - `core\excel_fixer.py` (**Phương pháp A**): Copy file mới (không ghi đè gốc), đổi `Normal` → `Calibri 11`, gỡ khung ký cũ, chèn/neo khung ký chuẩn tại `A1` (`xlFreeFloating`), tùy biến ẩn/hiện & sửa nhãn 8 ô ký mà giữ nguyên tọa độ các ô còn lại, khóa `Print_Area` sát dữ liệu thực, tự co tỷ lệ cột + `WrapText` + `AutoFit` chiều cao dòng (hệ số `0.90`), khóa `FitToPagesWide/Tall=False` + `Zoom=80%`, xuất PDF và **tự động sửa khổ `US Letter (612×792 pt)` → `A4 (595×842 pt)`** theo tỷ lệ `1:1` neo góc trái trên.
  - `core\pdf_engine.py` (**Phương pháp B + Xem trước dấu đỏ VDM**): Chuyển Excel/Word sang PDF qua COM `DispatchEx`, chuẩn hóa PDF trực tiếp lên đúng khổ đích (`A4/A3`, `Dọc/Ngang`), vẽ khung ô ký vector font `arialbd.ttf` khớp tuyệt đối tọa độ VDM, và render ảnh xem trước PNG (native `tkinter.PhotoImage`, không cần `PIL`) kèm vòng tròn dấu đỏ `r = 18 pt` (`ESIGN HERE #0..#7`) + vị trí `SeqNo / AutonomyCode / QR`.
  - `app.py` & `Mo_App_eSign.bat`: Giao diện 2 Chế độ (`Theo File Gốc chuẩn` / `Theo Danh mục 28 loại VDM`), 3 Tab (`1 File & Xem trước dấu đỏ`, `Xử lý Hàng loạt Batch`, `Quản lý Danh mục & Đồng bộ SQL`).
- **Tài liệu:** Viết `README_HuongDan.md`, `ProjectLog.md`, `FilesRegistry.md`.

### Lỗi đã phát hiện & xử lý trong quá trình kiểm thử thực tế
1. **UTF-8 BOM trong TSV từ `sqlcmd -f 65001`:** Khiến mã dòng đầu tiên thành `\ufeffE010-001` và mất 3/4 tọa độ. → Đã sửa `catalog.py` dùng `lstrip("\ufeff")` + `encoding="utf-8-sig"`, kiểm tra lại `E010-001` đủ 4 tọa độ.
2. **`Shape.HasTextFrame` không tồn tại trên Excel COM (`pywin32`):** Bỏ `HasTextFrame`, đọc trực tiếp `TextFrame2.HasText / TextFrame2.TextRange.Text` và fallback `TextFrame.Characters().Text`.
3. **`ws.Range("A1").Select()` lỗi trên sheet `comment` của VDA6.3:** Sửa thành `wb_out.Activate(); ws.Activate(); ws.Paste()`.
4. **Windows `Microsoft Print to PDF` tự xuất khổ `US Letter (612×792 pt)` dù Excel đặt A4:** Phát hiện nhờ kiểm tra ảnh preview `M1-A` (4 vòng tròn đỏ nhảy vọt lên ~50pt đè chữ tiêu đề). → Bổ sung `_ensure_exact_pdf_page_size()` trong `excel_fixer.py` chuẩn lại PDF `1:1` neo góc trái trên về đúng `595×842 pt`.
5. **Hệ số co cột `0.96` hơi sát ở A3 Ngang:** Hạ xuống `0.90` để toàn bộ **11/11 cột** (đủ cả cột K `Remark`) của VDA6.3 lọt gọn trên 1 trang ngang ở `80%`.

### Kết quả kiểm thử (Gate 2)
- `python -m py_compile` cho cả 6 file `.py`: **PASS (`EXIT=0`)**.
- **Test 1 (Chẩn đoán OOXML):**
  - `ESIGN_E114-005_Excel (A4-Doc).xlsx` vs `E114-005`: PASS mục 1–5 (chỉ WARN thiếu `Print_Area` và info máy in).
  - `LIST TONG HOP COMMENT VDA6.3.xlsx` vs `E114-005`: Bắt đủ lỗi (`Fit to page / 56%`, `Univers 10`, `col=1 / X=40.7mm`, `A3 Ngang`, lề khác chuẩn, `AutoFilter A5:L42`) và tự nhận diện chính xác 4 ô đang hiện (`#0 Phụ trách`, `#1 Xác nhận 1`, `#2 Xác nhận 2`, `#3 Công nhận`).
- **Test 2 (Chế độ 1 — `E114-005` A4 Dọc):**
  - Phương pháp A (`_TEST_M1_A_E114-005.xlsx` / `.pdf`): Re-inspect PASS 6/6; tự chuẩn `612×792` → `595×842 pt`; preview audit PASS `8/8`; ảnh kiểm tra trực quan xác nhận cả 4 vòng tròn đỏ nằm gọn trong 4 ô ký (có cảnh báo gợi ý A3/Phương pháp B vì bảng 11 cột phải co `32%`).
  - Phương pháp B (`_TEST_M1_B_E114-005.pdf`): PASS `A4 Dọc (595×842 pt)`, `8/8`.
- **Test 3 (Chế độ 2 — `E114-008` A3 Ngang):**
  - Phương pháp A (`_TEST_M2_A_E114-008.xlsx` / `.pdf`): Re-inspect PASS 6/6; `0` warning; preview audit PASS `A3 Ngang (1191×842 pt)`, `8/8`; ảnh kiểm tra trực quan xác nhận đủ **11/11 cột** và 4 vòng tròn đỏ chính tâm ô ký!
  - Phương pháp B (`_TEST_M2_B_E114-008.pdf`): PASS `A3 Ngang (1191×842 pt)`, `8/8`; ảnh kiểm tra trực quan xác nhận 4 vòng tròn đỏ chính tâm `0.0 pt`, chữ tiếng Việt sắc nét.
- **Test 4 (GUI Smoke Test & Dọn dẹp):**
  - Khởi tạo `ESignStandardizerApp`: `GUI OK | catalog: 28 | target: E114-008 | tabs: 3` (`EXIT=0`).
  - Đã dừng tiến trình `EXCEL.EXE` lẻ còn sót (PID `16468`), xác nhận không còn `EXCEL.EXE` treo ngầm.
  - Đã xóa sạch `_test_e2e.py` và `_test_previews\`.
- **Chưa tự kiểm chứng trực tiếp:** Chưa thao tác click chuột thực tế trên từng nút GUI (Batch & CRUD Catalog Tab 3, Word `.docx` input) — cần user mở `Mo_App_eSign.bat` trải nghiệm thực tế và phản hồi nếu muốn tinh chỉnh thêm.

### Ngày 2026-12-22 — Tự động loại bỏ phần gạch thừa dưới ô ký ở Phương pháp B
- **Nguyên nhân:** Ở Phương pháp B (`core\pdf_engine.py`), `crop_top_pt` mặc định `0.0` nên khung ký cũ từ file nguồn vẫn nằm trong vùng ghép dưới mép `header_bottom = 103.9 pt`; trên file VDA6.3 phần đáy khung ký cũ thò ra `9.5 pt` (`M2_B`) và `4.8 pt` (`M1_B`), tạo nét gạch hình chữ U dưới các ô ký mới.
- **Thay đổi trong `core\pdf_engine.py`:**
  - Bổ sung `_is_signature_text()`, `_is_white_or_none()`, `_is_dark_stroke()`, và `_detect_old_signature_frame(page)` (tái sử dụng `SIGN_KEYWORDS` từ `core\excel_inspector.py`, chuẩn hóa Unicode NFC + bỏ khoảng trắng để bắt cả `"Phụtrách"`, `"Tổtrưởng"`, `"Xác nhận"` NFD).
  - Trong `standardize_pdf_direct()`: khi `crop_top_pt <= 0` và `draw_frame == True`, tự động dò cụm ô ký cũ ở đầu trang nguồn (`y < 200 pt`):
    - **Chế độ `crop`**: nếu không có logo/tiêu đề nội dung cùng dải ngang → tự cắt ngay dưới đáy khung ký cũ (`+1.5 pt`, chặn trước nội dung kế tiếp `-0.5 pt`).
    - **Chế độ `redact`**: nếu có logo/tiêu đề bên cạnh → chỉ che sạch vùng bounding box khung ký cũ và nhãn chữ ký liên quan bằng nền trắng (`PDF_REDACT_IMAGE_NONE`, `PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED`).
  - Giữ nguyên ưu tiên tuyệt đối khi người dùng nhập tay `crop_top_pt > 0`; không tự cắt các trang không vẽ khung ký (`apply_pages="first"`).
- **Kiểm thử thực tế (Gate 2):**
  - `python -m py_compile core\pdf_engine.py`: **PASS (`EXIT=0`)**.
  - **VDA6.3 → `E114-008` (A3 Ngang, `crop_top_pt=0`):** Tự cắt `y ≤ 86.1 pt`; `0` nét gạch thừa trong `y ∈ (96.5, 116)`; tiêu đề `VDA6.3 INTERNAL AUDIT...` giữ nguyên tại `(44.9, 107.6)`; Preview audit `PASS (8/8)`. Kiểm tra ảnh trực quan xác nhận sạch hoàn toàn.
  - **VDA6.3 → `E114-005` (A4 Dọc, `crop_top_pt=0`):** Tự cắt `y ≤ 86.1 pt`; `0` nét gạch thừa; tiêu đề giữ nguyên tại `(36.8, 105.7)`; Preview audit `PASS (8/8)`. Kiểm tra ảnh trực quan xác nhận sạch hoàn toàn.
  - **PDF tổng hợp có logo bên trái khung ký cũ (`crop_top_pt=0`):** Tự chuyển chế độ `redact`, giữ nguyên `COMPANY HEADER LOGO` và `MAIN BODY TITLE HERE`, xóa sạch khung ký cũ (đã xem ảnh trực quan).
  - **PDF thường không có khung ký cũ:** Không cắt/che nhầm; khi nhập tay `crop_top_pt=60` vẫn tôn trọng đúng giá trị người dùng.
  - **Ghi chú:** Các file cũ trong `Output\*_TEST_M*_B_*.pdf` chưa bị ghi đè; khi chạy lại App sẽ tự tạo bản sạch. Chưa kiểm thử qua thao tác click GUI trực tiếp và chưa test với mẫu PDF thật từ Word/máy scan có logo.

### Ngày 2026-12-22 — Căn chỉnh trực tiếp dấu & gạch chéo vector trên `Downloads\VDA6.3 2026 T10.pdf`
- **Phát hiện cấu trúc:** File đã qua VDM eSign (`E114-005-2612-0353`, A3 Ngang `1190.4×841.68 pt`), không có chữ ký số mã hóa. Các dấu đỏ (`vdm_createSeal` `r=18pt`, `vdm_createSeal_Date` `r=20pt`) và nét gạch chéo `/` (`40×40 pt`) được `iText 5.5.7` ghi riêng vào các content stream `xref 17` và `xref 10` (mỗi bước ký/skip là 1 khối riêng).
- **Thực hiện:** Xuất bản sao mới `C:\Users\12953 Bao\Downloads\VDA6.3 2026 T10_CanDau.pdf` (không ghi đè gốc), chèn ma trận dịch `q 1 0 0 1 dx dy cm ... Q` giữ nguyên độ dài `/` `40×40 pt`, font gốc (`Xi0`/`Xi1`), `SeqNo`, và mã QR:
  - Dấu `#0` (`BẢO 12953`): `(-20.155, +10.16) pt` → dư lề `L6.1 R6.1 T3.0 B3.1 pt`.
  - Gạch `/` `#1` (`Xác nhận 1`): `(-10.35, +10.16) pt` → dư lề `L4.1 R4.2 T1.0 B1.1 pt`.
  - Gạch `/` `#2` (`Xác nhận 2`): `(-0.45, +10.16) pt` → dư lề `L4.0 R4.1 T1.0 B1.1 pt`.
  - Dấu `#3` (`VŨ 10630`): `(+8.55, +10.16) pt` → dư lề `L4.0 R4.1 T1.0 B1.1 pt`.
- **Kiểm chứng:** `inside=True` cho cả 5 nét vẽ (2 vòng tròn, 2 gạch `/`, 2 đường ngang trong dấu ngày), kiểm tra trực quan `check_stamps_zoom.png` & `check_full_page.png` xác nhận cả 4 ô cân đối, không đè dòng tiêu đề `VDA6.3 INTERNAL AUDIT...`, giữ nguyên mã đơn & QR.

### Ngày 2026-12-22 — Xây dựng Module & Tab 4 tự động căn chỉnh dấu PDF đã ký (`core\stamp_realigner.py`)
- **Mục tiêu:** Tự động kiểm tra & sửa vị trí dấu tròn đỏ (`vdm_createSeal` `r=18pt`, `vdm_createSeal_Date` `r=20pt`) và nét gạch chéo bỏ qua (`/` hoặc `\`, `1` hoặc `2` đoạn theo `EDPServlet.java`) cho mọi file PDF đã qua VDM eSign trong tương lai — hoàn toàn lossless vector, không ghi đè file gốc.
- **Tạo mới `core\stamp_realigner.py`:**
  - `inspect_signed_pdf()`: phát hiện chữ ký số mật mã (`/Type /Sig` + `/ByteRange`), dò ô đích tầng dưới (chỉ nhận hình chữ nhật kín `re` hoặc `>=4` cạnh `l`, tuyệt đối không nhầm nét gạch chéo đơn), tách byte-safe từng phần tử eSign trong các content stream nối thêm, đọc riêng chữ màu đỏ bên trong dấu tròn để tránh lẫn tiêu đề đen bên dưới, tính `(Δx, Δy)` và trạng thái (`OK / LỆCH / TRÀN Ô / CHƯA CÓ Ô`).
  - `realign_signed_pdf()`: áp ma trận `q sx 0 0 sy tx ty cm ... Q` theo thứ tự ngược offset byte trên từng `xref` stream, hỗ trợ `keep_slash_length=True/False` và `overrides` chỉnh tay từng dòng.
  - `render_realign_preview()`: vẽ khung xanh ô đích + chấm đỏ tâm hiện tại + mũi tên xanh tới tâm đích để xem trước trong GUI.
- **Cập nhật `app.py`:** Thêm **Tab 4: `4. Căn chỉnh dấu PDF đã ký`** với bảng phát hiện từng dấu/gạch, chỉnh tay `Δx/Δy`, checkbox giữ nguyên độ dài `/`, xem trước phóng to vùng khung ký, và nút xuất/mở file.
- **Lỗi phát hiện & sửa ngay khi kiểm thử:**
  - Ban đầu `_detect_signature_stamp_boxes()` nhận nhầm nét gạch chéo 1 đoạn (`items[0][0] == "l"`) thành khung ô đích ở 2 cột giữa → sửa chỉ nhận hình chữ nhật kín (`re` hoặc `>=4` cạnh `l`).
  - `_RE_SHIFT_WRAPPER` chỉ khớp dịch chuyển thuần `1 0 0 1` → mở rộng khớp cả scale+translate `sx 0 0 sy tx ty`.
  - Bổ sung `_extract_red_stamp_text()` lọc đúng span màu đỏ để tránh dính chữ đen `"026 Hạ"` / `"ội bộ"`.
- **Kiểm thử thực tế (Gate 2):**
  - `python -m py_compile core\stamp_realigner.py app.py`: **PASS (`EXIT=0`)**.
  - **File thật `VDA6.3 2026 T10.pdf`:** Tự nhận diện `4/4` ô & `4/4` dấu/gạch (`P.Ktra 2026/12/22 VŨ 10630`, `/`, `/`, `BẢO 12953`), tự căn chỉnh `4/4`, `warnings=[]`, kiểm tra lại `all OK`, ảnh preview trước/sau sắc nét tuyệt đối.
  - **Tái kiểm `VDA6.3 2026 T10_CanDau.pdf`:** `4/4` báo `OK` (`Δ ≤ 0.03 pt`).
  - **PDF tổng hợp ô hẹp + gạch `\` 2 đoạn (`keep_slash_length=False`):** tự co `70%` vừa gọn ô, `warnings=[]`.
  - **PDF tổng hợp có `/Type /Sig`:** phát hiện đúng `has_digital_sig=True`.
  - **GUI Smoke Test:** `tabs=4 | catalog=28 | Tab 4 table rows=4`.
  - **Chưa tự kiểm chứng trực tiếp:** Chưa thao tác click chuột thực tế trên Tab 4 trong GUI — cần user mở `Mo_App_eSign.bat` kiểm tra trải nghiệm thực tế và thử với các mẫu PDF phòng ban khác (8 ô / Word / PowerPoint).

### Ngày 2026-12-23 — Cập nhật `README_HuongDan.md` v1.1 & Bổ sung nút `?` + Hover Tooltip trong `app.py`
- **Cập nhật `README_HuongDan.md` (v1.1, 11.491 ký tự):**
  - Thêm bảng chọn nhanh tình huống (`Tab 1 Phương pháp A`, `Phương pháp B`, `Tab 2 Batch`, `Tab 3 Danh mục`, `Tab 4 Căn chỉnh dấu PDF đã ký`).
  - Bổ sung giải thích tự động `crop`/`redact` khung ký cũ ở Phương pháp B.
  - Thêm hướng dẫn đầy đủ cho **Tab 4** (ý nghĩa từng cột, trạng thái `OK/LỆCH/TRÀN Ô/CHƯA CÓ Ô`, chỉnh tay `Δx/Δy`, tùy chọn giữ độ dài `/`, cảnh báo chữ ký số `/Type /Sig`).
  - Thêm bảng xử lý sự cố thường gặp và cập nhật sơ đồ thư mục có `core\stamp_realigner.py`.
- **Cập nhật `app.py`:**
  - Thêm `HELP_TEXTS` (13 mục tiếng Việt), `_ToolTip` (rê chuột xem nhanh), `_show_help_dialog` (popup dễ đọc, có thể copy, riêng `overview` có nút mở `README_HuongDan.md`), và `_make_help_btn`.
  - Gắn nút **`? Hướng dẫn`** ở Header Banner và **12 nút `?`** tại thanh Chế độ, Tab 1 (① File nguồn, ③ Chẩn đoán, ④ Phương pháp A/B, ⑤ Tùy biến 8 ô ký, Preview dấu đỏ), Tab 2 (Batch), Tab 3 (Danh mục & SQL), Tab 4 (Bảng phát hiện, Chỉnh tay `Δx/Δy`, Giữ độ dài `/`, Preview mũi tên).
  - Sửa `_on_method_change()` để không vô hiệu hóa nút `?` nằm trong `row_b_opts` khi chọn Phương pháp A.
- **Kiểm thử thực tế (Gate 2):**
  - `python -m py_compile app.py`: **PASS (`EXIT=0`)**.
  - Kiểm tra `README_HuongDan.md` UTF-8 đầy đủ nội dung v1.1: **PASS**.
  - GUI Smoke Test: `Total '?' buttons = 12`, kiểm tra chuyển Phương pháp A vẫn giữ nút `?` ở trạng thái `normal`: **PASS**.
  - Mở và đóng sạch toàn bộ `13/13` popup hướng dẫn: **PASS**.
  - **Chưa tự kiểm chứng trực tiếp:** Chưa nhìn trực tiếp giao diện hiển thị tooltip & căn lề nút `?` trên màn hình thực tế — cần user mở `Mo_App_eSign.bat` kiểm tra.

### Ngày 2026-12-23 — Bảo vệ bố cục bảng phức tạp (`ô gộp` + `icon neo`), giữ đủ `Print_Area` cột `P` & xuất bản A4 Dọc chuẩn (`E114-005`)
- **Sự cố thực tế:** Khi chạy Phương pháp A với file nguồn `A3 Dọc` (`QUAN LY KY NANG NHAN VIEN-HIEU CHINH.xlsx`, sheet `Form`, `598` ô gộp, `852` shape/icon neo, `Print_Area $A$1:$P$308`) sang mẫu `E114-005 (A4 Dọc @ 80%)`:
  1. `_find_real_used_bounds()` bỏ sót biên phải ô gộp (`A15:P23`) → cắt cụt `Print_Area` còn `$A$1:$M$308`.
  2. `auto_fit_cols` ép 13 cột xuống `8.86–9.43` ký tự và chạy `ws.Rows("2:308").AutoFit()` đè lên ô gộp & icon → `Row 3` chỉ còn `"TRA"`, `Row 6` cắt `"Người đánh giá"`, `Row 9` phình `105.95 pt`, `Row 12` xẹp `22.7 pt`, các icon tròn chồng lên nhau.
- **Thay đổi đã thực hiện:**
  - `core\excel_inspector.py`: Bổ sung `merge_count` và `body_shape_count` (đọc nhanh trực tiếp từ OOXML `sh_root` & drawing XML) phục vụ cảnh báo tức thì trước khi chạy.
  - `core\excel_fixer.py`:
    - Thay vòng lặp COM chậm bằng `_ooxml_sheet_stats()` (<70 ms) để lấy chính xác biên ngoài của `mergeCells` & `drawing` trong `_find_real_used_bounds()` (giữ đủ tới cột `P` và hàng `308`).
    - Bổ sung `_detect_complex_layout()` (kích hoạt khi `merge_count >= 10` hoặc `body_shapes > 5`): tự động giữ nguyên độ rộng cột, chiều cao dòng và vị trí icon thay vì ép co / `AutoFit`, đồng thời ghi cảnh báo gợi ý Phương pháp B (nếu ép `A3 → A4`) hoặc đổi đúng khổ gốc (`E114-007`).
    - Với bảng đơn giản (như VDA6.3), bỏ qua `AutoFit` trên các hàng có ô gộp (`_row_has_merge()`).
    - Thêm retry 4 lần cho `ref_sig.Copy()` / `ws.Paste()` để chống lỗi tạm thời `CLIPBRD_E_CANT_OPEN`.
  - `app.py`: Thêm banner cảnh báo/gợi ý thông minh `lbl_diag_hint` ngay dưới bảng `③ Chẩn đoán` khi phát hiện `A3 → A4` hoặc bố cục phức tạp (tự xóa/ẩn khi đổi về file/khổ khớp chuẩn); cập nhật `HELP_TEXTS["tab1_method"]`.
- **Xuất file A4 Dọc chuẩn theo yêu cầu user (Phương pháp B, giữ nguyên file gốc & file cũ):**
  - `C:\Users\12953 Bao\Desktop\QUAN LY KY NANG NHAN VIEN-HIEU CHINH_eSign_E114-005_A4_Chuan.pdf` (`8` trang A4 Dọc `595×842 pt`, 3 ô ký `#0 Phụ trách`, `#1 Tổ trưởng`, `#2 Trưởng phòng`).
- **Kiểm thử thực tế (Gate 2):**
  - `python -m py_compile core\excel_fixer.py core\excel_inspector.py app.py`: **PASS (`EXIT=0`)**.
  - **Phương pháp B (`E114-005` A4 Dọc) trên `QUAN LY KY NANG...`:** Preview audit `PASS (8/8)`. Kiểm tra ảnh trực quan trang 1 (sạch & có dấu đỏ) và trang 2: giữ nguyên 100% tiêu đề, `Người đánh giá`, `Tiêu chuẩn đánh giá:`, `Cấp 1..4`, toàn bộ icon tròn sắc nét không chồng, 3 dấu đỏ chính tâm ô ký, `0` nét gạch thừa.
  - **Phương pháp A (`E114-007` A3 Dọc) trên `QUAN LY KY NANG...` (`17.2s`):** `Print_Area=Form!$A$1:$P$308`, kích hoạt cảnh báo bảo vệ (`598` ô gộp, `851` hình/icon), giữ nguyên `Row 1=90.6`, `Row 3=28.5`, `Row 6=35.1`, `Row 9=20.25`, `Row 12=51`.
  - **Regression Phương pháp A (`VDA6.3 → E114-008` A3 Ngang, `20.6s`):** `Warnings=[]`, `Print_Area=$A$1:$K$42`, tự co `11` cột (`≈0.68`) và giữ nguyên `1` hàng có ô gộp.
  - **GUI Smart Hint:** Hiển thị đúng cảnh báo cho `A3→A4` + `598 ô gộp / 852 icon`, và tự ẩn/xóa sạch khi đổi về `VDA6.3→E114-008`.
  - **Ghi chú dọn dẹp:** Đã xóa toàn bộ file tạm kiểm thử trong thư mục scratch (riêng file khóa tạm từ lần test bị hủy sẽ được Windows giải phóng sau khi Excel đóng). Chưa tự kiểm tra trực quan trang 3–8 của PDF A4 và chưa click chuột trực tiếp trên GUI App sau sửa.

---

## 📌 Ghi chú hướng phát triển tương lai
- Có thể dùng `reference\imart_esign_src\java\ESignUtils.java` để bổ sung **Chế độ chèn ký tự tự dò La Mã (`Ⅰ..Ⅹ`)** vào file Excel/Word/PDF khi chuyển sang cơ chế `iSignType = 6/7`.
- Có thể bổ sung tùy chọn tự nhận diện `crop_top_pt` tự động trong Phương pháp B bằng cách quét đường kẻ đáy khung ký cũ trên trang PDF nguồn.
- Có thể mở rộng hỗ trợ trực tiếp PowerPoint (`.pptx`) nếu phòng ban có nhu cầu (`E114-009`).
