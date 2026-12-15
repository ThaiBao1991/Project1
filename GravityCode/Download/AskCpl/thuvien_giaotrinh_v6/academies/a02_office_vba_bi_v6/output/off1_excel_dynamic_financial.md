# Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp

> **Mã khóa:** `off1_excel_dynamic_financial` · **Tổng số ngày:** 50 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** Không (bắt đầu từ con số 0)
> **Mục tiêu:** Đi từ con số 0 tuyệt đối đến làm chủ trọn vẹn Excel 365 hiện đại ở đẳng cấp Chuyên gia Phân tích Tài chính (FP&A): thiết kế sổ tính 3 tầng chuẩn kiểm toán, `Excel Structured Table`, bộ hàm chuỗi – ngày làm việc (`TEXTSPLIT`, `WORKDAY.INTL`), tra cứu đa chiều `XLOOKUP` & `INDEX/XMATCH`, cuộc cách mạng mảng động (`FILTER`, `UNIQUE`, `VSTACK`, `LET`, `LAMBDA`, `BYROW`, `SCAN`, `REDUCE`, `PIVOTBY`), `Data Validation`, `Conditional Formatting`, `PivotTable` Dashboard, và xây dựng Mô hình 3 Báo cáo Tài chính – Dòng tiền chuẩn TT200/IFRS 2025–2026.

> **Lưu ý môi trường / an toàn:** Chạy mượt trên mọi máy tính cá nhân cài đặt Microsoft Excel 2021 / Microsoft 365 (hoặc Excel for the Web miễn phí cho hàm mảng động).

# Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại

## Day 1 — Kiến Trúc Sổ Tính Chuyên Nghiệp Ba Tầng (`Input` Nhập Liệu – `Engine` Tính Toán – `Output` Báo Cáo) & Quy Chuẩn Màu Sắc Phố Wall
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Kiến trúc sổ tính 3 lớp (Input – Calculation – Output), Kiểu dữ liệu thô vs NumberFormat, Tham chiếu $/F4 & Excel Structured Table (Ctrl+T) | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy ước chữ xanh dương cho số nhập tay, chữ đen cho công thức nội trang và chữ xanh lá cho liên kết xuyên trang tính.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Bản Chất Năm Kiểu Dữ Liệu Hạt Nhân Trong `Excel` & Nghệ Thuật Định Dạng Hiển Thị Bốn Ngăn (`Custom NumberFormat`) Không Làm Đổi Giá Trị Số (Phân biệt triệt để con số thực dưới lớp mặt nạ hiển thị tiền tệ triệu đồng, phần trăm tăng trưởng và dấu gạch ngang cho )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ tính mẫu phân tầng chuẩn kiểm toán `clean_workbook_blueprint.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ tính mẫu phân tầng chuẩn kiểm toán `clean_workbook_blueprint.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy ước chữ xanh dương cho số nhập tay, chữ đen cho công thức nội trang và chữ xanh l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Sổ Tính Chuyên Nghiệp Ba Tầng (`Input` Nhập Liệu – `Engine` Tính Toán – `Output` Báo Cáo) & Quy Chuẩn Màu Sắc Phố Wall
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy ước chữ xanh dương cho số nhập tay, chữ đen cho công thức nội trang và chữ xanh lá cho liên kết xuyên trang tính.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ tính mẫu phân tầng chuẩn kiểm toán `clean_workbook_blueprint.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Sổ tính mẫu phân tầng chuẩn kiểm toán `clean_workbook_blueprint.xlsx`

**Tags:** #off1_excel_dynamic_financial #day1 #workbook_architecture #color_coding_standard #spreadsheet_hygiene

---

## Day 2 — Bản Chất Năm Kiểu Dữ Liệu Hạt Nhân Trong `Excel` & Nghệ Thuật Định Dạng Hiển Thị Bốn Ngăn (`Custom NumberFormat`) Không Làm Đổi Giá Trị Số
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Kiến trúc sổ tính 3 lớp (Input – Calculation – Output), Kiểu dữ liệu thô vs NumberFormat, Tham chiếu $/F4 & Excel Structured Table (Ctrl+T) | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt triệt để con số thực dưới lớp mặt nạ hiển thị tiền tệ triệu đồng, phần trăm tăng trưởng và dấu gạch ngang cho số 0.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc Sổ Tính Chuyên Nghiệp Ba Tầng (`Input` Nhập Liệu – `Engine` Tính Toán – `Output` Báo Cáo) & Quy Chuẩn Màu Sắc Phố Wall): Thiết lập quy ước chữ xanh dương cho số nhập tay, chữ đen cho công thức nội trang và chữ xanh lá cho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Hệ Phím Tắt Điều Hướng & Thao Tác Tốc Độ Cao Không Dùng Chuột (`Ctrl+Arrow`, `Ctrl+Shift+L`, `Alt+E+S`, `Ctrl+Enter`, F5 Special) (Quét chọn hàng vạn dòng, điền đồng loạt công thức cho các ô trống và dán chỉ giá trị hoặc chỉ công thức trong tích tắc.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng định dạng số liệu tài chính bốn ngăn `executive_number_formats.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng định dạng số liệu tài chính bốn ngăn `executive_number_formats.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt triệt để con số thực dưới lớp mặt nạ hiển thị tiền tệ triệu đồng, phần trăm tăng trưở
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bản Chất Năm Kiểu Dữ Liệu Hạt Nhân Trong `Excel` & Nghệ Thuật Định Dạng Hiển Thị Bốn Ngăn (`Custom NumberFormat`) Không Làm Đổi Giá Trị Số
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt triệt để con số thực dưới lớp mặt nạ hiển thị tiền tệ triệu đồng, phần trăm tăng trưởng và dấu gạch ngang cho số 0.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng định dạng số liệu tài chính bốn ngăn `executive_number_formats.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng định dạng số liệu tài chính bốn ngăn `executive_number_formats.xlsx`

**Tags:** #off1_excel_dynamic_financial #day2 #custom_number_format #excel_data_types #numeric_vs_text

---

## Day 3 — Hệ Phím Tắt Điều Hướng & Thao Tác Tốc Độ Cao Không Dùng Chuột (`Ctrl+Arrow`, `Ctrl+Shift+L`, `Alt+E+S`, `Ctrl+Enter`, F5 Special)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Kiến trúc sổ tính 3 lớp (Input – Calculation – Output), Kiểu dữ liệu thô vs NumberFormat, Tham chiếu $/F4 & Excel Structured Table (Ctrl+T) | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quét chọn hàng vạn dòng, điền đồng loạt công thức cho các ô trống và dán chỉ giá trị hoặc chỉ công thức trong tích tắc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc Sổ Tính Chuyên Nghiệp Ba Tầng (`Input` Nhập Liệu – `Engine` Tính Toán – `Output` Báo Cáo) & Quy Chuẩn Màu Sắc Phố Wall): Thiết lập quy ước chữ xanh dương cho số nhập tay, chữ đen cho công thức nội trang và chữ xanh lá cho; Day 2 (Bản Chất Năm Kiểu Dữ Liệu Hạt Nhân Trong `Excel` & Nghệ Thuật Định Dạng Hiển Thị Bốn Ngăn (`Custom NumberFormat`) Không Làm Đổi Giá Trị Số): Phân biệt triệt để con số thực dưới lớp mặt nạ hiển thị tiền tệ triệu đồng, phần trăm tăng trưởng và
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Làm Chủ Tọa Độ Tham Chiếu Tương Đối, Tuyệt Đối & Hỗn Hợp (`A1`, `$A$1`, `$A1`, `A$1`) Trên Bảng Tính Hai Chiều (Viết duy nhất một công thức ở góc trên bên trái rồi kéo phủ toàn bộ ma trận chiết khấu 12 tháng × 10 nhóm hàng không sai)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài luyện thao tác tốc độ trên bảng sổ nhật ký 10.000 dòng `speed_navigation_drill.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài luyện thao tác tốc độ trên bảng sổ nhật ký 10.000 dòng `speed_navigation_drill.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quét chọn hàng vạn dòng, điền đồng loạt công thức cho các ô trống và dán chỉ giá trị hoặc chỉ c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Phím Tắt Điều Hướng & Thao Tác Tốc Độ Cao Không Dùng Chuột (`Ctrl+Arrow`, `Ctrl+Shift+L`, `Alt+E+S`, `Ctrl+Enter`, F5 Special)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quét chọn hàng vạn dòng, điền đồng loạt công thức cho các ô trống và dán chỉ giá trị hoặc chỉ công thức trong tích tắc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài luyện thao tác tốc độ trên bảng sổ nhật ký 10.000 dòng `speed_navigation_drill.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bài luyện thao tác tốc độ trên bảng sổ nhật ký 10.000 dòng `speed_navigation_drill.xlsx`

**Tags:** #off1_excel_dynamic_financial #day3 #excel_shortcuts #goto_special_cells #paste_special_ops

---

## Day 4 — Làm Chủ Tọa Độ Tham Chiếu Tương Đối, Tuyệt Đối & Hỗn Hợp (`A1`, `$A$1`, `$A1`, `A$1`) Trên Bảng Tính Hai Chiều
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Kiến trúc sổ tính 3 lớp (Input – Calculation – Output), Kiểu dữ liệu thô vs NumberFormat, Tham chiếu $/F4 & Excel Structured Table (Ctrl+T) | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết duy nhất một công thức ở góc trên bên trái rồi kéo phủ toàn bộ ma trận chiết khấu 12 tháng × 10 nhóm hàng không sai một ô.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc Sổ Tính Chuyên Nghiệp Ba Tầng (`Input` Nhập Liệu – `Engine` Tính Toán – `Output` Báo Cáo) & Quy Chuẩn Màu Sắc Phố Wall): Thiết lập quy ước chữ xanh dương cho số nhập tay, chữ đen cho công thức nội trang và chữ xanh lá cho; Day 2 (Bản Chất Năm Kiểu Dữ Liệu Hạt Nhân Trong `Excel` & Nghệ Thuật Định Dạng Hiển Thị Bốn Ngăn (`Custom NumberFormat`) Không Làm Đổi Giá Trị Số): Phân biệt triệt để con số thực dưới lớp mặt nạ hiển thị tiền tệ triệu đồng, phần trăm tăng trưởng và; Day 3 (Hệ Phím Tắt Điều Hướng & Thao Tác Tốc Độ Cao Không Dùng Chuột (`Ctrl+Arrow`, `Ctrl+Shift+L`, `Alt+E+S`, `Ctrl+Enter`, F5 Special)): Quét chọn hàng vạn dòng, điền đồng loạt công thức cho các ô trống và dán chỉ giá trị hoặc chỉ công t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Biến Vùng Dữ Liệu Rời Thành Bảng Cấu Trúc `Excel Table` (`Ctrl+T`) & Quản Lý Vùng Đặt Tên Động Qua `Name Manager` (Sử dụng tham chiếu tên cột tường minh `[@SoLuong]*[@DonGia]` tự động mở rộng khi chèn thêm giao dịch mới ở cuối bảng.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ma trận tính giá chiết khấu đa bậc một công thức `mixed_reference_matrix.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ma trận tính giá chiết khấu đa bậc một công thức `mixed_reference_matrix.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết duy nhất một công thức ở góc trên bên trái rồi kéo phủ toàn bộ ma trận chiết khấu 12 tháng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Làm Chủ Tọa Độ Tham Chiếu Tương Đối, Tuyệt Đối & Hỗn Hợp (`A1`, `$A$1`, `$A1`, `A$1`) Trên Bảng Tính Hai Chiều
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết duy nhất một công thức ở góc trên bên trái rồi kéo phủ toàn bộ ma trận chiết khấu 12 tháng × 10 nhóm hàng không sai một ô.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ma trận tính giá chiết khấu đa bậc một công thức `mixed_reference_matrix.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Ma trận tính giá chiết khấu đa bậc một công thức `mixed_reference_matrix.xlsx`

**Tags:** #off1_excel_dynamic_financial #day4 #cell_references #mixed_dollar_ref #matrix_formula_fill

---

## Day 5 — Biến Vùng Dữ Liệu Rời Thành Bảng Cấu Trúc `Excel Table` (`Ctrl+T`) & Quản Lý Vùng Đặt Tên Động Qua `Name Manager`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Kiến trúc sổ tính 3 lớp (Input – Calculation – Output), Kiểu dữ liệu thô vs NumberFormat, Tham chiếu $/F4 & Excel Structured Table (Ctrl+T) | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng tham chiếu tên cột tường minh `[@SoLuong]*[@DonGia]` tự động mở rộng khi chèn thêm giao dịch mới ở cuối bảng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc Sổ Tính Chuyên Nghiệp Ba Tầng (`Input` Nhập Liệu – `Engine` Tính Toán – `Output` Báo Cáo) & Quy Chuẩn Màu Sắc Phố Wall): Thiết lập quy ước chữ xanh dương cho số nhập tay, chữ đen cho công thức nội trang và chữ xanh lá cho; Day 2 (Bản Chất Năm Kiểu Dữ Liệu Hạt Nhân Trong `Excel` & Nghệ Thuật Định Dạng Hiển Thị Bốn Ngăn (`Custom NumberFormat`) Không Làm Đổi Giá Trị Số): Phân biệt triệt để con số thực dưới lớp mặt nạ hiển thị tiền tệ triệu đồng, phần trăm tăng trưởng và; Day 3 (Hệ Phím Tắt Điều Hướng & Thao Tác Tốc Độ Cao Không Dùng Chuột (`Ctrl+Arrow`, `Ctrl+Shift+L`, `Alt+E+S`, `Ctrl+Enter`, F5 Special)): Quét chọn hàng vạn dòng, điền đồng loạt công thức cho các ô trống và dán chỉ giá trị hoặc chỉ công t; Day 4 (Làm Chủ Tọa Độ Tham Chiếu Tương Đối, Tuyệt Đối & Hỗn Hợp (`A1`, `$A$1`, `$A1`, `A$1`) Trên Bảng Tính Hai Chiều): Viết duy nhất một công thức ở góc trên bên trái rồi kéo phủ toàn bộ ma trận chiết khấu 12 tháng × 10
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Gỡ Bẫy Hủy Diệt Bảng Tính: Tai Họa Trộn Ô (`Merge & Center` Thay Bằng `Center Across Selection`) & Con Số Bị Lưu Nhầm Dạng Chuỗi (Phát hiện và chuyển đổi sạch hàng loạt cột mã hàng, số tiền dính khoảng trắng không ngắt (`CHAR(160)`) từ phần mềm kế to)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống sổ bán hàng dùng `Structured Table` tự mở rộng `sales_structured_table.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống sổ bán hàng dùng `Structured Table` tự mở rộng `sales_structured_table.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng tham chiếu tên cột tường minh `[@SoLuong]*[@DonGia]` tự động mở rộng khi chèn thêm giao
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Biến Vùng Dữ Liệu Rời Thành Bảng Cấu Trúc `Excel Table` (`Ctrl+T`) & Quản Lý Vùng Đặt Tên Động Qua `Name Manager`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng tham chiếu tên cột tường minh `[@SoLuong]*[@DonGia]` tự động mở rộng khi chèn thêm giao dịch mới ở cuối bảng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ thống sổ bán hàng dùng `Structured Table` tự mở rộng `sales_structured_table.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống sổ bán hàng dùng `Structured Table` tự mở rộng `sales_structured_table.xlsx`

**Tags:** #off1_excel_dynamic_financial #day5 #excel_structured_table #name_manager_scope #structured_references

---

## Day 6 — Gỡ Bẫy Hủy Diệt Bảng Tính: Tai Họa Trộn Ô (`Merge & Center` Thay Bằng `Center Across Selection`) & Con Số Bị Lưu Nhầm Dạng Chuỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Kiến trúc sổ tính 3 lớp (Input – Calculation – Output), Kiểu dữ liệu thô vs NumberFormat, Tham chiếu $/F4 & Excel Structured Table (Ctrl+T) | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát hiện và chuyển đổi sạch hàng loạt cột mã hàng, số tiền dính khoảng trắng không ngắt (`CHAR(160)`) từ phần mềm kế toán xuất ra.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Bản Chất Năm Kiểu Dữ Liệu Hạt Nhân Trong `Excel` & Nghệ Thuật Định Dạng Hiển Thị Bốn Ngăn (`Custom NumberFormat`) Không Làm Đổi Giá Trị Số): Phân biệt triệt để con số thực dưới lớp mặt nạ hiển thị tiền tệ triệu đồng, phần trăm tăng trưởng và; Day 3 (Hệ Phím Tắt Điều Hướng & Thao Tác Tốc Độ Cao Không Dùng Chuột (`Ctrl+Arrow`, `Ctrl+Shift+L`, `Alt+E+S`, `Ctrl+Enter`, F5 Special)): Quét chọn hàng vạn dòng, điền đồng loạt công thức cho các ô trống và dán chỉ giá trị hoặc chỉ công t; Day 4 (Làm Chủ Tọa Độ Tham Chiếu Tương Đối, Tuyệt Đối & Hỗn Hợp (`A1`, `$A$1`, `$A1`, `A$1`) Trên Bảng Tính Hai Chiều): Viết duy nhất một công thức ở góc trên bên trái rồi kéo phủ toàn bộ ma trận chiết khấu 12 tháng × 10; Day 5 (Biến Vùng Dữ Liệu Rời Thành Bảng Cấu Trúc `Excel Table` (`Ctrl+T`) & Quản Lý Vùng Đặt Tên Động Qua `Name Manager`): Sử dụng tham chiếu tên cột tường minh `[@SoLuong]*[@DonGia]` tự động mở rộng khi chèn thêm giao dịch
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ công cụ làm sạch sổ xuất thô không dùng trộn ô `unmerge_clean_toolkit.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ công cụ làm sạch sổ xuất thô không dùng trộn ô `unmerge_clean_toolkit.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát hiện và chuyển đổi sạch hàng loạt cột mã hàng, số tiền dính khoảng trắng không ngắt (`CHAR
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Hủy Diệt Bảng Tính: Tai Họa Trộn Ô (`Merge & Center` Thay Bằng `Center Across Selection`) & Con Số Bị Lưu Nhầm Dạng Chuỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện và chuyển đổi sạch hàng loạt cột mã hàng, số tiền dính khoảng trắng không ngắt (`CHAR(160)`) từ phần mềm kế toán xuất ra.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ công cụ làm sạch sổ xuất thô không dùng trộn ô `unmerge_clean_toolkit.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ công cụ làm sạch sổ xuất thô không dùng trộn ô `unmerge_clean_toolkit.xlsx`

**Tags:** #off1_excel_dynamic_financial #day6 #center_across_selection #char160_nbsp_fix #text_stored_as_number

---

## Day 7 — Tư Duy Logic Đa Điều Kiện Sạch Sẽ Với `IFS`, `SWITCH`, `AND/OR/XOR` & Kỹ Thuật Nhân Mảng Logic `TRUE/FALSE` Thay Thế IF Lồng Sâu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Hàm logic IF/IFS/SWITCH/IFERROR, Bộ hàm chuỗi hiện đại TEXTSPLIT/TEXTBEFORE/TEXTAFTER & Xử lý ngày làm việc WORKDAY.INTL/EOMONTH | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Loại bỏ các chuỗi 7 tầng `IF` rối rắm khi tính bậc hoa hồng lũy tiến và xếp loại tín nhiệm khách hàng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Phòng Thủ Lỗi Công Thức Có Chọn Lọc Với `IFNA`, `IFERROR`, `ISNUMBER` — Tại Sao Bọc `IFERROR` Tràn Lan Dễ Che Giấu Sai Sót Nghiêm Trọng? (Chỉ bắt đúng lỗi không tìm thấy mã `#N/A` trong khi vẫn để lộ lỗi sai tên hàm `#NAME?` hoặc gãy tham chiếu `#REF!` để kị)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tính thưởng doanh số lũy tiến không lồng `IF` `clean_commission_logic.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tính thưởng doanh số lũy tiến không lồng `IF` `clean_commission_logic.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Loại bỏ các chuỗi 7 tầng `IF` rối rắm khi tính bậc hoa hồng lũy tiến và xếp loại tín nhiệm khác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tư Duy Logic Đa Điều Kiện Sạch Sẽ Với `IFS`, `SWITCH`, `AND/OR/XOR` & Kỹ Thuật Nhân Mảng Logic `TRUE/FALSE` Thay Thế IF Lồng Sâu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ các chuỗi 7 tầng `IF` rối rắm khi tính bậc hoa hồng lũy tiến và xếp loại tín nhiệm khách hàng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tính thưởng doanh số lũy tiến không lồng `IF` `clean_commission_logic.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tính thưởng doanh số lũy tiến không lồng `IF` `clean_commission_logic.xlsx`

**Tags:** #off1_excel_dynamic_financial #day7 #ifs_switch_formulas #boolean_math_excel #progressive_tier_calc

---

## Day 8 — Phòng Thủ Lỗi Công Thức Có Chọn Lọc Với `IFNA`, `IFERROR`, `ISNUMBER` — Tại Sao Bọc `IFERROR` Tràn Lan Dễ Che Giấu Sai Sót Nghiêm Trọng?
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Hàm logic IF/IFS/SWITCH/IFERROR, Bộ hàm chuỗi hiện đại TEXTSPLIT/TEXTBEFORE/TEXTAFTER & Xử lý ngày làm việc WORKDAY.INTL/EOMONTH | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ bắt đúng lỗi không tìm thấy mã `#N/A` trong khi vẫn để lộ lỗi sai tên hàm `#NAME?` hoặc gãy tham chiếu `#REF!` để kịp thời sửa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Tư Duy Logic Đa Điều Kiện Sạch Sẽ Với `IFS`, `SWITCH`, `AND/OR/XOR` & Kỹ Thuật Nhân Mảng Logic `TRUE/FALSE` Thay Thế IF Lồng Sâu): Loại bỏ các chuỗi 7 tầng `IF` rối rắm khi tính bậc hoa hồng lũy tiến và xếp loại tín nhiệm khách hàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Xử Lý Chuỗi Thế Hệ Mới: Bóc Tách Mã Chứng Từ & Địa Chỉ Bằng `TEXTBEFORE`, `TEXTAFTER`, `TEXTSPLIT` Và Ghép Nối Có Bỏ Ô Trống Với `TEXTJOIN` (Tách chuỗi mô tả giao dịch ngân hàng hỗn tạp thành từng cột Mã đơn, Tên khách và Nội dung chuyển khoản chỉ bằng một công)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng đối chiếu công nợ có cảnh báo lỗi phân loại rõ ràng `defensive_error_formulas.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng đối chiếu công nợ có cảnh báo lỗi phân loại rõ ràng `defensive_error_formulas.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ bắt đúng lỗi không tìm thấy mã `#N/A` trong khi vẫn để lộ lỗi sai tên hàm `#NAME?` hoặc gãy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Thủ Lỗi Công Thức Có Chọn Lọc Với `IFNA`, `IFERROR`, `ISNUMBER` — Tại Sao Bọc `IFERROR` Tràn Lan Dễ Che Giấu Sai Sót Nghiêm Trọng?
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ bắt đúng lỗi không tìm thấy mã `#N/A` trong khi vẫn để lộ lỗi sai tên hàm `#NAME?` hoặc gãy tham chiếu `#REF!` để kịp thời sửa.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng đối chiếu công nợ có cảnh báo lỗi phân loại rõ ràng `defensive_error_formulas.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng đối chiếu công nợ có cảnh báo lỗi phân loại rõ ràng `defensive_error_formulas.xlsx`

**Tags:** #off1_excel_dynamic_financial #day8 #ifna_vs_iferror #formula_error_types #audit_safe_handling

---

## Day 9 — Xử Lý Chuỗi Thế Hệ Mới: Bóc Tách Mã Chứng Từ & Địa Chỉ Bằng `TEXTBEFORE`, `TEXTAFTER`, `TEXTSPLIT` Và Ghép Nối Có Bỏ Ô Trống Với `TEXTJOIN`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Hàm logic IF/IFS/SWITCH/IFERROR, Bộ hàm chuỗi hiện đại TEXTSPLIT/TEXTBEFORE/TEXTAFTER & Xử lý ngày làm việc WORKDAY.INTL/EOMONTH | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách chuỗi mô tả giao dịch ngân hàng hỗn tạp thành từng cột Mã đơn, Tên khách và Nội dung chuyển khoản chỉ bằng một công thức.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Tư Duy Logic Đa Điều Kiện Sạch Sẽ Với `IFS`, `SWITCH`, `AND/OR/XOR` & Kỹ Thuật Nhân Mảng Logic `TRUE/FALSE` Thay Thế IF Lồng Sâu): Loại bỏ các chuỗi 7 tầng `IF` rối rắm khi tính bậc hoa hồng lũy tiến và xếp loại tín nhiệm khách hàn; Day 8 (Phòng Thủ Lỗi Công Thức Có Chọn Lọc Với `IFNA`, `IFERROR`, `ISNUMBER` — Tại Sao Bọc `IFERROR` Tràn Lan Dễ Che Giấu Sai Sót Nghiêm Trọng?): Chỉ bắt đúng lỗi không tìm thấy mã `#N/A` trong khi vẫn để lộ lỗi sai tên hàm `#NAME?` hoặc gãy tham
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Chuẩn Hóa Văn Bản Tiếng Việt & Mã Định Danh Cố Định Với `TRIM`, `CLEAN`, `SUBSTITUTE`, `PROPER`, LEFT/MID/RIGHT & Định Dạng Chuỗi TEXT (Tạo mã chứng từ tự động có đệm số 0 đứng đầu (`PXK-2026-00125`) và chuẩn hóa danh sách họ tên nhân viên nhập lệch khoảng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ giải mã nội dung sao kê ngân hàng tự động `bank_memo_textsplit.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ giải mã nội dung sao kê ngân hàng tự động `bank_memo_textsplit.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách chuỗi mô tả giao dịch ngân hàng hỗn tạp thành từng cột Mã đơn, Tên khách và Nội dung chuyể
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Chuỗi Thế Hệ Mới: Bóc Tách Mã Chứng Từ & Địa Chỉ Bằng `TEXTBEFORE`, `TEXTAFTER`, `TEXTSPLIT` Và Ghép Nối Có Bỏ Ô Trống Với `TEXTJOIN`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách chuỗi mô tả giao dịch ngân hàng hỗn tạp thành từng cột Mã đơn, Tên khách và Nội dung chuyển khoản chỉ bằng một công thức.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ giải mã nội dung sao kê ngân hàng tự động `bank_memo_textsplit.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ giải mã nội dung sao kê ngân hàng tự động `bank_memo_textsplit.xlsx`

**Tags:** #off1_excel_dynamic_financial #day9 #textsplit_textjoin #textbefore_textafter #vietnamese_string_clean

---

## Day 10 — Chuẩn Hóa Văn Bản Tiếng Việt & Mã Định Danh Cố Định Với `TRIM`, `CLEAN`, `SUBSTITUTE`, `PROPER`, LEFT/MID/RIGHT & Định Dạng Chuỗi TEXT
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Hàm logic IF/IFS/SWITCH/IFERROR, Bộ hàm chuỗi hiện đại TEXTSPLIT/TEXTBEFORE/TEXTAFTER & Xử lý ngày làm việc WORKDAY.INTL/EOMONTH | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo mã chứng từ tự động có đệm số 0 đứng đầu (`PXK-2026-00125`) và chuẩn hóa danh sách họ tên nhân viên nhập lệch khoảng trắng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Tư Duy Logic Đa Điều Kiện Sạch Sẽ Với `IFS`, `SWITCH`, `AND/OR/XOR` & Kỹ Thuật Nhân Mảng Logic `TRUE/FALSE` Thay Thế IF Lồng Sâu): Loại bỏ các chuỗi 7 tầng `IF` rối rắm khi tính bậc hoa hồng lũy tiến và xếp loại tín nhiệm khách hàn; Day 8 (Phòng Thủ Lỗi Công Thức Có Chọn Lọc Với `IFNA`, `IFERROR`, `ISNUMBER` — Tại Sao Bọc `IFERROR` Tràn Lan Dễ Che Giấu Sai Sót Nghiêm Trọng?): Chỉ bắt đúng lỗi không tìm thấy mã `#N/A` trong khi vẫn để lộ lỗi sai tên hàm `#NAME?` hoặc gãy tham; Day 9 (Xử Lý Chuỗi Thế Hệ Mới: Bóc Tách Mã Chứng Từ & Địa Chỉ Bằng `TEXTBEFORE`, `TEXTAFTER`, `TEXTSPLIT` Và Ghép Nối Có Bỏ Ô Trống Với `TEXTJOIN`): Tách chuỗi mô tả giao dịch ngân hàng hỗn tạp thành từng cột Mã đơn, Tên khách và Nội dung chuyển kho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Bản Chất Số Nguyên Ngày Tháng (`Serial Date`) & Nhóm Hàm Chu Kỳ Tài Chính `DATE`, `EDATE`, `EOMONTH`, YEARFRAC, DATEDIF (Tính chính xác ngày đáo hạn hợp đồng, ngày chốt kỳ sao kê cuối tháng và thâm niên làm việc tới từng năm – tháng – ngày.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng chuẩn hóa danh mục nhân sự & sinh mã phiếu tự động `voucher_code_formatter.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng chuẩn hóa danh mục nhân sự & sinh mã phiếu tự động `voucher_code_formatter.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo mã chứng từ tự động có đệm số 0 đứng đầu (`PXK-2026-00125`) và chuẩn hóa danh sách họ tên n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuẩn Hóa Văn Bản Tiếng Việt & Mã Định Danh Cố Định Với `TRIM`, `CLEAN`, `SUBSTITUTE`, `PROPER`, LEFT/MID/RIGHT & Định Dạng Chuỗi TEXT
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo mã chứng từ tự động có đệm số 0 đứng đầu (`PXK-2026-00125`) và chuẩn hóa danh sách họ tên nhân viên nhập lệch khoảng trắng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng chuẩn hóa danh mục nhân sự & sinh mã phiếu tự động `voucher_code_formatter.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng chuẩn hóa danh mục nhân sự & sinh mã phiếu tự động `voucher_code_formatter.xlsx`

**Tags:** #off1_excel_dynamic_financial #day10 #substitute_clean_trim #text_padding_format #id_standardization

---

## Day 11 — Bản Chất Số Nguyên Ngày Tháng (`Serial Date`) & Nhóm Hàm Chu Kỳ Tài Chính `DATE`, `EDATE`, `EOMONTH`, YEARFRAC, DATEDIF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Hàm logic IF/IFS/SWITCH/IFERROR, Bộ hàm chuỗi hiện đại TEXTSPLIT/TEXTBEFORE/TEXTAFTER & Xử lý ngày làm việc WORKDAY.INTL/EOMONTH | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính chính xác ngày đáo hạn hợp đồng, ngày chốt kỳ sao kê cuối tháng và thâm niên làm việc tới từng năm – tháng – ngày.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Tư Duy Logic Đa Điều Kiện Sạch Sẽ Với `IFS`, `SWITCH`, `AND/OR/XOR` & Kỹ Thuật Nhân Mảng Logic `TRUE/FALSE` Thay Thế IF Lồng Sâu): Loại bỏ các chuỗi 7 tầng `IF` rối rắm khi tính bậc hoa hồng lũy tiến và xếp loại tín nhiệm khách hàn; Day 8 (Phòng Thủ Lỗi Công Thức Có Chọn Lọc Với `IFNA`, `IFERROR`, `ISNUMBER` — Tại Sao Bọc `IFERROR` Tràn Lan Dễ Che Giấu Sai Sót Nghiêm Trọng?): Chỉ bắt đúng lỗi không tìm thấy mã `#N/A` trong khi vẫn để lộ lỗi sai tên hàm `#NAME?` hoặc gãy tham; Day 9 (Xử Lý Chuỗi Thế Hệ Mới: Bóc Tách Mã Chứng Từ & Địa Chỉ Bằng `TEXTBEFORE`, `TEXTAFTER`, `TEXTSPLIT` Và Ghép Nối Có Bỏ Ô Trống Với `TEXTJOIN`): Tách chuỗi mô tả giao dịch ngân hàng hỗn tạp thành từng cột Mã đơn, Tên khách và Nội dung chuyển kho; Day 10 (Chuẩn Hóa Văn Bản Tiếng Việt & Mã Định Danh Cố Định Với `TRIM`, `CLEAN`, `SUBSTITUTE`, `PROPER`, LEFT/MID/RIGHT & Định Dạng Chuỗi TEXT): Tạo mã chứng từ tự động có đệm số 0 đứng đầu (`PXK-2026-00125`) và chuẩn hóa danh sách họ tên nhân v
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Tính Tiến Độ Giao Hàng & Tuổi Nợ Thực Tế Trừ Thứ Bảy/Chủ Nhật Và Lịch Nghỉ Lễ Việt Nam Bằng `WORKDAY.INTL` & `NETWORKDAYS.INTL` (Xây dựng lịch sản xuất và tính số ngày trễ hạn thanh toán thực tế có trừ danh mục ngày nghỉ Tết Nguyên đán và lễ quốc gi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng theo dõi kỳ hạn hợp đồng và thâm niên nhân sự `contract_maturity_dates.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng theo dõi kỳ hạn hợp đồng và thâm niên nhân sự `contract_maturity_dates.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính chính xác ngày đáo hạn hợp đồng, ngày chốt kỳ sao kê cuối tháng và thâm niên làm việc tới
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bản Chất Số Nguyên Ngày Tháng (`Serial Date`) & Nhóm Hàm Chu Kỳ Tài Chính `DATE`, `EDATE`, `EOMONTH`, YEARFRAC, DATEDIF
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính chính xác ngày đáo hạn hợp đồng, ngày chốt kỳ sao kê cuối tháng và thâm niên làm việc tới từng năm – tháng – ngày.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng theo dõi kỳ hạn hợp đồng và thâm niên nhân sự `contract_maturity_dates.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng theo dõi kỳ hạn hợp đồng và thâm niên nhân sự `contract_maturity_dates.xlsx`

**Tags:** #off1_excel_dynamic_financial #day11 #excel_serial_dates #eomonth_edate #datedif_tenure

---

## Day 12 — Tính Tiến Độ Giao Hàng & Tuổi Nợ Thực Tế Trừ Thứ Bảy/Chủ Nhật Và Lịch Nghỉ Lễ Việt Nam Bằng `WORKDAY.INTL` & `NETWORKDAYS.INTL`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Hàm logic IF/IFS/SWITCH/IFERROR, Bộ hàm chuỗi hiện đại TEXTSPLIT/TEXTBEFORE/TEXTAFTER & Xử lý ngày làm việc WORKDAY.INTL/EOMONTH | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng lịch sản xuất và tính số ngày trễ hạn thanh toán thực tế có trừ danh mục ngày nghỉ Tết Nguyên đán và lễ quốc gia.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Phòng Thủ Lỗi Công Thức Có Chọn Lọc Với `IFNA`, `IFERROR`, `ISNUMBER` — Tại Sao Bọc `IFERROR` Tràn Lan Dễ Che Giấu Sai Sót Nghiêm Trọng?): Chỉ bắt đúng lỗi không tìm thấy mã `#N/A` trong khi vẫn để lộ lỗi sai tên hàm `#NAME?` hoặc gãy tham; Day 9 (Xử Lý Chuỗi Thế Hệ Mới: Bóc Tách Mã Chứng Từ & Địa Chỉ Bằng `TEXTBEFORE`, `TEXTAFTER`, `TEXTSPLIT` Và Ghép Nối Có Bỏ Ô Trống Với `TEXTJOIN`): Tách chuỗi mô tả giao dịch ngân hàng hỗn tạp thành từng cột Mã đơn, Tên khách và Nội dung chuyển kho; Day 10 (Chuẩn Hóa Văn Bản Tiếng Việt & Mã Định Danh Cố Định Với `TRIM`, `CLEAN`, `SUBSTITUTE`, `PROPER`, LEFT/MID/RIGHT & Định Dạng Chuỗi TEXT): Tạo mã chứng từ tự động có đệm số 0 đứng đầu (`PXK-2026-00125`) và chuẩn hóa danh sách họ tên nhân v; Day 11 (Bản Chất Số Nguyên Ngày Tháng (`Serial Date`) & Nhóm Hàm Chu Kỳ Tài Chính `DATE`, `EDATE`, `EOMONTH`, YEARFRAC, DATEDIF): Tính chính xác ngày đáo hạn hợp đồng, ngày chốt kỳ sao kê cuối tháng và thâm niên làm việc tới từng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Gỡ Bẫy Ngày Tháng Đảo Ngược `DD/MM/YYYY` ↔ `MM/DD/YYYY` Khi Nhập CSV Quốc Tế & Xử Lý Giờ Ca Đêm Qua Mốc `00:00` (Viết công thức tính giờ tăng ca ca đêm từ 22:00 hôm trước sang 06:00 sáng hôm sau bằng phép chia lấy dư `MOD` không bị r)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lịch điều độ đơn hàng tính theo ngày làm việc thực tế `vietnam_workday_scheduler.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lịch điều độ đơn hàng tính theo ngày làm việc thực tế `vietnam_workday_scheduler.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng lịch sản xuất và tính số ngày trễ hạn thanh toán thực tế có trừ danh mục ngày nghỉ Tết
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tính Tiến Độ Giao Hàng & Tuổi Nợ Thực Tế Trừ Thứ Bảy/Chủ Nhật Và Lịch Nghỉ Lễ Việt Nam Bằng `WORKDAY.INTL` & `NETWORKDAYS.INTL`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng lịch sản xuất và tính số ngày trễ hạn thanh toán thực tế có trừ danh mục ngày nghỉ Tết Nguyên đán và lễ quốc gia.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lịch điều độ đơn hàng tính theo ngày làm việc thực tế `vietnam_workday_scheduler.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Lịch điều độ đơn hàng tính theo ngày làm việc thực tế `vietnam_workday_scheduler.xlsx`

**Tags:** #off1_excel_dynamic_financial #day12 #workday_intl #networkdays_holidays #sla_business_days

---

## Day 13 — Gỡ Bẫy Ngày Tháng Đảo Ngược `DD/MM/YYYY` ↔ `MM/DD/YYYY` Khi Nhập CSV Quốc Tế & Xử Lý Giờ Ca Đêm Qua Mốc `00:00`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Hàm logic IF/IFS/SWITCH/IFERROR, Bộ hàm chuỗi hiện đại TEXTSPLIT/TEXTBEFORE/TEXTAFTER & Xử lý ngày làm việc WORKDAY.INTL/EOMONTH | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết công thức tính giờ tăng ca ca đêm từ 22:00 hôm trước sang 06:00 sáng hôm sau bằng phép chia lấy dư `MOD` không bị ra số âm `#####`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Xử Lý Chuỗi Thế Hệ Mới: Bóc Tách Mã Chứng Từ & Địa Chỉ Bằng `TEXTBEFORE`, `TEXTAFTER`, `TEXTSPLIT` Và Ghép Nối Có Bỏ Ô Trống Với `TEXTJOIN`): Tách chuỗi mô tả giao dịch ngân hàng hỗn tạp thành từng cột Mã đơn, Tên khách và Nội dung chuyển kho; Day 10 (Chuẩn Hóa Văn Bản Tiếng Việt & Mã Định Danh Cố Định Với `TRIM`, `CLEAN`, `SUBSTITUTE`, `PROPER`, LEFT/MID/RIGHT & Định Dạng Chuỗi TEXT): Tạo mã chứng từ tự động có đệm số 0 đứng đầu (`PXK-2026-00125`) và chuẩn hóa danh sách họ tên nhân v; Day 11 (Bản Chất Số Nguyên Ngày Tháng (`Serial Date`) & Nhóm Hàm Chu Kỳ Tài Chính `DATE`, `EDATE`, `EOMONTH`, YEARFRAC, DATEDIF): Tính chính xác ngày đáo hạn hợp đồng, ngày chốt kỳ sao kê cuối tháng và thâm niên làm việc tới từng ; Day 12 (Tính Tiến Độ Giao Hàng & Tuổi Nợ Thực Tế Trừ Thứ Bảy/Chủ Nhật Và Lịch Nghỉ Lễ Việt Nam Bằng `WORKDAY.INTL` & `NETWORKDAYS.INTL`): Xây dựng lịch sản xuất và tính số ngày trễ hạn thanh toán thực tế có trừ danh mục ngày nghỉ Tết Nguy
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Hệ Thống Hóa Chương 1: Kiểm Định Thiết Kế Sổ Tính 3 Tầng, `Excel Table`, Tham Chiếu Hỗn Hợp & Bộ Hàm Chuỗi – Thời Gian (Tổng hợp toàn bộ kỹ năng chuẩn hóa dữ liệu đầu vào sạch sẽ trước khi bước sang tra cứu đa chiều và mảng động.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng chấm công ca gãy – ca đêm tự tính giờ làm thêm `nightshift_timesheet_calc.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng chấm công ca gãy – ca đêm tự tính giờ làm thêm `nightshift_timesheet_calc.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết công thức tính giờ tăng ca ca đêm từ 22:00 hôm trước sang 06:00 sáng hôm sau bằng phép chi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Ngày Tháng Đảo Ngược `DD/MM/YYYY` ↔ `MM/DD/YYYY` Khi Nhập CSV Quốc Tế & Xử Lý Giờ Ca Đêm Qua Mốc `00:00`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết công thức tính giờ tăng ca ca đêm từ 22:00 hôm trước sang 06:00 sáng hôm sau bằng phép chia lấy dư `MOD` không bị ra số âm `#####`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng chấm công ca gãy – ca đêm tự tính giờ làm thêm `nightshift_timesheet_calc.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng chấm công ca gãy – ca đêm tự tính giờ làm thêm `nightshift_timesheet_calc.xlsx`

**Tags:** #off1_excel_dynamic_financial #day13 #date_locale_mismatch #midnight_span_time #mod_time_formula

---

## Day 14 — Hệ Thống Hóa Chương 1: Kiểm Định Thiết Kế Sổ Tính 3 Tầng, `Excel Table`, Tham Chiếu Hỗn Hợp & Bộ Hàm Chuỗi – Thời Gian
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại | Unit: Hàm logic IF/IFS/SWITCH/IFERROR, Bộ hàm chuỗi hiện đại TEXTSPLIT/TEXTBEFORE/TEXTAFTER & Xử lý ngày làm việc WORKDAY.INTL/EOMONTH | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp toàn bộ kỹ năng chuẩn hóa dữ liệu đầu vào sạch sẽ trước khi bước sang tra cứu đa chiều và mảng động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Chuẩn Hóa Văn Bản Tiếng Việt & Mã Định Danh Cố Định Với `TRIM`, `CLEAN`, `SUBSTITUTE`, `PROPER`, LEFT/MID/RIGHT & Định Dạng Chuỗi TEXT): Tạo mã chứng từ tự động có đệm số 0 đứng đầu (`PXK-2026-00125`) và chuẩn hóa danh sách họ tên nhân v; Day 11 (Bản Chất Số Nguyên Ngày Tháng (`Serial Date`) & Nhóm Hàm Chu Kỳ Tài Chính `DATE`, `EDATE`, `EOMONTH`, YEARFRAC, DATEDIF): Tính chính xác ngày đáo hạn hợp đồng, ngày chốt kỳ sao kê cuối tháng và thâm niên làm việc tới từng ; Day 12 (Tính Tiến Độ Giao Hàng & Tuổi Nợ Thực Tế Trừ Thứ Bảy/Chủ Nhật Và Lịch Nghỉ Lễ Việt Nam Bằng `WORKDAY.INTL` & `NETWORKDAYS.INTL`): Xây dựng lịch sản xuất và tính số ngày trễ hạn thanh toán thực tế có trừ danh mục ngày nghỉ Tết Nguy; Day 13 (Gỡ Bẫy Ngày Tháng Đảo Ngược `DD/MM/YYYY` ↔ `MM/DD/YYYY` Khi Nhập CSV Quốc Tế & Xử Lý Giờ Ca Đêm Qua Mốc `00:00`): Viết công thức tính giờ tăng ca ca đêm từ 22:00 hôm trước sang 06:00 sáng hôm sau bằng phép chia lấy
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài kiểm tra thực hành chuẩn hóa sổ giao dịch thô `ch01_clean_ledger_verified.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài kiểm tra thực hành chuẩn hóa sổ giao dịch thô `ch01_clean_ledger_verified.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp toàn bộ kỹ năng chuẩn hóa dữ liệu đầu vào sạch sẽ trước khi bước sang tra cứu đa chiều
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Thống Hóa Chương 1: Kiểm Định Thiết Kế Sổ Tính 3 Tầng, `Excel Table`, Tham Chiếu Hỗn Hợp & Bộ Hàm Chuỗi – Thời Gian
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp toàn bộ kỹ năng chuẩn hóa dữ liệu đầu vào sạch sẽ trước khi bước sang tra cứu đa chiều và mảng động.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài kiểm tra thực hành chuẩn hóa sổ giao dịch thô `ch01_clean_ledger_verified.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bài kiểm tra thực hành chuẩn hóa sổ giao dịch thô `ch01_clean_ledger_verified.xlsx`

**Tags:** #off1_excel_dynamic_financial #day14 #review #structured_tables #textsplit_dates #workbook_standards

---

# Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`)

## Day 15 — Tổng Hợp Số Liệu Đa Điều Kiện Với `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `MINIFS/MAXIFS` Kèm Ký Tự Đại Diện * / ? & Khoảng Ngày Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Nhóm hàm SUMIFS/COUNTIFS/MAXIFS, Tra cứu XLOOKUP hai chiều & xấp xỉ bậc thang, Tổ hợp kinh điển INDEX/XMATCH & Tra cứu đa điều kiện | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp doanh số theo từng kênh bán, nhóm mã hàng bắt đầu bằng tiền tố quy định và nằm trong khoảng ngày người dùng chọn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Làm Chủ Toàn Diện `XLOOKUP`: Tra Cứu Ngược Trái, Giá Trị Mặc Định Khi Không Thấy, Tìm Từ Cuối Lên (`search_mode = -1`) Lấy Đơn Giá Mới Nhất (Lấy ngay lần nhập kho gần nhất của từng mặt hàng từ sổ nhật ký xếp theo thời gian mà không cần sắp xếp lại bảng gốc.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo tổng hợp doanh thu theo khoảng ngày tùy chọn `dynamic_sumifs_report.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo tổng hợp doanh thu theo khoảng ngày tùy chọn `dynamic_sumifs_report.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp doanh số theo từng kênh bán, nhóm mã hàng bắt đầu bằng tiền tố quy định và nằm trong k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổng Hợp Số Liệu Đa Điều Kiện Với `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `MINIFS/MAXIFS` Kèm Ký Tự Đại Diện * / ? & Khoảng Ngày Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp doanh số theo từng kênh bán, nhóm mã hàng bắt đầu bằng tiền tố quy định và nằm trong khoảng ngày người dùng chọn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo tổng hợp doanh thu theo khoảng ngày tùy chọn `dynamic_sumifs_report.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo tổng hợp doanh thu theo khoảng ngày tùy chọn `dynamic_sumifs_report.xlsx`

**Tags:** #off1_excel_dynamic_financial #day15 #sumifs_countifs #wildcard_criteria #date_window_sum

---

## Day 16 — Làm Chủ Toàn Diện `XLOOKUP`: Tra Cứu Ngược Trái, Giá Trị Mặc Định Khi Không Thấy, Tìm Từ Cuối Lên (`search_mode = -1`) Lấy Đơn Giá Mới Nhất
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Nhóm hàm SUMIFS/COUNTIFS/MAXIFS, Tra cứu XLOOKUP hai chiều & xấp xỉ bậc thang, Tổ hợp kinh điển INDEX/XMATCH & Tra cứu đa điều kiện | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lấy ngay lần nhập kho gần nhất của từng mặt hàng từ sổ nhật ký xếp theo thời gian mà không cần sắp xếp lại bảng gốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Tổng Hợp Số Liệu Đa Điều Kiện Với `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `MINIFS/MAXIFS` Kèm Ký Tự Đại Diện * / ? & Khoảng Ngày Động): Tổng hợp doanh số theo từng kênh bán, nhóm mã hàng bắt đầu bằng tiền tố quy định và nằm trong khoảng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Tra Cứu Hai Chiều (`XLOOKUP` Lồng `XLOOKUP`) & Dò Bậc Thang Thuế/Chiết Khấu (`match_mode = -1 / 1`) Không Cần Chuỗi `IF` Dài (Tra tự động đơn giá cước vận chuyển theo đồng thời Tỉnh đến × Mức trọng lượng hàng hóa từ bảng biểu phí của hãng vận tải)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ tra cứu giá nhập kho mới nhất & hạn mức khách hàng `xlookup_latest_price.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ tra cứu giá nhập kho mới nhất & hạn mức khách hàng `xlookup_latest_price.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lấy ngay lần nhập kho gần nhất của từng mặt hàng từ sổ nhật ký xếp theo thời gian mà không cần
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Làm Chủ Toàn Diện `XLOOKUP`: Tra Cứu Ngược Trái, Giá Trị Mặc Định Khi Không Thấy, Tìm Từ Cuối Lên (`search_mode = -1`) Lấy Đơn Giá Mới Nhất
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lấy ngay lần nhập kho gần nhất của từng mặt hàng từ sổ nhật ký xếp theo thời gian mà không cần sắp xếp lại bảng gốc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ tra cứu giá nhập kho mới nhất & hạn mức khách hàng `xlookup_latest_price.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Sổ tra cứu giá nhập kho mới nhất & hạn mức khách hàng `xlookup_latest_price.xlsx`

**Tags:** #off1_excel_dynamic_financial #day16 #xlookup_reverse_search #not_found_default #last_purchase_price

---

## Day 17 — Tra Cứu Hai Chiều (`XLOOKUP` Lồng `XLOOKUP`) & Dò Bậc Thang Thuế/Chiết Khấu (`match_mode = -1 / 1`) Không Cần Chuỗi `IF` Dài
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Nhóm hàm SUMIFS/COUNTIFS/MAXIFS, Tra cứu XLOOKUP hai chiều & xấp xỉ bậc thang, Tổ hợp kinh điển INDEX/XMATCH & Tra cứu đa điều kiện | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tra tự động đơn giá cước vận chuyển theo đồng thời Tỉnh đến × Mức trọng lượng hàng hóa từ bảng biểu phí của hãng vận tải.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Tổng Hợp Số Liệu Đa Điều Kiện Với `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `MINIFS/MAXIFS` Kèm Ký Tự Đại Diện * / ? & Khoảng Ngày Động): Tổng hợp doanh số theo từng kênh bán, nhóm mã hàng bắt đầu bằng tiền tố quy định và nằm trong khoảng; Day 16 (Làm Chủ Toàn Diện `XLOOKUP`: Tra Cứu Ngược Trái, Giá Trị Mặc Định Khi Không Thấy, Tìm Từ Cuối Lên (`search_mode = -1`) Lấy Đơn Giá Mới Nhất): Lấy ngay lần nhập kho gần nhất của từng mặt hàng từ sổ nhật ký xếp theo thời gian mà không cần sắp x
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Tổ Hợp Kinh Điển `INDEX + XMATCH / MATCH` Tương Thích Ngược Cao & Kỹ Thuật Tham Chiếu Động Tới Nhiều Bảng Theo Tên Chọn (Cho phép người xem đổi tên chi nhánh hoặc chỉ tiêu cần xem trên ô chọn để toàn bộ bảng báo cáo tự chuyển cột nguồn tương)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ tính cước vận chuyển hai chiều theo vùng & khối lượng `freight_rate_2d_lookup.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ tính cước vận chuyển hai chiều theo vùng & khối lượng `freight_rate_2d_lookup.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tra tự động đơn giá cước vận chuyển theo đồng thời Tỉnh đến × Mức trọng lượng hàng hóa từ bảng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tra Cứu Hai Chiều (`XLOOKUP` Lồng `XLOOKUP`) & Dò Bậc Thang Thuế/Chiết Khấu (`match_mode = -1 / 1`) Không Cần Chuỗi `IF` Dài
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tra tự động đơn giá cước vận chuyển theo đồng thời Tỉnh đến × Mức trọng lượng hàng hóa từ bảng biểu phí của hãng vận tải.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ tính cước vận chuyển hai chiều theo vùng & khối lượng `freight_rate_2d_lookup.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ tính cước vận chuyển hai chiều theo vùng & khối lượng `freight_rate_2d_lookup.xlsx`

**Tags:** #off1_excel_dynamic_financial #day17 #two_way_xlookup #approximate_tier_match #shipping_tariff_calc

---

## Day 18 — Tổ Hợp Kinh Điển `INDEX + XMATCH / MATCH` Tương Thích Ngược Cao & Kỹ Thuật Tham Chiếu Động Tới Nhiều Bảng Theo Tên Chọn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Nhóm hàm SUMIFS/COUNTIFS/MAXIFS, Tra cứu XLOOKUP hai chiều & xấp xỉ bậc thang, Tổ hợp kinh điển INDEX/XMATCH & Tra cứu đa điều kiện | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép người xem đổi tên chi nhánh hoặc chỉ tiêu cần xem trên ô chọn để toàn bộ bảng báo cáo tự chuyển cột nguồn tương ứng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Tổng Hợp Số Liệu Đa Điều Kiện Với `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `MINIFS/MAXIFS` Kèm Ký Tự Đại Diện * / ? & Khoảng Ngày Động): Tổng hợp doanh số theo từng kênh bán, nhóm mã hàng bắt đầu bằng tiền tố quy định và nằm trong khoảng; Day 16 (Làm Chủ Toàn Diện `XLOOKUP`: Tra Cứu Ngược Trái, Giá Trị Mặc Định Khi Không Thấy, Tìm Từ Cuối Lên (`search_mode = -1`) Lấy Đơn Giá Mới Nhất): Lấy ngay lần nhập kho gần nhất của từng mặt hàng từ sổ nhật ký xếp theo thời gian mà không cần sắp x; Day 17 (Tra Cứu Hai Chiều (`XLOOKUP` Lồng `XLOOKUP`) & Dò Bậc Thang Thuế/Chiết Khấu (`match_mode = -1 / 1`) Không Cần Chuỗi `IF` Dài): Tra tự động đơn giá cước vận chuyển theo đồng thời Tỉnh đến × Mức trọng lượng hàng hóa từ bảng biểu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Tra Cứu Theo Nhiều Khóa Kết Hợp (Mã Hàng + Mã Kho + Lô Sản Xuất) & Gỡ Bẫy Lệch Kiểu/Trùng Khóa Khiến Kết Quả Tổng Sai Lệch Ngầm (Phát hiện ngay khi bảng danh mục gốc vô tình bị lặp hai dòng cùng một mã vật tư làm báo cáo nhân đôi doanh số khi ghép n)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo quản trị chuyển đổi chỉ tiêu động theo lựa chọn `index_xmatch_selector.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo quản trị chuyển đổi chỉ tiêu động theo lựa chọn `index_xmatch_selector.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép người xem đổi tên chi nhánh hoặc chỉ tiêu cần xem trên ô chọn để toàn bộ bảng báo cáo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổ Hợp Kinh Điển `INDEX + XMATCH / MATCH` Tương Thích Ngược Cao & Kỹ Thuật Tham Chiếu Động Tới Nhiều Bảng Theo Tên Chọn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người xem đổi tên chi nhánh hoặc chỉ tiêu cần xem trên ô chọn để toàn bộ bảng báo cáo tự chuyển cột nguồn tương ứng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo quản trị chuyển đổi chỉ tiêu động theo lựa chọn `index_xmatch_selector.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo quản trị chuyển đổi chỉ tiêu động theo lựa chọn `index_xmatch_selector.xlsx`

**Tags:** #off1_excel_dynamic_financial #day18 #index_xmatch_combo #dynamic_column_return #switch_table_source

---

## Day 19 — Tra Cứu Theo Nhiều Khóa Kết Hợp (Mã Hàng + Mã Kho + Lô Sản Xuất) & Gỡ Bẫy Lệch Kiểu/Trùng Khóa Khiến Kết Quả Tổng Sai Lệch Ngầm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Nhóm hàm SUMIFS/COUNTIFS/MAXIFS, Tra cứu XLOOKUP hai chiều & xấp xỉ bậc thang, Tổ hợp kinh điển INDEX/XMATCH & Tra cứu đa điều kiện | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát hiện ngay khi bảng danh mục gốc vô tình bị lặp hai dòng cùng một mã vật tư làm báo cáo nhân đôi doanh số khi ghép nối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Tổng Hợp Số Liệu Đa Điều Kiện Với `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `MINIFS/MAXIFS` Kèm Ký Tự Đại Diện * / ? & Khoảng Ngày Động): Tổng hợp doanh số theo từng kênh bán, nhóm mã hàng bắt đầu bằng tiền tố quy định và nằm trong khoảng; Day 16 (Làm Chủ Toàn Diện `XLOOKUP`: Tra Cứu Ngược Trái, Giá Trị Mặc Định Khi Không Thấy, Tìm Từ Cuối Lên (`search_mode = -1`) Lấy Đơn Giá Mới Nhất): Lấy ngay lần nhập kho gần nhất của từng mặt hàng từ sổ nhật ký xếp theo thời gian mà không cần sắp x; Day 17 (Tra Cứu Hai Chiều (`XLOOKUP` Lồng `XLOOKUP`) & Dò Bậc Thang Thuế/Chiết Khấu (`match_mode = -1 / 1`) Không Cần Chuỗi `IF` Dài): Tra tự động đơn giá cước vận chuyển theo đồng thời Tỉnh đến × Mức trọng lượng hàng hóa từ bảng biểu ; Day 18 (Tổ Hợp Kinh Điển `INDEX + XMATCH / MATCH` Tương Thích Ngược Cao & Kỹ Thuật Tham Chiếu Động Tới Nhiều Bảng Theo Tên Chọn): Cho phép người xem đổi tên chi nhánh hoặc chỉ tiêu cần xem trên ô chọn để toàn bộ bảng báo cáo tự ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Thực Hành Tổng Hợp Tra Cứu & Thống Kê: Xây Dựng Bảng Tính Lương – Phụ Cấp – Thuế TNCN Lũy Tiến Năm 2025–2026 Hoàn Toàn Tự Động (Phối hợp bảng chấm công, bảng hệ số chức vụ và biểu thuế bậc thang (theo quy định thuế TNCN hiện hành 2025–2026) thành b)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm tra tính duy nhất khóa chính và tra cứu đa khóa `multi_key_lookup_guard.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm tra tính duy nhất khóa chính và tra cứu đa khóa `multi_key_lookup_guard.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát hiện ngay khi bảng danh mục gốc vô tình bị lặp hai dòng cùng một mã vật tư làm báo cáo nhâ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tra Cứu Theo Nhiều Khóa Kết Hợp (Mã Hàng + Mã Kho + Lô Sản Xuất) & Gỡ Bẫy Lệch Kiểu/Trùng Khóa Khiến Kết Quả Tổng Sai Lệch Ngầm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện ngay khi bảng danh mục gốc vô tình bị lặp hai dòng cùng một mã vật tư làm báo cáo nhân đôi doanh số khi ghép nối.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm tra tính duy nhất khóa chính và tra cứu đa khóa `multi_key_lookup_guard.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm tra tính duy nhất khóa chính và tra cứu đa khóa `multi_key_lookup_guard.xlsx`

**Tags:** #off1_excel_dynamic_financial #day19 #multi_column_lookup #duplicate_key_audit #lookup_performance

---

## Day 20 — Thực Hành Tổng Hợp Tra Cứu & Thống Kê: Xây Dựng Bảng Tính Lương – Phụ Cấp – Thuế TNCN Lũy Tiến Năm 2025–2026 Hoàn Toàn Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Nhóm hàm SUMIFS/COUNTIFS/MAXIFS, Tra cứu XLOOKUP hai chiều & xấp xỉ bậc thang, Tổ hợp kinh điển INDEX/XMATCH & Tra cứu đa điều kiện | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phối hợp bảng chấm công, bảng hệ số chức vụ và biểu thuế bậc thang (theo quy định thuế TNCN hiện hành 2025–2026) thành bảng lương chuẩn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 16 (Làm Chủ Toàn Diện `XLOOKUP`: Tra Cứu Ngược Trái, Giá Trị Mặc Định Khi Không Thấy, Tìm Từ Cuối Lên (`search_mode = -1`) Lấy Đơn Giá Mới Nhất): Lấy ngay lần nhập kho gần nhất của từng mặt hàng từ sổ nhật ký xếp theo thời gian mà không cần sắp x; Day 17 (Tra Cứu Hai Chiều (`XLOOKUP` Lồng `XLOOKUP`) & Dò Bậc Thang Thuế/Chiết Khấu (`match_mode = -1 / 1`) Không Cần Chuỗi `IF` Dài): Tra tự động đơn giá cước vận chuyển theo đồng thời Tỉnh đến × Mức trọng lượng hàng hóa từ bảng biểu ; Day 18 (Tổ Hợp Kinh Điển `INDEX + XMATCH / MATCH` Tương Thích Ngược Cao & Kỹ Thuật Tham Chiếu Động Tới Nhiều Bảng Theo Tên Chọn): Cho phép người xem đổi tên chi nhánh hoặc chỉ tiêu cần xem trên ô chọn để toàn bộ bảng báo cáo tự ch; Day 19 (Tra Cứu Theo Nhiều Khóa Kết Hợp (Mã Hàng + Mã Kho + Lô Sản Xuất) & Gỡ Bẫy Lệch Kiểu/Trùng Khóa Khiến Kết Quả Tổng Sai Lệch Ngầm): Phát hiện ngay khi bảng danh mục gốc vô tình bị lặp hai dòng cùng một mã vật tư làm báo cáo nhân đôi
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống tính lương và khấu trừ thuế lũy tiến tự động `payroll_tax_calculator_2026.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống tính lương và khấu trừ thuế lũy tiến tự động `payroll_tax_calculator_2026.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phối hợp bảng chấm công, bảng hệ số chức vụ và biểu thuế bậc thang (theo quy định thuế TNCN hiệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Tổng Hợp Tra Cứu & Thống Kê: Xây Dựng Bảng Tính Lương – Phụ Cấp – Thuế TNCN Lũy Tiến Năm 2025–2026 Hoàn Toàn Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phối hợp bảng chấm công, bảng hệ số chức vụ và biểu thuế bậc thang (theo quy định thuế TNCN hiện hành 2025–2026) thành bảng lương chuẩn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ thống tính lương và khấu trừ thuế lũy tiến tự động `payroll_tax_calculator_2026.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống tính lương và khấu trừ thuế lũy tiến tự động `payroll_tax_calculator_2026.xlsx`

**Tags:** #off1_excel_dynamic_financial #day20 #progressive_pit_2026 #payroll_lookup_sheet #automated_payslip

---

## Day 21 — Cơ Chế Tràn Mảng Động (`Spill Range #`): Trích Lọc Tức Thì Danh Sách Độc Nhất & Sắp Xếp Đa Điều Kiện Với `FILTER`, `UNIQUE`, `SORT`, SORTBY
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Động cơ mảng tràn Spill (#), FILTER/UNIQUE/SORT/SEQUENCE, VSTACK/CHOOSECOLS, Biến cục bộ LET, Hàm tự tạo LAMBDA & BYROW/REDUCE/GROUPBY | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo màn hình tra cứu hóa đơn quá hạn tự động co giãn số dòng ngay khi gõ tên nhân viên phụ trách mà không cần bấm nút Refresh.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Tạo Lưới Lịch Động Với `SEQUENCE` & Nhào Nặn Hình Dáng Bảng Bằng `VSTACK`, `HSTACK`, `CHOOSECOLS`, TAKE, DROP, TOCOL (Gộp dữ liệu 4 quý nằm ở 4 trang tính rời thành một bảng hợp nhất duy nhất chỉ lấy đúng 5 cột cần thiết và tự đánh số thứ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình truy vấn công nợ tương tác tức thì bằng mảng động `live_overdue_filter_app.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình truy vấn công nợ tương tác tức thì bằng mảng động `live_overdue_filter_app.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo màn hình tra cứu hóa đơn quá hạn tự động co giãn số dòng ngay khi gõ tên nhân viên phụ trác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cơ Chế Tràn Mảng Động (`Spill Range #`): Trích Lọc Tức Thì Danh Sách Độc Nhất & Sắp Xếp Đa Điều Kiện Với `FILTER`, `UNIQUE`, `SORT`, SORTBY
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo màn hình tra cứu hóa đơn quá hạn tự động co giãn số dòng ngay khi gõ tên nhân viên phụ trách mà không cần bấm nút Refresh.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình truy vấn công nợ tương tác tức thì bằng mảng động `live_overdue_filter_app.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình truy vấn công nợ tương tác tức thì bằng mảng động `live_overdue_filter_app.xlsx`

**Tags:** #off1_excel_dynamic_financial #day21 #dynamic_array_spill #filter_unique_sort #hash_spill_operator

---

## Day 22 — Tạo Lưới Lịch Động Với `SEQUENCE` & Nhào Nặn Hình Dáng Bảng Bằng `VSTACK`, `HSTACK`, `CHOOSECOLS`, TAKE, DROP, TOCOL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Động cơ mảng tràn Spill (#), FILTER/UNIQUE/SORT/SEQUENCE, VSTACK/CHOOSECOLS, Biến cục bộ LET, Hàm tự tạo LAMBDA & BYROW/REDUCE/GROUPBY | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gộp dữ liệu 4 quý nằm ở 4 trang tính rời thành một bảng hợp nhất duy nhất chỉ lấy đúng 5 cột cần thiết và tự đánh số thứ tự.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Cơ Chế Tràn Mảng Động (`Spill Range #`): Trích Lọc Tức Thì Danh Sách Độc Nhất & Sắp Xếp Đa Điều Kiện Với `FILTER`, `UNIQUE`, `SORT`, SORTBY): Tạo màn hình tra cứu hóa đơn quá hạn tự động co giãn số dòng ngay khi gõ tên nhân viên phụ trách mà 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Khai Báo Biến Trung Gian Với `LET`: Xóa Bỏ Việc Tính Lặp Cùng Một Biểu Thức Nặng 3–4 Lần Và Giúp Công Thức Dài Trở Nên Tự Giải Thích (Viết lại công thức phân tích biên lợi nhuận ròng phức tạp thành từng biến có tên rõ ràng chạy nhanh gấp đôi và dễ kiểm t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo hợp nhất 4 quý và lịch trực động bằng `VSTACK/SEQUENCE` `vstack_quarterly_merger.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo hợp nhất 4 quý và lịch trực động bằng `VSTACK/SEQUENCE` `vstack_quarterly_merger.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gộp dữ liệu 4 quý nằm ở 4 trang tính rời thành một bảng hợp nhất duy nhất chỉ lấy đúng 5 cột cầ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tạo Lưới Lịch Động Với `SEQUENCE` & Nhào Nặn Hình Dáng Bảng Bằng `VSTACK`, `HSTACK`, `CHOOSECOLS`, TAKE, DROP, TOCOL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gộp dữ liệu 4 quý nằm ở 4 trang tính rời thành một bảng hợp nhất duy nhất chỉ lấy đúng 5 cột cần thiết và tự đánh số thứ tự.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo hợp nhất 4 quý và lịch trực động bằng `VSTACK/SEQUENCE` `vstack_quarterly_merger.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo hợp nhất 4 quý và lịch trực động bằng `VSTACK/SEQUENCE` `vstack_quarterly_merger.xlsx`

**Tags:** #off1_excel_dynamic_financial #day22 #vstack_hstack_arrays #choosecols_take_drop #sequence_calendar

---

## Day 23 — Khai Báo Biến Trung Gian Với `LET`: Xóa Bỏ Việc Tính Lặp Cùng Một Biểu Thức Nặng 3–4 Lần Và Giúp Công Thức Dài Trở Nên Tự Giải Thích
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Động cơ mảng tràn Spill (#), FILTER/UNIQUE/SORT/SEQUENCE, VSTACK/CHOOSECOLS, Biến cục bộ LET, Hàm tự tạo LAMBDA & BYROW/REDUCE/GROUPBY | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết lại công thức phân tích biên lợi nhuận ròng phức tạp thành từng biến có tên rõ ràng chạy nhanh gấp đôi và dễ kiểm tra từng bước.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Cơ Chế Tràn Mảng Động (`Spill Range #`): Trích Lọc Tức Thì Danh Sách Độc Nhất & Sắp Xếp Đa Điều Kiện Với `FILTER`, `UNIQUE`, `SORT`, SORTBY): Tạo màn hình tra cứu hóa đơn quá hạn tự động co giãn số dòng ngay khi gõ tên nhân viên phụ trách mà ; Day 22 (Tạo Lưới Lịch Động Với `SEQUENCE` & Nhào Nặn Hình Dáng Bảng Bằng `VSTACK`, `HSTACK`, `CHOOSECOLS`, TAKE, DROP, TOCOL): Gộp dữ liệu 4 quý nằm ở 4 trang tính rời thành một bảng hợp nhất duy nhất chỉ lấy đúng 5 cột cần thi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Đóng Gói Công Thức Riêng Thành Hàm Tái Sử Dụng Toàn Sổ Tính Bằng `LAMBDA` (Không Cần `.xlsm` Hay Bật Macro): Đệ Quy & Tham Số Tùy Chọn `[x]` (Tự tạo hàm `=DOC_SO_TIEN_VIET(so_tien)` và `=BO_DAU_TIENG_VIET(chuoi)` gọi ngắn gọn ở bất kỳ ô nào giống hệt hàm có sẵn )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ công thức phân tích hiệu quả đơn hàng viết sạch bằng `LET` `readable_let_margin_model.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ công thức phân tích hiệu quả đơn hàng viết sạch bằng `LET` `readable_let_margin_model.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết lại công thức phân tích biên lợi nhuận ròng phức tạp thành từng biến có tên rõ ràng chạy n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khai Báo Biến Trung Gian Với `LET`: Xóa Bỏ Việc Tính Lặp Cùng Một Biểu Thức Nặng 3–4 Lần Và Giúp Công Thức Dài Trở Nên Tự Giải Thích
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết lại công thức phân tích biên lợi nhuận ròng phức tạp thành từng biến có tên rõ ràng chạy nhanh gấp đôi và dễ kiểm tra từng bước.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ công thức phân tích hiệu quả đơn hàng viết sạch bằng `LET` `readable_let_margin_model.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ công thức phân tích hiệu quả đơn hàng viết sạch bằng `LET` `readable_let_margin_model.xlsx`

**Tags:** #off1_excel_dynamic_financial #day23 #excel_let_variables #single_eval_speedup #self_documenting_formula

---

## Day 24 — Đóng Gói Công Thức Riêng Thành Hàm Tái Sử Dụng Toàn Sổ Tính Bằng `LAMBDA` (Không Cần `.xlsm` Hay Bật Macro): Đệ Quy & Tham Số Tùy Chọn `[x]`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Động cơ mảng tràn Spill (#), FILTER/UNIQUE/SORT/SEQUENCE, VSTACK/CHOOSECOLS, Biến cục bộ LET, Hàm tự tạo LAMBDA & BYROW/REDUCE/GROUPBY | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự tạo hàm `=DOC_SO_TIEN_VIET(so_tien)` và `=BO_DAU_TIENG_VIET(chuoi)` gọi ngắn gọn ở bất kỳ ô nào giống hệt hàm có sẵn của hãng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Cơ Chế Tràn Mảng Động (`Spill Range #`): Trích Lọc Tức Thì Danh Sách Độc Nhất & Sắp Xếp Đa Điều Kiện Với `FILTER`, `UNIQUE`, `SORT`, SORTBY): Tạo màn hình tra cứu hóa đơn quá hạn tự động co giãn số dòng ngay khi gõ tên nhân viên phụ trách mà ; Day 22 (Tạo Lưới Lịch Động Với `SEQUENCE` & Nhào Nặn Hình Dáng Bảng Bằng `VSTACK`, `HSTACK`, `CHOOSECOLS`, TAKE, DROP, TOCOL): Gộp dữ liệu 4 quý nằm ở 4 trang tính rời thành một bảng hợp nhất duy nhất chỉ lấy đúng 5 cột cần thi; Day 23 (Khai Báo Biến Trung Gian Với `LET`: Xóa Bỏ Việc Tính Lặp Cùng Một Biểu Thức Nặng 3–4 Lần Và Giúp Công Thức Dài Trở Nên Tự Giải Thích): Viết lại công thức phân tích biên lợi nhuận ròng phức tạp thành từng biến có tên rõ ràng chạy nhanh 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Lập Trình Hàm Bậc Cao Trên Mảng Với `MAP`, `BYROW`, `BYCOL`, `SCAN` (Lũy Kế Động) & REDUCE (Gom Gộp Đa Bảng Phức Tạp) (Tính cột tồn kho lũy kế chạy dọc mảng tràn bằng `SCAN` và tính tổng theo từng dòng trên mảng động không bị lỗi gộp toàn )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện 6 hàm nghiệp vụ tiếng Việt viết thuần `LAMBDA` `vn_business_lambda_pack.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện 6 hàm nghiệp vụ tiếng Việt viết thuần `LAMBDA` `vn_business_lambda_pack.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự tạo hàm `=DOC_SO_TIEN_VIET(so_tien)` và `=BO_DAU_TIENG_VIET(chuoi)` gọi ngắn gọn ở bất kỳ ô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đóng Gói Công Thức Riêng Thành Hàm Tái Sử Dụng Toàn Sổ Tính Bằng `LAMBDA` (Không Cần `.xlsm` Hay Bật Macro): Đệ Quy & Tham Số Tùy Chọn `[x]`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự tạo hàm `=DOC_SO_TIEN_VIET(so_tien)` và `=BO_DAU_TIENG_VIET(chuoi)` gọi ngắn gọn ở bất kỳ ô nào giống hệt hàm có sẵn của hãng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện 6 hàm nghiệp vụ tiếng Việt viết thuần `LAMBDA` `vn_business_lambda_pack.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện 6 hàm nghiệp vụ tiếng Việt viết thuần `LAMBDA` `vn_business_lambda_pack.xlsx`

**Tags:** #off1_excel_dynamic_financial #day24 #excel_lambda_custom #recursive_lambda #macro_free_udf

---

## Day 25 — Lập Trình Hàm Bậc Cao Trên Mảng Với `MAP`, `BYROW`, `BYCOL`, `SCAN` (Lũy Kế Động) & REDUCE (Gom Gộp Đa Bảng Phức Tạp)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Động cơ mảng tràn Spill (#), FILTER/UNIQUE/SORT/SEQUENCE, VSTACK/CHOOSECOLS, Biến cục bộ LET, Hàm tự tạo LAMBDA & BYROW/REDUCE/GROUPBY | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính cột tồn kho lũy kế chạy dọc mảng tràn bằng `SCAN` và tính tổng theo từng dòng trên mảng động không bị lỗi gộp toàn khối của `SUM`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Cơ Chế Tràn Mảng Động (`Spill Range #`): Trích Lọc Tức Thì Danh Sách Độc Nhất & Sắp Xếp Đa Điều Kiện Với `FILTER`, `UNIQUE`, `SORT`, SORTBY): Tạo màn hình tra cứu hóa đơn quá hạn tự động co giãn số dòng ngay khi gõ tên nhân viên phụ trách mà ; Day 22 (Tạo Lưới Lịch Động Với `SEQUENCE` & Nhào Nặn Hình Dáng Bảng Bằng `VSTACK`, `HSTACK`, `CHOOSECOLS`, TAKE, DROP, TOCOL): Gộp dữ liệu 4 quý nằm ở 4 trang tính rời thành một bảng hợp nhất duy nhất chỉ lấy đúng 5 cột cần thi; Day 23 (Khai Báo Biến Trung Gian Với `LET`: Xóa Bỏ Việc Tính Lặp Cùng Một Biểu Thức Nặng 3–4 Lần Và Giúp Công Thức Dài Trở Nên Tự Giải Thích): Viết lại công thức phân tích biên lợi nhuận ròng phức tạp thành từng biến có tên rõ ràng chạy nhanh ; Day 24 (Đóng Gói Công Thức Riêng Thành Hàm Tái Sử Dụng Toàn Sổ Tính Bằng `LAMBDA` (Không Cần `.xlsm` Hay Bật Macro): Đệ Quy & Tham Số Tùy Chọn `[x]`): Tự tạo hàm `=DOC_SO_TIEN_VIET(so_tien)` và `=BO_DAU_TIENG_VIET(chuoi)` gọi ngắn gọn ở bất kỳ ô nào g
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Nhóm Hàm Tổng Hợp Thế Hệ Mới Nhất `GROUPBY`, `PIVOTBY`, `PERCENTOF` & Biểu Thức Chính Quy Thuần Công Thức `REGEXEXTRACT / REGEXTEST` (Sinh bảng tổng hợp chéo có cột tỷ trọng phần trăm cập nhật tức thì mỗi giây mà không cần tạo và bấm làm mới PivotTable t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ thẻ kho lũy kế mảng tràn viết bằng `SCAN` & `BYROW` `running_inventory_scan.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ thẻ kho lũy kế mảng tràn viết bằng `SCAN` & `BYROW` `running_inventory_scan.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính cột tồn kho lũy kế chạy dọc mảng tràn bằng `SCAN` và tính tổng theo từng dòng trên mảng độ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình Hàm Bậc Cao Trên Mảng Với `MAP`, `BYROW`, `BYCOL`, `SCAN` (Lũy Kế Động) & REDUCE (Gom Gộp Đa Bảng Phức Tạp)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính cột tồn kho lũy kế chạy dọc mảng tràn bằng `SCAN` và tính tổng theo từng dòng trên mảng động không bị lỗi gộp toàn khối của `SUM`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ thẻ kho lũy kế mảng tràn viết bằng `SCAN` & `BYROW` `running_inventory_scan.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Sổ thẻ kho lũy kế mảng tràn viết bằng `SCAN` & `BYROW` `running_inventory_scan.xlsx`

**Tags:** #off1_excel_dynamic_financial #day25 #byrow_bycol_map #scan_running_total #reduce_accumulator

---

## Day 26 — Nhóm Hàm Tổng Hợp Thế Hệ Mới Nhất `GROUPBY`, `PIVOTBY`, `PERCENTOF` & Biểu Thức Chính Quy Thuần Công Thức `REGEXEXTRACT / REGEXTEST`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Động cơ mảng tràn Spill (#), FILTER/UNIQUE/SORT/SEQUENCE, VSTACK/CHOOSECOLS, Biến cục bộ LET, Hàm tự tạo LAMBDA & BYROW/REDUCE/GROUPBY | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sinh bảng tổng hợp chéo có cột tỷ trọng phần trăm cập nhật tức thì mỗi giây mà không cần tạo và bấm làm mới PivotTable truyền thống.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Tạo Lưới Lịch Động Với `SEQUENCE` & Nhào Nặn Hình Dáng Bảng Bằng `VSTACK`, `HSTACK`, `CHOOSECOLS`, TAKE, DROP, TOCOL): Gộp dữ liệu 4 quý nằm ở 4 trang tính rời thành một bảng hợp nhất duy nhất chỉ lấy đúng 5 cột cần thi; Day 23 (Khai Báo Biến Trung Gian Với `LET`: Xóa Bỏ Việc Tính Lặp Cùng Một Biểu Thức Nặng 3–4 Lần Và Giúp Công Thức Dài Trở Nên Tự Giải Thích): Viết lại công thức phân tích biên lợi nhuận ròng phức tạp thành từng biến có tên rõ ràng chạy nhanh ; Day 24 (Đóng Gói Công Thức Riêng Thành Hàm Tái Sử Dụng Toàn Sổ Tính Bằng `LAMBDA` (Không Cần `.xlsm` Hay Bật Macro): Đệ Quy & Tham Số Tùy Chọn `[x]`): Tự tạo hàm `=DOC_SO_TIEN_VIET(so_tien)` và `=BO_DAU_TIENG_VIET(chuoi)` gọi ngắn gọn ở bất kỳ ô nào g; Day 25 (Lập Trình Hàm Bậc Cao Trên Mảng Với `MAP`, `BYROW`, `BYCOL`, `SCAN` (Lũy Kế Động) & REDUCE (Gom Gộp Đa Bảng Phức Tạp)): Tính cột tồn kho lũy kế chạy dọc mảng tràn bằng `SCAN` và tính tổng theo từng dòng trên mảng động kh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Gỡ Bẫy Mảng Động: Lỗi Cản Đường Tràn `#SPILL!`, Đặt Mảng Động Bên Trong `Excel Table` & Tránh Hàm Dễ Bay Hơi (`OFFSET`, `INDIRECT`) Gây Đơ Máy (Thay thế hoàn toàn `INDIRECT` và `OFFSET` làm chậm toàn bộ sổ tính bằng hàm tham chiếu chỉ mục `INDEX` không bay hơi (`N)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo cơ cấu doanh thu tức thì dùng `PIVOTBY` & `REGEXEXTRACT` `instant_pivotby_regex.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo cơ cấu doanh thu tức thì dùng `PIVOTBY` & `REGEXEXTRACT` `instant_pivotby_regex.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sinh bảng tổng hợp chéo có cột tỷ trọng phần trăm cập nhật tức thì mỗi giây mà không cần tạo và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nhóm Hàm Tổng Hợp Thế Hệ Mới Nhất `GROUPBY`, `PIVOTBY`, `PERCENTOF` & Biểu Thức Chính Quy Thuần Công Thức `REGEXEXTRACT / REGEXTEST`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sinh bảng tổng hợp chéo có cột tỷ trọng phần trăm cập nhật tức thì mỗi giây mà không cần tạo và bấm làm mới PivotTable truyền thống.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo cơ cấu doanh thu tức thì dùng `PIVOTBY` & `REGEXEXTRACT` `instant_pivotby_regex.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo cơ cấu doanh thu tức thì dùng `PIVOTBY` & `REGEXEXTRACT` `instant_pivotby_regex.xlsx`

**Tags:** #off1_excel_dynamic_financial #day26 #excel_groupby_pivotby #regexextract_formula #live_summary_matrix

---

## Day 27 — Gỡ Bẫy Mảng Động: Lỗi Cản Đường Tràn `#SPILL!`, Đặt Mảng Động Bên Trong `Excel Table` & Tránh Hàm Dễ Bay Hơi (`OFFSET`, `INDIRECT`) Gây Đơ Máy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Động cơ mảng tràn Spill (#), FILTER/UNIQUE/SORT/SEQUENCE, VSTACK/CHOOSECOLS, Biến cục bộ LET, Hàm tự tạo LAMBDA & BYROW/REDUCE/GROUPBY | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay thế hoàn toàn `INDIRECT` và `OFFSET` làm chậm toàn bộ sổ tính bằng hàm tham chiếu chỉ mục `INDEX` không bay hơi (`Non-Volatile`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Khai Báo Biến Trung Gian Với `LET`: Xóa Bỏ Việc Tính Lặp Cùng Một Biểu Thức Nặng 3–4 Lần Và Giúp Công Thức Dài Trở Nên Tự Giải Thích): Viết lại công thức phân tích biên lợi nhuận ròng phức tạp thành từng biến có tên rõ ràng chạy nhanh ; Day 24 (Đóng Gói Công Thức Riêng Thành Hàm Tái Sử Dụng Toàn Sổ Tính Bằng `LAMBDA` (Không Cần `.xlsm` Hay Bật Macro): Đệ Quy & Tham Số Tùy Chọn `[x]`): Tự tạo hàm `=DOC_SO_TIEN_VIET(so_tien)` và `=BO_DAU_TIENG_VIET(chuoi)` gọi ngắn gọn ở bất kỳ ô nào g; Day 25 (Lập Trình Hàm Bậc Cao Trên Mảng Với `MAP`, `BYROW`, `BYCOL`, `SCAN` (Lũy Kế Động) & REDUCE (Gom Gộp Đa Bảng Phức Tạp)): Tính cột tồn kho lũy kế chạy dọc mảng tràn bằng `SCAN` và tính tổng theo từng dòng trên mảng động kh; Day 26 (Nhóm Hàm Tổng Hợp Thế Hệ Mới Nhất `GROUPBY`, `PIVOTBY`, `PERCENTOF` & Biểu Thức Chính Quy Thuần Công Thức `REGEXEXTRACT / REGEXTEST`): Sinh bảng tổng hợp chéo có cột tỷ trọng phần trăm cập nhật tức thì mỗi giây mà không cần tạo và bấm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `XLOOKUP`, Mảng Tràn `FILTER/VSTACK`, Hàm Tự Tạo `LET/LAMBDA` & `GROUPBY/PIVOTBY` (Hệ thống hóa trọn bộ tư duy mảng động giúp rút ngắn 80% số lượng cột phụ và công thức lặp trong sổ tính doanh nghiệp.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực hành khử hàm bay hơi tăng tốc sổ tính 50.000 dòng `non_volatile_refactor.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực hành khử hàm bay hơi tăng tốc sổ tính 50.000 dòng `non_volatile_refactor.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay thế hoàn toàn `INDIRECT` và `OFFSET` làm chậm toàn bộ sổ tính bằng hàm tham chiếu chỉ mục
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Mảng Động: Lỗi Cản Đường Tràn `#SPILL!`, Đặt Mảng Động Bên Trong `Excel Table` & Tránh Hàm Dễ Bay Hơi (`OFFSET`, `INDIRECT`) Gây Đơ Máy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế hoàn toàn `INDIRECT` và `OFFSET` làm chậm toàn bộ sổ tính bằng hàm tham chiếu chỉ mục `INDEX` không bay hơi (`Non-Volatile`).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực hành khử hàm bay hơi tăng tốc sổ tính 50.000 dòng `non_volatile_refactor.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực hành khử hàm bay hơi tăng tốc sổ tính 50.000 dòng `non_volatile_refactor.xlsx`

**Tags:** #off1_excel_dynamic_financial #day27 #spill_blocked_error #volatile_functions_trap #index_range_dynamic

---

## Day 28 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `XLOOKUP`, Mảng Tràn `FILTER/VSTACK`, Hàm Tự Tạo `LET/LAMBDA` & `GROUPBY/PIVOTBY`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) | Unit: Động cơ mảng tràn Spill (#), FILTER/UNIQUE/SORT/SEQUENCE, VSTACK/CHOOSECOLS, Biến cục bộ LET, Hàm tự tạo LAMBDA & BYROW/REDUCE/GROUPBY | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa trọn bộ tư duy mảng động giúp rút ngắn 80% số lượng cột phụ và công thức lặp trong sổ tính doanh nghiệp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Đóng Gói Công Thức Riêng Thành Hàm Tái Sử Dụng Toàn Sổ Tính Bằng `LAMBDA` (Không Cần `.xlsm` Hay Bật Macro): Đệ Quy & Tham Số Tùy Chọn `[x]`): Tự tạo hàm `=DOC_SO_TIEN_VIET(so_tien)` và `=BO_DAU_TIENG_VIET(chuoi)` gọi ngắn gọn ở bất kỳ ô nào g; Day 25 (Lập Trình Hàm Bậc Cao Trên Mảng Với `MAP`, `BYROW`, `BYCOL`, `SCAN` (Lũy Kế Động) & REDUCE (Gom Gộp Đa Bảng Phức Tạp)): Tính cột tồn kho lũy kế chạy dọc mảng tràn bằng `SCAN` và tính tổng theo từng dòng trên mảng động kh; Day 26 (Nhóm Hàm Tổng Hợp Thế Hệ Mới Nhất `GROUPBY`, `PIVOTBY`, `PERCENTOF` & Biểu Thức Chính Quy Thuần Công Thức `REGEXEXTRACT / REGEXTEST`): Sinh bảng tổng hợp chéo có cột tỷ trọng phần trăm cập nhật tức thì mỗi giây mà không cần tạo và bấm ; Day 27 (Gỡ Bẫy Mảng Động: Lỗi Cản Đường Tràn `#SPILL!`, Đặt Mảng Động Bên Trong `Excel Table` & Tránh Hàm Dễ Bay Hơi (`OFFSET`, `INDIRECT`) Gây Đơ Máy): Thay thế hoàn toàn `INDIRECT` và `OFFSET` làm chậm toàn bộ sổ tính bằng hàm tham chiếu chỉ mục `INDE
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ đề giải bài toán điều phối hàng hóa bằng thuần mảng động `ch02_dynamic_engine_suite.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ đề giải bài toán điều phối hàng hóa bằng thuần mảng động `ch02_dynamic_engine_suite.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa trọn bộ tư duy mảng động giúp rút ngắn 80% số lượng cột phụ và công thức lặp trong
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `XLOOKUP`, Mảng Tràn `FILTER/VSTACK`, Hàm Tự Tạo `LET/LAMBDA` & `GROUPBY/PIVOTBY`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa trọn bộ tư duy mảng động giúp rút ngắn 80% số lượng cột phụ và công thức lặp trong sổ tính doanh nghiệp.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ đề giải bài toán điều phối hàng hóa bằng thuần mảng động `ch02_dynamic_engine_suite.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ đề giải bài toán điều phối hàng hóa bằng thuần mảng động `ch02_dynamic_engine_suite.xlsx`

**Tags:** #off1_excel_dynamic_financial #day28 #review #xlookup_index #dynamic_arrays #let_lambda_groupby

---

# Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị

## Day 29 — Thiết Kế `Data Validation` Chuyên Sâu: Danh Sách Thả Xuống Phụ Thuộc Đa Cấp (Tỉnh → Quận/Phường) Kết Hợp Mảng Động & Chặn Nhập Trùng Mã Hóa Đơn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị | Unit: Data Validation danh sách phụ thuộc đa cấp & công thức chặn sai, Conditional Formatting theo dòng, Biểu đồ tiến độ Gantt trên ô & Icon KPI | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết công thức xác thực tùy chỉnh ngăn nhập ngày giao hàng nhỏ hơn ngày đặt hàng và từ chối mã chứng từ đã tồn tại trong cột.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Định Dạng Có Điều Kiện Bằng Công Thức (`Conditional Formatting`): Tô Sáng Toàn Dòng Theo Trạng Thái & Dựng Sơ Đồ Tiến Độ Dự Án `Gantt Chart` Trên Lưới Ô (Nắm vững quy tắc khóa cột `$C2` để bôi màu cả hàng và dựng lịch theo dõi dự án trực quan có vạch chỉ ngày hôm nay tự dịc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biểu mẫu nhập đơn hàng chống sai sót dữ liệu từ gốc `bulletproof_order_entry.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biểu mẫu nhập đơn hàng chống sai sót dữ liệu từ gốc `bulletproof_order_entry.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết công thức xác thực tùy chỉnh ngăn nhập ngày giao hàng nhỏ hơn ngày đặt hàng và từ chối mã
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế `Data Validation` Chuyên Sâu: Danh Sách Thả Xuống Phụ Thuộc Đa Cấp (Tỉnh → Quận/Phường) Kết Hợp Mảng Động & Chặn Nhập Trùng Mã Hóa Đơn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết công thức xác thực tùy chỉnh ngăn nhập ngày giao hàng nhỏ hơn ngày đặt hàng và từ chối mã chứng từ đã tồn tại trong cột.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biểu mẫu nhập đơn hàng chống sai sót dữ liệu từ gốc `bulletproof_order_entry.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Biểu mẫu nhập đơn hàng chống sai sót dữ liệu từ gốc `bulletproof_order_entry.xlsx`

**Tags:** #off1_excel_dynamic_financial #day29 #data_validation_custom #cascading_dropdowns #duplicate_entry_block

---

## Day 30 — Định Dạng Có Điều Kiện Bằng Công Thức (`Conditional Formatting`): Tô Sáng Toàn Dòng Theo Trạng Thái & Dựng Sơ Đồ Tiến Độ Dự Án `Gantt Chart` Trên Lưới Ô
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị | Unit: Data Validation danh sách phụ thuộc đa cấp & công thức chặn sai, Conditional Formatting theo dòng, Biểu đồ tiến độ Gantt trên ô & Icon KPI | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm vững quy tắc khóa cột `$C2` để bôi màu cả hàng và dựng lịch theo dõi dự án trực quan có vạch chỉ ngày hôm nay tự dịch chuyển.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Thiết Kế `Data Validation` Chuyên Sâu: Danh Sách Thả Xuống Phụ Thuộc Đa Cấp (Tỉnh → Quận/Phường) Kết Hợp Mảng Động & Chặn Nhập Trùng Mã Hóa Đơn): Viết công thức xác thực tùy chỉnh ngăn nhập ngày giao hàng nhỏ hơn ngày đặt hàng và từ chối mã chứng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Thiết Kế Thẻ Chỉ Số `KPI Cards`, Biểu Đồ Thu Nhỏ Trong Ô (`Sparklines` Xu Hướng 12 Tháng) & Thang Màu Nhiệt Độ Không Gây Nhiễu Thị Giác (Áp dụng nguyên tắc thiết kế trực quan tối giản: chỉ dùng màu đỏ cam cho các chỉ tiêu âm hoặc vượt ngưỡng cảnh báo cần hà)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng quản lý tiến độ dự án `Gantt` tự động cập nhật theo ngày `formula_gantt_tracker.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng quản lý tiến độ dự án `Gantt` tự động cập nhật theo ngày `formula_gantt_tracker.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm vững quy tắc khóa cột `$C2` để bôi màu cả hàng và dựng lịch theo dõi dự án trực quan có vạc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Định Dạng Có Điều Kiện Bằng Công Thức (`Conditional Formatting`): Tô Sáng Toàn Dòng Theo Trạng Thái & Dựng Sơ Đồ Tiến Độ Dự Án `Gantt Chart` Trên Lưới Ô
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm vững quy tắc khóa cột `$C2` để bôi màu cả hàng và dựng lịch theo dõi dự án trực quan có vạch chỉ ngày hôm nay tự dịch chuyển.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng quản lý tiến độ dự án `Gantt` tự động cập nhật theo ngày `formula_gantt_tracker.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng quản lý tiến độ dự án `Gantt` tự động cập nhật theo ngày `formula_gantt_tracker.xlsx`

**Tags:** #off1_excel_dynamic_financial #day30 #conditional_formatting #row_highlight_formula #excel_gantt_chart

---

## Day 31 — Thiết Kế Thẻ Chỉ Số `KPI Cards`, Biểu Đồ Thu Nhỏ Trong Ô (`Sparklines` Xu Hướng 12 Tháng) & Thang Màu Nhiệt Độ Không Gây Nhiễu Thị Giác
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị | Unit: Data Validation danh sách phụ thuộc đa cấp & công thức chặn sai, Conditional Formatting theo dòng, Biểu đồ tiến độ Gantt trên ô & Icon KPI | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng nguyên tắc thiết kế trực quan tối giản: chỉ dùng màu đỏ cam cho các chỉ tiêu âm hoặc vượt ngưỡng cảnh báo cần hành động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Thiết Kế `Data Validation` Chuyên Sâu: Danh Sách Thả Xuống Phụ Thuộc Đa Cấp (Tỉnh → Quận/Phường) Kết Hợp Mảng Động & Chặn Nhập Trùng Mã Hóa Đơn): Viết công thức xác thực tùy chỉnh ngăn nhập ngày giao hàng nhỏ hơn ngày đặt hàng và từ chối mã chứng; Day 30 (Định Dạng Có Điều Kiện Bằng Công Thức (`Conditional Formatting`): Tô Sáng Toàn Dòng Theo Trạng Thái & Dựng Sơ Đồ Tiến Độ Dự Án `Gantt Chart` Trên Lưới Ô): Nắm vững quy tắc khóa cột `$C2` để bôi màu cả hàng và dựng lịch theo dõi dự án trực quan có vạch chỉ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Gỡ Bẫy Vỡ Vụn Hàng Nghìn Quy Tắc `Conditional Formatting` Do Sao Chép Dán (`Copy-Paste Rule Fragmentation`) Làm Nặng Tệp Excel (Dọn sạch các vùng áp dụng bị cắt nát và khóa cách dán chỉ giá trị để giữ tệp báo cáo luôn mượt nhẹ sau nhiều tháng sử dụ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng điểm hiệu suất kinh doanh 15 cửa hàng có `Sparklines` `retail_kpi_scorecard.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng điểm hiệu suất kinh doanh 15 cửa hàng có `Sparklines` `retail_kpi_scorecard.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng nguyên tắc thiết kế trực quan tối giản: chỉ dùng màu đỏ cam cho các chỉ tiêu âm hoặc vư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Thẻ Chỉ Số `KPI Cards`, Biểu Đồ Thu Nhỏ Trong Ô (`Sparklines` Xu Hướng 12 Tháng) & Thang Màu Nhiệt Độ Không Gây Nhiễu Thị Giác
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng nguyên tắc thiết kế trực quan tối giản: chỉ dùng màu đỏ cam cho các chỉ tiêu âm hoặc vượt ngưỡng cảnh báo cần hành động.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng điểm hiệu suất kinh doanh 15 cửa hàng có `Sparklines` `retail_kpi_scorecard.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng điểm hiệu suất kinh doanh 15 cửa hàng có `Sparklines` `retail_kpi_scorecard.xlsx`

**Tags:** #off1_excel_dynamic_financial #day31 #sparklines_in_cell #heatmap_color_scales #kpi_card_layout

---

## Day 32 — Gỡ Bẫy Vỡ Vụn Hàng Nghìn Quy Tắc `Conditional Formatting` Do Sao Chép Dán (`Copy-Paste Rule Fragmentation`) Làm Nặng Tệp Excel
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị | Unit: Data Validation danh sách phụ thuộc đa cấp & công thức chặn sai, Conditional Formatting theo dòng, Biểu đồ tiến độ Gantt trên ô & Icon KPI | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dọn sạch các vùng áp dụng bị cắt nát và khóa cách dán chỉ giá trị để giữ tệp báo cáo luôn mượt nhẹ sau nhiều tháng sử dụng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Thiết Kế `Data Validation` Chuyên Sâu: Danh Sách Thả Xuống Phụ Thuộc Đa Cấp (Tỉnh → Quận/Phường) Kết Hợp Mảng Động & Chặn Nhập Trùng Mã Hóa Đơn): Viết công thức xác thực tùy chỉnh ngăn nhập ngày giao hàng nhỏ hơn ngày đặt hàng và từ chối mã chứng; Day 30 (Định Dạng Có Điều Kiện Bằng Công Thức (`Conditional Formatting`): Tô Sáng Toàn Dòng Theo Trạng Thái & Dựng Sơ Đồ Tiến Độ Dự Án `Gantt Chart` Trên Lưới Ô): Nắm vững quy tắc khóa cột `$C2` để bôi màu cả hàng và dựng lịch theo dõi dự án trực quan có vạch chỉ; Day 31 (Thiết Kế Thẻ Chỉ Số `KPI Cards`, Biểu Đồ Thu Nhỏ Trong Ô (`Sparklines` Xu Hướng 12 Tháng) & Thang Màu Nhiệt Độ Không Gây Nhiễu Thị Giác): Áp dụng nguyên tắc thiết kế trực quan tối giản: chỉ dùng màu đỏ cam cho các chỉ tiêu âm hoặc vượt ng
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình dọn dẹp quy tắc định dạng vỡ vụn `clean_cf_rules_workbook.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình dọn dẹp quy tắc định dạng vỡ vụn `clean_cf_rules_workbook.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dọn sạch các vùng áp dụng bị cắt nát và khóa cách dán chỉ giá trị để giữ tệp báo cáo luôn mượt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Vỡ Vụn Hàng Nghìn Quy Tắc `Conditional Formatting` Do Sao Chép Dán (`Copy-Paste Rule Fragmentation`) Làm Nặng Tệp Excel
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dọn sạch các vùng áp dụng bị cắt nát và khóa cách dán chỉ giá trị để giữ tệp báo cáo luôn mượt nhẹ sau nhiều tháng sử dụng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình dọn dẹp quy tắc định dạng vỡ vụn `clean_cf_rules_workbook.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình dọn dẹp quy tắc định dạng vỡ vụn `clean_cf_rules_workbook.xlsx`

**Tags:** #off1_excel_dynamic_financial #day32 #cf_rule_fragmentation #applies_to_cleanup #workbook_bloat_fix

---

## Day 33 — Làm Chủ `PivotTable` Chuẩn Thực Chiến: Bố Cục Dạng Bảng (`Tabular Layout`), Gom Nhóm Khung Giá/Tháng – Quý & Hiển Thị Tỷ Trọng `% of Parent / Running Total`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị | Unit: PivotTable chuẩn Tabular, Grouping & Calculated Fields, Slicer/Timeline liên kết đa bảng, GETPIVOTDATA & Biểu đồ Waterfall / Combo Dashboard | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tắt tự động co giãn độ rộng cột khi làm mới và khai thác các chế độ hiển thị phần trăm đóng góp sẵn có không cần viết công thức ngoài.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Điều Phối Đa Bảng `Pivot` Qua `Slicer` + `Timeline` Dùng Chung (`Report Connections`) & Hút Số Vào Biểu Mẫu Cố Định Bằng GETPIVOTDATA (Tách lớp bảng Pivot ẩn phía sau và dùng `GETPIVOTDATA` đổ số lên trang báo cáo trình bày đẹp để Slicer bấm lọc mượt mà k)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ báo cáo phân tích cơ cấu bán hàng đa chiều bằng `PivotTable` `sales_mix_pivottables.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ báo cáo phân tích cơ cấu bán hàng đa chiều bằng `PivotTable` `sales_mix_pivottables.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tắt tự động co giãn độ rộng cột khi làm mới và khai thác các chế độ hiển thị phần trăm đóng góp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Làm Chủ `PivotTable` Chuẩn Thực Chiến: Bố Cục Dạng Bảng (`Tabular Layout`), Gom Nhóm Khung Giá/Tháng – Quý & Hiển Thị Tỷ Trọng `% of Parent / Running Total`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tắt tự động co giãn độ rộng cột khi làm mới và khai thác các chế độ hiển thị phần trăm đóng góp sẵn có không cần viết công thức ngoài.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ báo cáo phân tích cơ cấu bán hàng đa chiều bằng `PivotTable` `sales_mix_pivottables.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ báo cáo phân tích cơ cấu bán hàng đa chiều bằng `PivotTable` `sales_mix_pivottables.xlsx`

**Tags:** #off1_excel_dynamic_financial #day33 #pivottable_tabular #show_values_as_pct #date_bucket_grouping

---

## Day 34 — Điều Phối Đa Bảng `Pivot` Qua `Slicer` + `Timeline` Dùng Chung (`Report Connections`) & Hút Số Vào Biểu Mẫu Cố Định Bằng GETPIVOTDATA
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị | Unit: PivotTable chuẩn Tabular, Grouping & Calculated Fields, Slicer/Timeline liên kết đa bảng, GETPIVOTDATA & Biểu đồ Waterfall / Combo Dashboard | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách lớp bảng Pivot ẩn phía sau và dùng `GETPIVOTDATA` đổ số lên trang báo cáo trình bày đẹp để Slicer bấm lọc mượt mà không vỡ khung.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Làm Chủ `PivotTable` Chuẩn Thực Chiến: Bố Cục Dạng Bảng (`Tabular Layout`), Gom Nhóm Khung Giá/Tháng – Quý & Hiển Thị Tỷ Trọng `% of Parent / Running Total`): Tắt tự động co giãn độ rộng cột khi làm mới và khai thác các chế độ hiển thị phần trăm đóng góp sẵn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Kỹ Nghệ Vẽ Biểu Đồ Thuyết Trình Ban Giám Đốc: Biểu Đồ Thác Nước (`Waterfall` Cầu Nối Lợi Nhuận), `Combo Chart` Hai Trục & Nhãn Động Tự Nổi Đỉnh/Đáy (Dùng dãy số phụ thông minh để tự động đánh dấu chấm tròn xanh ở tháng cao nhất và chấm đỏ ở tháng thấp nhất ngay trên đư)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trang báo cáo quản trị cố định bố cục điều khiển bằng `Slicer` `slicer_getpivot_report.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trang báo cáo quản trị cố định bố cục điều khiển bằng `Slicer` `slicer_getpivot_report.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách lớp bảng Pivot ẩn phía sau và dùng `GETPIVOTDATA` đổ số lên trang báo cáo trình bày đẹp để
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Điều Phối Đa Bảng `Pivot` Qua `Slicer` + `Timeline` Dùng Chung (`Report Connections`) & Hút Số Vào Biểu Mẫu Cố Định Bằng GETPIVOTDATA
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách lớp bảng Pivot ẩn phía sau và dùng `GETPIVOTDATA` đổ số lên trang báo cáo trình bày đẹp để Slicer bấm lọc mượt mà không vỡ khung.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trang báo cáo quản trị cố định bố cục điều khiển bằng `Slicer` `slicer_getpivot_report.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Trang báo cáo quản trị cố định bố cục điều khiển bằng `Slicer` `slicer_getpivot_report.xlsx`

**Tags:** #off1_excel_dynamic_financial #day34 #slicer_report_connect #getpivotdata_layout #timeline_date_filter

---

## Day 35 — Kỹ Nghệ Vẽ Biểu Đồ Thuyết Trình Ban Giám Đốc: Biểu Đồ Thác Nước (`Waterfall` Cầu Nối Lợi Nhuận), `Combo Chart` Hai Trục & Nhãn Động Tự Nổi Đỉnh/Đáy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị | Unit: PivotTable chuẩn Tabular, Grouping & Calculated Fields, Slicer/Timeline liên kết đa bảng, GETPIVOTDATA & Biểu đồ Waterfall / Combo Dashboard | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng dãy số phụ thông minh để tự động đánh dấu chấm tròn xanh ở tháng cao nhất và chấm đỏ ở tháng thấp nhất ngay trên đường xu hướng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Làm Chủ `PivotTable` Chuẩn Thực Chiến: Bố Cục Dạng Bảng (`Tabular Layout`), Gom Nhóm Khung Giá/Tháng – Quý & Hiển Thị Tỷ Trọng `% of Parent / Running Total`): Tắt tự động co giãn độ rộng cột khi làm mới và khai thác các chế độ hiển thị phần trăm đóng góp sẵn ; Day 34 (Điều Phối Đa Bảng `Pivot` Qua `Slicer` + `Timeline` Dùng Chung (`Report Connections`) & Hút Số Vào Biểu Mẫu Cố Định Bằng GETPIVOTDATA): Tách lớp bảng Pivot ẩn phía sau và dùng `GETPIVOTDATA` đổ số lên trang báo cáo trình bày đẹp để Slic
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Gỡ Bẫy `PivotTable`: Nhân Đôi Bộ Đệm `PivotCache` Làm Phình Dung Lượng Tệp Gấp 3 Lần & Rác Mục Cũ Đã Xóa Còn Nằm Trong Bộ Lọc (Chia sẻ chung một bộ đệm duy nhất cho nhiều bảng Pivot và thiết lập `Number of items to retain per field = None` để làm )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 5 biểu đồ quản trị tài chính có điểm nhấn tự động `executive_chart_gallery.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 5 biểu đồ quản trị tài chính có điểm nhấn tự động `executive_chart_gallery.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng dãy số phụ thông minh để tự động đánh dấu chấm tròn xanh ở tháng cao nhất và chấm đỏ ở thá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Nghệ Vẽ Biểu Đồ Thuyết Trình Ban Giám Đốc: Biểu Đồ Thác Nước (`Waterfall` Cầu Nối Lợi Nhuận), `Combo Chart` Hai Trục & Nhãn Động Tự Nổi Đỉnh/Đáy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng dãy số phụ thông minh để tự động đánh dấu chấm tròn xanh ở tháng cao nhất và chấm đỏ ở tháng thấp nhất ngay trên đường xu hướng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 5 biểu đồ quản trị tài chính có điểm nhấn tự động `executive_chart_gallery.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ 5 biểu đồ quản trị tài chính có điểm nhấn tự động `executive_chart_gallery.xlsx`

**Tags:** #off1_excel_dynamic_financial #day35 #waterfall_bridge_chart #min_max_chart_markers #combo_secondary_axis

---

## Day 36 — Gỡ Bẫy `PivotTable`: Nhân Đôi Bộ Đệm `PivotCache` Làm Phình Dung Lượng Tệp Gấp 3 Lần & Rác Mục Cũ Đã Xóa Còn Nằm Trong Bộ Lọc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị | Unit: PivotTable chuẩn Tabular, Grouping & Calculated Fields, Slicer/Timeline liên kết đa bảng, GETPIVOTDATA & Biểu đồ Waterfall / Combo Dashboard | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chia sẻ chung một bộ đệm duy nhất cho nhiều bảng Pivot và thiết lập `Number of items to retain per field = None` để làm sạch danh sách lọc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Làm Chủ `PivotTable` Chuẩn Thực Chiến: Bố Cục Dạng Bảng (`Tabular Layout`), Gom Nhóm Khung Giá/Tháng – Quý & Hiển Thị Tỷ Trọng `% of Parent / Running Total`): Tắt tự động co giãn độ rộng cột khi làm mới và khai thác các chế độ hiển thị phần trăm đóng góp sẵn ; Day 34 (Điều Phối Đa Bảng `Pivot` Qua `Slicer` + `Timeline` Dùng Chung (`Report Connections`) & Hút Số Vào Biểu Mẫu Cố Định Bằng GETPIVOTDATA): Tách lớp bảng Pivot ẩn phía sau và dùng `GETPIVOTDATA` đổ số lên trang báo cáo trình bày đẹp để Slic; Day 35 (Kỹ Nghệ Vẽ Biểu Đồ Thuyết Trình Ban Giám Đốc: Biểu Đồ Thác Nước (`Waterfall` Cầu Nối Lợi Nhuận), `Combo Chart` Hai Trục & Nhãn Động Tự Nổi Đỉnh/Đáy): Dùng dãy số phụ thông minh để tự động đánh dấu chấm tròn xanh ở tháng cao nhất và chấm đỏ ở tháng th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `Data Validation`, `Conditional Formatting`, `PivotTable`, `GETPIVOTDATA` & Thiết Kế Dashboard (Tổng hợp quy trình từ khóa chặt đầu vào sạch tới lắp ráp bảng điều khiển điều hành một trang màn hình.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ tính tối ưu hóa bộ đệm và làm sạch mục lọc cũ `lean_pivotcache_dashboard.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ tính tối ưu hóa bộ đệm và làm sạch mục lọc cũ `lean_pivotcache_dashboard.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chia sẻ chung một bộ đệm duy nhất cho nhiều bảng Pivot và thiết lập `Number of items to retain
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `PivotTable`: Nhân Đôi Bộ Đệm `PivotCache` Làm Phình Dung Lượng Tệp Gấp 3 Lần & Rác Mục Cũ Đã Xóa Còn Nằm Trong Bộ Lọc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chia sẻ chung một bộ đệm duy nhất cho nhiều bảng Pivot và thiết lập `Number of items to retain per field = None` để làm sạch danh sách lọc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ tính tối ưu hóa bộ đệm và làm sạch mục lọc cũ `lean_pivotcache_dashboard.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Sổ tính tối ưu hóa bộ đệm và làm sạch mục lọc cũ `lean_pivotcache_dashboard.xlsx`

**Tags:** #off1_excel_dynamic_financial #day36 #shared_pivot_cache #ghost_slicer_items #file_size_reduction

---

## Day 37 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `Data Validation`, `Conditional Formatting`, `PivotTable`, `GETPIVOTDATA` & Thiết Kế Dashboard
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị | Unit: PivotTable chuẩn Tabular, Grouping & Calculated Fields, Slicer/Timeline liên kết đa bảng, GETPIVOTDATA & Biểu đồ Waterfall / Combo Dashboard | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp quy trình từ khóa chặt đầu vào sạch tới lắp ráp bảng điều khiển điều hành một trang màn hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Làm Chủ `PivotTable` Chuẩn Thực Chiến: Bố Cục Dạng Bảng (`Tabular Layout`), Gom Nhóm Khung Giá/Tháng – Quý & Hiển Thị Tỷ Trọng `% of Parent / Running Total`): Tắt tự động co giãn độ rộng cột khi làm mới và khai thác các chế độ hiển thị phần trăm đóng góp sẵn ; Day 34 (Điều Phối Đa Bảng `Pivot` Qua `Slicer` + `Timeline` Dùng Chung (`Report Connections`) & Hút Số Vào Biểu Mẫu Cố Định Bằng GETPIVOTDATA): Tách lớp bảng Pivot ẩn phía sau và dùng `GETPIVOTDATA` đổ số lên trang báo cáo trình bày đẹp để Slic; Day 35 (Kỹ Nghệ Vẽ Biểu Đồ Thuyết Trình Ban Giám Đốc: Biểu Đồ Thác Nước (`Waterfall` Cầu Nối Lợi Nhuận), `Combo Chart` Hai Trục & Nhãn Động Tự Nổi Đỉnh/Đáy): Dùng dãy số phụ thông minh để tự động đánh dấu chấm tròn xanh ở tháng cao nhất và chấm đỏ ở tháng th; Day 36 (Gỡ Bẫy `PivotTable`: Nhân Đôi Bộ Đệm `PivotCache` Làm Phình Dung Lượng Tệp Gấp 3 Lần & Rác Mục Cũ Đã Xóa Còn Nằm Trong Bộ Lọc): Chia sẻ chung một bộ đệm duy nhất cho nhiều bảng Pivot và thiết lập `Number of items to retain per f
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng điều khiển kinh doanh một trang hoàn chỉnh `ch03_onepage_exec_dashboard.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng điều khiển kinh doanh một trang hoàn chỉnh `ch03_onepage_exec_dashboard.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp quy trình từ khóa chặt đầu vào sạch tới lắp ráp bảng điều khiển điều hành một trang mà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `Data Validation`, `Conditional Formatting`, `PivotTable`, `GETPIVOTDATA` & Thiết Kế Dashboard
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp quy trình từ khóa chặt đầu vào sạch tới lắp ráp bảng điều khiển điều hành một trang màn hình.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng điều khiển kinh doanh một trang hoàn chỉnh `ch03_onepage_exec_dashboard.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng điều khiển kinh doanh một trang hoàn chỉnh `ch03_onepage_exec_dashboard.xlsx`

**Tags:** #off1_excel_dynamic_financial #day37 #review #data_validation #pivottable_slicers #executive_dashboard

---

# Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1

## Day 38 — Toán Tài Chính Thẩm Định Dự Án Đầu Tư Thực Tế: Tại Sao Phải Dùng `XNPV` & `XIRR` (Theo Ngày Giải Ngân Thực) Thay Cho `NPV` / `IRR` Đều Kỳ?
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Thẩm định dự án XNPV/XIRR, Lịch vay nợ PMT/IPMT/PPMT, Khấu hao TSCĐ & Thuê tài sản (TT200/IFRS 16 2025–2026) & Mô hình 3 báo cáo liên kết | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính thời gian hoàn vốn có chiết khấu (`Discounted Payback`), hiện giá thuần và suất sinh lời nội bộ cho dòng tiền dự án không đều ngày.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Lập Lịch Trả Nợ Vay Ngân Hàng Đa Gói (`PMT`, `IPMT`, `PPMT`, Ân Hạn Gốc) & Bảng Khấu Hao TSCĐ `Corkscrew` (Chuẩn TT200/TT45 & IFRS 2025–2026) (Xây dựng cấu trúc xoắn ốc (`Đầu kỳ + Tăng trong kỳ - Khấu hao = Cuối kỳ`) kết nối trực tiếp chi phí lãi vay và khấu hao )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình thẩm định hiệu quả dự án mở nhà máy mới `capex_xnpv_xirr_appraisal.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình thẩm định hiệu quả dự án mở nhà máy mới `capex_xnpv_xirr_appraisal.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính thời gian hoàn vốn có chiết khấu (`Discounted Payback`), hiện giá thuần và suất sinh lời n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Toán Tài Chính Thẩm Định Dự Án Đầu Tư Thực Tế: Tại Sao Phải Dùng `XNPV` & `XIRR` (Theo Ngày Giải Ngân Thực) Thay Cho `NPV` / `IRR` Đều Kỳ?
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính thời gian hoàn vốn có chiết khấu (`Discounted Payback`), hiện giá thuần và suất sinh lời nội bộ cho dòng tiền dự án không đều ngày.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình thẩm định hiệu quả dự án mở nhà máy mới `capex_xnpv_xirr_appraisal.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình thẩm định hiệu quả dự án mở nhà máy mới `capex_xnpv_xirr_appraisal.xlsx`

**Tags:** #off1_excel_dynamic_financial #day38 #xnpv_xirr_valuation #discounted_payback #wacc_hurdle_rate

---

## Day 39 — Lập Lịch Trả Nợ Vay Ngân Hàng Đa Gói (`PMT`, `IPMT`, `PPMT`, Ân Hạn Gốc) & Bảng Khấu Hao TSCĐ `Corkscrew` (Chuẩn TT200/TT45 & IFRS 2025–2026)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Thẩm định dự án XNPV/XIRR, Lịch vay nợ PMT/IPMT/PPMT, Khấu hao TSCĐ & Thuê tài sản (TT200/IFRS 16 2025–2026) & Mô hình 3 báo cáo liên kết | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng cấu trúc xoắn ốc (`Đầu kỳ + Tăng trong kỳ - Khấu hao = Cuối kỳ`) kết nối trực tiếp chi phí lãi vay và khấu hao lên báo cáo.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Toán Tài Chính Thẩm Định Dự Án Đầu Tư Thực Tế: Tại Sao Phải Dùng `XNPV` & `XIRR` (Theo Ngày Giải Ngân Thực) Thay Cho `NPV` / `IRR` Đều Kỳ?): Tính thời gian hoàn vốn có chiết khấu (`Discounted Payback`), hiện giá thuần và suất sinh lời nội bộ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Dự Phóng Vốn Lưu Động Hoạt Động Theo Số Ngày Vòng Quay: Phải Thu (`DSO`), Tồn Kho (`DIO`), Phải Trả (`DPO`) & Chu Kỳ Tiền Mặt (`CCC`) (Định lượng chính xác tốc độ tăng doanh thu quá nóng sẽ hút cạn tiền mặt doanh nghiệp như thế nào nếu số ngày công nợ kéo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun lịch nợ vay ân hạn gốc & bảng khấu hao xoắn ốc `debt_capex_corkscrew_2026.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun lịch nợ vay ân hạn gốc & bảng khấu hao xoắn ốc `debt_capex_corkscrew_2026.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng cấu trúc xoắn ốc (`Đầu kỳ + Tăng trong kỳ - Khấu hao = Cuối kỳ`) kết nối trực tiếp chi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Lịch Trả Nợ Vay Ngân Hàng Đa Gói (`PMT`, `IPMT`, `PPMT`, Ân Hạn Gốc) & Bảng Khấu Hao TSCĐ `Corkscrew` (Chuẩn TT200/TT45 & IFRS 2025–2026)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng cấu trúc xoắn ốc (`Đầu kỳ + Tăng trong kỳ - Khấu hao = Cuối kỳ`) kết nối trực tiếp chi phí lãi vay và khấu hao lên báo cáo.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun lịch nợ vay ân hạn gốc & bảng khấu hao xoắn ốc `debt_capex_corkscrew_2026.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun lịch nợ vay ân hạn gốc & bảng khấu hao xoắn ốc `debt_capex_corkscrew_2026.xlsx`

**Tags:** #off1_excel_dynamic_financial #day39 #loan_amortization #corkscrew_schedule #tt200_ifrs_depreciation

---

## Day 40 — Dự Phóng Vốn Lưu Động Hoạt Động Theo Số Ngày Vòng Quay: Phải Thu (`DSO`), Tồn Kho (`DIO`), Phải Trả (`DPO`) & Chu Kỳ Tiền Mặt (`CCC`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Thẩm định dự án XNPV/XIRR, Lịch vay nợ PMT/IPMT/PPMT, Khấu hao TSCĐ & Thuê tài sản (TT200/IFRS 16 2025–2026) & Mô hình 3 báo cáo liên kết | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Định lượng chính xác tốc độ tăng doanh thu quá nóng sẽ hút cạn tiền mặt doanh nghiệp như thế nào nếu số ngày công nợ kéo dài.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Toán Tài Chính Thẩm Định Dự Án Đầu Tư Thực Tế: Tại Sao Phải Dùng `XNPV` & `XIRR` (Theo Ngày Giải Ngân Thực) Thay Cho `NPV` / `IRR` Đều Kỳ?): Tính thời gian hoàn vốn có chiết khấu (`Discounted Payback`), hiện giá thuần và suất sinh lời nội bộ; Day 39 (Lập Lịch Trả Nợ Vay Ngân Hàng Đa Gói (`PMT`, `IPMT`, `PPMT`, Ân Hạn Gốc) & Bảng Khấu Hao TSCĐ `Corkscrew` (Chuẩn TT200/TT45 & IFRS 2025–2026)): Xây dựng cấu trúc xoắn ốc (`Đầu kỳ + Tăng trong kỳ - Khấu hao = Cuối kỳ`) kết nối trực tiếp chi phí 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Liên Kết Trọn Vẹn Mô Hình Ba Báo Cáo Tài Chính (`KQKD P&L` ↔ `Cân Đối Kế Toán BS` ↔ `Lưu Chuyển Tiền Tệ Gián Tiếp CF` Chuẩn TT200/IFRS 2025–2026) (Khép kín vòng tuần hoàn lợi nhuận giữ lại, biến động vốn lưu động và tiền cuối kỳ sao cho chênh lệch `Tài sản - Nguồn vố)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng dự phóng nhu cầu vốn lưu động theo chu kỳ tiền mặt `working_capital_ccc_model.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng dự phóng nhu cầu vốn lưu động theo chu kỳ tiền mặt `working_capital_ccc_model.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Định lượng chính xác tốc độ tăng doanh thu quá nóng sẽ hút cạn tiền mặt doanh nghiệp như thế nà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Dự Phóng Vốn Lưu Động Hoạt Động Theo Số Ngày Vòng Quay: Phải Thu (`DSO`), Tồn Kho (`DIO`), Phải Trả (`DPO`) & Chu Kỳ Tiền Mặt (`CCC`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Định lượng chính xác tốc độ tăng doanh thu quá nóng sẽ hút cạn tiền mặt doanh nghiệp như thế nào nếu số ngày công nợ kéo dài.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng dự phóng nhu cầu vốn lưu động theo chu kỳ tiền mặt `working_capital_ccc_model.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng dự phóng nhu cầu vốn lưu động theo chu kỳ tiền mặt `working_capital_ccc_model.xlsx`

**Tags:** #off1_excel_dynamic_financial #day40 #dso_dio_dpo_days #cash_conversion_cycle #working_capital_forecast

---

## Day 41 — Liên Kết Trọn Vẹn Mô Hình Ba Báo Cáo Tài Chính (`KQKD P&L` ↔ `Cân Đối Kế Toán BS` ↔ `Lưu Chuyển Tiền Tệ Gián Tiếp CF` Chuẩn TT200/IFRS 2025–2026)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Thẩm định dự án XNPV/XIRR, Lịch vay nợ PMT/IPMT/PPMT, Khấu hao TSCĐ & Thuê tài sản (TT200/IFRS 16 2025–2026) & Mô hình 3 báo cáo liên kết | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khép kín vòng tuần hoàn lợi nhuận giữ lại, biến động vốn lưu động và tiền cuối kỳ sao cho chênh lệch `Tài sản - Nguồn vốn = 0` mọi tháng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Toán Tài Chính Thẩm Định Dự Án Đầu Tư Thực Tế: Tại Sao Phải Dùng `XNPV` & `XIRR` (Theo Ngày Giải Ngân Thực) Thay Cho `NPV` / `IRR` Đều Kỳ?): Tính thời gian hoàn vốn có chiết khấu (`Discounted Payback`), hiện giá thuần và suất sinh lời nội bộ; Day 39 (Lập Lịch Trả Nợ Vay Ngân Hàng Đa Gói (`PMT`, `IPMT`, `PPMT`, Ân Hạn Gốc) & Bảng Khấu Hao TSCĐ `Corkscrew` (Chuẩn TT200/TT45 & IFRS 2025–2026)): Xây dựng cấu trúc xoắn ốc (`Đầu kỳ + Tăng trong kỳ - Khấu hao = Cuối kỳ`) kết nối trực tiếp chi phí ; Day 40 (Dự Phóng Vốn Lưu Động Hoạt Động Theo Số Ngày Vòng Quay: Phải Thu (`DSO`), Tồn Kho (`DIO`), Phải Trả (`DPO`) & Chu Kỳ Tiền Mặt (`CCC`)): Định lượng chính xác tốc độ tăng doanh thu quá nóng sẽ hút cạn tiền mặt doanh nghiệp như thế nào nếu
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình 3 báo cáo tài chính liên kết tự động cân bằng `three_statement_linked_2026.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình 3 báo cáo tài chính liên kết tự động cân bằng `three_statement_linked_2026.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khép kín vòng tuần hoàn lợi nhuận giữ lại, biến động vốn lưu động và tiền cuối kỳ sao cho chênh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Liên Kết Trọn Vẹn Mô Hình Ba Báo Cáo Tài Chính (`KQKD P&L` ↔ `Cân Đối Kế Toán BS` ↔ `Lưu Chuyển Tiền Tệ Gián Tiếp CF` Chuẩn TT200/IFRS 2025–2026)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khép kín vòng tuần hoàn lợi nhuận giữ lại, biến động vốn lưu động và tiền cuối kỳ sao cho chênh lệch `Tài sản - Nguồn vốn = 0` mọi tháng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình 3 báo cáo tài chính liên kết tự động cân bằng `three_statement_linked_2026.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình 3 báo cáo tài chính liên kết tự động cân bằng `three_statement_linked_2026.xlsx`

**Tags:** #off1_excel_dynamic_financial #day41 #three_statement_model #indirect_cash_flow #balance_sheet_check

---

## Day 42 — Phân Tích Độ Nhạy Hai Chiều (`2D Data Table`), Công Tắc Kịch Bản (`Base / Upside / Downside Case` Với `INDEX`) & Tìm Điểm Hòa Vốn Bằng `Goal Seek`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép hội đồng quản trị gạt một nút chọn kịch bản để xem ngay mức đáy tiền mặt và ngưỡng sản lượng hòa vốn tương ứng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Bài Toán Tối Ưu Hóa Phân Bổ Nguồn Lực Có Ràng Buộc Bằng `Excel Solver` (`Simplex LP`): Cực Đại Lợi Nhuận Dưới Giới Hạn Giờ Máy & Tồn Kho (Thiết lập hàm mục tiêu, các biến quyết định nguyên dương và các bất phương trình giới hạn năng lực nhà máy để tìm cơ cấu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng phân tích độ nhạy lợi nhuận & công tắc 3 kịch bản `scenario_sensitivity_deck.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng phân tích độ nhạy lợi nhuận & công tắc 3 kịch bản `scenario_sensitivity_deck.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép hội đồng quản trị gạt một nút chọn kịch bản để xem ngay mức đáy tiền mặt và ngưỡng sản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tích Độ Nhạy Hai Chiều (`2D Data Table`), Công Tắc Kịch Bản (`Base / Upside / Downside Case` Với `INDEX`) & Tìm Điểm Hòa Vốn Bằng `Goal Seek`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép hội đồng quản trị gạt một nút chọn kịch bản để xem ngay mức đáy tiền mặt và ngưỡng sản lượng hòa vốn tương ứng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng phân tích độ nhạy lợi nhuận & công tắc 3 kịch bản `scenario_sensitivity_deck.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng phân tích độ nhạy lợi nhuận & công tắc 3 kịch bản `scenario_sensitivity_deck.xlsx`

**Tags:** #off1_excel_dynamic_financial #day42 #two_way_data_table #scenario_switch_index #breakeven_goal_seek

---

## Day 43 — Bài Toán Tối Ưu Hóa Phân Bổ Nguồn Lực Có Ràng Buộc Bằng `Excel Solver` (`Simplex LP`): Cực Đại Lợi Nhuận Dưới Giới Hạn Giờ Máy & Tồn Kho
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập hàm mục tiêu, các biến quyết định nguyên dương và các bất phương trình giới hạn năng lực nhà máy để tìm cơ cấu sản xuất tối ưu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Phân Tích Độ Nhạy Hai Chiều (`2D Data Table`), Công Tắc Kịch Bản (`Base / Upside / Downside Case` Với `INDEX`) & Tìm Điểm Hòa Vốn Bằng `Goal Seek`): Cho phép hội đồng quản trị gạt một nút chọn kịch bản để xem ngay mức đáy tiền mặt và ngưỡng sản lượn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Kiểm Toán Mô Hình Tài Chính & Gỡ Bẫy Tham Chiếu Vòng (`Circular Reference` Giữa Lãi Vay Thấu Chi Và Tiền Cuối Kỳ) Bằng Công Tắc Ngắt Mạch (Thiết lập trang tổng hợp cờ kiểm tra chéo (`Master Error Check Banner`) báo động ngay ở đầu mọi trang nếu phát hiện lệch)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình tối ưu hóa kế hoạch sản xuất & vận tải bằng `Solver` `production_mix_solver.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình tối ưu hóa kế hoạch sản xuất & vận tải bằng `Solver` `production_mix_solver.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập hàm mục tiêu, các biến quyết định nguyên dương và các bất phương trình giới hạn năng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bài Toán Tối Ưu Hóa Phân Bổ Nguồn Lực Có Ràng Buộc Bằng `Excel Solver` (`Simplex LP`): Cực Đại Lợi Nhuận Dưới Giới Hạn Giờ Máy & Tồn Kho
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập hàm mục tiêu, các biến quyết định nguyên dương và các bất phương trình giới hạn năng lực nhà máy để tìm cơ cấu sản xuất tối ưu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình tối ưu hóa kế hoạch sản xuất & vận tải bằng `Solver` `production_mix_solver.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình tối ưu hóa kế hoạch sản xuất & vận tải bằng `Solver` `production_mix_solver.xlsx`

**Tags:** #off1_excel_dynamic_financial #day43 #excel_solver_simplex #constrained_optimization #resource_allocation

---

## Day 44 — Kiểm Toán Mô Hình Tài Chính & Gỡ Bẫy Tham Chiếu Vòng (`Circular Reference` Giữa Lãi Vay Thấu Chi Và Tiền Cuối Kỳ) Bằng Công Tắc Ngắt Mạch
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập trang tổng hợp cờ kiểm tra chéo (`Master Error Check Banner`) báo động ngay ở đầu mọi trang nếu phát hiện lệch cân đối hoặc lỗi số học.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Phân Tích Độ Nhạy Hai Chiều (`2D Data Table`), Công Tắc Kịch Bản (`Base / Upside / Downside Case` Với `INDEX`) & Tìm Điểm Hòa Vốn Bằng `Goal Seek`): Cho phép hội đồng quản trị gạt một nút chọn kịch bản để xem ngay mức đáy tiền mặt và ngưỡng sản lượn; Day 43 (Bài Toán Tối Ưu Hóa Phân Bổ Nguồn Lực Có Ràng Buộc Bằng `Excel Solver` (`Simplex LP`): Cực Đại Lợi Nhuận Dưới Giới Hạn Giờ Máy & Tồn Kho): Thiết lập hàm mục tiêu, các biến quyết định nguyên dương và các bất phương trình giới hạn năng lực n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 1: Kiểm Chứng Thẩm Định `XNPV/XIRR`, Mô Hình 3 Báo Cáo, Phân Tích Độ Nhạy & Tối Ưu `Solver` (Rà soát toàn bộ tiêu chuẩn thiết kế mô hình bảng tính minh bạch, không chứa số gõ chết trong công thức trước khi làm đồ )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung kiểm toán công thức và xử lý vòng lặp lãi vay `model_integrity_auditor.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung kiểm toán công thức và xử lý vòng lặp lãi vay `model_integrity_auditor.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập trang tổng hợp cờ kiểm tra chéo (`Master Error Check Banner`) báo động ngay ở đầu mọi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Toán Mô Hình Tài Chính & Gỡ Bẫy Tham Chiếu Vòng (`Circular Reference` Giữa Lãi Vay Thấu Chi Và Tiền Cuối Kỳ) Bằng Công Tắc Ngắt Mạch
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập trang tổng hợp cờ kiểm tra chéo (`Master Error Check Banner`) báo động ngay ở đầu mọi trang nếu phát hiện lệch cân đối hoặc lỗi số học.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung kiểm toán công thức và xử lý vòng lặp lãi vay `model_integrity_auditor.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung kiểm toán công thức và xử lý vòng lặp lãi vay `model_integrity_auditor.xlsx`

**Tags:** #off1_excel_dynamic_financial #day44 #circular_ref_breaker #master_error_flags #formula_trace_audit

---

## Day 45 — Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 1: Kiểm Chứng Thẩm Định `XNPV/XIRR`, Mô Hình 3 Báo Cáo, Phân Tích Độ Nhạy & Tối Ưu `Solver`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rà soát toàn bộ tiêu chuẩn thiết kế mô hình bảng tính minh bạch, không chứa số gõ chết trong công thức trước khi làm đồ án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Phân Tích Độ Nhạy Hai Chiều (`2D Data Table`), Công Tắc Kịch Bản (`Base / Upside / Downside Case` Với `INDEX`) & Tìm Điểm Hòa Vốn Bằng `Goal Seek`): Cho phép hội đồng quản trị gạt một nút chọn kịch bản để xem ngay mức đáy tiền mặt và ngưỡng sản lượn; Day 43 (Bài Toán Tối Ưu Hóa Phân Bổ Nguồn Lực Có Ràng Buộc Bằng `Excel Solver` (`Simplex LP`): Cực Đại Lợi Nhuận Dưới Giới Hạn Giờ Máy & Tồn Kho): Thiết lập hàm mục tiêu, các biến quyết định nguyên dương và các bất phương trình giới hạn năng lực n; Day 44 (Kiểm Toán Mô Hình Tài Chính & Gỡ Bẫy Tham Chiếu Vòng (`Circular Reference` Giữa Lãi Vay Thấu Chi Và Tiền Cuối Kỳ) Bằng Công Tắc Ngắt Mạch): Thiết lập trang tổng hợp cờ kiểm tra chéo (`Master Error Check Banner`) báo động ngay ở đầu mọi tran
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Capstone Khóa 1 (Ngày 1/5): Thiết Kế Kiến Trúc Sổ Kế Hoạch 36 Tháng, Trang Giả Định Kinh Tế Vĩ Mô & Động Cơ Dự Báo Doanh Thu – Giá Vốn Bằng Mảng Động (Xây dựng tầng giả định tách biệt hoàn toàn và tính doanh thu chi tiết theo kênh × dòng sản phẩm có yếu tố mùa vụ bằng `L)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Danh mục 25 tiêu chuẩn vàng kiểm định mô hình tài chính `ch04_financial_model_checklist.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Danh mục 25 tiêu chuẩn vàng kiểm định mô hình tài chính `ch04_financial_model_checklist.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rà soát toàn bộ tiêu chuẩn thiết kế mô hình bảng tính minh bạch, không chứa số gõ chết trong cô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 1: Kiểm Chứng Thẩm Định `XNPV/XIRR`, Mô Hình 3 Báo Cáo, Phân Tích Độ Nhạy & Tối Ưu `Solver`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát toàn bộ tiêu chuẩn thiết kế mô hình bảng tính minh bạch, không chứa số gõ chết trong công thức trước khi làm đồ án.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Danh mục 25 tiêu chuẩn vàng kiểm định mô hình tài chính `ch04_financial_model_checklist.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Danh mục 25 tiêu chuẩn vàng kiểm định mô hình tài chính `ch04_financial_model_checklist.xlsx`

**Tags:** #off1_excel_dynamic_financial #day45 #review #xnpv_xirr #three_statement #sensitivity_solver

---

## Day 46 — Capstone Khóa 1 (Ngày 1/5): Thiết Kế Kiến Trúc Sổ Kế Hoạch 36 Tháng, Trang Giả Định Kinh Tế Vĩ Mô & Động Cơ Dự Báo Doanh Thu – Giá Vốn Bằng Mảng Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng tầng giả định tách biệt hoàn toàn và tính doanh thu chi tiết theo kênh × dòng sản phẩm có yếu tố mùa vụ bằng `LET` & `LAMBDA`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Phân Tích Độ Nhạy Hai Chiều (`2D Data Table`), Công Tắc Kịch Bản (`Base / Upside / Downside Case` Với `INDEX`) & Tìm Điểm Hòa Vốn Bằng `Goal Seek`): Cho phép hội đồng quản trị gạt một nút chọn kịch bản để xem ngay mức đáy tiền mặt và ngưỡng sản lượn; Day 43 (Bài Toán Tối Ưu Hóa Phân Bổ Nguồn Lực Có Ràng Buộc Bằng `Excel Solver` (`Simplex LP`): Cực Đại Lợi Nhuận Dưới Giới Hạn Giờ Máy & Tồn Kho): Thiết lập hàm mục tiêu, các biến quyết định nguyên dương và các bất phương trình giới hạn năng lực n; Day 44 (Kiểm Toán Mô Hình Tài Chính & Gỡ Bẫy Tham Chiếu Vòng (`Circular Reference` Giữa Lãi Vay Thấu Chi Và Tiền Cuối Kỳ) Bằng Công Tắc Ngắt Mạch): Thiết lập trang tổng hợp cờ kiểm tra chéo (`Master Error Check Banner`) báo động ngay ở đầu mọi tran; Day 45 (Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 1: Kiểm Chứng Thẩm Định `XNPV/XIRR`, Mô Hình 3 Báo Cáo, Phân Tích Độ Nhạy & Tối Ưu `Solver`): Rà soát toàn bộ tiêu chuẩn thiết kế mô hình bảng tính minh bạch, không chứa số gõ chết trong công th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Capstone Khóa 1 (Ngày 2/5): Xây Dựng Lịch Định Biên Nhân Sự (`Headcount`), Chi Phí Hoạt Động `OPEX`, Khấu Hao `CAPEX` & Lịch Vay Trả Nợ Ngân Hàng (Tính tự động quỹ lương, bảo hiểm bắt buộc, khấu hao tài sản mua mới theo từng tháng và lịch trả gốc lãi vay (áp dụng chu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ giả định và dự phóng doanh thu – giá vốn 36 tháng `cap1_d1_revenue_cogs_engine.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ giả định và dự phóng doanh thu – giá vốn 36 tháng `cap1_d1_revenue_cogs_engine.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng tầng giả định tách biệt hoàn toàn và tính doanh thu chi tiết theo kênh × dòng sản phẩm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 1/5): Thiết Kế Kiến Trúc Sổ Kế Hoạch 36 Tháng, Trang Giả Định Kinh Tế Vĩ Mô & Động Cơ Dự Báo Doanh Thu – Giá Vốn Bằng Mảng Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng tầng giả định tách biệt hoàn toàn và tính doanh thu chi tiết theo kênh × dòng sản phẩm có yếu tố mùa vụ bằng `LET` & `LAMBDA`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ giả định và dự phóng doanh thu – giá vốn 36 tháng `cap1_d1_revenue_cogs_engine.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ giả định và dự phóng doanh thu – giá vốn 36 tháng `cap1_d1_revenue_cogs_engine.xlsx`

**Tags:** #off1_excel_dynamic_financial #day46 #driver_based_revenue #seasonality_lambda #assumptions_control_tab

---

## Day 47 — Capstone Khóa 1 (Ngày 2/5): Xây Dựng Lịch Định Biên Nhân Sự (`Headcount`), Chi Phí Hoạt Động `OPEX`, Khấu Hao `CAPEX` & Lịch Vay Trả Nợ Ngân Hàng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính tự động quỹ lương, bảo hiểm bắt buộc, khấu hao tài sản mua mới theo từng tháng và lịch trả gốc lãi vay (áp dụng chuẩn 2025–2026).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 43 (Bài Toán Tối Ưu Hóa Phân Bổ Nguồn Lực Có Ràng Buộc Bằng `Excel Solver` (`Simplex LP`): Cực Đại Lợi Nhuận Dưới Giới Hạn Giờ Máy & Tồn Kho): Thiết lập hàm mục tiêu, các biến quyết định nguyên dương và các bất phương trình giới hạn năng lực n; Day 44 (Kiểm Toán Mô Hình Tài Chính & Gỡ Bẫy Tham Chiếu Vòng (`Circular Reference` Giữa Lãi Vay Thấu Chi Và Tiền Cuối Kỳ) Bằng Công Tắc Ngắt Mạch): Thiết lập trang tổng hợp cờ kiểm tra chéo (`Master Error Check Banner`) báo động ngay ở đầu mọi tran; Day 45 (Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 1: Kiểm Chứng Thẩm Định `XNPV/XIRR`, Mô Hình 3 Báo Cáo, Phân Tích Độ Nhạy & Tối Ưu `Solver`): Rà soát toàn bộ tiêu chuẩn thiết kế mô hình bảng tính minh bạch, không chứa số gõ chết trong công th; Day 46 (Capstone Khóa 1 (Ngày 1/5): Thiết Kế Kiến Trúc Sổ Kế Hoạch 36 Tháng, Trang Giả Định Kinh Tế Vĩ Mô & Động Cơ Dự Báo Doanh Thu – Giá Vốn Bằng Mảng Động): Xây dựng tầng giả định tách biệt hoàn toàn và tính doanh thu chi tiết theo kênh × dòng sản phẩm có y
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Capstone Khóa 1 (Ngày 3/5): Khép Kín Ba Báo Cáo Tài Chính Tháng & Năm (`P&L`, `BS`, `Cash Flow` Chuẩn TT200/IFRS 2025–2026) Kèm Chuyển Lỗ Thuế TNDN (Hoàn thiện cơ chế kết chuyển lỗ tính thuế tự động, vốn lưu động theo vòng quay ngày và chứng minh cân bằng Bảng cân đối )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ nhân sự, tài sản cố định và lịch vay vốn `cap1_d2_opex_capex_debt.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ nhân sự, tài sản cố định và lịch vay vốn `cap1_d2_opex_capex_debt.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính tự động quỹ lương, bảo hiểm bắt buộc, khấu hao tài sản mua mới theo từng tháng và lịch trả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 2/5): Xây Dựng Lịch Định Biên Nhân Sự (`Headcount`), Chi Phí Hoạt Động `OPEX`, Khấu Hao `CAPEX` & Lịch Vay Trả Nợ Ngân Hàng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính tự động quỹ lương, bảo hiểm bắt buộc, khấu hao tài sản mua mới theo từng tháng và lịch trả gốc lãi vay (áp dụng chuẩn 2025–2026).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ nhân sự, tài sản cố định và lịch vay vốn `cap1_d2_opex_capex_debt.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ nhân sự, tài sản cố định và lịch vay vốn `cap1_d2_opex_capex_debt.xlsx`

**Tags:** #off1_excel_dynamic_financial #day47 #headcount_opex_plan #capex_corkscrew_schedule #bank_debt_facility

---

## Day 48 — Capstone Khóa 1 (Ngày 3/5): Khép Kín Ba Báo Cáo Tài Chính Tháng & Năm (`P&L`, `BS`, `Cash Flow` Chuẩn TT200/IFRS 2025–2026) Kèm Chuyển Lỗ Thuế TNDN
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện cơ chế kết chuyển lỗ tính thuế tự động, vốn lưu động theo vòng quay ngày và chứng minh cân bằng Bảng cân đối bằng 0 tuyệt đối suốt 36 kỳ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 44 (Kiểm Toán Mô Hình Tài Chính & Gỡ Bẫy Tham Chiếu Vòng (`Circular Reference` Giữa Lãi Vay Thấu Chi Và Tiền Cuối Kỳ) Bằng Công Tắc Ngắt Mạch): Thiết lập trang tổng hợp cờ kiểm tra chéo (`Master Error Check Banner`) báo động ngay ở đầu mọi tran; Day 45 (Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 1: Kiểm Chứng Thẩm Định `XNPV/XIRR`, Mô Hình 3 Báo Cáo, Phân Tích Độ Nhạy & Tối Ưu `Solver`): Rà soát toàn bộ tiêu chuẩn thiết kế mô hình bảng tính minh bạch, không chứa số gõ chết trong công th; Day 46 (Capstone Khóa 1 (Ngày 1/5): Thiết Kế Kiến Trúc Sổ Kế Hoạch 36 Tháng, Trang Giả Định Kinh Tế Vĩ Mô & Động Cơ Dự Báo Doanh Thu – Giá Vốn Bằng Mảng Động): Xây dựng tầng giả định tách biệt hoàn toàn và tính doanh thu chi tiết theo kênh × dòng sản phẩm có y; Day 47 (Capstone Khóa 1 (Ngày 2/5): Xây Dựng Lịch Định Biên Nhân Sự (`Headcount`), Chi Phí Hoạt Động `OPEX`, Khấu Hao `CAPEX` & Lịch Vay Trả Nợ Ngân Hàng): Tính tự động quỹ lương, bảo hiểm bắt buộc, khấu hao tài sản mua mới theo từng tháng và lịch trả gốc 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Capstone Khóa 1 (Ngày 4/5): Định Giá Dòng Tiền Tự Do (`DCF / XNPV / XIRR`), Kịch Bản Chịu Đựng Khủng Hoảng (`Stress Test`) & Tối Ưu Ngân Sách Quảng Cáo `Solver` (Đánh giá sức chịu đựng thanh khoản khi doanh thu sụt 25% và tìm phương án phân bổ ngân sách tiếp thị mang lại biên lợi n)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình 3 báo cáo tài chính 36 tháng cân bằng 100% `cap1_d3_integrated_3statements.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình 3 báo cáo tài chính 36 tháng cân bằng 100% `cap1_d3_integrated_3statements.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện cơ chế kết chuyển lỗ tính thuế tự động, vốn lưu động theo vòng quay ngày và chứng mi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 3/5): Khép Kín Ba Báo Cáo Tài Chính Tháng & Năm (`P&L`, `BS`, `Cash Flow` Chuẩn TT200/IFRS 2025–2026) Kèm Chuyển Lỗ Thuế TNDN
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện cơ chế kết chuyển lỗ tính thuế tự động, vốn lưu động theo vòng quay ngày và chứng minh cân bằng Bảng cân đối bằng 0 tuyệt đối suốt 36 kỳ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình 3 báo cáo tài chính 36 tháng cân bằng 100% `cap1_d3_integrated_3statements.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình 3 báo cáo tài chính 36 tháng cân bằng 100% `cap1_d3_integrated_3statements.xlsx`

**Tags:** #off1_excel_dynamic_financial #day48 #monthly_annual_rollup #tax_loss_carryforward #zero_balance_diff

---

## Day 49 — Capstone Khóa 1 (Ngày 4/5): Định Giá Dòng Tiền Tự Do (`DCF / XNPV / XIRR`), Kịch Bản Chịu Đựng Khủng Hoảng (`Stress Test`) & Tối Ưu Ngân Sách Quảng Cáo `Solver`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đánh giá sức chịu đựng thanh khoản khi doanh thu sụt 25% và tìm phương án phân bổ ngân sách tiếp thị mang lại biên lợi nhuận cao nhất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 45 (Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 1: Kiểm Chứng Thẩm Định `XNPV/XIRR`, Mô Hình 3 Báo Cáo, Phân Tích Độ Nhạy & Tối Ưu `Solver`): Rà soát toàn bộ tiêu chuẩn thiết kế mô hình bảng tính minh bạch, không chứa số gõ chết trong công th; Day 46 (Capstone Khóa 1 (Ngày 1/5): Thiết Kế Kiến Trúc Sổ Kế Hoạch 36 Tháng, Trang Giả Định Kinh Tế Vĩ Mô & Động Cơ Dự Báo Doanh Thu – Giá Vốn Bằng Mảng Động): Xây dựng tầng giả định tách biệt hoàn toàn và tính doanh thu chi tiết theo kênh × dòng sản phẩm có y; Day 47 (Capstone Khóa 1 (Ngày 2/5): Xây Dựng Lịch Định Biên Nhân Sự (`Headcount`), Chi Phí Hoạt Động `OPEX`, Khấu Hao `CAPEX` & Lịch Vay Trả Nợ Ngân Hàng): Tính tự động quỹ lương, bảo hiểm bắt buộc, khấu hao tài sản mua mới theo từng tháng và lịch trả gốc ; Day 48 (Capstone Khóa 1 (Ngày 3/5): Khép Kín Ba Báo Cáo Tài Chính Tháng & Năm (`P&L`, `BS`, `Cash Flow` Chuẩn TT200/IFRS 2025–2026) Kèm Chuyển Lỗ Thuế TNDN): Hoàn thiện cơ chế kết chuyển lỗ tính thuế tự động, vốn lưu động theo vòng quay ngày và chứng minh câ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Capstone Khóa 1 (Ngày 5/5): Lắp Ráp Trang `Executive Dashboard` Tương Tác (`Waterfall`, `KPI Cards`, `Sparklines`, Công Tắc Kịch Bản) & Kiểm Toán Bàn Giao (Hoàn thiện trang điều hành tổng hợp dành cho Ban giám đốc kèm thanh kiểm tra toàn vẹn mô hình xanh 100% và hướng dẫn sử )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ định giá DCF, kiểm tra sức chịu đựng & tối ưu `Solver` `cap1_d4_dcf_stress_solver.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ định giá DCF, kiểm tra sức chịu đựng & tối ưu `Solver` `cap1_d4_dcf_stress_solver.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đánh giá sức chịu đựng thanh khoản khi doanh thu sụt 25% và tìm phương án phân bổ ngân sách tiế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 4/5): Định Giá Dòng Tiền Tự Do (`DCF / XNPV / XIRR`), Kịch Bản Chịu Đựng Khủng Hoảng (`Stress Test`) & Tối Ưu Ngân Sách Quảng Cáo `Solver`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đánh giá sức chịu đựng thanh khoản khi doanh thu sụt 25% và tìm phương án phân bổ ngân sách tiếp thị mang lại biên lợi nhuận cao nhất.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ định giá DCF, kiểm tra sức chịu đựng & tối ưu `Solver` `cap1_d4_dcf_stress_solver.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ định giá DCF, kiểm tra sức chịu đựng & tối ưu `Solver` `cap1_d4_dcf_stress_solver.xlsx`

**Tags:** #off1_excel_dynamic_financial #day49 #dcf_free_cashflow #liquidity_stress_test #marketing_budget_solver

---

## Day 50 — Capstone Khóa 1 (Ngày 5/5): Lắp Ráp Trang `Executive Dashboard` Tương Tác (`Waterfall`, `KPI Cards`, `Sparklines`, Công Tắc Kịch Bản) & Kiểm Toán Bàn Giao
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp | Chương: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 | Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện trang điều hành tổng hợp dành cho Ban giám đốc kèm thanh kiểm tra toàn vẹn mô hình xanh 100% và hướng dẫn sử dụng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Capstone Khóa 1 (Ngày 1/5): Thiết Kế Kiến Trúc Sổ Kế Hoạch 36 Tháng, Trang Giả Định Kinh Tế Vĩ Mô & Động Cơ Dự Báo Doanh Thu – Giá Vốn Bằng Mảng Động): Xây dựng tầng giả định tách biệt hoàn toàn và tính doanh thu chi tiết theo kênh × dòng sản phẩm có y; Day 47 (Capstone Khóa 1 (Ngày 2/5): Xây Dựng Lịch Định Biên Nhân Sự (`Headcount`), Chi Phí Hoạt Động `OPEX`, Khấu Hao `CAPEX` & Lịch Vay Trả Nợ Ngân Hàng): Tính tự động quỹ lương, bảo hiểm bắt buộc, khấu hao tài sản mua mới theo từng tháng và lịch trả gốc ; Day 48 (Capstone Khóa 1 (Ngày 3/5): Khép Kín Ba Báo Cáo Tài Chính Tháng & Năm (`P&L`, `BS`, `Cash Flow` Chuẩn TT200/IFRS 2025–2026) Kèm Chuyển Lỗ Thuế TNDN): Hoàn thiện cơ chế kết chuyển lỗ tính thuế tự động, vốn lưu động theo vòng quay ngày và chứng minh câ; Day 49 (Capstone Khóa 1 (Ngày 4/5): Định Giá Dòng Tiền Tự Do (`DCF / XNPV / XIRR`), Kịch Bản Chịu Đựng Khủng Hoảng (`Stress Test`) & Tối Ưu Ngân Sách Quảng Cáo `Solver`): Đánh giá sức chịu đựng thanh khoản khi doanh thu sụt 25% và tìm phương án phân bổ ngân sách tiếp thị
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ mô hình tài chính & Dashboard điều hành hoàn chỉnh `cap1_corporate_fpna_suite_v1.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ mô hình tài chính & Dashboard điều hành hoàn chỉnh `cap1_corporate_fpna_suite_v1.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện trang điều hành tổng hợp dành cho Ban giám đốc kèm thanh kiểm tra toàn vẹn mô hình x
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 5/5): Lắp Ráp Trang `Executive Dashboard` Tương Tác (`Waterfall`, `KPI Cards`, `Sparklines`, Công Tắc Kịch Bản) & Kiểm Toán Bàn Giao
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện trang điều hành tổng hợp dành cho Ban giám đốc kèm thanh kiểm tra toàn vẹn mô hình xanh 100% và hướng dẫn sử dụng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ mô hình tài chính & Dashboard điều hành hoàn chỉnh `cap1_corporate_fpna_suite_v1.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ mô hình tài chính & Dashboard điều hành hoàn chỉnh `cap1_corporate_fpna_suite_v1.xlsx`

**Tags:** #off1_excel_dynamic_financial #day50 #fpna_exec_cockpit #audit_banner_green #boardroom_ready_model

---
