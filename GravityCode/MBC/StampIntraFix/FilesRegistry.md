# FilesRegistry — VDM eSign Form & PDF Standardizer (`D:\Bao\ChangePdfFile`)

Danh mục toàn bộ file thuộc dự án độc lập **VDM eSign Form & PDF Standardizer** (cập nhật ngày `2026-12-22`).

---

## 1. Mã nguồn & Khởi chạy ứng dụng

| Tên file | Link tuyệt đối | Ngày tạo | Mục đích |
|---|---|---|---|
| `Mo_App_eSign.bat` | [Mo_App_eSign.bat](file:///D:/Bao/ChangePdfFile/Mo_App_eSign.bat) | 2026-12-22 | Khởi chạy App 1-click (`pythonw.exe` / fallback `python.exe`), an toàn Trend Micro |
| `app.py` | [app.py](file:///D:/Bao/ChangePdfFile/app.py) | 2026-12-22 | Giao diện Desktop Python (`tkinter/ttk`): 2 Chế độ, 3 Tab, Xem trước dấu đỏ VDM |
| `core\__init__.py` | [__init__.py](file:///D:/Bao/ChangePdfFile/core/__init__.py) | 2026-12-22 | Hằng số khổ giấy PT/in, Excel COM, nhãn 8 ô ký chuẩn |
| `core\catalog.py` | [catalog.py](file:///D:/Bao/ChangePdfFile/core/catalog.py) | 2026-12-22 | CRUD danh mục JSON 28 loại eSign & đồng bộ read-only từ SQL `imdb_vdm` |
| `core\excel_inspector.py` | [excel_inspector.py](file:///D:/Bao/ChangePdfFile/core/excel_inspector.py) | 2026-12-22 | Giải phẫu OOXML (`.xlsx/.xlsm`), đọc khung ô ký & chẩn đoán `PASS/WARN/FAIL` |
| `core\excel_fixer.py` | [excel_fixer.py](file:///D:/Bao/ChangePdfFile/core/excel_fixer.py) | 2026-12-22 | Phương pháp A: chuẩn hóa Excel COM, khóa `80%`, neo `A1`, tự sửa `Letter → A4` |
| `core\pdf_engine.py` | [pdf_engine.py](file:///D:/Bao/ChangePdfFile/core/pdf_engine.py) | 2026-12-22 | Phương pháp B: chuẩn hóa trực tiếp trên PDF, tự cắt/che khung ký cũ, export Word/Excel, preview vòng tròn đỏ `r=18pt` |
| `core\stamp_realigner.py` | [stamp_realigner.py](file:///c:/Users/12953%20Bao/Desktop/desktop/work/Project/Python/BasicLearnPython/W3schools/Python%20Tutorial/GravityCode/MBC/StampIntraFix/core/stamp_realigner.py) | 2026-12-22 | Tự động dò & dịch lossless dấu tròn đỏ / gạch chéo `/` trên PDF đã qua VDM eSign (phục vụ Tab 4) |

## 2. Cấu hình & Tài liệu dự án

| Tên file | Link tuyệt đối | Ngày tạo | Mục đích |
|---|---|---|---|
| `config\esign_catalog.json` | [esign_catalog.json](file:///D:/Bao/ChangePdfFile/config/esign_catalog.json) | 2026-12-22 | Danh mục offline 28 loại văn bản & tọa độ `(X, Y)` chuẩn từ `imdb_vdm` |
| `README_HuongDan.md` | [README_HuongDan.md](file:///D:/Bao/ChangePdfFile/README_HuongDan.md) | 2026-12-22 | Hướng dẫn sử dụng App & tổng hợp 6 nguyên nhân lệch ô dấu |
| `ProjectLog.md` | [ProjectLog.md](file:///D:/Bao/ChangePdfFile/ProjectLog.md) | 2026-12-22 | Nhật ký dự án riêng của `ChangePdfFile` |
| `FilesRegistry.md` | [FilesRegistry.md](file:///D:/Bao/ChangePdfFile/FilesRegistry.md) | 2026-12-22 | Bảng đăng ký toàn bộ file trong dự án |

## 3. File kết quả kiểm thử mẫu (`Output\`)

| Tên file | Link tuyệt đối | Ghi chú |
|---|---|---|
| `LIST TONG HOP COMMENT VDA6.3_TEST_M1_A_E114-005.xlsx` | [M1_A xlsx](file:///D:/Bao/ChangePdfFile/Output/LIST%20TONG%20HOP%20COMMENT%20VDA6.3_TEST_M1_A_E114-005.xlsx) | Chế độ 1 (`E114-005` A4 Dọc) — Phương pháp A |
| `LIST TONG HOP COMMENT VDA6.3_TEST_M1_A_E114-005.pdf` | [M1_A pdf](file:///D:/Bao/ChangePdfFile/Output/LIST%20TONG%20HOP%20COMMENT%20VDA6.3_TEST_M1_A_E114-005.pdf) | PDF chuẩn A4 Dọc `595×842 pt` (đã tự sửa từ Letter) |
| `LIST TONG HOP COMMENT VDA6.3_TEST_M1_B_E114-005.pdf` | [M1_B pdf](file:///D:/Bao/ChangePdfFile/Output/LIST%20TONG%20HOP%20COMMENT%20VDA6.3_TEST_M1_B_E114-005.pdf) | Chế độ 1 (`E114-005` A4 Dọc) — Phương pháp B |
| `LIST TONG HOP COMMENT VDA6.3_TEST_M2_A_E114-008.xlsx` | [M2_A xlsx](file:///D:/Bao/ChangePdfFile/Output/LIST%20TONG%20HOP%20COMMENT%20VDA6.3_TEST_M2_A_E114-008.xlsx) | Chế độ 2 (`E114-008` A3 Ngang) — Phương pháp A |
| `LIST TONG HOP COMMENT VDA6.3_TEST_M2_A_E114-008.pdf` | [M2_A pdf](file:///D:/Bao/ChangePdfFile/Output/LIST%20TONG%20HOP%20COMMENT%20VDA6.3_TEST_M2_A_E114-008.pdf) | PDF chuẩn A3 Ngang `1191×842 pt`, đủ 11/11 cột |
| `LIST TONG HOP COMMENT VDA6.3_TEST_M2_B_E114-008.pdf` | [M2_B pdf](file:///D:/Bao/ChangePdfFile/Output/LIST%20TONG%20HOP%20COMMENT%20VDA6.3_TEST_M2_B_E114-008.pdf) | Chế độ 2 (`E114-008` A3 Ngang) — Phương pháp B |

## 4. Thư mục lưu trữ tham khảo & mẫu gốc (chỉ sao chép đọc, giữ nguyên nguồn)

- **`reference\forms_sample\`** — Bản sao 2 file mẫu từ `D:\Bao\Project KTXH\FORM\`:
  - [ESIGN_E114-005_Excel (A4-Doc).xlsx](file:///D:/Bao/ChangePdfFile/reference/forms_sample/ESIGN_E114-005_Excel%20(A4-Doc).xlsx)
  - [LIST TONG HOP COMMENT VDA6.3.xlsx](file:///D:/Bao/ChangePdfFile/reference/forms_sample/LIST%20TONG%20HOP%20COMMENT%20VDA6.3.xlsx)
- **`reference\sql\`** — TSV dump gốc từ `192.168.48.204 / imdb_vdm`:
  - [VDM_EDP_ESIGN_DocumentList.tsv](file:///D:/Bao/ChangePdfFile/reference/sql/VDM_EDP_ESIGN_DocumentList.tsv) (28 dòng)
  - [VDM_EDP_ESIGN_Coordinates.tsv](file:///D:/Bao/ChangePdfFile/reference/sql/VDM_EDP_ESIGN_Coordinates.tsv) (132 dòng)
- **`reference\imart_esign_src\java\`** — Bản sao mã nguồn Java xử lý ký điện tử từ `IMVDM`:
  - [ESignUtils.java](file:///D:/Bao/ChangePdfFile/reference/imart_esign_src/java/ESignUtils.java)
  - [ESignServlet.java](file:///D:/Bao/ChangePdfFile/reference/imart_esign_src/java/ESignServlet.java)
  - [EDPServlet.java](file:///D:/Bao/ChangePdfFile/reference/imart_esign_src/java/EDPServlet.java)
- **`reference\imart_esign_src\vdmesignjsp\`** — Bản sao 9 file JSP giao diện ký điện tử từ `IMVDM`:
  - `eSign_Apply.jsp`, `eSign_ApprovalList.jsp`, `eSign_ApprovedList.jsp`, `eSign_CommonList.jsp`, `eSign_Detail.jsp`, `eSign_FlowApproval.jsp`, `eSign_FlowHistory.jsp`, `eSign_Preview.jsp`, `eSign_SearchList.jsp`
- **`templates\`** — Bản sao 25 file từ `C:\imart\doc\imart\reports\esign\` (gồm 4 mẫu Excel `E114-005..008`, mẫu Word `E114-001..004`, `E010-001`, `E112-001`, `E113-001/002`, `E311-*`, `E312-001`, `E414-001`, `E416-001`, `EDP_ESIGN_List.xlsx/.xml`).
