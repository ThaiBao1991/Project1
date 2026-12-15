# Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP

> **Mã khóa:** `off6_modern_officejs_python_ai_erp` · **Tổng số ngày:** 50 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** off3_excel_vba_automation, off5_sqlserver_upsizing_hybrid
> **Mục tiêu:** Đỉnh cao tự động hóa và chuyển đổi số doanh nghiệp 2026 (50 ngày): chạy ngầm trên đám mây với Office Scripts (TypeScript) + Power Automate, khoa học dữ liệu triệu dòng với Python in Excel & Polars/XlsxWriter, viết Office.js Web Add-ins, tích hợp trợ lý AI có bộ nhớ đệm an toàn, sinh mã VietQR EMVCo ngoại tuyến, nhập sỉ XML hóa đơn điện tử đối soát 3 chiều và hoàn thành Đại Đồ Án 15 ngày xây dựng hệ thống OmniOffice Mini-ERP & BI.

> **Lưu ý môi trường / an toàn:** Thực hành trọn vẹn trên máy tính cá nhân Windows; phần AI hỗ trợ chạy mô hình cục bộ miễn phí qua Ollama hoặc bộ nhớ đệm giả lập offline.

# Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl`

## Day 1 — Kiến Trúc `Office Scripts (TypeScript ExcelScript)` Đối Chiếu `VBA`: Chạy Chung Trên Cả `Excel Web / Mac / Windows` & Luật Sắt Đọc–Ghi Mảng Khối `range.getValues() / setValues()`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Kiến trúc Office Scripts (TypeScript ExcelScript API), Đọc/ghi mảng 2D tốc độ cao, Bảng/Pivot/Ảnh biểu đồ Base64, Kết nối Power Automate JSON Webhook, Xử lý giới hạn 5MB/120s & Quản trị đa sổ SharePoint | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trong môi trường Web, gọi `getCell(r,c).setValue()` trong vòng lặp 5.000 dòng sẽ hết giờ (`Timeout`) ngay — đọc/ghi cả mảng 2D `string | number | boolean[][]` chạy trong 0.2 giây!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Tận Dụng Kiểu Tĩnh `TypeScript Interfaces` Ngay Trong `Office Scripts`: Định Nghĩa Hợp Đồng Dữ Liệu Rõ Ràng, Kiểm Tra Cột Thiếu & Chuẩn Hóa Ngày Số Serial Excel Sang Chuỗi `ISO 8601`! (Hiểu cách quy đổi số ngày nguyên của Excel (`46000`) sang đối tượng `Date` trong JavaScript/TypeScript chính xác không l)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản `standardize_raw_export.osts` làm sạch dữ liệu xuất từ ERP và dựng `ExcelScript.Table` chuẩn
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản `standardize_raw_export.osts` làm sạch dữ liệu xuất từ ERP và dựng `ExcelScript.Table` chuẩn; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trong môi trường Web, gọi `getCell(r,c).setValue()` trong vòng lặp 5.000 dòng sẽ hết giờ (`Time
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc `Office Scripts (TypeScript ExcelScript)` Đối Chiếu `VBA`: Chạy Chung Trên Cả `Excel Web / Mac / Windows` & Luật Sắt Đọc–Ghi Mảng Khối `range.getValues() / setValues()`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trong môi trường Web, gọi `getCell(r,c).setValue()` trong vòng lặp 5.000 dòng sẽ hết giờ (`Timeout`) ngay — đọc/ghi cả mảng 2D `string | number | boolean[][]` chạy trong 0.2 giây!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản `standardize_raw_export.osts` làm sạch dữ liệu xuất từ ERP và dựng `ExcelScript.Table` chuẩn
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản `standardize_raw_export.osts` làm sạch dữ liệu xuất từ ERP và dựng `ExcelScript.Table` chuẩn

**Tags:** #off6_modern_officejs_python_ai_erp #day1 #office_scripts_typescript #batch_2d_array_values

---

## Day 2 — Tận Dụng Kiểu Tĩnh `TypeScript Interfaces` Ngay Trong `Office Scripts`: Định Nghĩa Hợp Đồng Dữ Liệu Rõ Ràng, Kiểm Tra Cột Thiếu & Chuẩn Hóa Ngày Số Serial Excel Sang Chuỗi `ISO 8601`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Kiến trúc Office Scripts (TypeScript ExcelScript API), Đọc/ghi mảng 2D tốc độ cao, Bảng/Pivot/Ảnh biểu đồ Base64, Kết nối Power Automate JSON Webhook, Xử lý giới hạn 5MB/120s & Quản trị đa sổ SharePoint | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cách quy đổi số ngày nguyên của Excel (`46000`) sang đối tượng `Date` trong JavaScript/TypeScript chính xác không lệch múi giờ UTC
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc `Office Scripts (TypeScript ExcelScript)` Đối Chiếu `VBA`: Chạy Chung Trên Cả `Excel Web / Mac / Windows` & Luật Sắt Đọc–Ghi Mảng Khối `range.getValues() / setValues()`!): Trong môi trường Web, gọi `getCell(r,c).setValue()` trong vòng lặp 5.000 dòng sẽ hết giờ (`Timeout`)
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Lập Trình `Table`, Làm Mới `PivotTable`, Định Dạng Có Điều Kiện & Chụp Ảnh Biểu Đồ Độ Phân Giải Cao Dạng Chuỗi `Base64 (chart.getImage())` Trả Ra Ngoài Cho Luồng Tự Động! (Hàm `main()` trả về đối tượng `{ summaryKpis, chartPngBase64 }` để nhúng thẳng hình biểu đồ sắc nét vào thân Email điều )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện hàm tiện ích kiểm tra lược đồ bảng và chuyển đổi ngày số trong `.osts` `ts_excel_schema_utils.osts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện hàm tiện ích kiểm tra lược đồ bảng và chuyển đổi ngày số trong `.osts` `ts_excel_schema_utils.osts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cách quy đổi số ngày nguyên của Excel (`46000`) sang đối tượng `Date` trong JavaScript/Typ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tận Dụng Kiểu Tĩnh `TypeScript Interfaces` Ngay Trong `Office Scripts`: Định Nghĩa Hợp Đồng Dữ Liệu Rõ Ràng, Kiểm Tra Cột Thiếu & Chuẩn Hóa Ngày Số Serial Excel Sang Chuỗi `ISO 8601`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách quy đổi số ngày nguyên của Excel (`46000`) sang đối tượng `Date` trong JavaScript/TypeScript chính xác không lệch múi giờ UTC
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện hàm tiện ích kiểm tra lược đồ bảng và chuyển đổi ngày số trong `.osts` `ts_excel_schema_utils.osts`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện hàm tiện ích kiểm tra lược đồ bảng và chuyển đổi ngày số trong `.osts` `ts_excel_schema_utils.osts`

**Tags:** #off6_modern_officejs_python_ai_erp #day2 #excel_serial_date_to_iso #typescript_typed_records

---

## Day 3 — Lập Trình `Table`, Làm Mới `PivotTable`, Định Dạng Có Điều Kiện & Chụp Ảnh Biểu Đồ Độ Phân Giải Cao Dạng Chuỗi `Base64 (chart.getImage())` Trả Ra Ngoài Cho Luồng Tự Động!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Kiến trúc Office Scripts (TypeScript ExcelScript API), Đọc/ghi mảng 2D tốc độ cao, Bảng/Pivot/Ảnh biểu đồ Base64, Kết nối Power Automate JSON Webhook, Xử lý giới hạn 5MB/120s & Quản trị đa sổ SharePoint | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hàm `main()` trả về đối tượng `{ summaryKpis, chartPngBase64 }` để nhúng thẳng hình biểu đồ sắc nét vào thân Email điều hành sáng sớm!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc `Office Scripts (TypeScript ExcelScript)` Đối Chiếu `VBA`: Chạy Chung Trên Cả `Excel Web / Mac / Windows` & Luật Sắt Đọc–Ghi Mảng Khối `range.getValues() / setValues()`!): Trong môi trường Web, gọi `getCell(r,c).setValue()` trong vòng lặp 5.000 dòng sẽ hết giờ (`Timeout`); Day 2 (Tận Dụng Kiểu Tĩnh `TypeScript Interfaces` Ngay Trong `Office Scripts`: Định Nghĩa Hợp Đồng Dữ Liệu Rõ Ràng, Kiểm Tra Cột Thiếu & Chuẩn Hóa Ngày Số Serial Excel Sang Chuỗi `ISO 8601`!): Hiểu cách quy đổi số ngày nguyên của Excel (`46000`) sang đối tượng `Date` trong JavaScript/TypeScri
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Kết Nối `Office Scripts` Với `Power Automate`: Kích Hoạt Theo Lịch Định Kỳ / Khi Có Email Đính Kèm Báo Cáo Chi Nhánh Gửi Tới → Chạy Script Gom Dữ Liệu → Đẩy Thẻ `Adaptive Card` Lên `Teams`! (Truyền nguyên mảng JSON 1.000 dòng vào tham số hàm `main(workbook, rowsJson)` nhanh gấp 50 lần hành động 'Add a row into)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản làm mới sổ doanh số và xuất gói KPI kèm ảnh biểu đồ `capture_kpi_digest.osts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản làm mới sổ doanh số và xuất gói KPI kèm ảnh biểu đồ `capture_kpi_digest.osts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hàm `main()` trả về đối tượng `{ summaryKpis, chartPngBase64 }` để nhúng thẳng hình biểu đồ sắc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình `Table`, Làm Mới `PivotTable`, Định Dạng Có Điều Kiện & Chụp Ảnh Biểu Đồ Độ Phân Giải Cao Dạng Chuỗi `Base64 (chart.getImage())` Trả Ra Ngoài Cho Luồng Tự Động!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hàm `main()` trả về đối tượng `{ summaryKpis, chartPngBase64 }` để nhúng thẳng hình biểu đồ sắc nét vào thân Email điều hành sáng sớm!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản làm mới sổ doanh số và xuất gói KPI kèm ảnh biểu đồ `capture_kpi_digest.osts`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản làm mới sổ doanh số và xuất gói KPI kèm ảnh biểu đồ `capture_kpi_digest.osts`

**Tags:** #off6_modern_officejs_python_ai_erp #day3 #chart_getimage_base64 #automated_pivot_refresh

---

## Day 4 — Kết Nối `Office Scripts` Với `Power Automate`: Kích Hoạt Theo Lịch Định Kỳ / Khi Có Email Đính Kèm Báo Cáo Chi Nhánh Gửi Tới → Chạy Script Gom Dữ Liệu → Đẩy Thẻ `Adaptive Card` Lên `Teams`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Kiến trúc Office Scripts (TypeScript ExcelScript API), Đọc/ghi mảng 2D tốc độ cao, Bảng/Pivot/Ảnh biểu đồ Base64, Kết nối Power Automate JSON Webhook, Xử lý giới hạn 5MB/120s & Quản trị đa sổ SharePoint | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Truyền nguyên mảng JSON 1.000 dòng vào tham số hàm `main(workbook, rowsJson)` nhanh gấp 50 lần hành động 'Add a row into a table' lẻ tẻ của Power Automate!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc `Office Scripts (TypeScript ExcelScript)` Đối Chiếu `VBA`: Chạy Chung Trên Cả `Excel Web / Mac / Windows` & Luật Sắt Đọc–Ghi Mảng Khối `range.getValues() / setValues()`!): Trong môi trường Web, gọi `getCell(r,c).setValue()` trong vòng lặp 5.000 dòng sẽ hết giờ (`Timeout`); Day 2 (Tận Dụng Kiểu Tĩnh `TypeScript Interfaces` Ngay Trong `Office Scripts`: Định Nghĩa Hợp Đồng Dữ Liệu Rõ Ràng, Kiểm Tra Cột Thiếu & Chuẩn Hóa Ngày Số Serial Excel Sang Chuỗi `ISO 8601`!): Hiểu cách quy đổi số ngày nguyên của Excel (`46000`) sang đối tượng `Date` trong JavaScript/TypeScri; Day 3 (Lập Trình `Table`, Làm Mới `PivotTable`, Định Dạng Có Điều Kiện & Chụp Ảnh Biểu Đồ Độ Phân Giải Cao Dạng Chuỗi `Base64 (chart.getImage())` Trả Ra Ngoài Cho Luồng Tự Động!): Hàm `main()` trả về đối tượng `{ summaryKpis, chartPngBase64 }` để nhúng thẳng hình biểu đồ sắc nét 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Gỡ Bẫy Thực Chiến Của `Office Scripts` Trên Đám Mây: Giới Hạn Thời Gian Chạy `120 Giây`, Trần Gói Tin `5MB`, Khóa Tệp Đang Có Người Mở Trên SharePoint & Kỹ Thuật Phân Đoạn Con Trỏ `Batch Cursor` + Chống Chèn Trùng (Idempotency)! (Nếu luồng mạng thử lại lần 2 (`Retry`), kịch bản phải nhận ra mã giao dịch đã có để cập nhật thay vì nhân đôi doanh thu!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng hợp nhất báo cáo 10 chi nhánh tự động không cần mở máy tính `cloud_branch_consolidator/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng hợp nhất báo cáo 10 chi nhánh tự động không cần mở máy tính `cloud_branch_consolidator/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Truyền nguyên mảng JSON 1.000 dòng vào tham số hàm `main(workbook, rowsJson)` nhanh gấp 50 lần
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Nối `Office Scripts` Với `Power Automate`: Kích Hoạt Theo Lịch Định Kỳ / Khi Có Email Đính Kèm Báo Cáo Chi Nhánh Gửi Tới → Chạy Script Gom Dữ Liệu → Đẩy Thẻ `Adaptive Card` Lên `Teams`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền nguyên mảng JSON 1.000 dòng vào tham số hàm `main(workbook, rowsJson)` nhanh gấp 50 lần hành động 'Add a row into a table' lẻ tẻ của Power Automate!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng hợp nhất báo cáo 10 chi nhánh tự động không cần mở máy tính `cloud_branch_consolidator/`
- Sản phẩm đầu ra tự kiểm chứng: Luồng hợp nhất báo cáo 10 chi nhánh tự động không cần mở máy tính `cloud_branch_consolidator/`

**Tags:** #off6_modern_officejs_python_ai_erp #day4 #power_automate_run_script #teams_adaptive_card_kpi

---

## Day 5 — Gỡ Bẫy Thực Chiến Của `Office Scripts` Trên Đám Mây: Giới Hạn Thời Gian Chạy `120 Giây`, Trần Gói Tin `5MB`, Khóa Tệp Đang Có Người Mở Trên SharePoint & Kỹ Thuật Phân Đoạn Con Trỏ `Batch Cursor` + Chống Chèn Trùng (Idempotency)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Kiến trúc Office Scripts (TypeScript ExcelScript API), Đọc/ghi mảng 2D tốc độ cao, Bảng/Pivot/Ảnh biểu đồ Base64, Kết nối Power Automate JSON Webhook, Xử lý giới hạn 5MB/120s & Quản trị đa sổ SharePoint | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu luồng mạng thử lại lần 2 (`Retry`), kịch bản phải nhận ra mã giao dịch đã có để cập nhật thay vì nhân đôi doanh thu!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc `Office Scripts (TypeScript ExcelScript)` Đối Chiếu `VBA`: Chạy Chung Trên Cả `Excel Web / Mac / Windows` & Luật Sắt Đọc–Ghi Mảng Khối `range.getValues() / setValues()`!): Trong môi trường Web, gọi `getCell(r,c).setValue()` trong vòng lặp 5.000 dòng sẽ hết giờ (`Timeout`); Day 2 (Tận Dụng Kiểu Tĩnh `TypeScript Interfaces` Ngay Trong `Office Scripts`: Định Nghĩa Hợp Đồng Dữ Liệu Rõ Ràng, Kiểm Tra Cột Thiếu & Chuẩn Hóa Ngày Số Serial Excel Sang Chuỗi `ISO 8601`!): Hiểu cách quy đổi số ngày nguyên của Excel (`46000`) sang đối tượng `Date` trong JavaScript/TypeScri; Day 3 (Lập Trình `Table`, Làm Mới `PivotTable`, Định Dạng Có Điều Kiện & Chụp Ảnh Biểu Đồ Độ Phân Giải Cao Dạng Chuỗi `Base64 (chart.getImage())` Trả Ra Ngoài Cho Luồng Tự Động!): Hàm `main()` trả về đối tượng `{ summaryKpis, chartPngBase64 }` để nhúng thẳng hình biểu đồ sắc nét ; Day 4 (Kết Nối `Office Scripts` Với `Power Automate`: Kích Hoạt Theo Lịch Định Kỳ / Khi Có Email Đính Kèm Báo Cáo Chi Nhánh Gửi Tới → Chạy Script Gom Dữ Liệu → Đẩy Thẻ `Adaptive Card` Lên `Teams`!): Truyền nguyên mảng JSON 1.000 dòng vào tham số hàm `main(workbook, rowsJson)` nhanh gấp 50 lần hành 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Ôn Tập Nửa Đầu Chương 1: Kiểm Tra Chuỗi Tự Động Hóa Đám Mây Khép Kín (`Email/Webhook → Power Automate → Office Scripts Mảng 2D → Biểu Đồ Base64`)! (Đảm bảo luồng đám mây có bắt lỗi, gửi cảnh báo khi tệp sai cấu trúc và chạy ổn định)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu kịch bản xử lý theo lô phân trang và chống ghi trùng khóa trên đám mây `idempotent_chunked_sync.osts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu kịch bản xử lý theo lô phân trang và chống ghi trùng khóa trên đám mây `idempotent_chunked_sync.osts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu luồng mạng thử lại lần 2 (`Retry`), kịch bản phải nhận ra mã giao dịch đã có để cập nhật th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Thực Chiến Của `Office Scripts` Trên Đám Mây: Giới Hạn Thời Gian Chạy `120 Giây`, Trần Gói Tin `5MB`, Khóa Tệp Đang Có Người Mở Trên SharePoint & Kỹ Thuật Phân Đoạn Con Trỏ `Batch Cursor` + Chống Chèn Trùng (Idempotency)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu luồng mạng thử lại lần 2 (`Retry`), kịch bản phải nhận ra mã giao dịch đã có để cập nhật thay vì nhân đôi doanh thu!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu kịch bản xử lý theo lô phân trang và chống ghi trùng khóa trên đám mây `idempotent_chunked_sync.osts`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu kịch bản xử lý theo lô phân trang và chống ghi trùng khóa trên đám mây `idempotent_chunked_sync.osts`

**Tags:** #off6_modern_officejs_python_ai_erp #day5 #power_automate_5mb_limit #idempotent_upsert_osts

---

## Day 6 — Ôn Tập Nửa Đầu Chương 1: Kiểm Tra Chuỗi Tự Động Hóa Đám Mây Khép Kín (`Email/Webhook → Power Automate → Office Scripts Mảng 2D → Biểu Đồ Base64`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Kiến trúc Office Scripts (TypeScript ExcelScript API), Đọc/ghi mảng 2D tốc độ cao, Bảng/Pivot/Ảnh biểu đồ Base64, Kết nối Power Automate JSON Webhook, Xử lý giới hạn 5MB/120s & Quản trị đa sổ SharePoint | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo luồng đám mây có bắt lỗi, gửi cảnh báo khi tệp sai cấu trúc và chạy ổn định
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Tận Dụng Kiểu Tĩnh `TypeScript Interfaces` Ngay Trong `Office Scripts`: Định Nghĩa Hợp Đồng Dữ Liệu Rõ Ràng, Kiểm Tra Cột Thiếu & Chuẩn Hóa Ngày Số Serial Excel Sang Chuỗi `ISO 8601`!): Hiểu cách quy đổi số ngày nguyên của Excel (`46000`) sang đối tượng `Date` trong JavaScript/TypeScri; Day 3 (Lập Trình `Table`, Làm Mới `PivotTable`, Định Dạng Có Điều Kiện & Chụp Ảnh Biểu Đồ Độ Phân Giải Cao Dạng Chuỗi `Base64 (chart.getImage())` Trả Ra Ngoài Cho Luồng Tự Động!): Hàm `main()` trả về đối tượng `{ summaryKpis, chartPngBase64 }` để nhúng thẳng hình biểu đồ sắc nét ; Day 4 (Kết Nối `Office Scripts` Với `Power Automate`: Kích Hoạt Theo Lịch Định Kỳ / Khi Có Email Đính Kèm Báo Cáo Chi Nhánh Gửi Tới → Chạy Script Gom Dữ Liệu → Đẩy Thẻ `Adaptive Card` Lên `Teams`!): Truyền nguyên mảng JSON 1.000 dòng vào tham số hàm `main(workbook, rowsJson)` nhanh gấp 50 lần hành ; Day 5 (Gỡ Bẫy Thực Chiến Của `Office Scripts` Trên Đám Mây: Giới Hạn Thời Gian Chạy `120 Giây`, Trần Gói Tin `5MB`, Khóa Tệp Đang Có Người Mở Trên SharePoint & Kỹ Thuật Phân Đoạn Con Trỏ `Batch Cursor` + Chống Chèn Trùng (Idempotency)!): Nếu luồng mạng thử lại lần 2 (`Retry`), kịch bản phải nhận ra mã giao dịch đã có để cập nhật thay vì
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản đám mây chuẩn hóa và tổng hợp báo cáo tuần tự động `u01_cloud_reporting_suite/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản đám mây chuẩn hóa và tổng hợp báo cáo tuần tự động `u01_cloud_reporting_suite/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo luồng đám mây có bắt lỗi, gửi cảnh báo khi tệp sai cấu trúc và chạy ổn định
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Nửa Đầu Chương 1: Kiểm Tra Chuỗi Tự Động Hóa Đám Mây Khép Kín (`Email/Webhook → Power Automate → Office Scripts Mảng 2D → Biểu Đồ Base64`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo luồng đám mây có bắt lỗi, gửi cảnh báo khi tệp sai cấu trúc và chạy ổn định
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản đám mây chuẩn hóa và tổng hợp báo cáo tuần tự động `u01_cloud_reporting_suite/`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản đám mây chuẩn hóa và tổng hợp báo cáo tuần tự động `u01_cloud_reporting_suite/`

**Tags:** #off6_modern_officejs_python_ai_erp #day6 #review #officescripts_powerautomate #batch_json_chart_export

---

## Day 7 — Cơ Chế Hoạt Động Của `Python in Excel (=PY())`: Hàm Cầu Nối `xl("tblLedger[#All]", headers=True)`, Thứ Tự Tính Toán Theo Hàng–Trang Tính (`Row-Major Order`!) & Chế Độ Trả Đối Tượng Python vs Mảng Giá Trị Tràn!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Làm chủ =PY() (Python in Excel với pandas/seaborn/statsmodels/scipy), Tối ưu tốc độ xl(), Kết hợp Python cục bộ siêu tốc (Polars đọc 10 triệu dòng CSV + XlsxWriter/openpyxl xuất sổ Excel đầy đủ công thức & định dạng in ấn) + Cầu nối hai chiều VBA <-> Python CLI | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khác với công thức Excel tính tự do theo đồ thị phụ thuộc, các ô `=PY()` chạy tuần tự từ trái sang phải, từ trên xuống dưới!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Trực Quan Hóa Thống Kê Chuyên Sâu (`seaborn` Violin/JointPlot/Correlation Heatmap) & Mô Phỏng Rủi Ro Dòng Tiền `Monte Carlo 10.000 Kịch Bản` + Tối Ưu Hóa Danh Mục `SciPy` Ngay Trong `Excel`! (Vẽ những biểu đồ phân phối xác suất và dự báo chuỗi thời gian có dải tin cậy 95% mà biểu đồ gốc của Excel rất vất vả mới)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ làm việc làm sạch dữ liệu ngoại lai, nối mờ `Fuzzy Merge` và thống kê bằng `=PY()` `py_in_excel_workbench.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ làm việc làm sạch dữ liệu ngoại lai, nối mờ `Fuzzy Merge` và thống kê bằng `=PY()` `py_in_excel_workbench.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khác với công thức Excel tính tự do theo đồ thị phụ thuộc, các ô `=PY()` chạy tuần tự từ trái s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cơ Chế Hoạt Động Của `Python in Excel (=PY())`: Hàm Cầu Nối `xl("tblLedger[#All]", headers=True)`, Thứ Tự Tính Toán Theo Hàng–Trang Tính (`Row-Major Order`!) & Chế Độ Trả Đối Tượng Python vs Mảng Giá Trị Tràn!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khác với công thức Excel tính tự do theo đồ thị phụ thuộc, các ô `=PY()` chạy tuần tự từ trái sang phải, từ trên xuống dưới!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ làm việc làm sạch dữ liệu ngoại lai, nối mờ `Fuzzy Merge` và thống kê bằng `=PY()` `py_in_excel_workbench.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Sổ làm việc làm sạch dữ liệu ngoại lai, nối mờ `Fuzzy Merge` và thống kê bằng `=PY()` `py_in_excel_workbench.xlsx`

**Tags:** #off6_modern_officejs_python_ai_erp #day7 #python_in_excel_xl_ref #row_major_eval_order_py

---

## Day 8 — Trực Quan Hóa Thống Kê Chuyên Sâu (`seaborn` Violin/JointPlot/Correlation Heatmap) & Mô Phỏng Rủi Ro Dòng Tiền `Monte Carlo 10.000 Kịch Bản` + Tối Ưu Hóa Danh Mục `SciPy` Ngay Trong `Excel`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Làm chủ =PY() (Python in Excel với pandas/seaborn/statsmodels/scipy), Tối ưu tốc độ xl(), Kết hợp Python cục bộ siêu tốc (Polars đọc 10 triệu dòng CSV + XlsxWriter/openpyxl xuất sổ Excel đầy đủ công thức & định dạng in ấn) + Cầu nối hai chiều VBA <-> Python CLI | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Vẽ những biểu đồ phân phối xác suất và dự báo chuỗi thời gian có dải tin cậy 95% mà biểu đồ gốc của Excel rất vất vả mới dựng được
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Cơ Chế Hoạt Động Của `Python in Excel (=PY())`: Hàm Cầu Nối `xl("tblLedger[#All]", headers=True)`, Thứ Tự Tính Toán Theo Hàng–Trang Tính (`Row-Major Order`!) & Chế Độ Trả Đối Tượng Python vs Mảng Giá Trị Tràn!): Khác với công thức Excel tính tự do theo đồ thị phụ thuộc, các ô `=PY()` chạy tuần tự từ trái sang p
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Khi Tệp Dữ Liệu Nặng `5GB (20 Triệu Dòng CSV / Parquet)` Vượt Khả Năng Mở Của Excel — Dùng `Python Polars` Cục Bộ Quét Lười Đa Nhân Trong `3 Giây` Rồi Xuất Bảng Tổng Hợp Tinh Gọn Sang `.xlsx`! (Không ép Excel nuốt 20 triệu dòng thô; dùng `pl.scan_csv()` gom nhóm siêu tốc bên ngoài rồi giao cho Excel phần trình bà)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình dự báo nhu cầu tồn kho mùa vụ và mô phỏng rủi ro tài chính `py_excel_monte_carlo.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình dự báo nhu cầu tồn kho mùa vụ và mô phỏng rủi ro tài chính `py_excel_monte_carlo.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Vẽ những biểu đồ phân phối xác suất và dự báo chuỗi thời gian có dải tin cậy 95% mà biểu đồ gốc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Trực Quan Hóa Thống Kê Chuyên Sâu (`seaborn` Violin/JointPlot/Correlation Heatmap) & Mô Phỏng Rủi Ro Dòng Tiền `Monte Carlo 10.000 Kịch Bản` + Tối Ưu Hóa Danh Mục `SciPy` Ngay Trong `Excel`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vẽ những biểu đồ phân phối xác suất và dự báo chuỗi thời gian có dải tin cậy 95% mà biểu đồ gốc của Excel rất vất vả mới dựng được
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình dự báo nhu cầu tồn kho mùa vụ và mô phỏng rủi ro tài chính `py_excel_monte_carlo.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình dự báo nhu cầu tồn kho mùa vụ và mô phỏng rủi ro tài chính `py_excel_monte_carlo.xlsx`

**Tags:** #off6_modern_officejs_python_ai_erp #day8 #seaborn_stats_in_excel #monte_carlo_scipy_excel

---

## Day 9 — Khi Tệp Dữ Liệu Nặng `5GB (20 Triệu Dòng CSV / Parquet)` Vượt Khả Năng Mở Của Excel — Dùng `Python Polars` Cục Bộ Quét Lười Đa Nhân Trong `3 Giây` Rồi Xuất Bảng Tổng Hợp Tinh Gọn Sang `.xlsx`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Làm chủ =PY() (Python in Excel với pandas/seaborn/statsmodels/scipy), Tối ưu tốc độ xl(), Kết hợp Python cục bộ siêu tốc (Polars đọc 10 triệu dòng CSV + XlsxWriter/openpyxl xuất sổ Excel đầy đủ công thức & định dạng in ấn) + Cầu nối hai chiều VBA <-> Python CLI | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không ép Excel nuốt 20 triệu dòng thô; dùng `pl.scan_csv()` gom nhóm siêu tốc bên ngoài rồi giao cho Excel phần trình bày quản trị!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Cơ Chế Hoạt Động Của `Python in Excel (=PY())`: Hàm Cầu Nối `xl("tblLedger[#All]", headers=True)`, Thứ Tự Tính Toán Theo Hàng–Trang Tính (`Row-Major Order`!) & Chế Độ Trả Đối Tượng Python vs Mảng Giá Trị Tràn!): Khác với công thức Excel tính tự do theo đồ thị phụ thuộc, các ô `=PY()` chạy tuần tự từ trái sang p; Day 8 (Trực Quan Hóa Thống Kê Chuyên Sâu (`seaborn` Violin/JointPlot/Correlation Heatmap) & Mô Phỏng Rủi Ro Dòng Tiền `Monte Carlo 10.000 Kịch Bản` + Tối Ưu Hóa Danh Mục `SciPy` Ngay Trong `Excel`!): Vẽ những biểu đồ phân phối xác suất và dự báo chuỗi thời gian có dải tin cậy 95% mà biểu đồ gốc của 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Sinh Tự Động Hàng Trăm Sổ Báo Cáo `Excel` Đẹp Chuẩn In Ấn Doanh Nghiệp Bằng `XlsxWriter / openpyxl` (Khung Viền, Định Dạng Số Kế Toán `#,##0`, Đóng Băng Tiêu Đề, Công Thức Động, `Sparklines` & Vùng In A4 Ngang)! (Xuất ra tệp `.xlsx` chứa công thức `=SUM(...)` sống thật sự chứ không chỉ dán số chết để kế toán trưởng kiểm tra linh ho)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống `Polars LazyFrame` tổng hợp 10 triệu dòng nhật ký bán lẻ xuất ra sổ báo cáo quản trị `polars_to_excel_engine.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống `Polars LazyFrame` tổng hợp 10 triệu dòng nhật ký bán lẻ xuất ra sổ báo cáo quản trị `polars_to_excel_engine.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không ép Excel nuốt 20 triệu dòng thô; dùng `pl.scan_csv()` gom nhóm siêu tốc bên ngoài rồi gia
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khi Tệp Dữ Liệu Nặng `5GB (20 Triệu Dòng CSV / Parquet)` Vượt Khả Năng Mở Của Excel — Dùng `Python Polars` Cục Bộ Quét Lười Đa Nhân Trong `3 Giây` Rồi Xuất Bảng Tổng Hợp Tinh Gọn Sang `.xlsx`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không ép Excel nuốt 20 triệu dòng thô
- Bài 2: dùng `pl.scan_csv()` gom nhóm siêu tốc bên ngoài rồi giao cho Excel phần trình bày quản trị!
- Sản phẩm đầu ra tự kiểm chứng: Đường ống `Polars LazyFrame` tổng hợp 10 triệu dòng nhật ký bán lẻ xuất ra sổ báo cáo quản trị `polars_to_excel_engine.py`

**Tags:** #off6_modern_officejs_python_ai_erp #day9 #polars_lazy_scan_csv #out_of_core_aggregation

---

## Day 10 — Sinh Tự Động Hàng Trăm Sổ Báo Cáo `Excel` Đẹp Chuẩn In Ấn Doanh Nghiệp Bằng `XlsxWriter / openpyxl` (Khung Viền, Định Dạng Số Kế Toán `#,##0`, Đóng Băng Tiêu Đề, Công Thức Động, `Sparklines` & Vùng In A4 Ngang)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Làm chủ =PY() (Python in Excel với pandas/seaborn/statsmodels/scipy), Tối ưu tốc độ xl(), Kết hợp Python cục bộ siêu tốc (Polars đọc 10 triệu dòng CSV + XlsxWriter/openpyxl xuất sổ Excel đầy đủ công thức & định dạng in ấn) + Cầu nối hai chiều VBA <-> Python CLI | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xuất ra tệp `.xlsx` chứa công thức `=SUM(...)` sống thật sự chứ không chỉ dán số chết để kế toán trưởng kiểm tra linh hoạt!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Cơ Chế Hoạt Động Của `Python in Excel (=PY())`: Hàm Cầu Nối `xl("tblLedger[#All]", headers=True)`, Thứ Tự Tính Toán Theo Hàng–Trang Tính (`Row-Major Order`!) & Chế Độ Trả Đối Tượng Python vs Mảng Giá Trị Tràn!): Khác với công thức Excel tính tự do theo đồ thị phụ thuộc, các ô `=PY()` chạy tuần tự từ trái sang p; Day 8 (Trực Quan Hóa Thống Kê Chuyên Sâu (`seaborn` Violin/JointPlot/Correlation Heatmap) & Mô Phỏng Rủi Ro Dòng Tiền `Monte Carlo 10.000 Kịch Bản` + Tối Ưu Hóa Danh Mục `SciPy` Ngay Trong `Excel`!): Vẽ những biểu đồ phân phối xác suất và dự báo chuỗi thời gian có dải tin cậy 95% mà biểu đồ gốc của ; Day 9 (Khi Tệp Dữ Liệu Nặng `5GB (20 Triệu Dòng CSV / Parquet)` Vượt Khả Năng Mở Của Excel — Dùng `Python Polars` Cục Bộ Quét Lười Đa Nhân Trong `3 Giây` Rồi Xuất Bảng Tổng Hợp Tinh Gọn Sang `.xlsx`!): Không ép Excel nuốt 20 triệu dòng thô; dùng `pl.scan_csv()` gom nhóm siêu tốc bên ngoài rồi giao cho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Cầu Nối Hai Chiều Mượt Mà `Excel/Access VBA ↔ Local Python Script`: Gọi Tiến Trình Ngầm Truyền Đối Số `JSON UTF-8`, Bắt Luồng `stdout/stderr`, Kiểm Tra Mã Thoát `ExitCode` & Không Treo Cửa Sổ Đen CMD! (Nhân viên văn phòng chỉ việc bấm 1 nút quen thuộc trên thanh Ribbon Excel, bên dưới Python âm thầm xử lý thuật toán nặng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình xuất bộ báo cáo tài chính đa trang tính định dạng chuẩn doanh nghiệp bằng Python `corporate_xlsx_publisher.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình xuất bộ báo cáo tài chính đa trang tính định dạng chuẩn doanh nghiệp bằng Python `corporate_xlsx_publisher.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xuất ra tệp `.xlsx` chứa công thức `=SUM(...)` sống thật sự chứ không chỉ dán số chết để kế toá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Sinh Tự Động Hàng Trăm Sổ Báo Cáo `Excel` Đẹp Chuẩn In Ấn Doanh Nghiệp Bằng `XlsxWriter / openpyxl` (Khung Viền, Định Dạng Số Kế Toán `#,##0`, Đóng Băng Tiêu Đề, Công Thức Động, `Sparklines` & Vùng In A4 Ngang)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xuất ra tệp `.xlsx` chứa công thức `=SUM(...)` sống thật sự chứ không chỉ dán số chết để kế toán trưởng kiểm tra linh hoạt!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình xuất bộ báo cáo tài chính đa trang tính định dạng chuẩn doanh nghiệp bằng Python `corporate_xlsx_publisher.py`
- Sản phẩm đầu ra tự kiểm chứng: Trình xuất bộ báo cáo tài chính đa trang tính định dạng chuẩn doanh nghiệp bằng Python `corporate_xlsx_publisher.py`

**Tags:** #off6_modern_officejs_python_ai_erp #day10 #xlsxwriter_styled_reports #live_formulas_page_setup

---

## Day 11 — Cầu Nối Hai Chiều Mượt Mà `Excel/Access VBA ↔ Local Python Script`: Gọi Tiến Trình Ngầm Truyền Đối Số `JSON UTF-8`, Bắt Luồng `stdout/stderr`, Kiểm Tra Mã Thoát `ExitCode` & Không Treo Cửa Sổ Đen CMD!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Làm chủ =PY() (Python in Excel với pandas/seaborn/statsmodels/scipy), Tối ưu tốc độ xl(), Kết hợp Python cục bộ siêu tốc (Polars đọc 10 triệu dòng CSV + XlsxWriter/openpyxl xuất sổ Excel đầy đủ công thức & định dạng in ấn) + Cầu nối hai chiều VBA <-> Python CLI | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhân viên văn phòng chỉ việc bấm 1 nút quen thuộc trên thanh Ribbon Excel, bên dưới Python âm thầm xử lý thuật toán nặng và trả kết quả về bảng trong 2 giây!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Cơ Chế Hoạt Động Của `Python in Excel (=PY())`: Hàm Cầu Nối `xl("tblLedger[#All]", headers=True)`, Thứ Tự Tính Toán Theo Hàng–Trang Tính (`Row-Major Order`!) & Chế Độ Trả Đối Tượng Python vs Mảng Giá Trị Tràn!): Khác với công thức Excel tính tự do theo đồ thị phụ thuộc, các ô `=PY()` chạy tuần tự từ trái sang p; Day 8 (Trực Quan Hóa Thống Kê Chuyên Sâu (`seaborn` Violin/JointPlot/Correlation Heatmap) & Mô Phỏng Rủi Ro Dòng Tiền `Monte Carlo 10.000 Kịch Bản` + Tối Ưu Hóa Danh Mục `SciPy` Ngay Trong `Excel`!): Vẽ những biểu đồ phân phối xác suất và dự báo chuỗi thời gian có dải tin cậy 95% mà biểu đồ gốc của ; Day 9 (Khi Tệp Dữ Liệu Nặng `5GB (20 Triệu Dòng CSV / Parquet)` Vượt Khả Năng Mở Của Excel — Dùng `Python Polars` Cục Bộ Quét Lười Đa Nhân Trong `3 Giây` Rồi Xuất Bảng Tổng Hợp Tinh Gọn Sang `.xlsx`!): Không ép Excel nuốt 20 triệu dòng thô; dùng `pl.scan_csv()` gom nhóm siêu tốc bên ngoài rồi giao cho; Day 10 (Sinh Tự Động Hàng Trăm Sổ Báo Cáo `Excel` Đẹp Chuẩn In Ấn Doanh Nghiệp Bằng `XlsxWriter / openpyxl` (Khung Viền, Định Dạng Số Kế Toán `#,##0`, Đóng Băng Tiêu Đề, Công Thức Động, `Sparklines` & Vùng In A4 Ngang)!): Xuất ra tệp `.xlsx` chứa công thức `=SUM(...)` sống thật sự chứ không chỉ dán số chết để kế toán trư
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Phòng Khám Kiến Trúc Tự Động Hóa Hiện Đại: Khi Nào Chọn `Dynamic Arrays`, `Power Query`, `VBA`, `Access/SQL`, Office Scripts Hay Python? (Tránh Bẫy Dùng Dao Mổ Trâu Giết Gà Hoặc Bẫy Phụ Thuộc Máy Cá Nhân!) (Ma trận 8 tiêu chí đánh giá (Khối lượng dữ liệu, Offline/Cloud, Bảo mật, Tốc độ, Khả năng bàn giao cho người không biết )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung cầu nối `VBA ↔ Python UTF-8` có kiểm soát lỗi và thanh trạng thái `vba_python_utf8_bridge/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung cầu nối `VBA ↔ Python UTF-8` có kiểm soát lỗi và thanh trạng thái `vba_python_utf8_bridge/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhân viên văn phòng chỉ việc bấm 1 nút quen thuộc trên thanh Ribbon Excel, bên dưới Python âm t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cầu Nối Hai Chiều Mượt Mà `Excel/Access VBA ↔ Local Python Script`: Gọi Tiến Trình Ngầm Truyền Đối Số `JSON UTF-8`, Bắt Luồng `stdout/stderr`, Kiểm Tra Mã Thoát `ExitCode` & Không Treo Cửa Sổ Đen CMD!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhân viên văn phòng chỉ việc bấm 1 nút quen thuộc trên thanh Ribbon Excel, bên dưới Python âm thầm xử lý thuật toán nặng và trả kết quả về bảng trong 2 giây!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung cầu nối `VBA ↔ Python UTF-8` có kiểm soát lỗi và thanh trạng thái `vba_python_utf8_bridge/`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung cầu nối `VBA ↔ Python UTF-8` có kiểm soát lỗi và thanh trạng thái `vba_python_utf8_bridge/`

**Tags:** #off6_modern_officejs_python_ai_erp #day11 #vba_wscript_python_utf8 #seamless_desktop_bridge

---

## Day 12 — Phòng Khám Kiến Trúc Tự Động Hóa Hiện Đại: Khi Nào Chọn `Dynamic Arrays`, `Power Query`, `VBA`, `Access/SQL`, Office Scripts Hay Python? (Tránh Bẫy Dùng Dao Mổ Trâu Giết Gà Hoặc Bẫy Phụ Thuộc Máy Cá Nhân!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Làm chủ =PY() (Python in Excel với pandas/seaborn/statsmodels/scipy), Tối ưu tốc độ xl(), Kết hợp Python cục bộ siêu tốc (Polars đọc 10 triệu dòng CSV + XlsxWriter/openpyxl xuất sổ Excel đầy đủ công thức & định dạng in ấn) + Cầu nối hai chiều VBA <-> Python CLI | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ma trận 8 tiêu chí đánh giá (Khối lượng dữ liệu, Offline/Cloud, Bảo mật, Tốc độ, Khả năng bàn giao cho người không biết code)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Trực Quan Hóa Thống Kê Chuyên Sâu (`seaborn` Violin/JointPlot/Correlation Heatmap) & Mô Phỏng Rủi Ro Dòng Tiền `Monte Carlo 10.000 Kịch Bản` + Tối Ưu Hóa Danh Mục `SciPy` Ngay Trong `Excel`!): Vẽ những biểu đồ phân phối xác suất và dự báo chuỗi thời gian có dải tin cậy 95% mà biểu đồ gốc của ; Day 9 (Khi Tệp Dữ Liệu Nặng `5GB (20 Triệu Dòng CSV / Parquet)` Vượt Khả Năng Mở Của Excel — Dùng `Python Polars` Cục Bộ Quét Lười Đa Nhân Trong `3 Giây` Rồi Xuất Bảng Tổng Hợp Tinh Gọn Sang `.xlsx`!): Không ép Excel nuốt 20 triệu dòng thô; dùng `pl.scan_csv()` gom nhóm siêu tốc bên ngoài rồi giao cho; Day 10 (Sinh Tự Động Hàng Trăm Sổ Báo Cáo `Excel` Đẹp Chuẩn In Ấn Doanh Nghiệp Bằng `XlsxWriter / openpyxl` (Khung Viền, Định Dạng Số Kế Toán `#,##0`, Đóng Băng Tiêu Đề, Công Thức Động, `Sparklines` & Vùng In A4 Ngang)!): Xuất ra tệp `.xlsx` chứa công thức `=SUM(...)` sống thật sự chứ không chỉ dán số chết để kế toán trư; Day 11 (Cầu Nối Hai Chiều Mượt Mà `Excel/Access VBA ↔ Local Python Script`: Gọi Tiến Trình Ngầm Truyền Đối Số `JSON UTF-8`, Bắt Luồng `stdout/stderr`, Kiểm Tra Mã Thoát `ExitCode` & Không Treo Cửa Sổ Đen CMD!): Nhân viên văn phòng chỉ việc bấm 1 nút quen thuộc trên thanh Ribbon Excel, bên dưới Python âm thầm x
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Ôn Tập Toàn Chương 1: Kết Hợp Nhịp Nhàng `Office Scripts`, `=PY()` Thống Kê & Cầu Nối `VBA ↔ Python Polars/XlsxWriter` (Xử lý gọn nhẹ mọi quy mô dữ liệu từ vài nghìn dòng trên Web đến hàng chục triệu dòng cục bộ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản ma trận quyết định kiến trúc và sửa 6 ca chọn sai công cụ thực tế `automation_architecture_clinic.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản ma trận quyết định kiến trúc và sửa 6 ca chọn sai công cụ thực tế `automation_architecture_clinic.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ma trận 8 tiêu chí đánh giá (Khối lượng dữ liệu, Offline/Cloud, Bảo mật, Tốc độ, Khả năng bàn g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Khám Kiến Trúc Tự Động Hóa Hiện Đại: Khi Nào Chọn `Dynamic Arrays`, `Power Query`, `VBA`, `Access/SQL`, Office Scripts Hay Python? (Tránh Bẫy Dùng Dao Mổ Trâu Giết Gà Hoặc Bẫy Phụ Thuộc Máy Cá Nhân!)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ma trận 8 tiêu chí đánh giá (Khối lượng dữ liệu, Offline/Cloud, Bảo mật, Tốc độ, Khả năng bàn giao cho người không biết code)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản ma trận quyết định kiến trúc và sửa 6 ca chọn sai công cụ thực tế `automation_architecture_clinic.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản ma trận quyết định kiến trúc và sửa 6 ca chọn sai công cụ thực tế `automation_architecture_clinic.md`

**Tags:** #off6_modern_officejs_python_ai_erp #day12 #tool_selection_matrix #maintainable_office_arch

---

## Day 13 — Ôn Tập Toàn Chương 1: Kết Hợp Nhịp Nhàng `Office Scripts`, `=PY()` Thống Kê & Cầu Nối `VBA ↔ Python Polars/XlsxWriter`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 1: Tự Động Hóa Đám Mây Với `Office Scripts (TypeScript) + Power Automate` & Khoa Học Dữ Liệu Hai Chiều Với `Python in Excel / Polars / openpyxl` | Unit: Làm chủ =PY() (Python in Excel với pandas/seaborn/statsmodels/scipy), Tối ưu tốc độ xl(), Kết hợp Python cục bộ siêu tốc (Polars đọc 10 triệu dòng CSV + XlsxWriter/openpyxl xuất sổ Excel đầy đủ công thức & định dạng in ấn) + Cầu nối hai chiều VBA <-> Python CLI | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý gọn nhẹ mọi quy mô dữ liệu từ vài nghìn dòng trên Web đến hàng chục triệu dòng cục bộ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Khi Tệp Dữ Liệu Nặng `5GB (20 Triệu Dòng CSV / Parquet)` Vượt Khả Năng Mở Của Excel — Dùng `Python Polars` Cục Bộ Quét Lười Đa Nhân Trong `3 Giây` Rồi Xuất Bảng Tổng Hợp Tinh Gọn Sang `.xlsx`!): Không ép Excel nuốt 20 triệu dòng thô; dùng `pl.scan_csv()` gom nhóm siêu tốc bên ngoài rồi giao cho; Day 10 (Sinh Tự Động Hàng Trăm Sổ Báo Cáo `Excel` Đẹp Chuẩn In Ấn Doanh Nghiệp Bằng `XlsxWriter / openpyxl` (Khung Viền, Định Dạng Số Kế Toán `#,##0`, Đóng Băng Tiêu Đề, Công Thức Động, `Sparklines` & Vùng In A4 Ngang)!): Xuất ra tệp `.xlsx` chứa công thức `=SUM(...)` sống thật sự chứ không chỉ dán số chết để kế toán trư; Day 11 (Cầu Nối Hai Chiều Mượt Mà `Excel/Access VBA ↔ Local Python Script`: Gọi Tiến Trình Ngầm Truyền Đối Số `JSON UTF-8`, Bắt Luồng `stdout/stderr`, Kiểm Tra Mã Thoát `ExitCode` & Không Treo Cửa Sổ Đen CMD!): Nhân viên văn phòng chỉ việc bấm 1 nút quen thuộc trên thanh Ribbon Excel, bên dưới Python âm thầm x; Day 12 (Phòng Khám Kiến Trúc Tự Động Hóa Hiện Đại: Khi Nào Chọn `Dynamic Arrays`, `Power Query`, `VBA`, `Access/SQL`, Office Scripts Hay Python? (Tránh Bẫy Dùng Dao Mổ Trâu Giết Gà Hoặc Bẫy Phụ Thuộc Máy Cá Nhân!)): Ma trận 8 tiêu chí đánh giá (Khối lượng dữ liệu, Offline/Cloud, Bảo mật, Tốc độ, Khả năng bàn giao c
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trạm phân tích và xuất bản báo cáo tự động đa kênh `ch01_hybrid_python_office_hub/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trạm phân tích và xuất bản báo cáo tự động đa kênh `ch01_hybrid_python_office_hub/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý gọn nhẹ mọi quy mô dữ liệu từ vài nghìn dòng trên Web đến hàng chục triệu dòng cục bộ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Toàn Chương 1: Kết Hợp Nhịp Nhàng `Office Scripts`, `=PY()` Thống Kê & Cầu Nối `VBA ↔ Python Polars/XlsxWriter`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý gọn nhẹ mọi quy mô dữ liệu từ vài nghìn dòng trên Web đến hàng chục triệu dòng cục bộ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trạm phân tích và xuất bản báo cáo tự động đa kênh `ch01_hybrid_python_office_hub/`
- Sản phẩm đầu ra tự kiểm chứng: Trạm phân tích và xuất bản báo cáo tự động đa kênh `ch01_hybrid_python_office_hub/`

**Tags:** #off6_modern_officejs_python_ai_erp #day13 #review #polars_xlsxwriter_pyexcel #cloud_and_local_synergy

---

# Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày)

## Day 14 — Kiến Trúc `Office.js Web Add-in` Đa Nền Tảng (Chạy Trên Windows, Mac & Trình Duyệt): Tệp Khai Báo `manifest.xml`, Giao Diện `HTML/TS Task Pane` & Mô Hình Hàng Đợi Lệnh Bất Đồng Bộ `Excel.run` + range.load() Trước await context.sync()!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Kiến trúc Office.js Web Add-in (manifest, Task Pane, Custom Functions, context.sync), Tích hợp AI/LLM chuẩn JSON Schema có bộ nhớ đệm SHA-256 & ẩn PII, Thuật toán VietQR EMVCo CRC16 ngoại tuyến 100%, Đọc sỉ XML Hóa đơn điện tử Tổng cục Thuế & Ký/Xuất chứng từ số | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quên gọi `.load("values")` trước `context.sync()` sẽ văng lỗi `PropertyNotLoaded`; gọi `context.sync()` trong vòng lặp sẽ làm chậm Add-in đi 50 lần!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Viết Hàm Trang Tính Tùy Chỉnh Đa Nền Tảng Với `Office.js Custom Functions` (`@customfunction`, Hàm Bất Đồng Bộ Tra Cứu Tỷ Giá/API Nội Bộ Không Làm Đơ Giao Diện Như UDF VBA Truyền Thống)! (Khi hàm `Office.js` đang tải dữ liệu mạng, ô tính hiện `#BUSY!` nhẹ nhàng trong khi người dùng vẫn cuộn và gõ các ô khác)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng `Excel Task Pane Add-in` kiểm toán công thức gãy và chuẩn hóa bảng biểu `officejs_formula_auditor/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng `Excel Task Pane Add-in` kiểm toán công thức gãy và chuẩn hóa bảng biểu `officejs_formula_auditor/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quên gọi `.load("values")` trước `context.sync()` sẽ văng lỗi `PropertyNotLoaded`; gọi `context
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc `Office.js Web Add-in` Đa Nền Tảng (Chạy Trên Windows, Mac & Trình Duyệt): Tệp Khai Báo `manifest.xml`, Giao Diện `HTML/TS Task Pane` & Mô Hình Hàng Đợi Lệnh Bất Đồng Bộ `Excel.run` + range.load() Trước await context.sync()!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quên gọi `.load("values")` trước `context.sync()` sẽ văng lỗi `PropertyNotLoaded`
- Bài 2: gọi `context.sync()` trong vòng lặp sẽ làm chậm Add-in đi 50 lần!
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng `Excel Task Pane Add-in` kiểm toán công thức gãy và chuẩn hóa bảng biểu `officejs_formula_auditor/`

**Tags:** #off6_modern_officejs_python_ai_erp #day14 #officejs_context_sync #crossplatform_web_addin

---

## Day 15 — Viết Hàm Trang Tính Tùy Chỉnh Đa Nền Tảng Với `Office.js Custom Functions` (`@customfunction`, Hàm Bất Đồng Bộ Tra Cứu Tỷ Giá/API Nội Bộ Không Làm Đơ Giao Diện Như UDF VBA Truyền Thống)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Kiến trúc Office.js Web Add-in (manifest, Task Pane, Custom Functions, context.sync), Tích hợp AI/LLM chuẩn JSON Schema có bộ nhớ đệm SHA-256 & ẩn PII, Thuật toán VietQR EMVCo CRC16 ngoại tuyến 100%, Đọc sỉ XML Hóa đơn điện tử Tổng cục Thuế & Ký/Xuất chứng từ số | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi hàm `Office.js` đang tải dữ liệu mạng, ô tính hiện `#BUSY!` nhẹ nhàng trong khi người dùng vẫn cuộn và gõ các ô khác mượt mà!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kiến Trúc `Office.js Web Add-in` Đa Nền Tảng (Chạy Trên Windows, Mac & Trình Duyệt): Tệp Khai Báo `manifest.xml`, Giao Diện `HTML/TS Task Pane` & Mô Hình Hàng Đợi Lệnh Bất Đồng Bộ `Excel.run` + range.load() Trước await context.sync()!): Quên gọi `.load("values")` trước `context.sync()` sẽ văng lỗi `PropertyNotLoaded`; gọi `context.sync
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Tích Hợp `AI / Local LLM (Ollama Cục Bộ 0 Tốn Phí Hoặc API Chuẩn JSON Schema)` Vào `Excel & Access`: Phân Loại Diễn Giải Sao Kê Ngân Hàng, Chuẩn Hóa Tên Hàng Hóa Lộn Xộn & Bộ Nhớ Đệm `SQLite/Table SHA-256 Cache`! (Tuyệt đối ẩn thông tin nhạy cảm (`PII Redaction`) trước khi gọi API ngoài và băm câu hỏi lưu đệm để bấm `F9 Recalculate`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói hàm tùy chỉnh `@customfunction` tra cứu danh mục và tỷ giá bất đồng bộ `officejs_async_udfs/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói hàm tùy chỉnh `@customfunction` tra cứu danh mục và tỷ giá bất đồng bộ `officejs_async_udfs/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi hàm `Office.js` đang tải dữ liệu mạng, ô tính hiện `#BUSY!` nhẹ nhàng trong khi người dùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Viết Hàm Trang Tính Tùy Chỉnh Đa Nền Tảng Với `Office.js Custom Functions` (`@customfunction`, Hàm Bất Đồng Bộ Tra Cứu Tỷ Giá/API Nội Bộ Không Làm Đơ Giao Diện Như UDF VBA Truyền Thống)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi hàm `Office.js` đang tải dữ liệu mạng, ô tính hiện `#BUSY!` nhẹ nhàng trong khi người dùng vẫn cuộn và gõ các ô khác mượt mà!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói hàm tùy chỉnh `@customfunction` tra cứu danh mục và tỷ giá bất đồng bộ `officejs_async_udfs/`
- Sản phẩm đầu ra tự kiểm chứng: Gói hàm tùy chỉnh `@customfunction` tra cứu danh mục và tỷ giá bất đồng bộ `officejs_async_udfs/`

**Tags:** #off6_modern_officejs_python_ai_erp #day15 #officejs_custom_functions #nonblocking_busy_cell_udf

---

## Day 16 — Tích Hợp `AI / Local LLM (Ollama Cục Bộ 0 Tốn Phí Hoặc API Chuẩn JSON Schema)` Vào `Excel & Access`: Phân Loại Diễn Giải Sao Kê Ngân Hàng, Chuẩn Hóa Tên Hàng Hóa Lộn Xộn & Bộ Nhớ Đệm `SQLite/Table SHA-256 Cache`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Kiến trúc Office.js Web Add-in (manifest, Task Pane, Custom Functions, context.sync), Tích hợp AI/LLM chuẩn JSON Schema có bộ nhớ đệm SHA-256 & ẩn PII, Thuật toán VietQR EMVCo CRC16 ngoại tuyến 100%, Đọc sỉ XML Hóa đơn điện tử Tổng cục Thuế & Ký/Xuất chứng từ số | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tuyệt đối ẩn thông tin nhạy cảm (`PII Redaction`) trước khi gọi API ngoài và băm câu hỏi lưu đệm để bấm `F9 Recalculate` không bao giờ gọi lặp tốn tiền!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kiến Trúc `Office.js Web Add-in` Đa Nền Tảng (Chạy Trên Windows, Mac & Trình Duyệt): Tệp Khai Báo `manifest.xml`, Giao Diện `HTML/TS Task Pane` & Mô Hình Hàng Đợi Lệnh Bất Đồng Bộ `Excel.run` + range.load() Trước await context.sync()!): Quên gọi `.load("values")` trước `context.sync()` sẽ văng lỗi `PropertyNotLoaded`; gọi `context.sync; Day 15 (Viết Hàm Trang Tính Tùy Chỉnh Đa Nền Tảng Với `Office.js Custom Functions` (`@customfunction`, Hàm Bất Đồng Bộ Tra Cứu Tỷ Giá/API Nội Bộ Không Làm Đơ Giao Diện Như UDF VBA Truyền Thống)!): Khi hàm `Office.js` đang tải dữ liệu mạng, ô tính hiện `#BUSY!` nhẹ nhàng trong khi người dùng vẫn c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Giải Phẫu Chuẩn Quốc Gia `VietQR (EMVCo Payload Format)`: Cấu Trúc Cặp `Tag-Length-Value (TLV)`, Mã Ngân Hàng `BIN Napas`, Số Tài Khoản, Số Tiền, Nội Dung & Thuật Toán Kiểm Tổng `CRC-16/CCITT-FALSE (0x1021)` Ngoại Tuyến 100%! (Tự sinh chuỗi dữ liệu và dựng hình mã `QR Vector` ngay trong VBA/Python không cần gửi thông tin tài khoản/doanh thu của )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun trợ lý phân loại chứng từ thông minh có bộ nhớ đệm băm bền vững `modAiStructuredClassifier.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun trợ lý phân loại chứng từ thông minh có bộ nhớ đệm băm bền vững `modAiStructuredClassifier.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tuyệt đối ẩn thông tin nhạy cảm (`PII Redaction`) trước khi gọi API ngoài và băm câu hỏi lưu đệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp `AI / Local LLM (Ollama Cục Bộ 0 Tốn Phí Hoặc API Chuẩn JSON Schema)` Vào `Excel & Access`: Phân Loại Diễn Giải Sao Kê Ngân Hàng, Chuẩn Hóa Tên Hàng Hóa Lộn Xộn & Bộ Nhớ Đệm `SQLite/Table SHA-256 Cache`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tuyệt đối ẩn thông tin nhạy cảm (`PII Redaction`) trước khi gọi API ngoài và băm câu hỏi lưu đệm để bấm `F9 Recalculate` không bao giờ gọi lặp tốn tiền!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun trợ lý phân loại chứng từ thông minh có bộ nhớ đệm băm bền vững `modAiStructuredClassifier.bas`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun trợ lý phân loại chứng từ thông minh có bộ nhớ đệm băm bền vững `modAiStructuredClassifier.bas`

**Tags:** #off6_modern_officejs_python_ai_erp #day16 #llm_json_schema_extract #sha256_udf_response_cache

---

## Day 17 — Giải Phẫu Chuẩn Quốc Gia `VietQR (EMVCo Payload Format)`: Cấu Trúc Cặp `Tag-Length-Value (TLV)`, Mã Ngân Hàng `BIN Napas`, Số Tài Khoản, Số Tiền, Nội Dung & Thuật Toán Kiểm Tổng `CRC-16/CCITT-FALSE (0x1021)` Ngoại Tuyến 100%!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Kiến trúc Office.js Web Add-in (manifest, Task Pane, Custom Functions, context.sync), Tích hợp AI/LLM chuẩn JSON Schema có bộ nhớ đệm SHA-256 & ẩn PII, Thuật toán VietQR EMVCo CRC16 ngoại tuyến 100%, Đọc sỉ XML Hóa đơn điện tử Tổng cục Thuế & Ký/Xuất chứng từ số | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự sinh chuỗi dữ liệu và dựng hình mã `QR Vector` ngay trong VBA/Python không cần gửi thông tin tài khoản/doanh thu của công ty lên bất kỳ API bên thứ ba nào (theo chuẩn thanh toán 2025–2026)!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kiến Trúc `Office.js Web Add-in` Đa Nền Tảng (Chạy Trên Windows, Mac & Trình Duyệt): Tệp Khai Báo `manifest.xml`, Giao Diện `HTML/TS Task Pane` & Mô Hình Hàng Đợi Lệnh Bất Đồng Bộ `Excel.run` + range.load() Trước await context.sync()!): Quên gọi `.load("values")` trước `context.sync()` sẽ văng lỗi `PropertyNotLoaded`; gọi `context.sync; Day 15 (Viết Hàm Trang Tính Tùy Chỉnh Đa Nền Tảng Với `Office.js Custom Functions` (`@customfunction`, Hàm Bất Đồng Bộ Tra Cứu Tỷ Giá/API Nội Bộ Không Làm Đơ Giao Diện Như UDF VBA Truyền Thống)!): Khi hàm `Office.js` đang tải dữ liệu mạng, ô tính hiện `#BUSY!` nhẹ nhàng trong khi người dùng vẫn c; Day 16 (Tích Hợp `AI / Local LLM (Ollama Cục Bộ 0 Tốn Phí Hoặc API Chuẩn JSON Schema)` Vào `Excel & Access`: Phân Loại Diễn Giải Sao Kê Ngân Hàng, Chuẩn Hóa Tên Hàng Hóa Lộn Xộn & Bộ Nhớ Đệm `SQLite/Table SHA-256 Cache`!): Tuyệt đối ẩn thông tin nhạy cảm (`PII Redaction`) trước khi gọi API ngoài và băm câu hỏi lưu đệm để 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Bóc Tách Hàng Nghìn Tệp `XML` Hóa Đơn Điện Tử Chuẩn Tổng Cục Thuế Việt Nam (`MSXML2.DOMDocument60 / XPath`: `TTChung, NBan, NMua, DSHHDVu, TToan, MCCQT`) Nạp Thẳng Vào CSDL Trong Vài Giây! (Không bao giờ gõ tay lại từng dòng hóa đơn mua vào từ bản PDF! Đọc tệp gốc `.xml` chính xác 100% mã số thuế, thuế suất 8)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Động cơ sinh chuỗi `VietQR EMVCo` và vẽ mã QR ngoại tuyến chèn vào Hóa đơn/Đề nghị thanh toán `modVietQrOfflineGen.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Động cơ sinh chuỗi `VietQR EMVCo` và vẽ mã QR ngoại tuyến chèn vào Hóa đơn/Đề nghị thanh toán `modVietQrOfflineGen.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự sinh chuỗi dữ liệu và dựng hình mã `QR Vector` ngay trong VBA/Python không cần gửi thông tin
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Chuẩn Quốc Gia `VietQR (EMVCo Payload Format)`: Cấu Trúc Cặp `Tag-Length-Value (TLV)`, Mã Ngân Hàng `BIN Napas`, Số Tài Khoản, Số Tiền, Nội Dung & Thuật Toán Kiểm Tổng `CRC-16/CCITT-FALSE (0x1021)` Ngoại Tuyến 100%!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự sinh chuỗi dữ liệu và dựng hình mã `QR Vector` ngay trong VBA/Python không cần gửi thông tin tài khoản/doanh thu của công ty lên bất kỳ API bên thứ ba nào (theo chuẩn thanh toán 2025–2026)!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Động cơ sinh chuỗi `VietQR EMVCo` và vẽ mã QR ngoại tuyến chèn vào Hóa đơn/Đề nghị thanh toán `modVietQrOfflineGen.bas`
- Sản phẩm đầu ra tự kiểm chứng: Động cơ sinh chuỗi `VietQR EMVCo` và vẽ mã QR ngoại tuyến chèn vào Hóa đơn/Đề nghị thanh toán `modVietQrOfflineGen.bas`

**Tags:** #off6_modern_officejs_python_ai_erp #day17 #vietqr_emvco_tlv_crc16 #offline_qr_vector_invoice

---

## Day 18 — Bóc Tách Hàng Nghìn Tệp `XML` Hóa Đơn Điện Tử Chuẩn Tổng Cục Thuế Việt Nam (`MSXML2.DOMDocument60 / XPath`: `TTChung, NBan, NMua, DSHHDVu, TToan, MCCQT`) Nạp Thẳng Vào CSDL Trong Vài Giây!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Kiến trúc Office.js Web Add-in (manifest, Task Pane, Custom Functions, context.sync), Tích hợp AI/LLM chuẩn JSON Schema có bộ nhớ đệm SHA-256 & ẩn PII, Thuật toán VietQR EMVCo CRC16 ngoại tuyến 100%, Đọc sỉ XML Hóa đơn điện tử Tổng cục Thuế & Ký/Xuất chứng từ số | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không bao giờ gõ tay lại từng dòng hóa đơn mua vào từ bản PDF! Đọc tệp gốc `.xml` chính xác 100% mã số thuế, thuế suất 8%/10%, tiền thuế và chữ ký số (quy chuẩn hóa đơn điện tử 2025–2026)!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kiến Trúc `Office.js Web Add-in` Đa Nền Tảng (Chạy Trên Windows, Mac & Trình Duyệt): Tệp Khai Báo `manifest.xml`, Giao Diện `HTML/TS Task Pane` & Mô Hình Hàng Đợi Lệnh Bất Đồng Bộ `Excel.run` + range.load() Trước await context.sync()!): Quên gọi `.load("values")` trước `context.sync()` sẽ văng lỗi `PropertyNotLoaded`; gọi `context.sync; Day 15 (Viết Hàm Trang Tính Tùy Chỉnh Đa Nền Tảng Với `Office.js Custom Functions` (`@customfunction`, Hàm Bất Đồng Bộ Tra Cứu Tỷ Giá/API Nội Bộ Không Làm Đơ Giao Diện Như UDF VBA Truyền Thống)!): Khi hàm `Office.js` đang tải dữ liệu mạng, ô tính hiện `#BUSY!` nhẹ nhàng trong khi người dùng vẫn c; Day 16 (Tích Hợp `AI / Local LLM (Ollama Cục Bộ 0 Tốn Phí Hoặc API Chuẩn JSON Schema)` Vào `Excel & Access`: Phân Loại Diễn Giải Sao Kê Ngân Hàng, Chuẩn Hóa Tên Hàng Hóa Lộn Xộn & Bộ Nhớ Đệm `SQLite/Table SHA-256 Cache`!): Tuyệt đối ẩn thông tin nhạy cảm (`PII Redaction`) trước khi gọi API ngoài và băm câu hỏi lưu đệm để ; Day 17 (Giải Phẫu Chuẩn Quốc Gia `VietQR (EMVCo Payload Format)`: Cấu Trúc Cặp `Tag-Length-Value (TLV)`, Mã Ngân Hàng `BIN Napas`, Số Tài Khoản, Số Tiền, Nội Dung & Thuật Toán Kiểm Tổng `CRC-16/CCITT-FALSE (0x1021)` Ngoại Tuyến 100%!): Tự sinh chuỗi dữ liệu và dựng hình mã `QR Vector` ngay trong VBA/Python không cần gửi thông tin tài 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Tự Động Hóa Nghiệp Vụ Kiểm Soát Nội Bộ Đắt Giá Nhất Phòng Tài Chính — Đối Soát 3 Chiều (`3-Way Match: Đơn Mua PO ↔ Phiếu Nhập Kho GRN ↔ Hóa Đơn Điện Tử XML`) & Gạch Nợ Tự Động Sao Kê Ngân Hàng Theo Mã Tham Chiếu `VietQR`! (Tự động khớp 95% giao dịch chuyển khoản nhờ bắt mã đơn hàng trong nội dung sao kê, chỉ lọc ra 5% ca ghi sai nội dung cho)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình quét thư mục nhập sỉ `XML` hóa đơn điện tử và phát hiện hóa đơn nạp trùng `modVnEInvoiceXmlParser.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình quét thư mục nhập sỉ `XML` hóa đơn điện tử và phát hiện hóa đơn nạp trùng `modVnEInvoiceXmlParser.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không bao giờ gõ tay lại từng dòng hóa đơn mua vào từ bản PDF! Đọc tệp gốc `.xml` chính xác 100
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bóc Tách Hàng Nghìn Tệp `XML` Hóa Đơn Điện Tử Chuẩn Tổng Cục Thuế Việt Nam (`MSXML2.DOMDocument60 / XPath`: `TTChung, NBan, NMua, DSHHDVu, TToan, MCCQT`) Nạp Thẳng Vào CSDL Trong Vài Giây!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không bao giờ gõ tay lại từng dòng hóa đơn mua vào từ bản PDF! Đọc tệp gốc `.xml` chính xác 100% mã số thuế, thuế suất 8%/10%, tiền thuế và chữ ký số (quy chuẩn hóa đơn điện tử 2025–2026)!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình quét thư mục nhập sỉ `XML` hóa đơn điện tử và phát hiện hóa đơn nạp trùng `modVnEInvoiceXmlParser.bas`
- Sản phẩm đầu ra tự kiểm chứng: Trình quét thư mục nhập sỉ `XML` hóa đơn điện tử và phát hiện hóa đơn nạp trùng `modVnEInvoiceXmlParser.bas`

**Tags:** #off6_modern_officejs_python_ai_erp #day18 #vietnam_einvoice_xml_dom #xpath_invoice_line_import

---

## Day 19 — Tự Động Hóa Nghiệp Vụ Kiểm Soát Nội Bộ Đắt Giá Nhất Phòng Tài Chính — Đối Soát 3 Chiều (`3-Way Match: Đơn Mua PO ↔ Phiếu Nhập Kho GRN ↔ Hóa Đơn Điện Tử XML`) & Gạch Nợ Tự Động Sao Kê Ngân Hàng Theo Mã Tham Chiếu `VietQR`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Kiến trúc Office.js Web Add-in (manifest, Task Pane, Custom Functions, context.sync), Tích hợp AI/LLM chuẩn JSON Schema có bộ nhớ đệm SHA-256 & ẩn PII, Thuật toán VietQR EMVCo CRC16 ngoại tuyến 100%, Đọc sỉ XML Hóa đơn điện tử Tổng cục Thuế & Ký/Xuất chứng từ số | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động khớp 95% giao dịch chuyển khoản nhờ bắt mã đơn hàng trong nội dung sao kê, chỉ lọc ra 5% ca ghi sai nội dung cho kế toán duyệt tay!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Viết Hàm Trang Tính Tùy Chỉnh Đa Nền Tảng Với `Office.js Custom Functions` (`@customfunction`, Hàm Bất Đồng Bộ Tra Cứu Tỷ Giá/API Nội Bộ Không Làm Đơ Giao Diện Như UDF VBA Truyền Thống)!): Khi hàm `Office.js` đang tải dữ liệu mạng, ô tính hiện `#BUSY!` nhẹ nhàng trong khi người dùng vẫn c; Day 16 (Tích Hợp `AI / Local LLM (Ollama Cục Bộ 0 Tốn Phí Hoặc API Chuẩn JSON Schema)` Vào `Excel & Access`: Phân Loại Diễn Giải Sao Kê Ngân Hàng, Chuẩn Hóa Tên Hàng Hóa Lộn Xộn & Bộ Nhớ Đệm `SQLite/Table SHA-256 Cache`!): Tuyệt đối ẩn thông tin nhạy cảm (`PII Redaction`) trước khi gọi API ngoài và băm câu hỏi lưu đệm để ; Day 17 (Giải Phẫu Chuẩn Quốc Gia `VietQR (EMVCo Payload Format)`: Cấu Trúc Cặp `Tag-Length-Value (TLV)`, Mã Ngân Hàng `BIN Napas`, Số Tài Khoản, Số Tiền, Nội Dung & Thuật Toán Kiểm Tổng `CRC-16/CCITT-FALSE (0x1021)` Ngoại Tuyến 100%!): Tự sinh chuỗi dữ liệu và dựng hình mã `QR Vector` ngay trong VBA/Python không cần gửi thông tin tài ; Day 18 (Bóc Tách Hàng Nghìn Tệp `XML` Hóa Đơn Điện Tử Chuẩn Tổng Cục Thuế Việt Nam (`MSXML2.DOMDocument60 / XPath`: `TTChung, NBan, NMua, DSHHDVu, TToan, MCCQT`) Nạp Thẳng Vào CSDL Trong Vài Giây!): Không bao giờ gõ tay lại từng dòng hóa đơn mua vào từ bản PDF! Đọc tệp gốc `.xml` chính xác 100% mã 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Tự Động Hóa Liên Ứng Dụng Trong Hệ Sinh Thái Office (`Excel/Access Điều Khiển Word Bookmarks/Content Controls Sinh Hợp Đồng Pháp Lý & Xuất Bản Bộ Hồ Sơ Họp HĐQT PDF Có Mục Lục`) (Đổ dữ liệu khách hàng, bảng phụ lục thiết bị từ CSDL vào khuôn mẫu hợp đồng Word chuẩn định dạng không lệch một dòng căn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Động cơ đối soát 3 chiều mua hàng và gạch nợ sao kê ngân hàng tự động `modAutoBankAnd3WayMatch.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Động cơ đối soát 3 chiều mua hàng và gạch nợ sao kê ngân hàng tự động `modAutoBankAnd3WayMatch.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động khớp 95% giao dịch chuyển khoản nhờ bắt mã đơn hàng trong nội dung sao kê, chỉ lọc ra 5
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Hóa Nghiệp Vụ Kiểm Soát Nội Bộ Đắt Giá Nhất Phòng Tài Chính — Đối Soát 3 Chiều (`3-Way Match: Đơn Mua PO ↔ Phiếu Nhập Kho GRN ↔ Hóa Đơn Điện Tử XML`) & Gạch Nợ Tự Động Sao Kê Ngân Hàng Theo Mã Tham Chiếu `VietQR`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động khớp 95% giao dịch chuyển khoản nhờ bắt mã đơn hàng trong nội dung sao kê, chỉ lọc ra 5% ca ghi sai nội dung cho kế toán duyệt tay!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Động cơ đối soát 3 chiều mua hàng và gạch nợ sao kê ngân hàng tự động `modAutoBankAnd3WayMatch.bas`
- Sản phẩm đầu ra tự kiểm chứng: Động cơ đối soát 3 chiều mua hàng và gạch nợ sao kê ngân hàng tự động `modAutoBankAnd3WayMatch.bas`

**Tags:** #off6_modern_officejs_python_ai_erp #day19 #three_way_po_grn_invoice #automated_bank_reconcile

---

## Day 20 — Tự Động Hóa Liên Ứng Dụng Trong Hệ Sinh Thái Office (`Excel/Access Điều Khiển Word Bookmarks/Content Controls Sinh Hợp Đồng Pháp Lý & Xuất Bản Bộ Hồ Sơ Họp HĐQT PDF Có Mục Lục`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Kiến trúc Office.js Web Add-in (manifest, Task Pane, Custom Functions, context.sync), Tích hợp AI/LLM chuẩn JSON Schema có bộ nhớ đệm SHA-256 & ẩn PII, Thuật toán VietQR EMVCo CRC16 ngoại tuyến 100%, Đọc sỉ XML Hóa đơn điện tử Tổng cục Thuế & Ký/Xuất chứng từ số | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đổ dữ liệu khách hàng, bảng phụ lục thiết bị từ CSDL vào khuôn mẫu hợp đồng Word chuẩn định dạng không lệch một dòng căn lề!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 16 (Tích Hợp `AI / Local LLM (Ollama Cục Bộ 0 Tốn Phí Hoặc API Chuẩn JSON Schema)` Vào `Excel & Access`: Phân Loại Diễn Giải Sao Kê Ngân Hàng, Chuẩn Hóa Tên Hàng Hóa Lộn Xộn & Bộ Nhớ Đệm `SQLite/Table SHA-256 Cache`!): Tuyệt đối ẩn thông tin nhạy cảm (`PII Redaction`) trước khi gọi API ngoài và băm câu hỏi lưu đệm để ; Day 17 (Giải Phẫu Chuẩn Quốc Gia `VietQR (EMVCo Payload Format)`: Cấu Trúc Cặp `Tag-Length-Value (TLV)`, Mã Ngân Hàng `BIN Napas`, Số Tài Khoản, Số Tiền, Nội Dung & Thuật Toán Kiểm Tổng `CRC-16/CCITT-FALSE (0x1021)` Ngoại Tuyến 100%!): Tự sinh chuỗi dữ liệu và dựng hình mã `QR Vector` ngay trong VBA/Python không cần gửi thông tin tài ; Day 18 (Bóc Tách Hàng Nghìn Tệp `XML` Hóa Đơn Điện Tử Chuẩn Tổng Cục Thuế Việt Nam (`MSXML2.DOMDocument60 / XPath`: `TTChung, NBan, NMua, DSHHDVu, TToan, MCCQT`) Nạp Thẳng Vào CSDL Trong Vài Giây!): Không bao giờ gõ tay lại từng dòng hóa đơn mua vào từ bản PDF! Đọc tệp gốc `.xml` chính xác 100% mã ; Day 19 (Tự Động Hóa Nghiệp Vụ Kiểm Soát Nội Bộ Đắt Giá Nhất Phòng Tài Chính — Đối Soát 3 Chiều (`3-Way Match: Đơn Mua PO ↔ Phiếu Nhập Kho GRN ↔ Hóa Đơn Điện Tử XML`) & Gạch Nợ Tự Động Sao Kê Ngân Hàng Theo Mã Tham Chiếu `VietQR`!): Tự động khớp 95% giao dịch chuyển khoản nhờ bắt mã đơn hàng trong nội dung sao kê, chỉ lọc ra 5% ca 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Bảo Mật Triển Khai Giải Pháp Office Trong Doanh Nghiệp (`Macro Security`: Ký Số Mã Nguồn VBA Bằng Chứng Chỉ Nội Bộ `Code Signing Certificate`, Cấu Hình `Trusted Locations` Qua GPO & Quản Lý Chuỗi Kết Nối Mã Hóa DPAPI)! (Không bao giờ yêu cầu cả công ty hạ mức bảo mật thành 'Enable All Macros' nguy hiểm mã độc — hãy ký số dự án `.xlam / .a)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ sinh Hợp đồng – Biên bản nghiệm thu từ CSDL ra tệp Word & PDF khóa sửa `modContractDocGenerator.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ sinh Hợp đồng – Biên bản nghiệm thu từ CSDL ra tệp Word & PDF khóa sửa `modContractDocGenerator.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đổ dữ liệu khách hàng, bảng phụ lục thiết bị từ CSDL vào khuôn mẫu hợp đồng Word chuẩn định dạn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Hóa Liên Ứng Dụng Trong Hệ Sinh Thái Office (`Excel/Access Điều Khiển Word Bookmarks/Content Controls Sinh Hợp Đồng Pháp Lý & Xuất Bản Bộ Hồ Sơ Họp HĐQT PDF Có Mục Lục`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đổ dữ liệu khách hàng, bảng phụ lục thiết bị từ CSDL vào khuôn mẫu hợp đồng Word chuẩn định dạng không lệch một dòng căn lề!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ sinh Hợp đồng – Biên bản nghiệm thu từ CSDL ra tệp Word & PDF khóa sửa `modContractDocGenerator.bas`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ sinh Hợp đồng – Biên bản nghiệm thu từ CSDL ra tệp Word & PDF khóa sửa `modContractDocGenerator.bas`

**Tags:** #off6_modern_officejs_python_ai_erp #day20 #word_content_controls_vba #board_pack_pdf_publisher

---

## Day 21 — Bảo Mật Triển Khai Giải Pháp Office Trong Doanh Nghiệp (`Macro Security`: Ký Số Mã Nguồn VBA Bằng Chứng Chỉ Nội Bộ `Code Signing Certificate`, Cấu Hình `Trusted Locations` Qua GPO & Quản Lý Chuỗi Kết Nối Mã Hóa DPAPI)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Kiến trúc Office.js Web Add-in (manifest, Task Pane, Custom Functions, context.sync), Tích hợp AI/LLM chuẩn JSON Schema có bộ nhớ đệm SHA-256 & ẩn PII, Thuật toán VietQR EMVCo CRC16 ngoại tuyến 100%, Đọc sỉ XML Hóa đơn điện tử Tổng cục Thuế & Ký/Xuất chứng từ số | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không bao giờ yêu cầu cả công ty hạ mức bảo mật thành 'Enable All Macros' nguy hiểm mã độc — hãy ký số dự án `.xlam / .accde` chuẩn mực!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 17 (Giải Phẫu Chuẩn Quốc Gia `VietQR (EMVCo Payload Format)`: Cấu Trúc Cặp `Tag-Length-Value (TLV)`, Mã Ngân Hàng `BIN Napas`, Số Tài Khoản, Số Tiền, Nội Dung & Thuật Toán Kiểm Tổng `CRC-16/CCITT-FALSE (0x1021)` Ngoại Tuyến 100%!): Tự sinh chuỗi dữ liệu và dựng hình mã `QR Vector` ngay trong VBA/Python không cần gửi thông tin tài ; Day 18 (Bóc Tách Hàng Nghìn Tệp `XML` Hóa Đơn Điện Tử Chuẩn Tổng Cục Thuế Việt Nam (`MSXML2.DOMDocument60 / XPath`: `TTChung, NBan, NMua, DSHHDVu, TToan, MCCQT`) Nạp Thẳng Vào CSDL Trong Vài Giây!): Không bao giờ gõ tay lại từng dòng hóa đơn mua vào từ bản PDF! Đọc tệp gốc `.xml` chính xác 100% mã ; Day 19 (Tự Động Hóa Nghiệp Vụ Kiểm Soát Nội Bộ Đắt Giá Nhất Phòng Tài Chính — Đối Soát 3 Chiều (`3-Way Match: Đơn Mua PO ↔ Phiếu Nhập Kho GRN ↔ Hóa Đơn Điện Tử XML`) & Gạch Nợ Tự Động Sao Kê Ngân Hàng Theo Mã Tham Chiếu `VietQR`!): Tự động khớp 95% giao dịch chuyển khoản nhờ bắt mã đơn hàng trong nội dung sao kê, chỉ lọc ra 5% ca ; Day 20 (Tự Động Hóa Liên Ứng Dụng Trong Hệ Sinh Thái Office (`Excel/Access Điều Khiển Word Bookmarks/Content Controls Sinh Hợp Đồng Pháp Lý & Xuất Bản Bộ Hồ Sơ Họp HĐQT PDF Có Mục Lục`)): Đổ dữ liệu khách hàng, bảng phụ lục thiết bị từ CSDL vào khuôn mẫu hợp đồng Word chuẩn định dạng khô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Ôn Tập Đầu Chương 2: Kiểm Tra Phối Hợp `Office.js`, Trợ Lý `AI` Có Cache, Sinh Mã `VietQR` Ngoại Tuyến, Quét `XML` Hóa Đơn Điện Tử & Đối Soát Tự Động 3 Chiều (Sở hữu trọn bộ công cụ chuyển đổi số tài chính – kế toán thực dụng nhất cho doanh nghiệp Việt Nam)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình tạo chứng chỉ ký mã nguồn, mã hóa thông tin kết nối bằng Windows `DPAPI` và đóng gói triển khai `enterprise_macro_security/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình tạo chứng chỉ ký mã nguồn, mã hóa thông tin kết nối bằng Windows `DPAPI` và đóng gói triển khai `enterprise_macro_security/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không bao giờ yêu cầu cả công ty hạ mức bảo mật thành 'Enable All Macros' nguy hiểm mã độc — hã
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bảo Mật Triển Khai Giải Pháp Office Trong Doanh Nghiệp (`Macro Security`: Ký Số Mã Nguồn VBA Bằng Chứng Chỉ Nội Bộ `Code Signing Certificate`, Cấu Hình `Trusted Locations` Qua GPO & Quản Lý Chuỗi Kết Nối Mã Hóa DPAPI)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không bao giờ yêu cầu cả công ty hạ mức bảo mật thành 'Enable All Macros' nguy hiểm mã độc — hãy ký số dự án `.xlam / .accde` chuẩn mực!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình tạo chứng chỉ ký mã nguồn, mã hóa thông tin kết nối bằng Windows `DPAPI` và đóng gói triển khai `enterprise_macro_security/`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình tạo chứng chỉ ký mã nguồn, mã hóa thông tin kết nối bằng Windows `DPAPI` và đóng gói triển khai `enterprise_macro_security/`

**Tags:** #off6_modern_officejs_python_ai_erp #day21 #vba_code_signing_cert #windows_dpapi_secret_guard

---

## Day 22 — Ôn Tập Đầu Chương 2: Kiểm Tra Phối Hợp `Office.js`, Trợ Lý `AI` Có Cache, Sinh Mã `VietQR` Ngoại Tuyến, Quét `XML` Hóa Đơn Điện Tử & Đối Soát Tự Động 3 Chiều
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Kiến trúc Office.js Web Add-in (manifest, Task Pane, Custom Functions, context.sync), Tích hợp AI/LLM chuẩn JSON Schema có bộ nhớ đệm SHA-256 & ẩn PII, Thuật toán VietQR EMVCo CRC16 ngoại tuyến 100%, Đọc sỉ XML Hóa đơn điện tử Tổng cục Thuế & Ký/Xuất chứng từ số | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sở hữu trọn bộ công cụ chuyển đổi số tài chính – kế toán thực dụng nhất cho doanh nghiệp Việt Nam
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Bóc Tách Hàng Nghìn Tệp `XML` Hóa Đơn Điện Tử Chuẩn Tổng Cục Thuế Việt Nam (`MSXML2.DOMDocument60 / XPath`: `TTChung, NBan, NMua, DSHHDVu, TToan, MCCQT`) Nạp Thẳng Vào CSDL Trong Vài Giây!): Không bao giờ gõ tay lại từng dòng hóa đơn mua vào từ bản PDF! Đọc tệp gốc `.xml` chính xác 100% mã ; Day 19 (Tự Động Hóa Nghiệp Vụ Kiểm Soát Nội Bộ Đắt Giá Nhất Phòng Tài Chính — Đối Soát 3 Chiều (`3-Way Match: Đơn Mua PO ↔ Phiếu Nhập Kho GRN ↔ Hóa Đơn Điện Tử XML`) & Gạch Nợ Tự Động Sao Kê Ngân Hàng Theo Mã Tham Chiếu `VietQR`!): Tự động khớp 95% giao dịch chuyển khoản nhờ bắt mã đơn hàng trong nội dung sao kê, chỉ lọc ra 5% ca ; Day 20 (Tự Động Hóa Liên Ứng Dụng Trong Hệ Sinh Thái Office (`Excel/Access Điều Khiển Word Bookmarks/Content Controls Sinh Hợp Đồng Pháp Lý & Xuất Bản Bộ Hồ Sơ Họp HĐQT PDF Có Mục Lục`)): Đổ dữ liệu khách hàng, bảng phụ lục thiết bị từ CSDL vào khuôn mẫu hợp đồng Word chuẩn định dạng khô; Day 21 (Bảo Mật Triển Khai Giải Pháp Office Trong Doanh Nghiệp (`Macro Security`: Ký Số Mã Nguồn VBA Bằng Chứng Chỉ Nội Bộ `Code Signing Certificate`, Cấu Hình `Trusted Locations` Qua GPO & Quản Lý Chuỗi Kết Nối Mã Hóa DPAPI)!): Không bao giờ yêu cầu cả công ty hạ mức bảo mật thành 'Enable All Macros' nguy hiểm mã độc — hãy ký 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trạm tự động hóa đối soát Hóa đơn XML – Sao kê – VietQR khép kín `u03_fintech_office_station/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trạm tự động hóa đối soát Hóa đơn XML – Sao kê – VietQR khép kín `u03_fintech_office_station/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sở hữu trọn bộ công cụ chuyển đổi số tài chính – kế toán thực dụng nhất cho doanh nghiệp Việt N
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Đầu Chương 2: Kiểm Tra Phối Hợp `Office.js`, Trợ Lý `AI` Có Cache, Sinh Mã `VietQR` Ngoại Tuyến, Quét `XML` Hóa Đơn Điện Tử & Đối Soát Tự Động 3 Chiều
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sở hữu trọn bộ công cụ chuyển đổi số tài chính – kế toán thực dụng nhất cho doanh nghiệp Việt Nam
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trạm tự động hóa đối soát Hóa đơn XML – Sao kê – VietQR khép kín `u03_fintech_office_station/`
- Sản phẩm đầu ra tự kiểm chứng: Trạm tự động hóa đối soát Hóa đơn XML – Sao kê – VietQR khép kín `u03_fintech_office_station/`

**Tags:** #off6_modern_officejs_python_ai_erp #day22 #review #vietqr_einvoice_xml_ai #three_way_match_verified

---

## Day 23 — Tích Hợp Nghiệp Vụ (1/12): Thiết Kế Nhân Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry General Ledger`: Bảng `JournalHeader` + `JournalLines` Luôn Ràng Buộc `Tổng Nợ == Tổng Có` & Sửa Sai Bằng Bút Toán Đảo Reversal Entry Theo TT200 2025–2026)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mọi chứng từ Mua, Bán, Nhập, Xuất, Thu, Chi đều tự động định khoản đẩy bút toán cân đối xuống một Sổ cái trung tâm duy nhất!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Tích Hợp Nghiệp Vụ (2/12): Cài Đặt Hai Phương Pháp Tính Giá Vốn Hàng Xuất Kho Chuẩn Kế Toán — `Bình Quân Gia Quyền Cuối Kỳ/Tức Thời` & `Nhập Trước Xuất Trước (FIFO Layer Allocation)` Trên `T-SQL / VBA`! (Theo dõi chính xác từng lô hàng nhập còn tồn bao nhiêu để áp đúng đơn giá lô cũ trước khi chạm sang lô mới (chuẩn TT200/)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun định khoản tự động và kiểm chứng cân đối phát sinh Sổ cái kép `erp_drill_01_double_entry.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun định khoản tự động và kiểm chứng cân đối phát sinh Sổ cái kép `erp_drill_01_double_entry.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mọi chứng từ Mua, Bán, Nhập, Xuất, Thu, Chi đều tự động định khoản đẩy bút toán cân đối xuống m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (1/12): Thiết Kế Nhân Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry General Ledger`: Bảng `JournalHeader` + `JournalLines` Luôn Ràng Buộc `Tổng Nợ == Tổng Có` & Sửa Sai Bằng Bút Toán Đảo Reversal Entry Theo TT200 2025–2026)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mọi chứng từ Mua, Bán, Nhập, Xuất, Thu, Chi đều tự động định khoản đẩy bút toán cân đối xuống một Sổ cái trung tâm duy nhất!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun định khoản tự động và kiểm chứng cân đối phát sinh Sổ cái kép `erp_drill_01_double_entry.sql`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun định khoản tự động và kiểm chứng cân đối phát sinh Sổ cái kép `erp_drill_01_double_entry.sql`

**Tags:** #off6_modern_officejs_python_ai_erp #day23 #double_entry_ledger_sql #reversal_immutable_journal

---

## Day 24 — Tích Hợp Nghiệp Vụ (2/12): Cài Đặt Hai Phương Pháp Tính Giá Vốn Hàng Xuất Kho Chuẩn Kế Toán — `Bình Quân Gia Quyền Cuối Kỳ/Tức Thời` & `Nhập Trước Xuất Trước (FIFO Layer Allocation)` Trên `T-SQL / VBA`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Theo dõi chính xác từng lô hàng nhập còn tồn bao nhiêu để áp đúng đơn giá lô cũ trước khi chạm sang lô mới (chuẩn TT200/IFRS 2025–2026)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Tích Hợp Nghiệp Vụ (1/12): Thiết Kế Nhân Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry General Ledger`: Bảng `JournalHeader` + `JournalLines` Luôn Ràng Buộc `Tổng Nợ == Tổng Có` & Sửa Sai Bằng Bút Toán Đảo Reversal Entry Theo TT200 2025–2026)!): Mọi chứng từ Mua, Bán, Nhập, Xuất, Thu, Chi đều tự động định khoản đẩy bút toán cân đối xuống một Sổ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Tích Hợp Nghiệp Vụ (3/12): Quy Trình Phê Duyệt Đơn Bán Hàng Có Kiểm Soát Rủi Ro Công Nợ Tự Động (Khách Nợ Quá Hạn `> 30 Ngày` Hoặc Vượt Hạn Mức Tín Dụng Tự Động Chuyển Trạng Thái Chờ Giám Đốc Tài Chính Duyệt Mở Khóa)! (Chặn đứng nợ xấu ngay từ khâu lập đơn bán trước khi hàng rời khỏi cổng kho)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Động cơ phân bổ lô xuất kho `FIFO` và tính lại giá vốn cuối kỳ `erp_drill_02_fifo_costing.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Động cơ phân bổ lô xuất kho `FIFO` và tính lại giá vốn cuối kỳ `erp_drill_02_fifo_costing.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Theo dõi chính xác từng lô hàng nhập còn tồn bao nhiêu để áp đúng đơn giá lô cũ trước khi chạm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (2/12): Cài Đặt Hai Phương Pháp Tính Giá Vốn Hàng Xuất Kho Chuẩn Kế Toán — `Bình Quân Gia Quyền Cuối Kỳ/Tức Thời` & `Nhập Trước Xuất Trước (FIFO Layer Allocation)` Trên `T-SQL / VBA`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Theo dõi chính xác từng lô hàng nhập còn tồn bao nhiêu để áp đúng đơn giá lô cũ trước khi chạm sang lô mới (chuẩn TT200/IFRS 2025–2026)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Động cơ phân bổ lô xuất kho `FIFO` và tính lại giá vốn cuối kỳ `erp_drill_02_fifo_costing.sql`
- Sản phẩm đầu ra tự kiểm chứng: Động cơ phân bổ lô xuất kho `FIFO` và tính lại giá vốn cuối kỳ `erp_drill_02_fifo_costing.sql`

**Tags:** #off6_modern_officejs_python_ai_erp #day24 #fifo_layer_cost_engine #weighted_average_recalc

---

## Day 25 — Tích Hợp Nghiệp Vụ (3/12): Quy Trình Phê Duyệt Đơn Bán Hàng Có Kiểm Soát Rủi Ro Công Nợ Tự Động (Khách Nợ Quá Hạn `> 30 Ngày` Hoặc Vượt Hạn Mức Tín Dụng Tự Động Chuyển Trạng Thái Chờ Giám Đốc Tài Chính Duyệt Mở Khóa)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chặn đứng nợ xấu ngay từ khâu lập đơn bán trước khi hàng rời khỏi cổng kho
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Tích Hợp Nghiệp Vụ (1/12): Thiết Kế Nhân Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry General Ledger`: Bảng `JournalHeader` + `JournalLines` Luôn Ràng Buộc `Tổng Nợ == Tổng Có` & Sửa Sai Bằng Bút Toán Đảo Reversal Entry Theo TT200 2025–2026)!): Mọi chứng từ Mua, Bán, Nhập, Xuất, Thu, Chi đều tự động định khoản đẩy bút toán cân đối xuống một Sổ; Day 24 (Tích Hợp Nghiệp Vụ (2/12): Cài Đặt Hai Phương Pháp Tính Giá Vốn Hàng Xuất Kho Chuẩn Kế Toán — `Bình Quân Gia Quyền Cuối Kỳ/Tức Thời` & `Nhập Trước Xuất Trước (FIFO Layer Allocation)` Trên `T-SQL / VBA`!): Theo dõi chính xác từng lô hàng nhập còn tồn bao nhiêu để áp đúng đơn giá lô cũ trước khi chạm sang 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Tích Hợp Nghiệp Vụ (4/12): Phân Hệ Lệnh Sản Xuất Nhẹ (`Work Order`): Xuất Kho Nguyên Vật Liệu Theo Định Mức `BOM`, Nhập Kho Thành Phẩm, Ghi Nhận Hao Hụt Định Mức & Tập Hợp Giá Thành Sản Xuất! (Đáp ứng nhu cầu của hàng vạn doanh nghiệp vừa và nhỏ vừa thương mại vừa gia công lắp ráp sản xuất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng máy trạng thái phê duyệt đơn hàng và kiểm soát tín dụng khách hàng `erp_drill_03_credit_workflow/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng máy trạng thái phê duyệt đơn hàng và kiểm soát tín dụng khách hàng `erp_drill_03_credit_workflow/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chặn đứng nợ xấu ngay từ khâu lập đơn bán trước khi hàng rời khỏi cổng kho
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (3/12): Quy Trình Phê Duyệt Đơn Bán Hàng Có Kiểm Soát Rủi Ro Công Nợ Tự Động (Khách Nợ Quá Hạn `> 30 Ngày` Hoặc Vượt Hạn Mức Tín Dụng Tự Động Chuyển Trạng Thái Chờ Giám Đốc Tài Chính Duyệt Mở Khóa)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chặn đứng nợ xấu ngay từ khâu lập đơn bán trước khi hàng rời khỏi cổng kho
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng máy trạng thái phê duyệt đơn hàng và kiểm soát tín dụng khách hàng `erp_drill_03_credit_workflow/`
- Sản phẩm đầu ra tự kiểm chứng: Luồng máy trạng thái phê duyệt đơn hàng và kiểm soát tín dụng khách hàng `erp_drill_03_credit_workflow/`

**Tags:** #off6_modern_officejs_python_ai_erp #day25 #credit_hold_approval_flow #overdue_ar_order_block

---

## Day 26 — Tích Hợp Nghiệp Vụ (4/12): Phân Hệ Lệnh Sản Xuất Nhẹ (`Work Order`): Xuất Kho Nguyên Vật Liệu Theo Định Mức `BOM`, Nhập Kho Thành Phẩm, Ghi Nhận Hao Hụt Định Mức & Tập Hợp Giá Thành Sản Xuất!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đáp ứng nhu cầu của hàng vạn doanh nghiệp vừa và nhỏ vừa thương mại vừa gia công lắp ráp sản xuất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Tích Hợp Nghiệp Vụ (1/12): Thiết Kế Nhân Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry General Ledger`: Bảng `JournalHeader` + `JournalLines` Luôn Ràng Buộc `Tổng Nợ == Tổng Có` & Sửa Sai Bằng Bút Toán Đảo Reversal Entry Theo TT200 2025–2026)!): Mọi chứng từ Mua, Bán, Nhập, Xuất, Thu, Chi đều tự động định khoản đẩy bút toán cân đối xuống một Sổ; Day 24 (Tích Hợp Nghiệp Vụ (2/12): Cài Đặt Hai Phương Pháp Tính Giá Vốn Hàng Xuất Kho Chuẩn Kế Toán — `Bình Quân Gia Quyền Cuối Kỳ/Tức Thời` & `Nhập Trước Xuất Trước (FIFO Layer Allocation)` Trên `T-SQL / VBA`!): Theo dõi chính xác từng lô hàng nhập còn tồn bao nhiêu để áp đúng đơn giá lô cũ trước khi chạm sang ; Day 25 (Tích Hợp Nghiệp Vụ (3/12): Quy Trình Phê Duyệt Đơn Bán Hàng Có Kiểm Soát Rủi Ro Công Nợ Tự Động (Khách Nợ Quá Hạn `> 30 Ngày` Hoặc Vượt Hạn Mức Tín Dụng Tự Động Chuyển Trạng Thái Chờ Giám Đốc Tài Chính Duyệt Mở Khóa)!): Chặn đứng nợ xấu ngay từ khâu lập đơn bán trước khi hàng rời khỏi cổng kho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Tích Hợp Nghiệp Vụ (5/12): Động Cơ Tính Bảng Chấm Công Ca Kíp & Bảng Lương Tổng Hợp (`Lương Cơ Bản + KPI + Làm Thêm Giờ, Trích Bảo Hiểm & Biểu Thuế TNCN Bậc Thang Tham Số Hóa` — Cập Nhật Mức Tham Số 2025–2026 Trong Bảng Cấu Hình)! (Tuyệt đối KHÔNG gắn cứng mức giảm trừ hay trần bảo hiểm vào code — đặt toàn bộ vào bảng `tblTaxInsuranceConfig` có ngày )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ Lệnh sản xuất và tính giá thành thành phẩm theo `BOM` `erp_drill_04_work_order_bom/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ Lệnh sản xuất và tính giá thành thành phẩm theo `BOM` `erp_drill_04_work_order_bom/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đáp ứng nhu cầu của hàng vạn doanh nghiệp vừa và nhỏ vừa thương mại vừa gia công lắp ráp sản xu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (4/12): Phân Hệ Lệnh Sản Xuất Nhẹ (`Work Order`): Xuất Kho Nguyên Vật Liệu Theo Định Mức `BOM`, Nhập Kho Thành Phẩm, Ghi Nhận Hao Hụt Định Mức & Tập Hợp Giá Thành Sản Xuất!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đáp ứng nhu cầu của hàng vạn doanh nghiệp vừa và nhỏ vừa thương mại vừa gia công lắp ráp sản xuất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ Lệnh sản xuất và tính giá thành thành phẩm theo `BOM` `erp_drill_04_work_order_bom/`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ Lệnh sản xuất và tính giá thành thành phẩm theo `BOM` `erp_drill_04_work_order_bom/`

**Tags:** #off6_modern_officejs_python_ai_erp #day26 #work_order_bom_backflush #production_variance_cost

---

## Day 27 — Tích Hợp Nghiệp Vụ (5/12): Động Cơ Tính Bảng Chấm Công Ca Kíp & Bảng Lương Tổng Hợp (`Lương Cơ Bản + KPI + Làm Thêm Giờ, Trích Bảo Hiểm & Biểu Thuế TNCN Bậc Thang Tham Số Hóa` — Cập Nhật Mức Tham Số 2025–2026 Trong Bảng Cấu Hình)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tuyệt đối KHÔNG gắn cứng mức giảm trừ hay trần bảo hiểm vào code — đặt toàn bộ vào bảng `tblTaxInsuranceConfig` có ngày hiệu lực để khi luật đổi chỉ thêm 1 dòng cấu hình!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Tích Hợp Nghiệp Vụ (1/12): Thiết Kế Nhân Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry General Ledger`: Bảng `JournalHeader` + `JournalLines` Luôn Ràng Buộc `Tổng Nợ == Tổng Có` & Sửa Sai Bằng Bút Toán Đảo Reversal Entry Theo TT200 2025–2026)!): Mọi chứng từ Mua, Bán, Nhập, Xuất, Thu, Chi đều tự động định khoản đẩy bút toán cân đối xuống một Sổ; Day 24 (Tích Hợp Nghiệp Vụ (2/12): Cài Đặt Hai Phương Pháp Tính Giá Vốn Hàng Xuất Kho Chuẩn Kế Toán — `Bình Quân Gia Quyền Cuối Kỳ/Tức Thời` & `Nhập Trước Xuất Trước (FIFO Layer Allocation)` Trên `T-SQL / VBA`!): Theo dõi chính xác từng lô hàng nhập còn tồn bao nhiêu để áp đúng đơn giá lô cũ trước khi chạm sang ; Day 25 (Tích Hợp Nghiệp Vụ (3/12): Quy Trình Phê Duyệt Đơn Bán Hàng Có Kiểm Soát Rủi Ro Công Nợ Tự Động (Khách Nợ Quá Hạn `> 30 Ngày` Hoặc Vượt Hạn Mức Tín Dụng Tự Động Chuyển Trạng Thái Chờ Giám Đốc Tài Chính Duyệt Mở Khóa)!): Chặn đứng nợ xấu ngay từ khâu lập đơn bán trước khi hàng rời khỏi cổng kho; Day 26 (Tích Hợp Nghiệp Vụ (4/12): Phân Hệ Lệnh Sản Xuất Nhẹ (`Work Order`): Xuất Kho Nguyên Vật Liệu Theo Định Mức `BOM`, Nhập Kho Thành Phẩm, Ghi Nhận Hao Hụt Định Mức & Tập Hợp Giá Thành Sản Xuất!): Đáp ứng nhu cầu của hàng vạn doanh nghiệp vừa và nhỏ vừa thương mại vừa gia công lắp ráp sản xuất
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Tích Hợp Nghiệp Vụ (6/12): Mô Hình Dự Báo Dòng Tiền Cuốn Chiếu `13 Tuần Tiếp Theo (13-Week Rolling Cash Flow Forecast)` Bằng `Excel Dynamic Arrays + Power Query` Đọc Từ Lịch Hẹn Thu Nợ AR & Lịch Trả Nhà Cung Cấp AP! (Công cụ sống còn giúp Giám đốc biết trước tuần thứ 6 có bị thiếu hụt tiền mặt thanh toán lương/thuế hay không để chủ độn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình tính công – lương tham số hóa theo ngày hiệu lực và xuất phiếu lương PDF bảo mật `erp_drill_05_param_payroll/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình tính công – lương tham số hóa theo ngày hiệu lực và xuất phiếu lương PDF bảo mật `erp_drill_05_param_payroll/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tuyệt đối KHÔNG gắn cứng mức giảm trừ hay trần bảo hiểm vào code — đặt toàn bộ vào bảng `tblTax
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (5/12): Động Cơ Tính Bảng Chấm Công Ca Kíp & Bảng Lương Tổng Hợp (`Lương Cơ Bản + KPI + Làm Thêm Giờ, Trích Bảo Hiểm & Biểu Thuế TNCN Bậc Thang Tham Số Hóa` — Cập Nhật Mức Tham Số 2025–2026 Trong Bảng Cấu Hình)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tuyệt đối KHÔNG gắn cứng mức giảm trừ hay trần bảo hiểm vào code — đặt toàn bộ vào bảng `tblTaxInsuranceConfig` có ngày hiệu lực để khi luật đổi chỉ thêm 1 dòng cấu hình!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình tính công – lương tham số hóa theo ngày hiệu lực và xuất phiếu lương PDF bảo mật `erp_drill_05_param_payroll/`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình tính công – lương tham số hóa theo ngày hiệu lực và xuất phiếu lương PDF bảo mật `erp_drill_05_param_payroll/`

**Tags:** #off6_modern_officejs_python_ai_erp #day27 #effective_dated_tax_table #parameterized_payroll_calc

---

## Day 28 — Tích Hợp Nghiệp Vụ (6/12): Mô Hình Dự Báo Dòng Tiền Cuốn Chiếu `13 Tuần Tiếp Theo (13-Week Rolling Cash Flow Forecast)` Bằng `Excel Dynamic Arrays + Power Query` Đọc Từ Lịch Hẹn Thu Nợ AR & Lịch Trả Nhà Cung Cấp AP!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Công cụ sống còn giúp Giám đốc biết trước tuần thứ 6 có bị thiếu hụt tiền mặt thanh toán lương/thuế hay không để chủ động hạn mức vay
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Tích Hợp Nghiệp Vụ (2/12): Cài Đặt Hai Phương Pháp Tính Giá Vốn Hàng Xuất Kho Chuẩn Kế Toán — `Bình Quân Gia Quyền Cuối Kỳ/Tức Thời` & `Nhập Trước Xuất Trước (FIFO Layer Allocation)` Trên `T-SQL / VBA`!): Theo dõi chính xác từng lô hàng nhập còn tồn bao nhiêu để áp đúng đơn giá lô cũ trước khi chạm sang ; Day 25 (Tích Hợp Nghiệp Vụ (3/12): Quy Trình Phê Duyệt Đơn Bán Hàng Có Kiểm Soát Rủi Ro Công Nợ Tự Động (Khách Nợ Quá Hạn `> 30 Ngày` Hoặc Vượt Hạn Mức Tín Dụng Tự Động Chuyển Trạng Thái Chờ Giám Đốc Tài Chính Duyệt Mở Khóa)!): Chặn đứng nợ xấu ngay từ khâu lập đơn bán trước khi hàng rời khỏi cổng kho; Day 26 (Tích Hợp Nghiệp Vụ (4/12): Phân Hệ Lệnh Sản Xuất Nhẹ (`Work Order`): Xuất Kho Nguyên Vật Liệu Theo Định Mức `BOM`, Nhập Kho Thành Phẩm, Ghi Nhận Hao Hụt Định Mức & Tập Hợp Giá Thành Sản Xuất!): Đáp ứng nhu cầu của hàng vạn doanh nghiệp vừa và nhỏ vừa thương mại vừa gia công lắp ráp sản xuất; Day 27 (Tích Hợp Nghiệp Vụ (5/12): Động Cơ Tính Bảng Chấm Công Ca Kíp & Bảng Lương Tổng Hợp (`Lương Cơ Bản + KPI + Làm Thêm Giờ, Trích Bảo Hiểm & Biểu Thuế TNCN Bậc Thang Tham Số Hóa` — Cập Nhật Mức Tham Số 2025–2026 Trong Bảng Cấu Hình)!): Tuyệt đối KHÔNG gắn cứng mức giảm trừ hay trần bảo hiểm vào code — đặt toàn bộ vào bảng `tblTaxInsur
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Tích Hợp Nghiệp Vụ (7/12): Hệ Thống Kiểm Soát Ngân Sách Theo Trung Tâm Chi Phí (`Budget vs Actuals & Forecast — FP&A`): Xử Lý Khác Biệt Độ Chi Tiết Giữa Bảng Ngân Sách Tháng Và Bảng Phát Sinh Ngày Trong `Star Schema DAX`! (Sử dụng bảng cầu nối `Calendar / Product Category` và thước đo `TREATAS` phân bổ ngân sách không tạo quan hệ nhiều–nhiều)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ dự báo dòng tiền thanh khoản 13 tuần cuốn chiếu có kịch bản độ nhạy `erp_drill_06_13w_cashflow.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ dự báo dòng tiền thanh khoản 13 tuần cuốn chiếu có kịch bản độ nhạy `erp_drill_06_13w_cashflow.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Công cụ sống còn giúp Giám đốc biết trước tuần thứ 6 có bị thiếu hụt tiền mặt thanh toán lương/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (6/12): Mô Hình Dự Báo Dòng Tiền Cuốn Chiếu `13 Tuần Tiếp Theo (13-Week Rolling Cash Flow Forecast)` Bằng `Excel Dynamic Arrays + Power Query` Đọc Từ Lịch Hẹn Thu Nợ AR & Lịch Trả Nhà Cung Cấp AP!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Công cụ sống còn giúp Giám đốc biết trước tuần thứ 6 có bị thiếu hụt tiền mặt thanh toán lương/thuế hay không để chủ động hạn mức vay
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ dự báo dòng tiền thanh khoản 13 tuần cuốn chiếu có kịch bản độ nhạy `erp_drill_06_13w_cashflow.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Sổ dự báo dòng tiền thanh khoản 13 tuần cuốn chiếu có kịch bản độ nhạy `erp_drill_06_13w_cashflow.xlsx`

**Tags:** #off6_modern_officejs_python_ai_erp #day28 #thirteen_week_cash_model #liquidity_stress_scenario

---

## Day 29 — Tích Hợp Nghiệp Vụ (7/12): Hệ Thống Kiểm Soát Ngân Sách Theo Trung Tâm Chi Phí (`Budget vs Actuals & Forecast — FP&A`): Xử Lý Khác Biệt Độ Chi Tiết Giữa Bảng Ngân Sách Tháng Và Bảng Phát Sinh Ngày Trong `Star Schema DAX`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng bảng cầu nối `Calendar / Product Category` và thước đo `TREATAS` phân bổ ngân sách không tạo quan hệ nhiều–nhiều sai lệch!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Tích Hợp Nghiệp Vụ (3/12): Quy Trình Phê Duyệt Đơn Bán Hàng Có Kiểm Soát Rủi Ro Công Nợ Tự Động (Khách Nợ Quá Hạn `> 30 Ngày` Hoặc Vượt Hạn Mức Tín Dụng Tự Động Chuyển Trạng Thái Chờ Giám Đốc Tài Chính Duyệt Mở Khóa)!): Chặn đứng nợ xấu ngay từ khâu lập đơn bán trước khi hàng rời khỏi cổng kho; Day 26 (Tích Hợp Nghiệp Vụ (4/12): Phân Hệ Lệnh Sản Xuất Nhẹ (`Work Order`): Xuất Kho Nguyên Vật Liệu Theo Định Mức `BOM`, Nhập Kho Thành Phẩm, Ghi Nhận Hao Hụt Định Mức & Tập Hợp Giá Thành Sản Xuất!): Đáp ứng nhu cầu của hàng vạn doanh nghiệp vừa và nhỏ vừa thương mại vừa gia công lắp ráp sản xuất; Day 27 (Tích Hợp Nghiệp Vụ (5/12): Động Cơ Tính Bảng Chấm Công Ca Kíp & Bảng Lương Tổng Hợp (`Lương Cơ Bản + KPI + Làm Thêm Giờ, Trích Bảo Hiểm & Biểu Thuế TNCN Bậc Thang Tham Số Hóa` — Cập Nhật Mức Tham Số 2025–2026 Trong Bảng Cấu Hình)!): Tuyệt đối KHÔNG gắn cứng mức giảm trừ hay trần bảo hiểm vào code — đặt toàn bộ vào bảng `tblTaxInsur; Day 28 (Tích Hợp Nghiệp Vụ (6/12): Mô Hình Dự Báo Dòng Tiền Cuốn Chiếu `13 Tuần Tiếp Theo (13-Week Rolling Cash Flow Forecast)` Bằng `Excel Dynamic Arrays + Power Query` Đọc Từ Lịch Hẹn Thu Nợ AR & Lịch Trả Nhà Cung Cấp AP!): Công cụ sống còn giúp Giám đốc biết trước tuần thứ 6 có bị thiếu hụt tiền mặt thanh toán lương/thuế 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Tích Hợp Nghiệp Vụ (8/12): Phân Tích Tối Ưu Tồn Kho Ma Trận `ABC (Tỷ Trọng Doanh Thu) × XYZ (Độ Biến Động Nhu Cầu)` & Tính Điểm Đặt Hàng Lại `ROP (Reorder Point + Safety Stock)` Bằng `Python / DAX`! (Giải phóng vốn lưu động bị chôn trong hàng tồn chậm luân chuyển mà không để đứt hàng nhóm mặt hàng chủ lực `AX`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình `Power Pivot DAX` phân tích chênh lệch Ngân sách vs Thực hiện theo phòng ban `erp_drill_07_budget_actual.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình `Power Pivot DAX` phân tích chênh lệch Ngân sách vs Thực hiện theo phòng ban `erp_drill_07_budget_actual.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng bảng cầu nối `Calendar / Product Category` và thước đo `TREATAS` phân bổ ngân sách khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (7/12): Hệ Thống Kiểm Soát Ngân Sách Theo Trung Tâm Chi Phí (`Budget vs Actuals & Forecast — FP&A`): Xử Lý Khác Biệt Độ Chi Tiết Giữa Bảng Ngân Sách Tháng Và Bảng Phát Sinh Ngày Trong `Star Schema DAX`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng bảng cầu nối `Calendar / Product Category` và thước đo `TREATAS` phân bổ ngân sách không tạo quan hệ nhiều–nhiều sai lệch!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình `Power Pivot DAX` phân tích chênh lệch Ngân sách vs Thực hiện theo phòng ban `erp_drill_07_budget_actual.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình `Power Pivot DAX` phân tích chênh lệch Ngân sách vs Thực hiện theo phòng ban `erp_drill_07_budget_actual.xlsx`

**Tags:** #off6_modern_officejs_python_ai_erp #day29 #dax_treatas_granularity #fpa_budget_variance_bridge

---

## Day 30 — Tích Hợp Nghiệp Vụ (8/12): Phân Tích Tối Ưu Tồn Kho Ma Trận `ABC (Tỷ Trọng Doanh Thu) × XYZ (Độ Biến Động Nhu Cầu)` & Tính Điểm Đặt Hàng Lại `ROP (Reorder Point + Safety Stock)` Bằng `Python / DAX`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải phóng vốn lưu động bị chôn trong hàng tồn chậm luân chuyển mà không để đứt hàng nhóm mặt hàng chủ lực `AX`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Tích Hợp Nghiệp Vụ (4/12): Phân Hệ Lệnh Sản Xuất Nhẹ (`Work Order`): Xuất Kho Nguyên Vật Liệu Theo Định Mức `BOM`, Nhập Kho Thành Phẩm, Ghi Nhận Hao Hụt Định Mức & Tập Hợp Giá Thành Sản Xuất!): Đáp ứng nhu cầu của hàng vạn doanh nghiệp vừa và nhỏ vừa thương mại vừa gia công lắp ráp sản xuất; Day 27 (Tích Hợp Nghiệp Vụ (5/12): Động Cơ Tính Bảng Chấm Công Ca Kíp & Bảng Lương Tổng Hợp (`Lương Cơ Bản + KPI + Làm Thêm Giờ, Trích Bảo Hiểm & Biểu Thuế TNCN Bậc Thang Tham Số Hóa` — Cập Nhật Mức Tham Số 2025–2026 Trong Bảng Cấu Hình)!): Tuyệt đối KHÔNG gắn cứng mức giảm trừ hay trần bảo hiểm vào code — đặt toàn bộ vào bảng `tblTaxInsur; Day 28 (Tích Hợp Nghiệp Vụ (6/12): Mô Hình Dự Báo Dòng Tiền Cuốn Chiếu `13 Tuần Tiếp Theo (13-Week Rolling Cash Flow Forecast)` Bằng `Excel Dynamic Arrays + Power Query` Đọc Từ Lịch Hẹn Thu Nợ AR & Lịch Trả Nhà Cung Cấp AP!): Công cụ sống còn giúp Giám đốc biết trước tuần thứ 6 có bị thiếu hụt tiền mặt thanh toán lương/thuế ; Day 29 (Tích Hợp Nghiệp Vụ (7/12): Hệ Thống Kiểm Soát Ngân Sách Theo Trung Tâm Chi Phí (`Budget vs Actuals & Forecast — FP&A`): Xử Lý Khác Biệt Độ Chi Tiết Giữa Bảng Ngân Sách Tháng Và Bảng Phát Sinh Ngày Trong `Star Schema DAX`!): Sử dụng bảng cầu nối `Calendar / Product Category` và thước đo `TREATAS` phân bổ ngân sách không tạo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Tích Hợp Nghiệp Vụ (9/12): Thiết Kế Gói Tiện Ích `Excel Add-in (.xlam)` Chuẩn 64-Bit Có Thanh Công Cụ `CustomUI Ribbon XML` Chuyên Nghiệp Cho Phòng Tài Chính (Nút Kiểm Tra Chứng Từ, Sinh VietQR, Đẩy Lô Bút Toán Lên SQL)! (Đóng gói toàn bộ hàm LAMBDA/VBA dùng chung vào 1 tệp `.xlam` duy nhất không phải chép mã macro lặp lại vào từng sổ Excel)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ phân loại `ABC/XYZ` tự động và gợi ý đơn đặt hàng bổ sung `erp_drill_08_abc_xyz_rop.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ phân loại `ABC/XYZ` tự động và gợi ý đơn đặt hàng bổ sung `erp_drill_08_abc_xyz_rop.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải phóng vốn lưu động bị chôn trong hàng tồn chậm luân chuyển mà không để đứt hàng nhóm mặt h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (8/12): Phân Tích Tối Ưu Tồn Kho Ma Trận `ABC (Tỷ Trọng Doanh Thu) × XYZ (Độ Biến Động Nhu Cầu)` & Tính Điểm Đặt Hàng Lại `ROP (Reorder Point + Safety Stock)` Bằng `Python / DAX`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải phóng vốn lưu động bị chôn trong hàng tồn chậm luân chuyển mà không để đứt hàng nhóm mặt hàng chủ lực `AX`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ phân loại `ABC/XYZ` tự động và gợi ý đơn đặt hàng bổ sung `erp_drill_08_abc_xyz_rop.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ phân loại `ABC/XYZ` tự động và gợi ý đơn đặt hàng bổ sung `erp_drill_08_abc_xyz_rop.xlsx`

**Tags:** #off6_modern_officejs_python_ai_erp #day30 #abc_xyz_inventory_matrix #safety_stock_reorder_point

---

## Day 31 — Tích Hợp Nghiệp Vụ (9/12): Thiết Kế Gói Tiện Ích `Excel Add-in (.xlam)` Chuẩn 64-Bit Có Thanh Công Cụ `CustomUI Ribbon XML` Chuyên Nghiệp Cho Phòng Tài Chính (Nút Kiểm Tra Chứng Từ, Sinh VietQR, Đẩy Lô Bút Toán Lên SQL)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đóng gói toàn bộ hàm LAMBDA/VBA dùng chung vào 1 tệp `.xlam` duy nhất không phải chép mã macro lặp lại vào từng sổ Excel lẻ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Tích Hợp Nghiệp Vụ (5/12): Động Cơ Tính Bảng Chấm Công Ca Kíp & Bảng Lương Tổng Hợp (`Lương Cơ Bản + KPI + Làm Thêm Giờ, Trích Bảo Hiểm & Biểu Thuế TNCN Bậc Thang Tham Số Hóa` — Cập Nhật Mức Tham Số 2025–2026 Trong Bảng Cấu Hình)!): Tuyệt đối KHÔNG gắn cứng mức giảm trừ hay trần bảo hiểm vào code — đặt toàn bộ vào bảng `tblTaxInsur; Day 28 (Tích Hợp Nghiệp Vụ (6/12): Mô Hình Dự Báo Dòng Tiền Cuốn Chiếu `13 Tuần Tiếp Theo (13-Week Rolling Cash Flow Forecast)` Bằng `Excel Dynamic Arrays + Power Query` Đọc Từ Lịch Hẹn Thu Nợ AR & Lịch Trả Nhà Cung Cấp AP!): Công cụ sống còn giúp Giám đốc biết trước tuần thứ 6 có bị thiếu hụt tiền mặt thanh toán lương/thuế ; Day 29 (Tích Hợp Nghiệp Vụ (7/12): Hệ Thống Kiểm Soát Ngân Sách Theo Trung Tâm Chi Phí (`Budget vs Actuals & Forecast — FP&A`): Xử Lý Khác Biệt Độ Chi Tiết Giữa Bảng Ngân Sách Tháng Và Bảng Phát Sinh Ngày Trong `Star Schema DAX`!): Sử dụng bảng cầu nối `Calendar / Product Category` và thước đo `TREATAS` phân bổ ngân sách không tạo; Day 30 (Tích Hợp Nghiệp Vụ (8/12): Phân Tích Tối Ưu Tồn Kho Ma Trận `ABC (Tỷ Trọng Doanh Thu) × XYZ (Độ Biến Động Nhu Cầu)` & Tính Điểm Đặt Hàng Lại `ROP (Reorder Point + Safety Stock)` Bằng `Python / DAX`!): Giải phóng vốn lưu động bị chôn trong hàng tồn chậm luân chuyển mà không để đứt hàng nhóm mặt hàng c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Tích Hợp Nghiệp Vụ (10/12): Xây Dựng Trạm Kiểm Toán Sức Khỏe Số Liệu Hàng Đêm (`Automated Reconciliation & Anomaly Watchdog`): Tự Động Phát Hiện Lệch Sổ Cái – Sổ Chi Tiết, Mã Số Thuế Sai Cấu Trúc Hoặc Biên Lãi Gộp Âm Bất Thường! (Trước khi kế toán trưởng đến văn phòng lúc 8h00 sáng, hệ thống đã tự kiểm tra 20 chỉ tiêu cân đối và báo xanh toàn bộ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói tiện ích doanh nghiệp `OmniFinance_Tools.xlam` kèm biểu tượng Ribbon trực quan `erp_drill_09_ribbon_addin/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói tiện ích doanh nghiệp `OmniFinance_Tools.xlam` kèm biểu tượng Ribbon trực quan `erp_drill_09_ribbon_addin/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đóng gói toàn bộ hàm LAMBDA/VBA dùng chung vào 1 tệp `.xlam` duy nhất không phải chép mã macro
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (9/12): Thiết Kế Gói Tiện Ích `Excel Add-in (.xlam)` Chuẩn 64-Bit Có Thanh Công Cụ `CustomUI Ribbon XML` Chuyên Nghiệp Cho Phòng Tài Chính (Nút Kiểm Tra Chứng Từ, Sinh VietQR, Đẩy Lô Bút Toán Lên SQL)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói toàn bộ hàm LAMBDA/VBA dùng chung vào 1 tệp `.xlam` duy nhất không phải chép mã macro lặp lại vào từng sổ Excel lẻ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói tiện ích doanh nghiệp `OmniFinance_Tools.xlam` kèm biểu tượng Ribbon trực quan `erp_drill_09_ribbon_addin/`
- Sản phẩm đầu ra tự kiểm chứng: Gói tiện ích doanh nghiệp `OmniFinance_Tools.xlam` kèm biểu tượng Ribbon trực quan `erp_drill_09_ribbon_addin/`

**Tags:** #off6_modern_officejs_python_ai_erp #day31 #customui_ribbon_xml_xlam #centralized_vba_addin_64

---

## Day 32 — Tích Hợp Nghiệp Vụ (10/12): Xây Dựng Trạm Kiểm Toán Sức Khỏe Số Liệu Hàng Đêm (`Automated Reconciliation & Anomaly Watchdog`): Tự Động Phát Hiện Lệch Sổ Cái – Sổ Chi Tiết, Mã Số Thuế Sai Cấu Trúc Hoặc Biên Lãi Gộp Âm Bất Thường!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trước khi kế toán trưởng đến văn phòng lúc 8h00 sáng, hệ thống đã tự kiểm tra 20 chỉ tiêu cân đối và báo xanh toàn bộ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Tích Hợp Nghiệp Vụ (6/12): Mô Hình Dự Báo Dòng Tiền Cuốn Chiếu `13 Tuần Tiếp Theo (13-Week Rolling Cash Flow Forecast)` Bằng `Excel Dynamic Arrays + Power Query` Đọc Từ Lịch Hẹn Thu Nợ AR & Lịch Trả Nhà Cung Cấp AP!): Công cụ sống còn giúp Giám đốc biết trước tuần thứ 6 có bị thiếu hụt tiền mặt thanh toán lương/thuế ; Day 29 (Tích Hợp Nghiệp Vụ (7/12): Hệ Thống Kiểm Soát Ngân Sách Theo Trung Tâm Chi Phí (`Budget vs Actuals & Forecast — FP&A`): Xử Lý Khác Biệt Độ Chi Tiết Giữa Bảng Ngân Sách Tháng Và Bảng Phát Sinh Ngày Trong `Star Schema DAX`!): Sử dụng bảng cầu nối `Calendar / Product Category` và thước đo `TREATAS` phân bổ ngân sách không tạo; Day 30 (Tích Hợp Nghiệp Vụ (8/12): Phân Tích Tối Ưu Tồn Kho Ma Trận `ABC (Tỷ Trọng Doanh Thu) × XYZ (Độ Biến Động Nhu Cầu)` & Tính Điểm Đặt Hàng Lại `ROP (Reorder Point + Safety Stock)` Bằng `Python / DAX`!): Giải phóng vốn lưu động bị chôn trong hàng tồn chậm luân chuyển mà không để đứt hàng nhóm mặt hàng c; Day 31 (Tích Hợp Nghiệp Vụ (9/12): Thiết Kế Gói Tiện Ích `Excel Add-in (.xlam)` Chuẩn 64-Bit Có Thanh Công Cụ `CustomUI Ribbon XML` Chuyên Nghiệp Cho Phòng Tài Chính (Nút Kiểm Tra Chứng Từ, Sinh VietQR, Đẩy Lô Bút Toán Lên SQL)!): Đóng gói toàn bộ hàm LAMBDA/VBA dùng chung vào 1 tệp `.xlam` duy nhất không phải chép mã macro lặp l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Tích Hợp Nghiệp Vụ (11/12): Thiết Kế Trải Nghiệm Chống Nhầm Lẫn Cho Người Dùng Văn Phòng (`Poka-Yoke UX`: Màu Nền Phân Biệt Ô Nhập/Ô Công Thức, Thông Báo Lỗi Tiếng Việt Rõ Cách Sửa & Hướng Dẫn Ngữ Cảnh `F1`)! (Một phần mềm nội bộ xuất sắc là phần mềm nhân viên mới ngồi vào dùng đúng ngay trong 30 phút không cần gọi điện hỏi ngườ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 20 truy vấn kiểm toán chéo tự động phát hiện bất thường số liệu `erp_drill_10_reconcile_bot.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 20 truy vấn kiểm toán chéo tự động phát hiện bất thường số liệu `erp_drill_10_reconcile_bot.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trước khi kế toán trưởng đến văn phòng lúc 8h00 sáng, hệ thống đã tự kiểm tra 20 chỉ tiêu cân đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (10/12): Xây Dựng Trạm Kiểm Toán Sức Khỏe Số Liệu Hàng Đêm (`Automated Reconciliation & Anomaly Watchdog`): Tự Động Phát Hiện Lệch Sổ Cái – Sổ Chi Tiết, Mã Số Thuế Sai Cấu Trúc Hoặc Biên Lãi Gộp Âm Bất Thường!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trước khi kế toán trưởng đến văn phòng lúc 8h00 sáng, hệ thống đã tự kiểm tra 20 chỉ tiêu cân đối và báo xanh toàn bộ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 20 truy vấn kiểm toán chéo tự động phát hiện bất thường số liệu `erp_drill_10_reconcile_bot.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ 20 truy vấn kiểm toán chéo tự động phát hiện bất thường số liệu `erp_drill_10_reconcile_bot.sql`

**Tags:** #off6_modern_officejs_python_ai_erp #day32 #automated_ledger_reconcile #negative_margin_watchdog

---

## Day 33 — Tích Hợp Nghiệp Vụ (11/12): Thiết Kế Trải Nghiệm Chống Nhầm Lẫn Cho Người Dùng Văn Phòng (`Poka-Yoke UX`: Màu Nền Phân Biệt Ô Nhập/Ô Công Thức, Thông Báo Lỗi Tiếng Việt Rõ Cách Sửa & Hướng Dẫn Ngữ Cảnh `F1`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Một phần mềm nội bộ xuất sắc là phần mềm nhân viên mới ngồi vào dùng đúng ngay trong 30 phút không cần gọi điện hỏi người viết
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Tích Hợp Nghiệp Vụ (7/12): Hệ Thống Kiểm Soát Ngân Sách Theo Trung Tâm Chi Phí (`Budget vs Actuals & Forecast — FP&A`): Xử Lý Khác Biệt Độ Chi Tiết Giữa Bảng Ngân Sách Tháng Và Bảng Phát Sinh Ngày Trong `Star Schema DAX`!): Sử dụng bảng cầu nối `Calendar / Product Category` và thước đo `TREATAS` phân bổ ngân sách không tạo; Day 30 (Tích Hợp Nghiệp Vụ (8/12): Phân Tích Tối Ưu Tồn Kho Ma Trận `ABC (Tỷ Trọng Doanh Thu) × XYZ (Độ Biến Động Nhu Cầu)` & Tính Điểm Đặt Hàng Lại `ROP (Reorder Point + Safety Stock)` Bằng `Python / DAX`!): Giải phóng vốn lưu động bị chôn trong hàng tồn chậm luân chuyển mà không để đứt hàng nhóm mặt hàng c; Day 31 (Tích Hợp Nghiệp Vụ (9/12): Thiết Kế Gói Tiện Ích `Excel Add-in (.xlam)` Chuẩn 64-Bit Có Thanh Công Cụ `CustomUI Ribbon XML` Chuyên Nghiệp Cho Phòng Tài Chính (Nút Kiểm Tra Chứng Từ, Sinh VietQR, Đẩy Lô Bút Toán Lên SQL)!): Đóng gói toàn bộ hàm LAMBDA/VBA dùng chung vào 1 tệp `.xlam` duy nhất không phải chép mã macro lặp l; Day 32 (Tích Hợp Nghiệp Vụ (10/12): Xây Dựng Trạm Kiểm Toán Sức Khỏe Số Liệu Hàng Đêm (`Automated Reconciliation & Anomaly Watchdog`): Tự Động Phát Hiện Lệch Sổ Cái – Sổ Chi Tiết, Mã Số Thuế Sai Cấu Trúc Hoặc Biên Lãi Gộp Âm Bất Thường!): Trước khi kế toán trưởng đến văn phòng lúc 8h00 sáng, hệ thống đã tự kiểm tra 20 chỉ tiêu cân đối và
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Tích Hợp Nghiệp Vụ (12/12): Chạy Thử Nghiệm Liên Thông Dữ Liệu Xuyên Suốt 5 Tầng (`XML Hóa Đơn → Access/VBA → SQL Server → Power Query/DAX → Python/Office Scripts`)! (Kiểm chứng mọi đầu nối mã hóa UTF-8 tiếng Việt, số thập phân và ngày tháng đồng nhất hoàn toàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chuẩn giao diện `OmniOffice UI Style Guide` và hộp trợ giúp ngữ cảnh thông minh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chuẩn giao diện `OmniOffice UI Style Guide` và hộp trợ giúp ngữ cảnh thông minh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Một phần mềm nội bộ xuất sắc là phần mềm nhân viên mới ngồi vào dùng đúng ngay trong 30 phút kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (11/12): Thiết Kế Trải Nghiệm Chống Nhầm Lẫn Cho Người Dùng Văn Phòng (`Poka-Yoke UX`: Màu Nền Phân Biệt Ô Nhập/Ô Công Thức, Thông Báo Lỗi Tiếng Việt Rõ Cách Sửa & Hướng Dẫn Ngữ Cảnh `F1`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Một phần mềm nội bộ xuất sắc là phần mềm nhân viên mới ngồi vào dùng đúng ngay trong 30 phút không cần gọi điện hỏi người viết
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chuẩn giao diện `OmniOffice UI Style Guide` và hộp trợ giúp ngữ cảnh thông minh
- Sản phẩm đầu ra tự kiểm chứng: Bộ chuẩn giao diện `OmniOffice UI Style Guide` và hộp trợ giúp ngữ cảnh thông minh

**Tags:** #off6_modern_officejs_python_ai_erp #day33 #poka_yoke_spreadsheet_ux #actionable_vi_error_msgs

---

## Day 34 — Tích Hợp Nghiệp Vụ (12/12): Chạy Thử Nghiệm Liên Thông Dữ Liệu Xuyên Suốt 5 Tầng (`XML Hóa Đơn → Access/VBA → SQL Server → Power Query/DAX → Python/Office Scripts`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm chứng mọi đầu nối mã hóa UTF-8 tiếng Việt, số thập phân và ngày tháng đồng nhất hoàn toàn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 30 (Tích Hợp Nghiệp Vụ (8/12): Phân Tích Tối Ưu Tồn Kho Ma Trận `ABC (Tỷ Trọng Doanh Thu) × XYZ (Độ Biến Động Nhu Cầu)` & Tính Điểm Đặt Hàng Lại `ROP (Reorder Point + Safety Stock)` Bằng `Python / DAX`!): Giải phóng vốn lưu động bị chôn trong hàng tồn chậm luân chuyển mà không để đứt hàng nhóm mặt hàng c; Day 31 (Tích Hợp Nghiệp Vụ (9/12): Thiết Kế Gói Tiện Ích `Excel Add-in (.xlam)` Chuẩn 64-Bit Có Thanh Công Cụ `CustomUI Ribbon XML` Chuyên Nghiệp Cho Phòng Tài Chính (Nút Kiểm Tra Chứng Từ, Sinh VietQR, Đẩy Lô Bút Toán Lên SQL)!): Đóng gói toàn bộ hàm LAMBDA/VBA dùng chung vào 1 tệp `.xlam` duy nhất không phải chép mã macro lặp l; Day 32 (Tích Hợp Nghiệp Vụ (10/12): Xây Dựng Trạm Kiểm Toán Sức Khỏe Số Liệu Hàng Đêm (`Automated Reconciliation & Anomaly Watchdog`): Tự Động Phát Hiện Lệch Sổ Cái – Sổ Chi Tiết, Mã Số Thuế Sai Cấu Trúc Hoặc Biên Lãi Gộp Âm Bất Thường!): Trước khi kế toán trưởng đến văn phòng lúc 8h00 sáng, hệ thống đã tự kiểm tra 20 chỉ tiêu cân đối và; Day 33 (Tích Hợp Nghiệp Vụ (11/12): Thiết Kế Trải Nghiệm Chống Nhầm Lẫn Cho Người Dùng Văn Phòng (`Poka-Yoke UX`: Màu Nền Phân Biệt Ô Nhập/Ô Công Thức, Thông Báo Lỗi Tiếng Việt Rõ Cách Sửa & Hướng Dẫn Ngữ Cảnh `F1`)!): Một phần mềm nội bộ xuất sắc là phần mềm nhân viên mới ngồi vào dùng đúng ngay trong 30 phút không c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Ôn Tập Trước Đại Đồ Án Toàn Học Viện: Phê Duyệt Kiến Trúc Tổng Thể Hệ Thống `OmniOffice Mini-ERP & Executive BI Suite` (15 Ngày Đại Đồ Án Cuối Cùng) (Sẵn sàng kiến tạo công trình tổng kết kết tinh toàn bộ 6 Khóa học của Học viện Office – VBA – BI)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản kiểm thử tích hợp đầu-cuối đa công cụ `erp_drill_12_e2e_pipeline_test/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản kiểm thử tích hợp đầu-cuối đa công cụ `erp_drill_12_e2e_pipeline_test/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm chứng mọi đầu nối mã hóa UTF-8 tiếng Việt, số thập phân và ngày tháng đồng nhất hoàn toàn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Nghiệp Vụ (12/12): Chạy Thử Nghiệm Liên Thông Dữ Liệu Xuyên Suốt 5 Tầng (`XML Hóa Đơn → Access/VBA → SQL Server → Power Query/DAX → Python/Office Scripts`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm chứng mọi đầu nối mã hóa UTF-8 tiếng Việt, số thập phân và ngày tháng đồng nhất hoàn toàn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản kiểm thử tích hợp đầu-cuối đa công cụ `erp_drill_12_e2e_pipeline_test/`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản kiểm thử tích hợp đầu-cuối đa công cụ `erp_drill_12_e2e_pipeline_test/`

**Tags:** #off6_modern_officejs_python_ai_erp #day34 #five_tier_office_synergy #utf8_decimal_consistency

---

## Day 35 — Ôn Tập Trước Đại Đồ Án Toàn Học Viện: Phê Duyệt Kiến Trúc Tổng Thể Hệ Thống `OmniOffice Mini-ERP & Executive BI Suite` (15 Ngày Đại Đồ Án Cuối Cùng)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sẵn sàng kiến tạo công trình tổng kết kết tinh toàn bộ 6 Khóa học của Học viện Office – VBA – BI
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Tích Hợp Nghiệp Vụ (9/12): Thiết Kế Gói Tiện Ích `Excel Add-in (.xlam)` Chuẩn 64-Bit Có Thanh Công Cụ `CustomUI Ribbon XML` Chuyên Nghiệp Cho Phòng Tài Chính (Nút Kiểm Tra Chứng Từ, Sinh VietQR, Đẩy Lô Bút Toán Lên SQL)!): Đóng gói toàn bộ hàm LAMBDA/VBA dùng chung vào 1 tệp `.xlam` duy nhất không phải chép mã macro lặp l; Day 32 (Tích Hợp Nghiệp Vụ (10/12): Xây Dựng Trạm Kiểm Toán Sức Khỏe Số Liệu Hàng Đêm (`Automated Reconciliation & Anomaly Watchdog`): Tự Động Phát Hiện Lệch Sổ Cái – Sổ Chi Tiết, Mã Số Thuế Sai Cấu Trúc Hoặc Biên Lãi Gộp Âm Bất Thường!): Trước khi kế toán trưởng đến văn phòng lúc 8h00 sáng, hệ thống đã tự kiểm tra 20 chỉ tiêu cân đối và; Day 33 (Tích Hợp Nghiệp Vụ (11/12): Thiết Kế Trải Nghiệm Chống Nhầm Lẫn Cho Người Dùng Văn Phòng (`Poka-Yoke UX`: Màu Nền Phân Biệt Ô Nhập/Ô Công Thức, Thông Báo Lỗi Tiếng Việt Rõ Cách Sửa & Hướng Dẫn Ngữ Cảnh `F1`)!): Một phần mềm nội bộ xuất sắc là phần mềm nhân viên mới ngồi vào dùng đúng ngay trong 30 phút không c; Day 34 (Tích Hợp Nghiệp Vụ (12/12): Chạy Thử Nghiệm Liên Thông Dữ Liệu Xuyên Suốt 5 Tầng (`XML Hóa Đơn → Access/VBA → SQL Server → Power Query/DAX → Python/Office Scripts`)!): Kiểm chứng mọi đầu nối mã hóa UTF-8 tiếng Việt, số thập phân và ngày tháng đồng nhất hoàn toàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Đại Đồ Án Học Viện (Ngày 1/15): Khởi Tạo Lõi CSDL `SQL Server (OmniOffice_DB)` Chuẩn `3NF` Gồm 20 Bảng (Danh Mục, Mua, Bán, Kho, Sản Xuất BOM, Quỹ, Sổ Cái Kép TT200 2025–2026, Lương, Phân Quyền RLS & Temporal History)! (Bật `READ_COMMITTED_SNAPSHOT`, gắn `rowversion` và khóa quyền sửa bảng trực tiếp ngay từ ngày đầu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản thiết kế kiến trúc tổng thể `OmniOffice ERP v1.0` `omnioffice_master_blueprint.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản thiết kế kiến trúc tổng thể `OmniOffice ERP v1.0` `omnioffice_master_blueprint.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sẵn sàng kiến tạo công trình tổng kết kết tinh toàn bộ 6 Khóa học của Học viện Office – VBA – B
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Trước Đại Đồ Án Toàn Học Viện: Phê Duyệt Kiến Trúc Tổng Thể Hệ Thống `OmniOffice Mini-ERP & Executive BI Suite` (15 Ngày Đại Đồ Án Cuối Cùng)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sẵn sàng kiến tạo công trình tổng kết kết tinh toàn bộ 6 Khóa học của Học viện Office – VBA – BI
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản thiết kế kiến trúc tổng thể `OmniOffice ERP v1.0` `omnioffice_master_blueprint.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản thiết kế kiến trúc tổng thể `OmniOffice ERP v1.0` `omnioffice_master_blueprint.md`

**Tags:** #off6_modern_officejs_python_ai_erp #day35 #review #office_academy_final_gate #omnioffice_erp_approved

---

## Day 36 — Đại Đồ Án Học Viện (Ngày 1/15): Khởi Tạo Lõi CSDL `SQL Server (OmniOffice_DB)` Chuẩn `3NF` Gồm 20 Bảng (Danh Mục, Mua, Bán, Kho, Sản Xuất BOM, Quỹ, Sổ Cái Kép TT200 2025–2026, Lương, Phân Quyền RLS & Temporal History)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bật `READ_COMMITTED_SNAPSHOT`, gắn `rowversion` và khóa quyền sửa bảng trực tiếp ngay từ ngày đầu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Tích Hợp Nghiệp Vụ (10/12): Xây Dựng Trạm Kiểm Toán Sức Khỏe Số Liệu Hàng Đêm (`Automated Reconciliation & Anomaly Watchdog`): Tự Động Phát Hiện Lệch Sổ Cái – Sổ Chi Tiết, Mã Số Thuế Sai Cấu Trúc Hoặc Biên Lãi Gộp Âm Bất Thường!): Trước khi kế toán trưởng đến văn phòng lúc 8h00 sáng, hệ thống đã tự kiểm tra 20 chỉ tiêu cân đối và; Day 33 (Tích Hợp Nghiệp Vụ (11/12): Thiết Kế Trải Nghiệm Chống Nhầm Lẫn Cho Người Dùng Văn Phòng (`Poka-Yoke UX`: Màu Nền Phân Biệt Ô Nhập/Ô Công Thức, Thông Báo Lỗi Tiếng Việt Rõ Cách Sửa & Hướng Dẫn Ngữ Cảnh `F1`)!): Một phần mềm nội bộ xuất sắc là phần mềm nhân viên mới ngồi vào dùng đúng ngay trong 30 phút không c; Day 34 (Tích Hợp Nghiệp Vụ (12/12): Chạy Thử Nghiệm Liên Thông Dữ Liệu Xuyên Suốt 5 Tầng (`XML Hóa Đơn → Access/VBA → SQL Server → Power Query/DAX → Python/Office Scripts`)!): Kiểm chứng mọi đầu nối mã hóa UTF-8 tiếng Việt, số thập phân và ngày tháng đồng nhất hoàn toàn; Day 35 (Ôn Tập Trước Đại Đồ Án Toàn Học Viện: Phê Duyệt Kiến Trúc Tổng Thể Hệ Thống `OmniOffice Mini-ERP & Executive BI Suite` (15 Ngày Đại Đồ Án Cuối Cùng)): Sẵn sàng kiến tạo công trình tổng kết kết tinh toàn bộ 6 Khóa học của Học viện Office – VBA – BI
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Đại Đồ Án Học Viện (Ngày 2/15): Xây Dựng Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`OPENJSON` Cho Đơn Hàng, Xuất Kho `FIFO`, Định Khoản Tự Động Vào Sổ Cái Kép & Cấp Số Chứng Từ Tuần Tự)! (Mọi giao dịch nghiệp vụ đều đảm bảo `Tổng Nợ == Tổng Có` và không xuất âm kho khi nhiều máy bấm cùng lúc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lõi cơ sở dữ liệu máy chủ hoàn chỉnh `OmniOffice_ERP/01_sql_core/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lõi cơ sở dữ liệu máy chủ hoàn chỉnh `OmniOffice_ERP/01_sql_core/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bật `READ_COMMITTED_SNAPSHOT`, gắn `rowversion` và khóa quyền sửa bảng trực tiếp ngay từ ngày đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 1/15): Khởi Tạo Lõi CSDL `SQL Server (OmniOffice_DB)` Chuẩn `3NF` Gồm 20 Bảng (Danh Mục, Mua, Bán, Kho, Sản Xuất BOM, Quỹ, Sổ Cái Kép TT200 2025–2026, Lương, Phân Quyền RLS & Temporal History)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bật `READ_COMMITTED_SNAPSHOT`, gắn `rowversion` và khóa quyền sửa bảng trực tiếp ngay từ ngày đầu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lõi cơ sở dữ liệu máy chủ hoàn chỉnh `OmniOffice_ERP/01_sql_core/`
- Sản phẩm đầu ra tự kiểm chứng: Lõi cơ sở dữ liệu máy chủ hoàn chỉnh `OmniOffice_ERP/01_sql_core/`

**Tags:** #off6_modern_officejs_python_ai_erp #day36 #capstone #omnioffice_sql_3nf_core

---

## Day 37 — Đại Đồ Án Học Viện (Ngày 2/15): Xây Dựng Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`OPENJSON` Cho Đơn Hàng, Xuất Kho `FIFO`, Định Khoản Tự Động Vào Sổ Cái Kép & Cấp Số Chứng Từ Tuần Tự)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mọi giao dịch nghiệp vụ đều đảm bảo `Tổng Nợ == Tổng Có` và không xuất âm kho khi nhiều máy bấm cùng lúc
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Tích Hợp Nghiệp Vụ (11/12): Thiết Kế Trải Nghiệm Chống Nhầm Lẫn Cho Người Dùng Văn Phòng (`Poka-Yoke UX`: Màu Nền Phân Biệt Ô Nhập/Ô Công Thức, Thông Báo Lỗi Tiếng Việt Rõ Cách Sửa & Hướng Dẫn Ngữ Cảnh `F1`)!): Một phần mềm nội bộ xuất sắc là phần mềm nhân viên mới ngồi vào dùng đúng ngay trong 30 phút không c; Day 34 (Tích Hợp Nghiệp Vụ (12/12): Chạy Thử Nghiệm Liên Thông Dữ Liệu Xuyên Suốt 5 Tầng (`XML Hóa Đơn → Access/VBA → SQL Server → Power Query/DAX → Python/Office Scripts`)!): Kiểm chứng mọi đầu nối mã hóa UTF-8 tiếng Việt, số thập phân và ngày tháng đồng nhất hoàn toàn; Day 35 (Ôn Tập Trước Đại Đồ Án Toàn Học Viện: Phê Duyệt Kiến Trúc Tổng Thể Hệ Thống `OmniOffice Mini-ERP & Executive BI Suite` (15 Ngày Đại Đồ Án Cuối Cùng)): Sẵn sàng kiến tạo công trình tổng kết kết tinh toàn bộ 6 Khóa học của Học viện Office – VBA – BI; Day 36 (Đại Đồ Án Học Viện (Ngày 1/15): Khởi Tạo Lõi CSDL `SQL Server (OmniOffice_DB)` Chuẩn `3NF` Gồm 20 Bảng (Danh Mục, Mua, Bán, Kho, Sản Xuất BOM, Quỹ, Sổ Cái Kép TT200 2025–2026, Lương, Phân Quyền RLS & Temporal History)!): Bật `READ_COMMITTED_SNAPSHOT`, gắn `rowversion` và khóa quyền sửa bảng trực tiếp ngay từ ngày đầu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Đại Đồ Án Học Viện (Ngày 3/15): Dựng Khung Trạm Nhập Liệu `Access Front-End (OmniOffice_Client)` — Kết Nối `DSN-Less Driver 18`, Đăng Nhập `SHA-256`, Phân Quyền `RBAC` Theo Phòng Ban & Trình Auto-Updater Mạng LAN! (Giao diện điều hướng hiện đại, phản hồi dưới 50ms trên mọi màn hình tra cứu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tầng thủ tục hạch toán nguyên tử `OmniOffice_ERP/02_sql_sprocs/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tầng thủ tục hạch toán nguyên tử `OmniOffice_ERP/02_sql_sprocs/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mọi giao dịch nghiệp vụ đều đảm bảo `Tổng Nợ == Tổng Có` và không xuất âm kho khi nhiều máy bấm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 2/15): Xây Dựng Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`OPENJSON` Cho Đơn Hàng, Xuất Kho `FIFO`, Định Khoản Tự Động Vào Sổ Cái Kép & Cấp Số Chứng Từ Tuần Tự)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mọi giao dịch nghiệp vụ đều đảm bảo `Tổng Nợ == Tổng Có` và không xuất âm kho khi nhiều máy bấm cùng lúc
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tầng thủ tục hạch toán nguyên tử `OmniOffice_ERP/02_sql_sprocs/`
- Sản phẩm đầu ra tự kiểm chứng: Tầng thủ tục hạch toán nguyên tử `OmniOffice_ERP/02_sql_sprocs/`

**Tags:** #off6_modern_officejs_python_ai_erp #day37 #capstone #omnioffice_atomic_ledger

---

## Day 38 — Đại Đồ Án Học Viện (Ngày 3/15): Dựng Khung Trạm Nhập Liệu `Access Front-End (OmniOffice_Client)` — Kết Nối `DSN-Less Driver 18`, Đăng Nhập `SHA-256`, Phân Quyền `RBAC` Theo Phòng Ban & Trình Auto-Updater Mạng LAN!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giao diện điều hướng hiện đại, phản hồi dưới 50ms trên mọi màn hình tra cứu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Tích Hợp Nghiệp Vụ (12/12): Chạy Thử Nghiệm Liên Thông Dữ Liệu Xuyên Suốt 5 Tầng (`XML Hóa Đơn → Access/VBA → SQL Server → Power Query/DAX → Python/Office Scripts`)!): Kiểm chứng mọi đầu nối mã hóa UTF-8 tiếng Việt, số thập phân và ngày tháng đồng nhất hoàn toàn; Day 35 (Ôn Tập Trước Đại Đồ Án Toàn Học Viện: Phê Duyệt Kiến Trúc Tổng Thể Hệ Thống `OmniOffice Mini-ERP & Executive BI Suite` (15 Ngày Đại Đồ Án Cuối Cùng)): Sẵn sàng kiến tạo công trình tổng kết kết tinh toàn bộ 6 Khóa học của Học viện Office – VBA – BI; Day 36 (Đại Đồ Án Học Viện (Ngày 1/15): Khởi Tạo Lõi CSDL `SQL Server (OmniOffice_DB)` Chuẩn `3NF` Gồm 20 Bảng (Danh Mục, Mua, Bán, Kho, Sản Xuất BOM, Quỹ, Sổ Cái Kép TT200 2025–2026, Lương, Phân Quyền RLS & Temporal History)!): Bật `READ_COMMITTED_SNAPSHOT`, gắn `rowversion` và khóa quyền sửa bảng trực tiếp ngay từ ngày đầu; Day 37 (Đại Đồ Án Học Viện (Ngày 2/15): Xây Dựng Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`OPENJSON` Cho Đơn Hàng, Xuất Kho `FIFO`, Định Khoản Tự Động Vào Sổ Cái Kép & Cấp Số Chứng Từ Tuần Tự)!): Mọi giao dịch nghiệp vụ đều đảm bảo `Tổng Nợ == Tổng Có` và không xuất âm kho khi nhiều máy bấm cùng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Đại Đồ Án Học Viện (Ngày 4/15): Hoàn Thiện Chu Trình Mua Hàng – Nhập Kho – Quét Tự Động Thư Mục `XML` Hóa Đơn Điện Tử Đầu Vào & Đối Soát 3 Chiều (`PO ↔ GRN ↔ XML` Theo Chuẩn 2025–2026)! (Tự động tô đỏ cảnh báo ngay các dòng hàng lệch đơn giá, số lượng hoặc mã số thuế nhà cung cấp)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung ứng dụng máy trạm và phân quyền `OmniOffice_ERP/03_access_shell/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung ứng dụng máy trạm và phân quyền `OmniOffice_ERP/03_access_shell/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giao diện điều hướng hiện đại, phản hồi dưới 50ms trên mọi màn hình tra cứu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 3/15): Dựng Khung Trạm Nhập Liệu `Access Front-End (OmniOffice_Client)` — Kết Nối `DSN-Less Driver 18`, Đăng Nhập `SHA-256`, Phân Quyền `RBAC` Theo Phòng Ban & Trình Auto-Updater Mạng LAN!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giao diện điều hướng hiện đại, phản hồi dưới 50ms trên mọi màn hình tra cứu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung ứng dụng máy trạm và phân quyền `OmniOffice_ERP/03_access_shell/`
- Sản phẩm đầu ra tự kiểm chứng: Khung ứng dụng máy trạm và phân quyền `OmniOffice_ERP/03_access_shell/`

**Tags:** #off6_modern_officejs_python_ai_erp #day38 #capstone #omnioffice_access_shell

---

## Day 39 — Đại Đồ Án Học Viện (Ngày 4/15): Hoàn Thiện Chu Trình Mua Hàng – Nhập Kho – Quét Tự Động Thư Mục `XML` Hóa Đơn Điện Tử Đầu Vào & Đối Soát 3 Chiều (`PO ↔ GRN ↔ XML` Theo Chuẩn 2025–2026)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động tô đỏ cảnh báo ngay các dòng hàng lệch đơn giá, số lượng hoặc mã số thuế nhà cung cấp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Ôn Tập Trước Đại Đồ Án Toàn Học Viện: Phê Duyệt Kiến Trúc Tổng Thể Hệ Thống `OmniOffice Mini-ERP & Executive BI Suite` (15 Ngày Đại Đồ Án Cuối Cùng)): Sẵn sàng kiến tạo công trình tổng kết kết tinh toàn bộ 6 Khóa học của Học viện Office – VBA – BI; Day 36 (Đại Đồ Án Học Viện (Ngày 1/15): Khởi Tạo Lõi CSDL `SQL Server (OmniOffice_DB)` Chuẩn `3NF` Gồm 20 Bảng (Danh Mục, Mua, Bán, Kho, Sản Xuất BOM, Quỹ, Sổ Cái Kép TT200 2025–2026, Lương, Phân Quyền RLS & Temporal History)!): Bật `READ_COMMITTED_SNAPSHOT`, gắn `rowversion` và khóa quyền sửa bảng trực tiếp ngay từ ngày đầu; Day 37 (Đại Đồ Án Học Viện (Ngày 2/15): Xây Dựng Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`OPENJSON` Cho Đơn Hàng, Xuất Kho `FIFO`, Định Khoản Tự Động Vào Sổ Cái Kép & Cấp Số Chứng Từ Tuần Tự)!): Mọi giao dịch nghiệp vụ đều đảm bảo `Tổng Nợ == Tổng Có` và không xuất âm kho khi nhiều máy bấm cùng; Day 38 (Đại Đồ Án Học Viện (Ngày 3/15): Dựng Khung Trạm Nhập Liệu `Access Front-End (OmniOffice_Client)` — Kết Nối `DSN-Less Driver 18`, Đăng Nhập `SHA-256`, Phân Quyền `RBAC` Theo Phòng Ban & Trình Auto-Updater Mạng LAN!): Giao diện điều hướng hiện đại, phản hồi dưới 50ms trên mọi màn hình tra cứu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Đại Đồ Án Học Viện (Ngày 5/15): Hoàn Thiện Chu Trình Bán Hàng – Kiểm Soát Hạn Mức Tín Dụng – Xuất Kho & In Phiếu Xuất/Đề Nghị Thanh Toán Có Đọc Tiền Chữ Việt + Mã `VietQR EMVCo` Động Ngoại Tuyến! (Khách hàng quét mã QR trên phiếu PDF tự điền sẵn chính xác số tiền và mã hóa đơn không sai 1 chữ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ Mua hàng & Đối soát hóa đơn điện tử XML tự động
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ Mua hàng & Đối soát hóa đơn điện tử XML tự động; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động tô đỏ cảnh báo ngay các dòng hàng lệch đơn giá, số lượng hoặc mã số thuế nhà cung cấp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 4/15): Hoàn Thiện Chu Trình Mua Hàng – Nhập Kho – Quét Tự Động Thư Mục `XML` Hóa Đơn Điện Tử Đầu Vào & Đối Soát 3 Chiều (`PO ↔ GRN ↔ XML` Theo Chuẩn 2025–2026)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động tô đỏ cảnh báo ngay các dòng hàng lệch đơn giá, số lượng hoặc mã số thuế nhà cung cấp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ Mua hàng & Đối soát hóa đơn điện tử XML tự động
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ Mua hàng & Đối soát hóa đơn điện tử XML tự động

**Tags:** #off6_modern_officejs_python_ai_erp #day39 #capstone #omnioffice_p2p_xml_match

---

## Day 40 — Đại Đồ Án Học Viện (Ngày 5/15): Hoàn Thiện Chu Trình Bán Hàng – Kiểm Soát Hạn Mức Tín Dụng – Xuất Kho & In Phiếu Xuất/Đề Nghị Thanh Toán Có Đọc Tiền Chữ Việt + Mã `VietQR EMVCo` Động Ngoại Tuyến!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khách hàng quét mã QR trên phiếu PDF tự điền sẵn chính xác số tiền và mã hóa đơn không sai 1 chữ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Đại Đồ Án Học Viện (Ngày 1/15): Khởi Tạo Lõi CSDL `SQL Server (OmniOffice_DB)` Chuẩn `3NF` Gồm 20 Bảng (Danh Mục, Mua, Bán, Kho, Sản Xuất BOM, Quỹ, Sổ Cái Kép TT200 2025–2026, Lương, Phân Quyền RLS & Temporal History)!): Bật `READ_COMMITTED_SNAPSHOT`, gắn `rowversion` và khóa quyền sửa bảng trực tiếp ngay từ ngày đầu; Day 37 (Đại Đồ Án Học Viện (Ngày 2/15): Xây Dựng Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`OPENJSON` Cho Đơn Hàng, Xuất Kho `FIFO`, Định Khoản Tự Động Vào Sổ Cái Kép & Cấp Số Chứng Từ Tuần Tự)!): Mọi giao dịch nghiệp vụ đều đảm bảo `Tổng Nợ == Tổng Có` và không xuất âm kho khi nhiều máy bấm cùng; Day 38 (Đại Đồ Án Học Viện (Ngày 3/15): Dựng Khung Trạm Nhập Liệu `Access Front-End (OmniOffice_Client)` — Kết Nối `DSN-Less Driver 18`, Đăng Nhập `SHA-256`, Phân Quyền `RBAC` Theo Phòng Ban & Trình Auto-Updater Mạng LAN!): Giao diện điều hướng hiện đại, phản hồi dưới 50ms trên mọi màn hình tra cứu; Day 39 (Đại Đồ Án Học Viện (Ngày 4/15): Hoàn Thiện Chu Trình Mua Hàng – Nhập Kho – Quét Tự Động Thư Mục `XML` Hóa Đơn Điện Tử Đầu Vào & Đối Soát 3 Chiều (`PO ↔ GRN ↔ XML` Theo Chuẩn 2025–2026)!): Tự động tô đỏ cảnh báo ngay các dòng hàng lệch đơn giá, số lượng hoặc mã số thuế nhà cung cấp
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Đại Đồ Án Học Viện (Ngày 6/15): Phân Hệ Sổ Quỹ – Ngân Hàng: Nhập Sao Kê Tự Động Gạch Nợ Hóa Đơn Qua Mã `VietQR` & Trợ Lý `AI` Có Cache Gợi Ý Tài Khoản Hạch Toán Cho Các Khoản Chi Phí Lẻ! (Rút ngắn thời gian làm sổ ngân hàng cuối tháng từ 3 ngày xuống còn 10 phút duyệt xác nhận)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ Bán hàng, Kho & Xuất chứng từ PDF tích hợp `VietQR`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ Bán hàng, Kho & Xuất chứng từ PDF tích hợp `VietQR`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khách hàng quét mã QR trên phiếu PDF tự điền sẵn chính xác số tiền và mã hóa đơn không sai 1 ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 5/15): Hoàn Thiện Chu Trình Bán Hàng – Kiểm Soát Hạn Mức Tín Dụng – Xuất Kho & In Phiếu Xuất/Đề Nghị Thanh Toán Có Đọc Tiền Chữ Việt + Mã `VietQR EMVCo` Động Ngoại Tuyến!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khách hàng quét mã QR trên phiếu PDF tự điền sẵn chính xác số tiền và mã hóa đơn không sai 1 chữ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ Bán hàng, Kho & Xuất chứng từ PDF tích hợp `VietQR`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ Bán hàng, Kho & Xuất chứng từ PDF tích hợp `VietQR`

**Tags:** #off6_modern_officejs_python_ai_erp #day40 #capstone #omnioffice_o2c_vietqr_pdf

---

## Day 41 — Đại Đồ Án Học Viện (Ngày 6/15): Phân Hệ Sổ Quỹ – Ngân Hàng: Nhập Sao Kê Tự Động Gạch Nợ Hóa Đơn Qua Mã `VietQR` & Trợ Lý `AI` Có Cache Gợi Ý Tài Khoản Hạch Toán Cho Các Khoản Chi Phí Lẻ!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rút ngắn thời gian làm sổ ngân hàng cuối tháng từ 3 ngày xuống còn 10 phút duyệt xác nhận
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Đại Đồ Án Học Viện (Ngày 2/15): Xây Dựng Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`OPENJSON` Cho Đơn Hàng, Xuất Kho `FIFO`, Định Khoản Tự Động Vào Sổ Cái Kép & Cấp Số Chứng Từ Tuần Tự)!): Mọi giao dịch nghiệp vụ đều đảm bảo `Tổng Nợ == Tổng Có` và không xuất âm kho khi nhiều máy bấm cùng; Day 38 (Đại Đồ Án Học Viện (Ngày 3/15): Dựng Khung Trạm Nhập Liệu `Access Front-End (OmniOffice_Client)` — Kết Nối `DSN-Less Driver 18`, Đăng Nhập `SHA-256`, Phân Quyền `RBAC` Theo Phòng Ban & Trình Auto-Updater Mạng LAN!): Giao diện điều hướng hiện đại, phản hồi dưới 50ms trên mọi màn hình tra cứu; Day 39 (Đại Đồ Án Học Viện (Ngày 4/15): Hoàn Thiện Chu Trình Mua Hàng – Nhập Kho – Quét Tự Động Thư Mục `XML` Hóa Đơn Điện Tử Đầu Vào & Đối Soát 3 Chiều (`PO ↔ GRN ↔ XML` Theo Chuẩn 2025–2026)!): Tự động tô đỏ cảnh báo ngay các dòng hàng lệch đơn giá, số lượng hoặc mã số thuế nhà cung cấp; Day 40 (Đại Đồ Án Học Viện (Ngày 5/15): Hoàn Thiện Chu Trình Bán Hàng – Kiểm Soát Hạn Mức Tín Dụng – Xuất Kho & In Phiếu Xuất/Đề Nghị Thanh Toán Có Đọc Tiền Chữ Việt + Mã `VietQR EMVCo` Động Ngoại Tuyến!): Khách hàng quét mã QR trên phiếu PDF tự điền sẵn chính xác số tiền và mã hóa đơn không sai 1 chữ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Đại Đồ Án Học Viện (Ngày 7/15): Tích Hợp Phân Hệ Lệnh Sản Xuất Định Mức `BOM` Tính Giá Thành & Phân Hệ Tính Bảng Lương – Thuế/Bảo Hiểm Tham Số Hóa Xuất Phiếu Lương Hàng Loạt! (Khép kín toàn bộ bức tranh chi phí từ nguyên vật liệu, nhân công sản xuất đến lãi ròng doanh nghiệp)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ Ngân hàng tự động gạch nợ và phân loại chi phí thông minh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ Ngân hàng tự động gạch nợ và phân loại chi phí thông minh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rút ngắn thời gian làm sổ ngân hàng cuối tháng từ 3 ngày xuống còn 10 phút duyệt xác nhận
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 6/15): Phân Hệ Sổ Quỹ – Ngân Hàng: Nhập Sao Kê Tự Động Gạch Nợ Hóa Đơn Qua Mã `VietQR` & Trợ Lý `AI` Có Cache Gợi Ý Tài Khoản Hạch Toán Cho Các Khoản Chi Phí Lẻ!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rút ngắn thời gian làm sổ ngân hàng cuối tháng từ 3 ngày xuống còn 10 phút duyệt xác nhận
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ Ngân hàng tự động gạch nợ và phân loại chi phí thông minh
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ Ngân hàng tự động gạch nợ và phân loại chi phí thông minh

**Tags:** #off6_modern_officejs_python_ai_erp #day41 #capstone #omnioffice_bank_ai_match

---

## Day 42 — Đại Đồ Án Học Viện (Ngày 7/15): Tích Hợp Phân Hệ Lệnh Sản Xuất Định Mức `BOM` Tính Giá Thành & Phân Hệ Tính Bảng Lương – Thuế/Bảo Hiểm Tham Số Hóa Xuất Phiếu Lương Hàng Loạt!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khép kín toàn bộ bức tranh chi phí từ nguyên vật liệu, nhân công sản xuất đến lãi ròng doanh nghiệp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Đại Đồ Án Học Viện (Ngày 3/15): Dựng Khung Trạm Nhập Liệu `Access Front-End (OmniOffice_Client)` — Kết Nối `DSN-Less Driver 18`, Đăng Nhập `SHA-256`, Phân Quyền `RBAC` Theo Phòng Ban & Trình Auto-Updater Mạng LAN!): Giao diện điều hướng hiện đại, phản hồi dưới 50ms trên mọi màn hình tra cứu; Day 39 (Đại Đồ Án Học Viện (Ngày 4/15): Hoàn Thiện Chu Trình Mua Hàng – Nhập Kho – Quét Tự Động Thư Mục `XML` Hóa Đơn Điện Tử Đầu Vào & Đối Soát 3 Chiều (`PO ↔ GRN ↔ XML` Theo Chuẩn 2025–2026)!): Tự động tô đỏ cảnh báo ngay các dòng hàng lệch đơn giá, số lượng hoặc mã số thuế nhà cung cấp; Day 40 (Đại Đồ Án Học Viện (Ngày 5/15): Hoàn Thiện Chu Trình Bán Hàng – Kiểm Soát Hạn Mức Tín Dụng – Xuất Kho & In Phiếu Xuất/Đề Nghị Thanh Toán Có Đọc Tiền Chữ Việt + Mã `VietQR EMVCo` Động Ngoại Tuyến!): Khách hàng quét mã QR trên phiếu PDF tự điền sẵn chính xác số tiền và mã hóa đơn không sai 1 chữ; Day 41 (Đại Đồ Án Học Viện (Ngày 6/15): Phân Hệ Sổ Quỹ – Ngân Hàng: Nhập Sao Kê Tự Động Gạch Nợ Hóa Đơn Qua Mã `VietQR` & Trợ Lý `AI` Có Cache Gợi Ý Tài Khoản Hạch Toán Cho Các Khoản Chi Phí Lẻ!): Rút ngắn thời gian làm sổ ngân hàng cuối tháng từ 3 ngày xuống còn 10 phút duyệt xác nhận
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Đại Đồ Án Học Viện (Ngày 8/15): Đóng Gói Tiện Ích `OmniOffice_Finance.xlam` Có Thanh `Ribbon` Chuyên Dụng Cho Kế Toán Trưởng (Kiểm Tra Cân Đối Thử, Đẩy Bút Toán Phân Bổ/Khấu Hao Lô Lên SQL & Khóa Sổ Kỳ)! (Kết hợp sự linh hoạt lập bảng tính phân bổ trên Excel với sự chặt chẽ của Sổ cái SQL Server)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ Sản xuất `BOM` và Lương nhân sự tham số hóa trong `OmniOffice_ERP`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ Sản xuất `BOM` và Lương nhân sự tham số hóa trong `OmniOffice_ERP`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khép kín toàn bộ bức tranh chi phí từ nguyên vật liệu, nhân công sản xuất đến lãi ròng doanh ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 7/15): Tích Hợp Phân Hệ Lệnh Sản Xuất Định Mức `BOM` Tính Giá Thành & Phân Hệ Tính Bảng Lương – Thuế/Bảo Hiểm Tham Số Hóa Xuất Phiếu Lương Hàng Loạt!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khép kín toàn bộ bức tranh chi phí từ nguyên vật liệu, nhân công sản xuất đến lãi ròng doanh nghiệp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ Sản xuất `BOM` và Lương nhân sự tham số hóa trong `OmniOffice_ERP`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ Sản xuất `BOM` và Lương nhân sự tham số hóa trong `OmniOffice_ERP`

**Tags:** #off6_modern_officejs_python_ai_erp #day42 #capstone #omnioffice_bom_payroll

---

## Day 43 — Đại Đồ Án Học Viện (Ngày 8/15): Đóng Gói Tiện Ích `OmniOffice_Finance.xlam` Có Thanh `Ribbon` Chuyên Dụng Cho Kế Toán Trưởng (Kiểm Tra Cân Đối Thử, Đẩy Bút Toán Phân Bổ/Khấu Hao Lô Lên SQL & Khóa Sổ Kỳ)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết hợp sự linh hoạt lập bảng tính phân bổ trên Excel với sự chặt chẽ của Sổ cái SQL Server
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Đại Đồ Án Học Viện (Ngày 4/15): Hoàn Thiện Chu Trình Mua Hàng – Nhập Kho – Quét Tự Động Thư Mục `XML` Hóa Đơn Điện Tử Đầu Vào & Đối Soát 3 Chiều (`PO ↔ GRN ↔ XML` Theo Chuẩn 2025–2026)!): Tự động tô đỏ cảnh báo ngay các dòng hàng lệch đơn giá, số lượng hoặc mã số thuế nhà cung cấp; Day 40 (Đại Đồ Án Học Viện (Ngày 5/15): Hoàn Thiện Chu Trình Bán Hàng – Kiểm Soát Hạn Mức Tín Dụng – Xuất Kho & In Phiếu Xuất/Đề Nghị Thanh Toán Có Đọc Tiền Chữ Việt + Mã `VietQR EMVCo` Động Ngoại Tuyến!): Khách hàng quét mã QR trên phiếu PDF tự điền sẵn chính xác số tiền và mã hóa đơn không sai 1 chữ; Day 41 (Đại Đồ Án Học Viện (Ngày 6/15): Phân Hệ Sổ Quỹ – Ngân Hàng: Nhập Sao Kê Tự Động Gạch Nợ Hóa Đơn Qua Mã `VietQR` & Trợ Lý `AI` Có Cache Gợi Ý Tài Khoản Hạch Toán Cho Các Khoản Chi Phí Lẻ!): Rút ngắn thời gian làm sổ ngân hàng cuối tháng từ 3 ngày xuống còn 10 phút duyệt xác nhận; Day 42 (Đại Đồ Án Học Viện (Ngày 7/15): Tích Hợp Phân Hệ Lệnh Sản Xuất Định Mức `BOM` Tính Giá Thành & Phân Hệ Tính Bảng Lương – Thuế/Bảo Hiểm Tham Số Hóa Xuất Phiếu Lương Hàng Loạt!): Khép kín toàn bộ bức tranh chi phí từ nguyên vật liệu, nhân công sản xuất đến lãi ròng doanh nghiệp
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Đại Đồ Án Học Viện (Ngày 9/15): Xây Dựng Mô Hình Phân Tích Trung Tâm `Power Query (100% Query Folding) + Star Schema Power Pivot` Với `30 Thước Đo DAX` (P&L, Bảng CĐKT, YoY, Biên Lãi, Vòng Quay Kho, DSO, Ngân Sách `TREATAS`)! (Một nguồn sự thật duy nhất (`Single Source of Truth`) làm mới toàn bộ báo cáo tài chính & quản trị trong 2 giây)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói tiện ích `OmniOffice_Finance.xlam` 64-bit ký số nội bộ
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói tiện ích `OmniOffice_Finance.xlam` 64-bit ký số nội bộ; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết hợp sự linh hoạt lập bảng tính phân bổ trên Excel với sự chặt chẽ của Sổ cái SQL Server
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 8/15): Đóng Gói Tiện Ích `OmniOffice_Finance.xlam` Có Thanh `Ribbon` Chuyên Dụng Cho Kế Toán Trưởng (Kiểm Tra Cân Đối Thử, Đẩy Bút Toán Phân Bổ/Khấu Hao Lô Lên SQL & Khóa Sổ Kỳ)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp sự linh hoạt lập bảng tính phân bổ trên Excel với sự chặt chẽ của Sổ cái SQL Server
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói tiện ích `OmniOffice_Finance.xlam` 64-bit ký số nội bộ
- Sản phẩm đầu ra tự kiểm chứng: Gói tiện ích `OmniOffice_Finance.xlam` 64-bit ký số nội bộ

**Tags:** #off6_modern_officejs_python_ai_erp #day43 #capstone #omnioffice_ribbon_addin

---

## Day 44 — Đại Đồ Án Học Viện (Ngày 9/15): Xây Dựng Mô Hình Phân Tích Trung Tâm `Power Query (100% Query Folding) + Star Schema Power Pivot` Với `30 Thước Đo DAX` (P&L, Bảng CĐKT, YoY, Biên Lãi, Vòng Quay Kho, DSO, Ngân Sách `TREATAS`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Một nguồn sự thật duy nhất (`Single Source of Truth`) làm mới toàn bộ báo cáo tài chính & quản trị trong 2 giây
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Đại Đồ Án Học Viện (Ngày 5/15): Hoàn Thiện Chu Trình Bán Hàng – Kiểm Soát Hạn Mức Tín Dụng – Xuất Kho & In Phiếu Xuất/Đề Nghị Thanh Toán Có Đọc Tiền Chữ Việt + Mã `VietQR EMVCo` Động Ngoại Tuyến!): Khách hàng quét mã QR trên phiếu PDF tự điền sẵn chính xác số tiền và mã hóa đơn không sai 1 chữ; Day 41 (Đại Đồ Án Học Viện (Ngày 6/15): Phân Hệ Sổ Quỹ – Ngân Hàng: Nhập Sao Kê Tự Động Gạch Nợ Hóa Đơn Qua Mã `VietQR` & Trợ Lý `AI` Có Cache Gợi Ý Tài Khoản Hạch Toán Cho Các Khoản Chi Phí Lẻ!): Rút ngắn thời gian làm sổ ngân hàng cuối tháng từ 3 ngày xuống còn 10 phút duyệt xác nhận; Day 42 (Đại Đồ Án Học Viện (Ngày 7/15): Tích Hợp Phân Hệ Lệnh Sản Xuất Định Mức `BOM` Tính Giá Thành & Phân Hệ Tính Bảng Lương – Thuế/Bảo Hiểm Tham Số Hóa Xuất Phiếu Lương Hàng Loạt!): Khép kín toàn bộ bức tranh chi phí từ nguyên vật liệu, nhân công sản xuất đến lãi ròng doanh nghiệp; Day 43 (Đại Đồ Án Học Viện (Ngày 8/15): Đóng Gói Tiện Ích `OmniOffice_Finance.xlam` Có Thanh `Ribbon` Chuyên Dụng Cho Kế Toán Trưởng (Kiểm Tra Cân Đối Thử, Đẩy Bút Toán Phân Bổ/Khấu Hao Lô Lên SQL & Khóa Sổ Kỳ)!): Kết hợp sự linh hoạt lập bảng tính phân bổ trên Excel với sự chặt chẽ của Sổ cái SQL Server
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Đại Đồ Án Học Viện (Ngày 10/15): Xây Dựng Mô Hình Hoạch Định Tài Chính Động Bằng `Excel 365 LET / LAMBDA / SCAN` (Dự Báo Dòng Tiền `13 Tuần` & Phân Tích Độ Nhạy Kịch Bản Tỷ Giá/Giá Vốn/Doanh Số)! (Thay đổi con trượt giả định tăng giá nguyên liệu 8% lập tức thấy tác động lên dòng tiền và điểm hòa vốn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình phân tích dữ liệu doanh nghiệp `OmniOffice_BI_StarModel.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình phân tích dữ liệu doanh nghiệp `OmniOffice_BI_StarModel.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Một nguồn sự thật duy nhất (`Single Source of Truth`) làm mới toàn bộ báo cáo tài chính & quản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 9/15): Xây Dựng Mô Hình Phân Tích Trung Tâm `Power Query (100% Query Folding) + Star Schema Power Pivot` Với `30 Thước Đo DAX` (P&L, Bảng CĐKT, YoY, Biên Lãi, Vòng Quay Kho, DSO, Ngân Sách `TREATAS`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Một nguồn sự thật duy nhất (`Single Source of Truth`) làm mới toàn bộ báo cáo tài chính & quản trị trong 2 giây
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình phân tích dữ liệu doanh nghiệp `OmniOffice_BI_StarModel.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình phân tích dữ liệu doanh nghiệp `OmniOffice_BI_StarModel.xlsx`

**Tags:** #off6_modern_officejs_python_ai_erp #day44 #capstone #omnioffice_star_dax_30

---

## Day 45 — Đại Đồ Án Học Viện (Ngày 10/15): Xây Dựng Mô Hình Hoạch Định Tài Chính Động Bằng `Excel 365 LET / LAMBDA / SCAN` (Dự Báo Dòng Tiền `13 Tuần` & Phân Tích Độ Nhạy Kịch Bản Tỷ Giá/Giá Vốn/Doanh Số)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay đổi con trượt giả định tăng giá nguyên liệu 8% lập tức thấy tác động lên dòng tiền và điểm hòa vốn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Đại Đồ Án Học Viện (Ngày 6/15): Phân Hệ Sổ Quỹ – Ngân Hàng: Nhập Sao Kê Tự Động Gạch Nợ Hóa Đơn Qua Mã `VietQR` & Trợ Lý `AI` Có Cache Gợi Ý Tài Khoản Hạch Toán Cho Các Khoản Chi Phí Lẻ!): Rút ngắn thời gian làm sổ ngân hàng cuối tháng từ 3 ngày xuống còn 10 phút duyệt xác nhận; Day 42 (Đại Đồ Án Học Viện (Ngày 7/15): Tích Hợp Phân Hệ Lệnh Sản Xuất Định Mức `BOM` Tính Giá Thành & Phân Hệ Tính Bảng Lương – Thuế/Bảo Hiểm Tham Số Hóa Xuất Phiếu Lương Hàng Loạt!): Khép kín toàn bộ bức tranh chi phí từ nguyên vật liệu, nhân công sản xuất đến lãi ròng doanh nghiệp; Day 43 (Đại Đồ Án Học Viện (Ngày 8/15): Đóng Gói Tiện Ích `OmniOffice_Finance.xlam` Có Thanh `Ribbon` Chuyên Dụng Cho Kế Toán Trưởng (Kiểm Tra Cân Đối Thử, Đẩy Bút Toán Phân Bổ/Khấu Hao Lô Lên SQL & Khóa Sổ Kỳ)!): Kết hợp sự linh hoạt lập bảng tính phân bổ trên Excel với sự chặt chẽ của Sổ cái SQL Server; Day 44 (Đại Đồ Án Học Viện (Ngày 9/15): Xây Dựng Mô Hình Phân Tích Trung Tâm `Power Query (100% Query Folding) + Star Schema Power Pivot` Với `30 Thước Đo DAX` (P&L, Bảng CĐKT, YoY, Biên Lãi, Vòng Quay Kho, DSO, Ngân Sách `TREATAS`)!): Một nguồn sự thật duy nhất (`Single Source of Truth`) làm mới toàn bộ báo cáo tài chính & quản trị t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Đại Đồ Án Học Viện (Ngày 11/15): Tích Hợp Động Cơ `Python (Polars / Statsmodels / XlsxWriter)` Qua Cầu Nối Nút Bấm: Phân Loại Tồn Kho `ABC/XYZ`, Dự Báo Đặt Hàng Lại `ROP` & Xuất Bộ Sổ Quản Trị Định Dạng Sẵn! (Kết hợp thuật toán dự báo thống kê của Python mượt mà ngay trong quy trình mua hàng hàng tuần)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình hoạch định tài chính & dòng tiền động `OmniOffice_FPA_Simulator.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình hoạch định tài chính & dòng tiền động `OmniOffice_FPA_Simulator.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay đổi con trượt giả định tăng giá nguyên liệu 8% lập tức thấy tác động lên dòng tiền và điểm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 10/15): Xây Dựng Mô Hình Hoạch Định Tài Chính Động Bằng `Excel 365 LET / LAMBDA / SCAN` (Dự Báo Dòng Tiền `13 Tuần` & Phân Tích Độ Nhạy Kịch Bản Tỷ Giá/Giá Vốn/Doanh Số)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay đổi con trượt giả định tăng giá nguyên liệu 8% lập tức thấy tác động lên dòng tiền và điểm hòa vốn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình hoạch định tài chính & dòng tiền động `OmniOffice_FPA_Simulator.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình hoạch định tài chính & dòng tiền động `OmniOffice_FPA_Simulator.xlsx`

**Tags:** #off6_modern_officejs_python_ai_erp #day45 #capstone #omnioffice_lambda_fpa

---

## Day 46 — Đại Đồ Án Học Viện (Ngày 11/15): Tích Hợp Động Cơ `Python (Polars / Statsmodels / XlsxWriter)` Qua Cầu Nối Nút Bấm: Phân Loại Tồn Kho `ABC/XYZ`, Dự Báo Đặt Hàng Lại `ROP` & Xuất Bộ Sổ Quản Trị Định Dạng Sẵn!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết hợp thuật toán dự báo thống kê của Python mượt mà ngay trong quy trình mua hàng hàng tuần
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Đại Đồ Án Học Viện (Ngày 7/15): Tích Hợp Phân Hệ Lệnh Sản Xuất Định Mức `BOM` Tính Giá Thành & Phân Hệ Tính Bảng Lương – Thuế/Bảo Hiểm Tham Số Hóa Xuất Phiếu Lương Hàng Loạt!): Khép kín toàn bộ bức tranh chi phí từ nguyên vật liệu, nhân công sản xuất đến lãi ròng doanh nghiệp; Day 43 (Đại Đồ Án Học Viện (Ngày 8/15): Đóng Gói Tiện Ích `OmniOffice_Finance.xlam` Có Thanh `Ribbon` Chuyên Dụng Cho Kế Toán Trưởng (Kiểm Tra Cân Đối Thử, Đẩy Bút Toán Phân Bổ/Khấu Hao Lô Lên SQL & Khóa Sổ Kỳ)!): Kết hợp sự linh hoạt lập bảng tính phân bổ trên Excel với sự chặt chẽ của Sổ cái SQL Server; Day 44 (Đại Đồ Án Học Viện (Ngày 9/15): Xây Dựng Mô Hình Phân Tích Trung Tâm `Power Query (100% Query Folding) + Star Schema Power Pivot` Với `30 Thước Đo DAX` (P&L, Bảng CĐKT, YoY, Biên Lãi, Vòng Quay Kho, DSO, Ngân Sách `TREATAS`)!): Một nguồn sự thật duy nhất (`Single Source of Truth`) làm mới toàn bộ báo cáo tài chính & quản trị t; Day 45 (Đại Đồ Án Học Viện (Ngày 10/15): Xây Dựng Mô Hình Hoạch Định Tài Chính Động Bằng `Excel 365 LET / LAMBDA / SCAN` (Dự Báo Dòng Tiền `13 Tuần` & Phân Tích Độ Nhạy Kịch Bản Tỷ Giá/Giá Vốn/Doanh Số)!): Thay đổi con trượt giả định tăng giá nguyên liệu 8% lập tức thấy tác động lên dòng tiền và điểm hòa 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Đại Đồ Án Học Viện (Ngày 12/15): Thiết Lập Luồng Đám Mây `Office Scripts + Power Automate` Chạy Tự Động Mỗi Sáng Chụp Ảnh Biểu Đồ Doanh Thu – Tiền Mặt – Nợ Quá Hạn Gửi Báo Cáo Nhanh Cho Ban Giám Đốc! (Lãnh đạo đi công tác nước ngoài mở điện thoại lúc 7h00 sáng thấy ngay bức tranh sức khỏe công ty cập nhật mới nhất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tối ưu hóa tồn kho và dự báo bằng Python `OmniOffice_ERP/06_python_analytics/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tối ưu hóa tồn kho và dự báo bằng Python `OmniOffice_ERP/06_python_analytics/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết hợp thuật toán dự báo thống kê của Python mượt mà ngay trong quy trình mua hàng hàng tuần
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 11/15): Tích Hợp Động Cơ `Python (Polars / Statsmodels / XlsxWriter)` Qua Cầu Nối Nút Bấm: Phân Loại Tồn Kho `ABC/XYZ`, Dự Báo Đặt Hàng Lại `ROP` & Xuất Bộ Sổ Quản Trị Định Dạng Sẵn!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp thuật toán dự báo thống kê của Python mượt mà ngay trong quy trình mua hàng hàng tuần
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tối ưu hóa tồn kho và dự báo bằng Python `OmniOffice_ERP/06_python_analytics/`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tối ưu hóa tồn kho và dự báo bằng Python `OmniOffice_ERP/06_python_analytics/`

**Tags:** #off6_modern_officejs_python_ai_erp #day46 #capstone #omnioffice_python_rop

---

## Day 47 — Đại Đồ Án Học Viện (Ngày 12/15): Thiết Lập Luồng Đám Mây `Office Scripts + Power Automate` Chạy Tự Động Mỗi Sáng Chụp Ảnh Biểu Đồ Doanh Thu – Tiền Mặt – Nợ Quá Hạn Gửi Báo Cáo Nhanh Cho Ban Giám Đốc!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lãnh đạo đi công tác nước ngoài mở điện thoại lúc 7h00 sáng thấy ngay bức tranh sức khỏe công ty cập nhật mới nhất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 43 (Đại Đồ Án Học Viện (Ngày 8/15): Đóng Gói Tiện Ích `OmniOffice_Finance.xlam` Có Thanh `Ribbon` Chuyên Dụng Cho Kế Toán Trưởng (Kiểm Tra Cân Đối Thử, Đẩy Bút Toán Phân Bổ/Khấu Hao Lô Lên SQL & Khóa Sổ Kỳ)!): Kết hợp sự linh hoạt lập bảng tính phân bổ trên Excel với sự chặt chẽ của Sổ cái SQL Server; Day 44 (Đại Đồ Án Học Viện (Ngày 9/15): Xây Dựng Mô Hình Phân Tích Trung Tâm `Power Query (100% Query Folding) + Star Schema Power Pivot` Với `30 Thước Đo DAX` (P&L, Bảng CĐKT, YoY, Biên Lãi, Vòng Quay Kho, DSO, Ngân Sách `TREATAS`)!): Một nguồn sự thật duy nhất (`Single Source of Truth`) làm mới toàn bộ báo cáo tài chính & quản trị t; Day 45 (Đại Đồ Án Học Viện (Ngày 10/15): Xây Dựng Mô Hình Hoạch Định Tài Chính Động Bằng `Excel 365 LET / LAMBDA / SCAN` (Dự Báo Dòng Tiền `13 Tuần` & Phân Tích Độ Nhạy Kịch Bản Tỷ Giá/Giá Vốn/Doanh Số)!): Thay đổi con trượt giả định tăng giá nguyên liệu 8% lập tức thấy tác động lên dòng tiền và điểm hòa ; Day 46 (Đại Đồ Án Học Viện (Ngày 11/15): Tích Hợp Động Cơ `Python (Polars / Statsmodels / XlsxWriter)` Qua Cầu Nối Nút Bấm: Phân Loại Tồn Kho `ABC/XYZ`, Dự Báo Đặt Hàng Lại `ROP` & Xuất Bộ Sổ Quản Trị Định Dạng Sẵn!): Kết hợp thuật toán dự báo thống kê của Python mượt mà ngay trong quy trình mua hàng hàng tuần
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Đại Đồ Án Học Viện (Ngày 13/15): Thiết Kế Màn Hình Điều Hành Đỉnh Cao `CEO Cockpit Dashboard` (Tuân Thủ Chuẩn Trực Quan `IBCS` Rõ Ràng, Không Màu Mè Rối Mắt) & Nút Xuất `1-Click Board Pack PDF`! (Gom trọn báo cáo Kết quả kinh doanh, Lưu chuyển tiền tệ, Tồn kho và Công nợ ra 1 tệp PDF họp giao ban chỉ trong 5 giây)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản `.osts` và cấu hình luồng báo cáo đám mây tự động `OmniOffice_ERP/07_cloud_digest/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản `.osts` và cấu hình luồng báo cáo đám mây tự động `OmniOffice_ERP/07_cloud_digest/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lãnh đạo đi công tác nước ngoài mở điện thoại lúc 7h00 sáng thấy ngay bức tranh sức khỏe công t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 12/15): Thiết Lập Luồng Đám Mây `Office Scripts + Power Automate` Chạy Tự Động Mỗi Sáng Chụp Ảnh Biểu Đồ Doanh Thu – Tiền Mặt – Nợ Quá Hạn Gửi Báo Cáo Nhanh Cho Ban Giám Đốc!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lãnh đạo đi công tác nước ngoài mở điện thoại lúc 7h00 sáng thấy ngay bức tranh sức khỏe công ty cập nhật mới nhất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản `.osts` và cấu hình luồng báo cáo đám mây tự động `OmniOffice_ERP/07_cloud_digest/`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản `.osts` và cấu hình luồng báo cáo đám mây tự động `OmniOffice_ERP/07_cloud_digest/`

**Tags:** #off6_modern_officejs_python_ai_erp #day47 #capstone #omnioffice_cloud_morning

---

## Day 48 — Đại Đồ Án Học Viện (Ngày 13/15): Thiết Kế Màn Hình Điều Hành Đỉnh Cao `CEO Cockpit Dashboard` (Tuân Thủ Chuẩn Trực Quan `IBCS` Rõ Ràng, Không Màu Mè Rối Mắt) & Nút Xuất `1-Click Board Pack PDF`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gom trọn báo cáo Kết quả kinh doanh, Lưu chuyển tiền tệ, Tồn kho và Công nợ ra 1 tệp PDF họp giao ban chỉ trong 5 giây
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 44 (Đại Đồ Án Học Viện (Ngày 9/15): Xây Dựng Mô Hình Phân Tích Trung Tâm `Power Query (100% Query Folding) + Star Schema Power Pivot` Với `30 Thước Đo DAX` (P&L, Bảng CĐKT, YoY, Biên Lãi, Vòng Quay Kho, DSO, Ngân Sách `TREATAS`)!): Một nguồn sự thật duy nhất (`Single Source of Truth`) làm mới toàn bộ báo cáo tài chính & quản trị t; Day 45 (Đại Đồ Án Học Viện (Ngày 10/15): Xây Dựng Mô Hình Hoạch Định Tài Chính Động Bằng `Excel 365 LET / LAMBDA / SCAN` (Dự Báo Dòng Tiền `13 Tuần` & Phân Tích Độ Nhạy Kịch Bản Tỷ Giá/Giá Vốn/Doanh Số)!): Thay đổi con trượt giả định tăng giá nguyên liệu 8% lập tức thấy tác động lên dòng tiền và điểm hòa ; Day 46 (Đại Đồ Án Học Viện (Ngày 11/15): Tích Hợp Động Cơ `Python (Polars / Statsmodels / XlsxWriter)` Qua Cầu Nối Nút Bấm: Phân Loại Tồn Kho `ABC/XYZ`, Dự Báo Đặt Hàng Lại `ROP` & Xuất Bộ Sổ Quản Trị Định Dạng Sẵn!): Kết hợp thuật toán dự báo thống kê của Python mượt mà ngay trong quy trình mua hàng hàng tuần; Day 47 (Đại Đồ Án Học Viện (Ngày 12/15): Thiết Lập Luồng Đám Mây `Office Scripts + Power Automate` Chạy Tự Động Mỗi Sáng Chụp Ảnh Biểu Đồ Doanh Thu – Tiền Mặt – Nợ Quá Hạn Gửi Báo Cáo Nhanh Cho Ban Giám Đốc!): Lãnh đạo đi công tác nước ngoài mở điện thoại lúc 7h00 sáng thấy ngay bức tranh sức khỏe công ty cập
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Đại Đồ Án Học Viện (Ngày 14/15): Kiểm Thử Tổng Lực Trên `1 Triệu Dòng` Bút Toán, Chạy Bot Kiểm Toán `20 Quy Tắc Cân Đối (Sai Lệch = 0 Đồng!)`, Kiểm Thử Đa Máy Trạm & Diễn Tập Phục Hồi Thảm Họa `PITR`! (Chứng minh toàn hệ thống đạt độ tin cậy, tốc độ và bảo mật sẵn sàng triển khai thực tế tại doanh nghiệp)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Buồng lái điều hành tổng hợp `OmniOffice_CEO_Cockpit.xlsm`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Buồng lái điều hành tổng hợp `OmniOffice_CEO_Cockpit.xlsm`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gom trọn báo cáo Kết quả kinh doanh, Lưu chuyển tiền tệ, Tồn kho và Công nợ ra 1 tệp PDF họp gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 13/15): Thiết Kế Màn Hình Điều Hành Đỉnh Cao `CEO Cockpit Dashboard` (Tuân Thủ Chuẩn Trực Quan `IBCS` Rõ Ràng, Không Màu Mè Rối Mắt) & Nút Xuất `1-Click Board Pack PDF`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gom trọn báo cáo Kết quả kinh doanh, Lưu chuyển tiền tệ, Tồn kho và Công nợ ra 1 tệp PDF họp giao ban chỉ trong 5 giây
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Buồng lái điều hành tổng hợp `OmniOffice_CEO_Cockpit.xlsm`
- Sản phẩm đầu ra tự kiểm chứng: Buồng lái điều hành tổng hợp `OmniOffice_CEO_Cockpit.xlsm`

**Tags:** #off6_modern_officejs_python_ai_erp #day48 #capstone #omnioffice_ibcs_cockpit

---

## Day 49 — Đại Đồ Án Học Viện (Ngày 14/15): Kiểm Thử Tổng Lực Trên `1 Triệu Dòng` Bút Toán, Chạy Bot Kiểm Toán `20 Quy Tắc Cân Đối (Sai Lệch = 0 Đồng!)`, Kiểm Thử Đa Máy Trạm & Diễn Tập Phục Hồi Thảm Họa `PITR`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh toàn hệ thống đạt độ tin cậy, tốc độ và bảo mật sẵn sàng triển khai thực tế tại doanh nghiệp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 45 (Đại Đồ Án Học Viện (Ngày 10/15): Xây Dựng Mô Hình Hoạch Định Tài Chính Động Bằng `Excel 365 LET / LAMBDA / SCAN` (Dự Báo Dòng Tiền `13 Tuần` & Phân Tích Độ Nhạy Kịch Bản Tỷ Giá/Giá Vốn/Doanh Số)!): Thay đổi con trượt giả định tăng giá nguyên liệu 8% lập tức thấy tác động lên dòng tiền và điểm hòa ; Day 46 (Đại Đồ Án Học Viện (Ngày 11/15): Tích Hợp Động Cơ `Python (Polars / Statsmodels / XlsxWriter)` Qua Cầu Nối Nút Bấm: Phân Loại Tồn Kho `ABC/XYZ`, Dự Báo Đặt Hàng Lại `ROP` & Xuất Bộ Sổ Quản Trị Định Dạng Sẵn!): Kết hợp thuật toán dự báo thống kê của Python mượt mà ngay trong quy trình mua hàng hàng tuần; Day 47 (Đại Đồ Án Học Viện (Ngày 12/15): Thiết Lập Luồng Đám Mây `Office Scripts + Power Automate` Chạy Tự Động Mỗi Sáng Chụp Ảnh Biểu Đồ Doanh Thu – Tiền Mặt – Nợ Quá Hạn Gửi Báo Cáo Nhanh Cho Ban Giám Đốc!): Lãnh đạo đi công tác nước ngoài mở điện thoại lúc 7h00 sáng thấy ngay bức tranh sức khỏe công ty cập; Day 48 (Đại Đồ Án Học Viện (Ngày 13/15): Thiết Kế Màn Hình Điều Hành Đỉnh Cao `CEO Cockpit Dashboard` (Tuân Thủ Chuẩn Trực Quan `IBCS` Rõ Ràng, Không Màu Mè Rối Mắt) & Nút Xuất `1-Click Board Pack PDF`!): Gom trọn báo cáo Kết quả kinh doanh, Lưu chuyển tiền tệ, Tồn kho và Công nợ ra 1 tệp PDF họp giao ba
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Đại Đồ Án Học Viện (Ngày 15/15): Lễ Tốt Nghiệp & Đóng Gói Trọn Bộ `Học Viện Tự Động Hóa Office, Power Query/BI, Excel VBA, Access/SQL & Python ERP V6`! (Hoàn tất trọn vẹn bộ giải pháp chuyển đổi số doanh nghiệp toàn diện, thực tiễn và tiết kiệm chi phí nhất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biên bản kiểm toán cân đối sổ sách, đo tải 1 triệu dòng và diễn tập `PITR`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biên bản kiểm toán cân đối sổ sách, đo tải 1 triệu dòng và diễn tập `PITR`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh toàn hệ thống đạt độ tin cậy, tốc độ và bảo mật sẵn sàng triển khai thực tế tại doan
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 14/15): Kiểm Thử Tổng Lực Trên `1 Triệu Dòng` Bút Toán, Chạy Bot Kiểm Toán `20 Quy Tắc Cân Đối (Sai Lệch = 0 Đồng!)`, Kiểm Thử Đa Máy Trạm & Diễn Tập Phục Hồi Thảm Họa `PITR`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh toàn hệ thống đạt độ tin cậy, tốc độ và bảo mật sẵn sàng triển khai thực tế tại doanh nghiệp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biên bản kiểm toán cân đối sổ sách, đo tải 1 triệu dòng và diễn tập `PITR`
- Sản phẩm đầu ra tự kiểm chứng: Biên bản kiểm toán cân đối sổ sách, đo tải 1 triệu dòng và diễn tập `PITR`

**Tags:** #off6_modern_officejs_python_ai_erp #day49 #capstone #omnioffice_zero_diff_pass

---

## Day 50 — Đại Đồ Án Học Viện (Ngày 15/15): Lễ Tốt Nghiệp & Đóng Gói Trọn Bộ `Học Viện Tự Động Hóa Office, Power Query/BI, Excel VBA, Access/SQL & Python ERP V6`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 6: Office Scripts, Python in Excel/Polars, Office.js Add-ins, AI/VietQR/XML Hóa Đơn & Đại Đồ Án OmniOffice Mini-ERP | Chương: Chương 2: Phát Triển `Office.js` Web Add-ins, Trợ Lý `AI / Local LLM` Bảo Mật, Chuẩn `VietQR EMVCo`, Bóc Tách `XML` Hóa Đơn Điện Tử & Đại Đồ Án `OmniOffice Mini-ERP` (37 ngày) | Unit: Phòng Tích Hợp Nghiệp Vụ Liên Phân Hệ Doanh Nghiệp (Kế toán kép 2 vế, Giá thành FIFO, Bảng lương Bảo hiểm/Thuế, Dòng tiền 13 tuần — 13 Ngày) & Đại Đồ Án Tổng Capstone Toàn Học Viện: Hệ Thống OmniOffice Mini-ERP & BI (15 Ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn tất trọn vẹn bộ giải pháp chuyển đổi số doanh nghiệp toàn diện, thực tiễn và tiết kiệm chi phí nhất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Đại Đồ Án Học Viện (Ngày 11/15): Tích Hợp Động Cơ `Python (Polars / Statsmodels / XlsxWriter)` Qua Cầu Nối Nút Bấm: Phân Loại Tồn Kho `ABC/XYZ`, Dự Báo Đặt Hàng Lại `ROP` & Xuất Bộ Sổ Quản Trị Định Dạng Sẵn!): Kết hợp thuật toán dự báo thống kê của Python mượt mà ngay trong quy trình mua hàng hàng tuần; Day 47 (Đại Đồ Án Học Viện (Ngày 12/15): Thiết Lập Luồng Đám Mây `Office Scripts + Power Automate` Chạy Tự Động Mỗi Sáng Chụp Ảnh Biểu Đồ Doanh Thu – Tiền Mặt – Nợ Quá Hạn Gửi Báo Cáo Nhanh Cho Ban Giám Đốc!): Lãnh đạo đi công tác nước ngoài mở điện thoại lúc 7h00 sáng thấy ngay bức tranh sức khỏe công ty cập; Day 48 (Đại Đồ Án Học Viện (Ngày 13/15): Thiết Kế Màn Hình Điều Hành Đỉnh Cao `CEO Cockpit Dashboard` (Tuân Thủ Chuẩn Trực Quan `IBCS` Rõ Ràng, Không Màu Mè Rối Mắt) & Nút Xuất `1-Click Board Pack PDF`!): Gom trọn báo cáo Kết quả kinh doanh, Lưu chuyển tiền tệ, Tồn kho và Công nợ ra 1 tệp PDF họp giao ba; Day 49 (Đại Đồ Án Học Viện (Ngày 14/15): Kiểm Thử Tổng Lực Trên `1 Triệu Dòng` Bút Toán, Chạy Bot Kiểm Toán `20 Quy Tắc Cân Đối (Sai Lệch = 0 Đồng!)`, Kiểm Thử Đa Máy Trạm & Diễn Tập Phục Hồi Thảm Họa `PITR`!): Chứng minh toàn hệ thống đạt độ tin cậy, tốc độ và bảo mật sẵn sàng triển khai thực tế tại doanh ngh
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ấn bản Phát hành Toàn Học viện `OmniOffice Enterprise Suite v1.0` kèm Cẩm nang Vận hành
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ấn bản Phát hành Toàn Học viện `OmniOffice Enterprise Suite v1.0` kèm Cẩm nang Vận hành; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn tất trọn vẹn bộ giải pháp chuyển đổi số doanh nghiệp toàn diện, thực tiễn và tiết kiệm chi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Học Viện (Ngày 15/15): Lễ Tốt Nghiệp & Đóng Gói Trọn Bộ `Học Viện Tự Động Hóa Office, Power Query/BI, Excel VBA, Access/SQL & Python ERP V6`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn tất trọn vẹn bộ giải pháp chuyển đổi số doanh nghiệp toàn diện, thực tiễn và tiết kiệm chi phí nhất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ấn bản Phát hành Toàn Học viện `OmniOffice Enterprise Suite v1.0` kèm Cẩm nang Vận hành
- Sản phẩm đầu ra tự kiểm chứng: Ấn bản Phát hành Toàn Học viện `OmniOffice Enterprise Suite v1.0` kèm Cẩm nang Vận hành

**Tags:** #off6_modern_officejs_python_ai_erp #day50 #capstone #office_academy_graduation

---
