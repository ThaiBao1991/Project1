# Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence

> **Mã khóa:** `off2_power_query_dax_bi` · **Tổng số ngày:** 46 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** off1_excel_dynamic_financial
> **Mục tiêu:** Nâng cấp toàn diện kỹ năng xử lý dữ liệu từ vài vạn dòng trên bảng tính lên hàng triệu dòng tự động hóa hoàn toàn: làm chủ đường ống `ETL` bằng `Power Query` và ngôn ngữ hàm `M` (`Folder.Files`, `Unpivot`, `Anti-Join` đối soát lệch, `Custom Functions`, `List.Accumulate`, cách ly lỗi `try...otherwise`, gọi `REST API` phân trang, tối ưu `Query Folding`); thiết kế mô hình `Star Schema` nén cột `VertiPaq`; và chinh phục trọn vẹn `Power Pivot DAX` (`CALCULATE`, `TREATAS`, `Time Intelligence`, `Price-Volume-Mix`, `ABC Pareto`, báo cáo `CUBEVALUE`).

> **Lưu ý môi trường / an toàn:** Thực hành trực tiếp trên Excel 2021 / Microsoft 365 (có sẵn Power Query & Power Pivot) hoặc Power BI Desktop miễn phí trên Windows.

# Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot`

## Day 1 — Giải Phẫu Đường Ống `ETL` Trong `Power Query` & Cú Pháp Bất Biến `let ... in` Của Ngôn Ngữ `M` Trên Trình Soạn Thảo Advanced Editor
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Kiến trúc ETL trong Power Query, Cú pháp hạt nhân let...in, Kiểu dữ liệu kèm Locale, Xử lý báo cáo trộn ô Fill Down & Xoay trục Unpivot | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc hiểu từng dòng bước biến đổi được sinh ra, đặt lại tên bước gọn sạch không dấu cách thặng dư và chọn đích nạp (`Table` vs `Connection Only`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Chuyển Đổi Kiểu Dữ Liệu Có Ngữ Cảnh Quốc Gia (`Change Type Using Locale`): Trị Dứt Điểm Lỗi Ngày Mỹ/Việt & Dấu Phân Cách Ngàn `. / ,` (Áp dụng bước ép kiểu duy nhất ở đúng vị trí và tắt tính năng tự động đoán kiểu dễ gây gãy khi cấu trúc tệp nguồn thay đổ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống làm sạch sổ bán hàng đầu tiên viết sạch bước `M` `pq_clean_sales_starter.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống làm sạch sổ bán hàng đầu tiên viết sạch bước `M` `pq_clean_sales_starter.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc hiểu từng dòng bước biến đổi được sinh ra, đặt lại tên bước gọn sạch không dấu cách thặng d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Đường Ống `ETL` Trong `Power Query` & Cú Pháp Bất Biến `let ... in` Của Ngôn Ngữ `M` Trên Trình Soạn Thảo Advanced Editor
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc hiểu từng dòng bước biến đổi được sinh ra, đặt lại tên bước gọn sạch không dấu cách thặng dư và chọn đích nạp (`Table` vs `Connection Only`).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống làm sạch sổ bán hàng đầu tiên viết sạch bước `M` `pq_clean_sales_starter.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống làm sạch sổ bán hàng đầu tiên viết sạch bước `M` `pq_clean_sales_starter.xlsx`

**Tags:** #off2_power_query_dax_bi #day1 #power_query_etl #m_let_in_syntax #connection_only_load

---

## Day 2 — Chuyển Đổi Kiểu Dữ Liệu Có Ngữ Cảnh Quốc Gia (`Change Type Using Locale`): Trị Dứt Điểm Lỗi Ngày Mỹ/Việt & Dấu Phân Cách Ngàn `. / ,`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Kiến trúc ETL trong Power Query, Cú pháp hạt nhân let...in, Kiểu dữ liệu kèm Locale, Xử lý báo cáo trộn ô Fill Down & Xoay trục Unpivot | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng bước ép kiểu duy nhất ở đúng vị trí và tắt tính năng tự động đoán kiểu dễ gây gãy khi cấu trúc tệp nguồn thay đổi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Đường Ống `ETL` Trong `Power Query` & Cú Pháp Bất Biến `let ... in` Của Ngôn Ngữ `M` Trên Trình Soạn Thảo Advanced Editor): Đọc hiểu từng dòng bước biến đổi được sinh ra, đặt lại tên bước gọn sạch không dấu cách thặng dư và 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Cứu Hộ Báo Cáo Xuất Từ Phần Mềm Kế Toán Bị Trộn Ô & Thừa Dòng Tiêu Đề Phụ Bằng `Fill Down`, `Promote Headers`, `Trim/Clean` & `Split Column` (Loại bỏ tự động các dòng tổng cộng xen giữa trang in, lấp đầy mã chứng từ bị bỏ trống ở các dòng chi tiết con và cắt gọt)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình nạp tệp CSV đa quốc gia không lệch một ngày hay con số `pq_locale_safe_loader.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình nạp tệp CSV đa quốc gia không lệch một ngày hay con số `pq_locale_safe_loader.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng bước ép kiểu duy nhất ở đúng vị trí và tắt tính năng tự động đoán kiểu dễ gây gãy khi c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyển Đổi Kiểu Dữ Liệu Có Ngữ Cảnh Quốc Gia (`Change Type Using Locale`): Trị Dứt Điểm Lỗi Ngày Mỹ/Việt & Dấu Phân Cách Ngàn `. / ,`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng bước ép kiểu duy nhất ở đúng vị trí và tắt tính năng tự động đoán kiểu dễ gây gãy khi cấu trúc tệp nguồn thay đổi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình nạp tệp CSV đa quốc gia không lệch một ngày hay con số `pq_locale_safe_loader.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình nạp tệp CSV đa quốc gia không lệch một ngày hay con số `pq_locale_safe_loader.xlsx`

**Tags:** #off2_power_query_dax_bi #day2 #using_locale_type #disable_auto_type #csv_decimal_separator

---

## Day 3 — Cứu Hộ Báo Cáo Xuất Từ Phần Mềm Kế Toán Bị Trộn Ô & Thừa Dòng Tiêu Đề Phụ Bằng `Fill Down`, `Promote Headers`, `Trim/Clean` & `Split Column`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Kiến trúc ETL trong Power Query, Cú pháp hạt nhân let...in, Kiểu dữ liệu kèm Locale, Xử lý báo cáo trộn ô Fill Down & Xoay trục Unpivot | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Loại bỏ tự động các dòng tổng cộng xen giữa trang in, lấp đầy mã chứng từ bị bỏ trống ở các dòng chi tiết con và cắt gọt khoảng trắng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Đường Ống `ETL` Trong `Power Query` & Cú Pháp Bất Biến `let ... in` Của Ngôn Ngữ `M` Trên Trình Soạn Thảo Advanced Editor): Đọc hiểu từng dòng bước biến đổi được sinh ra, đặt lại tên bước gọn sạch không dấu cách thặng dư và ; Day 2 (Chuyển Đổi Kiểu Dữ Liệu Có Ngữ Cảnh Quốc Gia (`Change Type Using Locale`): Trị Dứt Điểm Lỗi Ngày Mỹ/Việt & Dấu Phân Cách Ngàn `. / ,`): Áp dụng bước ép kiểu duy nhất ở đúng vị trí và tắt tính năng tự động đoán kiểu dễ gây gãy khi cấu tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Phép Biến Đổi Quyền Năng Nhất `Table.UnpivotOtherColumns`: Xoay Bảng Kế Hoạch 12 Cột Tháng Ngang Thành Cột Ngày Chuẩn CSDL Kể Cả Khi Thêm Tháng Mới (Xử lý cả trường hợp tiêu đề kép hai dòng (ví dụ Năm ở dòng 1 + Chỉ tiêu Doanh thu/Chi phí ở dòng 2) bằng tổ hợp `Transpo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ biến đổi báo cáo sổ cái in ấn thành bảng dữ liệu phẳng `pq_erp_printout_rescuer.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ biến đổi báo cáo sổ cái in ấn thành bảng dữ liệu phẳng `pq_erp_printout_rescuer.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Loại bỏ tự động các dòng tổng cộng xen giữa trang in, lấp đầy mã chứng từ bị bỏ trống ở các dòn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cứu Hộ Báo Cáo Xuất Từ Phần Mềm Kế Toán Bị Trộn Ô & Thừa Dòng Tiêu Đề Phụ Bằng `Fill Down`, `Promote Headers`, `Trim/Clean` & `Split Column`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ tự động các dòng tổng cộng xen giữa trang in, lấp đầy mã chứng từ bị bỏ trống ở các dòng chi tiết con và cắt gọt khoảng trắng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ biến đổi báo cáo sổ cái in ấn thành bảng dữ liệu phẳng `pq_erp_printout_rescuer.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ biến đổi báo cáo sổ cái in ấn thành bảng dữ liệu phẳng `pq_erp_printout_rescuer.xlsx`

**Tags:** #off2_power_query_dax_bi #day3 #table_filldown #remove_subtotal_rows #promote_headers_pq

---

## Day 4 — Phép Biến Đổi Quyền Năng Nhất `Table.UnpivotOtherColumns`: Xoay Bảng Kế Hoạch 12 Cột Tháng Ngang Thành Cột Ngày Chuẩn CSDL Kể Cả Khi Thêm Tháng Mới
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Kiến trúc ETL trong Power Query, Cú pháp hạt nhân let...in, Kiểu dữ liệu kèm Locale, Xử lý báo cáo trộn ô Fill Down & Xoay trục Unpivot | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý cả trường hợp tiêu đề kép hai dòng (ví dụ Năm ở dòng 1 + Chỉ tiêu Doanh thu/Chi phí ở dòng 2) bằng tổ hợp `Transpose` + `Merge` + `Unpivot`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Đường Ống `ETL` Trong `Power Query` & Cú Pháp Bất Biến `let ... in` Của Ngôn Ngữ `M` Trên Trình Soạn Thảo Advanced Editor): Đọc hiểu từng dòng bước biến đổi được sinh ra, đặt lại tên bước gọn sạch không dấu cách thặng dư và ; Day 2 (Chuyển Đổi Kiểu Dữ Liệu Có Ngữ Cảnh Quốc Gia (`Change Type Using Locale`): Trị Dứt Điểm Lỗi Ngày Mỹ/Việt & Dấu Phân Cách Ngàn `. / ,`): Áp dụng bước ép kiểu duy nhất ở đúng vị trí và tắt tính năng tự động đoán kiểu dễ gây gãy khi cấu tr; Day 3 (Cứu Hộ Báo Cáo Xuất Từ Phần Mềm Kế Toán Bị Trộn Ô & Thừa Dòng Tiêu Đề Phụ Bằng `Fill Down`, `Promote Headers`, `Trim/Clean` & `Split Column`): Loại bỏ tự động các dòng tổng cộng xen giữa trang in, lấp đầy mã chứng từ bị bỏ trống ở các dòng chi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Tổng Hợp `Table.Group` Giữ Nguyên Bảng Con (`All Rows`): Tính Tỷ Trọng Trong Nhóm, Lấy Giao Dịch Gần Nhất & Đánh Số Thứ Tự Theo Từng Khách Hàng (Khai thác cột bảng lồng bên trong kết quả gom nhóm để đánh chỉ mục `Table.AddIndexColumn` riêng cho từng nhóm sản phẩm.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống xoay chuẩn hóa bảng ngân sách tiêu đề hai tầng `pq_double_header_unpivot.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống xoay chuẩn hóa bảng ngân sách tiêu đề hai tầng `pq_double_header_unpivot.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý cả trường hợp tiêu đề kép hai dòng (ví dụ Năm ở dòng 1 + Chỉ tiêu Doanh thu/Chi phí ở dòn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phép Biến Đổi Quyền Năng Nhất `Table.UnpivotOtherColumns`: Xoay Bảng Kế Hoạch 12 Cột Tháng Ngang Thành Cột Ngày Chuẩn CSDL Kể Cả Khi Thêm Tháng Mới
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý cả trường hợp tiêu đề kép hai dòng (ví dụ Năm ở dòng 1 + Chỉ tiêu Doanh thu/Chi phí ở dòng 2) bằng tổ hợp `Transpose` + `Merge` + `Unpivot`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống xoay chuẩn hóa bảng ngân sách tiêu đề hai tầng `pq_double_header_unpivot.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống xoay chuẩn hóa bảng ngân sách tiêu đề hai tầng `pq_double_header_unpivot.xlsx`

**Tags:** #off2_power_query_dax_bi #day4 #unpivot_other_columns #double_header_reshape #tidy_data_structure

---

## Day 5 — Tổng Hợp `Table.Group` Giữ Nguyên Bảng Con (`All Rows`): Tính Tỷ Trọng Trong Nhóm, Lấy Giao Dịch Gần Nhất & Đánh Số Thứ Tự Theo Từng Khách Hàng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Kiến trúc ETL trong Power Query, Cú pháp hạt nhân let...in, Kiểu dữ liệu kèm Locale, Xử lý báo cáo trộn ô Fill Down & Xoay trục Unpivot | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khai thác cột bảng lồng bên trong kết quả gom nhóm để đánh chỉ mục `Table.AddIndexColumn` riêng cho từng nhóm sản phẩm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Đường Ống `ETL` Trong `Power Query` & Cú Pháp Bất Biến `let ... in` Của Ngôn Ngữ `M` Trên Trình Soạn Thảo Advanced Editor): Đọc hiểu từng dòng bước biến đổi được sinh ra, đặt lại tên bước gọn sạch không dấu cách thặng dư và ; Day 2 (Chuyển Đổi Kiểu Dữ Liệu Có Ngữ Cảnh Quốc Gia (`Change Type Using Locale`): Trị Dứt Điểm Lỗi Ngày Mỹ/Việt & Dấu Phân Cách Ngàn `. / ,`): Áp dụng bước ép kiểu duy nhất ở đúng vị trí và tắt tính năng tự động đoán kiểu dễ gây gãy khi cấu tr; Day 3 (Cứu Hộ Báo Cáo Xuất Từ Phần Mềm Kế Toán Bị Trộn Ô & Thừa Dòng Tiêu Đề Phụ Bằng `Fill Down`, `Promote Headers`, `Trim/Clean` & `Split Column`): Loại bỏ tự động các dòng tổng cộng xen giữa trang in, lấp đầy mã chứng từ bị bỏ trống ở các dòng chi; Day 4 (Phép Biến Đổi Quyền Năng Nhất `Table.UnpivotOtherColumns`: Xoay Bảng Kế Hoạch 12 Cột Tháng Ngang Thành Cột Ngày Chuẩn CSDL Kể Cả Khi Thêm Tháng Mới): Xử lý cả trường hợp tiêu đề kép hai dòng (ví dụ Năm ở dòng 1 + Chỉ tiêu Doanh thu/Chi phí ở dòng 2) 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Gỡ Bẫy Gãy Đường Ống Khi Người Gửi Đổi Tên Hoặc Thiếu Cột (`The column '...' of the table wasn't found`): Tham Chiếu Động Với `MissingField.Ignore` (Thay thế danh sách tên cột đóng cứng bằng `Table.ColumnNames` kết hợp danh mục ánh xạ tên cột linh hoạt để truy vấn chạy)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun xếp hạng Top 3 đơn hàng lớn nhất mỗi khu vực bằng `Power Query` `pq_grouped_topn_rank.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun xếp hạng Top 3 đơn hàng lớn nhất mỗi khu vực bằng `Power Query` `pq_grouped_topn_rank.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khai thác cột bảng lồng bên trong kết quả gom nhóm để đánh chỉ mục `Table.AddIndexColumn` riêng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổng Hợp `Table.Group` Giữ Nguyên Bảng Con (`All Rows`): Tính Tỷ Trọng Trong Nhóm, Lấy Giao Dịch Gần Nhất & Đánh Số Thứ Tự Theo Từng Khách Hàng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khai thác cột bảng lồng bên trong kết quả gom nhóm để đánh chỉ mục `Table.AddIndexColumn` riêng cho từng nhóm sản phẩm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun xếp hạng Top 3 đơn hàng lớn nhất mỗi khu vực bằng `Power Query` `pq_grouped_topn_rank.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun xếp hạng Top 3 đơn hàng lớn nhất mỗi khu vực bằng `Power Query` `pq_grouped_topn_rank.xlsx`

**Tags:** #off2_power_query_dax_bi #day5 #table_group_allrows #nested_table_index #top_n_per_group_pq

---

## Day 6 — Gỡ Bẫy Gãy Đường Ống Khi Người Gửi Đổi Tên Hoặc Thiếu Cột (`The column '...' of the table wasn't found`): Tham Chiếu Động Với `MissingField.Ignore`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Kiến trúc ETL trong Power Query, Cú pháp hạt nhân let...in, Kiểu dữ liệu kèm Locale, Xử lý báo cáo trộn ô Fill Down & Xoay trục Unpivot | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay thế danh sách tên cột đóng cứng bằng `Table.ColumnNames` kết hợp danh mục ánh xạ tên cột linh hoạt để truy vấn chạy bền suốt nhiều năm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Chuyển Đổi Kiểu Dữ Liệu Có Ngữ Cảnh Quốc Gia (`Change Type Using Locale`): Trị Dứt Điểm Lỗi Ngày Mỹ/Việt & Dấu Phân Cách Ngàn `. / ,`): Áp dụng bước ép kiểu duy nhất ở đúng vị trí và tắt tính năng tự động đoán kiểu dễ gây gãy khi cấu tr; Day 3 (Cứu Hộ Báo Cáo Xuất Từ Phần Mềm Kế Toán Bị Trộn Ô & Thừa Dòng Tiêu Đề Phụ Bằng `Fill Down`, `Promote Headers`, `Trim/Clean` & `Split Column`): Loại bỏ tự động các dòng tổng cộng xen giữa trang in, lấp đầy mã chứng từ bị bỏ trống ở các dòng chi; Day 4 (Phép Biến Đổi Quyền Năng Nhất `Table.UnpivotOtherColumns`: Xoay Bảng Kế Hoạch 12 Cột Tháng Ngang Thành Cột Ngày Chuẩn CSDL Kể Cả Khi Thêm Tháng Mới): Xử lý cả trường hợp tiêu đề kép hai dòng (ví dụ Năm ở dòng 1 + Chỉ tiêu Doanh thu/Chi phí ở dòng 2) ; Day 5 (Tổng Hợp `Table.Group` Giữ Nguyên Bảng Con (`All Rows`): Tính Tỷ Trọng Trong Nhóm, Lấy Giao Dịch Gần Nhất & Đánh Số Thứ Tự Theo Từng Khách Hàng): Khai thác cột bảng lồng bên trong kết quả gom nhóm để đánh chỉ mục `Table.AddIndexColumn` riêng cho 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung nạp bảng chịu lỗi đổi tên/thiếu cột phụ `pq_schema_drift_shield.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung nạp bảng chịu lỗi đổi tên/thiếu cột phụ `pq_schema_drift_shield.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay thế danh sách tên cột đóng cứng bằng `Table.ColumnNames` kết hợp danh mục ánh xạ tên cột l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Gãy Đường Ống Khi Người Gửi Đổi Tên Hoặc Thiếu Cột (`The column '...' of the table wasn't found`): Tham Chiếu Động Với `MissingField.Ignore`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế danh sách tên cột đóng cứng bằng `Table.ColumnNames` kết hợp danh mục ánh xạ tên cột linh hoạt để truy vấn chạy bền suốt nhiều năm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung nạp bảng chịu lỗi đổi tên/thiếu cột phụ `pq_schema_drift_shield.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Khung nạp bảng chịu lỗi đổi tên/thiếu cột phụ `pq_schema_drift_shield.xlsx`

**Tags:** #off2_power_query_dax_bi #day6 #missingfield_ignore #dynamic_column_names #schema_drift_pq

---

## Day 7 — Tự Động Gom Hàng Trăm Tệp Báo Cáo Tháng Trong Thư Mục Với `Folder.Files`: Lọc Bỏ Tệp Tạm `~$`, Giữ Lại Tên Tệp Gốc Làm Cột Kỳ Báo Cáo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Gộp tự động cả thư mục Folder.Files, Hợp nhất nhiều Sheet không đồng nhất, Nối dọc Append & 6 kiểu kết nối ngang Merge (Left/Inner/Anti-Join) | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập đường ống chỉ cần thả thêm tệp tháng mới vào thư mục và bấm làm mới là toàn bộ biểu đồ cập nhật ngay lập tức.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Đọc Toàn Bộ Các `Sheet` Và `Table` Trong Nhiều Sổ Tính Bằng `Excel.Workbook(..., true)` Mà Không Bị Lặp Dữ Liệu Giữa `Sheet` Và Defined Name (Lọc chính xác loại đối tượng `Kind = "Table"` hoặc các trang tính mang tiền tố quy định trước khi mở rộng cột dữ liệu đồ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống tự động gộp báo cáo doanh số 12 tháng từ thư mục `pq_monthly_folder_ingestor`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống tự động gộp báo cáo doanh số 12 tháng từ thư mục `pq_monthly_folder_ingestor`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập đường ống chỉ cần thả thêm tệp tháng mới vào thư mục và bấm làm mới là toàn bộ biểu đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Gom Hàng Trăm Tệp Báo Cáo Tháng Trong Thư Mục Với `Folder.Files`: Lọc Bỏ Tệp Tạm `~$`, Giữ Lại Tên Tệp Gốc Làm Cột Kỳ Báo Cáo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập đường ống chỉ cần thả thêm tệp tháng mới vào thư mục và bấm làm mới là toàn bộ biểu đồ cập nhật ngay lập tức.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ thống tự động gộp báo cáo doanh số 12 tháng từ thư mục `pq_monthly_folder_ingestor`
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống tự động gộp báo cáo doanh số 12 tháng từ thư mục `pq_monthly_folder_ingestor`

**Tags:** #off2_power_query_dax_bi #day7 #folder_files_combine #temp_lockfile_filter #filename_date_extract

---

## Day 8 — Đọc Toàn Bộ Các `Sheet` Và `Table` Trong Nhiều Sổ Tính Bằng `Excel.Workbook(..., true)` Mà Không Bị Lặp Dữ Liệu Giữa `Sheet` Và Defined Name
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Gộp tự động cả thư mục Folder.Files, Hợp nhất nhiều Sheet không đồng nhất, Nối dọc Append & 6 kiểu kết nối ngang Merge (Left/Inner/Anti-Join) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lọc chính xác loại đối tượng `Kind = "Table"` hoặc các trang tính mang tiền tố quy định trước khi mở rộng cột dữ liệu đồng loạt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Tự Động Gom Hàng Trăm Tệp Báo Cáo Tháng Trong Thư Mục Với `Folder.Files`: Lọc Bỏ Tệp Tạm `~$`, Giữ Lại Tên Tệp Gốc Làm Cột Kỳ Báo Cáo): Thiết lập đường ống chỉ cần thả thêm tệp tháng mới vào thư mục và bấm làm mới là toàn bộ biểu đồ cập
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Làm Chủ Sáu Kiểu Kết Nối Ngang `Table.NestedJoin` (`Left`, `Inner`, `Full`, Left Anti, Right Anti): Đối Soát Chênh Lệch Hóa Đơn Thuế ↔ Sổ Nội Bộ (Sử dụng `Left Anti` và `Right Anti Join` để lọc ra trong 1 giây danh sách các hóa đơn có trên cổng thuế nhưng thiếu tron)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ hợp nhất 20 trang tính chi nhánh từ một sổ tính tổng `pq_multisheet_consolidator.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ hợp nhất 20 trang tính chi nhánh từ một sổ tính tổng `pq_multisheet_consolidator.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lọc chính xác loại đối tượng `Kind = "Table"` hoặc các trang tính mang tiền tố quy định trước k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đọc Toàn Bộ Các `Sheet` Và `Table` Trong Nhiều Sổ Tính Bằng `Excel.Workbook(..., true)` Mà Không Bị Lặp Dữ Liệu Giữa `Sheet` Và Defined Name
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lọc chính xác loại đối tượng `Kind = "Table"` hoặc các trang tính mang tiền tố quy định trước khi mở rộng cột dữ liệu đồng loạt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ hợp nhất 20 trang tính chi nhánh từ một sổ tính tổng `pq_multisheet_consolidator.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ hợp nhất 20 trang tính chi nhánh từ một sổ tính tổng `pq_multisheet_consolidator.xlsx`

**Tags:** #off2_power_query_dax_bi #day8 #excel_workbook_m #sheet_vs_table_kind #multi_branch_append

---

## Day 9 — Làm Chủ Sáu Kiểu Kết Nối Ngang `Table.NestedJoin` (`Left`, `Inner`, `Full`, Left Anti, Right Anti): Đối Soát Chênh Lệch Hóa Đơn Thuế ↔ Sổ Nội Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Gộp tự động cả thư mục Folder.Files, Hợp nhất nhiều Sheet không đồng nhất, Nối dọc Append & 6 kiểu kết nối ngang Merge (Left/Inner/Anti-Join) | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng `Left Anti` và `Right Anti Join` để lọc ra trong 1 giây danh sách các hóa đơn có trên cổng thuế nhưng thiếu trong sổ kế toán và ngược lại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Tự Động Gom Hàng Trăm Tệp Báo Cáo Tháng Trong Thư Mục Với `Folder.Files`: Lọc Bỏ Tệp Tạm `~$`, Giữ Lại Tên Tệp Gốc Làm Cột Kỳ Báo Cáo): Thiết lập đường ống chỉ cần thả thêm tệp tháng mới vào thư mục và bấm làm mới là toàn bộ biểu đồ cập; Day 8 (Đọc Toàn Bộ Các `Sheet` Và `Table` Trong Nhiều Sổ Tính Bằng `Excel.Workbook(..., true)` Mà Không Bị Lặp Dữ Liệu Giữa `Sheet` Và Defined Name): Lọc chính xác loại đối tượng `Kind = "Table"` hoặc các trang tính mang tiền tố quy định trước khi mở
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Kết Nối Gần Đúng Chuỗi Tên Viết Khác Nhau (`Fuzzy Merge` Có Bảng Ánh Xạ Từ Đồng Nghĩa) & Tra Cứu Bảng Giá Có Khoảng Ngày Hiệu Lực (`ValidFrom..ValidTo`) (Ghép chính xác đơn giá vốn theo đúng khoảng ngày hiệu lực của từng lô hàng bằng kỹ thuật lọc bảng con sau bước kết nối m)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ đối soát tự động hóa đơn điện tử và sổ mua vào (năm 2025–2026) `pq_anti_join_tax_reconcile.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ đối soát tự động hóa đơn điện tử và sổ mua vào (năm 2025–2026) `pq_anti_join_tax_reconcile.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng `Left Anti` và `Right Anti Join` để lọc ra trong 1 giây danh sách các hóa đơn có trên c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Làm Chủ Sáu Kiểu Kết Nối Ngang `Table.NestedJoin` (`Left`, `Inner`, `Full`, Left Anti, Right Anti): Đối Soát Chênh Lệch Hóa Đơn Thuế ↔ Sổ Nội Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng `Left Anti` và `Right Anti Join` để lọc ra trong 1 giây danh sách các hóa đơn có trên cổng thuế nhưng thiếu trong sổ kế toán và ngược lại.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ đối soát tự động hóa đơn điện tử và sổ mua vào (năm 2025–2026) `pq_anti_join_tax_reconcile.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ đối soát tự động hóa đơn điện tử và sổ mua vào (năm 2025–2026) `pq_anti_join_tax_reconcile.xlsx`

**Tags:** #off2_power_query_dax_bi #day9 #table_nestedjoin #left_right_anti_join #invoice_reconciliation

---

## Day 10 — Kết Nối Gần Đúng Chuỗi Tên Viết Khác Nhau (`Fuzzy Merge` Có Bảng Ánh Xạ Từ Đồng Nghĩa) & Tra Cứu Bảng Giá Có Khoảng Ngày Hiệu Lực (`ValidFrom..ValidTo`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Gộp tự động cả thư mục Folder.Files, Hợp nhất nhiều Sheet không đồng nhất, Nối dọc Append & 6 kiểu kết nối ngang Merge (Left/Inner/Anti-Join) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghép chính xác đơn giá vốn theo đúng khoảng ngày hiệu lực của từng lô hàng bằng kỹ thuật lọc bảng con sau bước kết nối mã vật tư.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Tự Động Gom Hàng Trăm Tệp Báo Cáo Tháng Trong Thư Mục Với `Folder.Files`: Lọc Bỏ Tệp Tạm `~$`, Giữ Lại Tên Tệp Gốc Làm Cột Kỳ Báo Cáo): Thiết lập đường ống chỉ cần thả thêm tệp tháng mới vào thư mục và bấm làm mới là toàn bộ biểu đồ cập; Day 8 (Đọc Toàn Bộ Các `Sheet` Và `Table` Trong Nhiều Sổ Tính Bằng `Excel.Workbook(..., true)` Mà Không Bị Lặp Dữ Liệu Giữa `Sheet` Và Defined Name): Lọc chính xác loại đối tượng `Kind = "Table"` hoặc các trang tính mang tiền tố quy định trước khi mở; Day 9 (Làm Chủ Sáu Kiểu Kết Nối Ngang `Table.NestedJoin` (`Left`, `Inner`, `Full`, Left Anti, Right Anti): Đối Soát Chênh Lệch Hóa Đơn Thuế ↔ Sổ Nội Bộ): Sử dụng `Left Anti` và `Right Anti Join` để lọc ra trong 1 giây danh sách các hóa đơn có trên cổng t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Tổ Chức Kiến Trúc Truy Vấn Nhiều Tầng (`Raw Connection` → `Staging Transform` → `Final Mart`) Chống Tải Lặp Cùng Một Tệp Nguồn Nhiều Lần (Phân biệt rõ `Duplicate` và `Reference` trong bảng điều hướng truy vấn để xây dựng luồng biến đổi sạch, rõ nhánh phụ thu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun ghép bảng giá hiệu lực theo khoảng thời gian `pq_effective_date_join.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun ghép bảng giá hiệu lực theo khoảng thời gian `pq_effective_date_join.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghép chính xác đơn giá vốn theo đúng khoảng ngày hiệu lực của từng lô hàng bằng kỹ thuật lọc bả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Nối Gần Đúng Chuỗi Tên Viết Khác Nhau (`Fuzzy Merge` Có Bảng Ánh Xạ Từ Đồng Nghĩa) & Tra Cứu Bảng Giá Có Khoảng Ngày Hiệu Lực (`ValidFrom..ValidTo`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép chính xác đơn giá vốn theo đúng khoảng ngày hiệu lực của từng lô hàng bằng kỹ thuật lọc bảng con sau bước kết nối mã vật tư.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun ghép bảng giá hiệu lực theo khoảng thời gian `pq_effective_date_join.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun ghép bảng giá hiệu lực theo khoảng thời gian `pq_effective_date_join.xlsx`

**Tags:** #off2_power_query_dax_bi #day10 #fuzzy_merge_mapping #interval_date_lookup #conditional_table_join

---

## Day 11 — Tổ Chức Kiến Trúc Truy Vấn Nhiều Tầng (`Raw Connection` → `Staging Transform` → `Final Mart`) Chống Tải Lặp Cùng Một Tệp Nguồn Nhiều Lần
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Gộp tự động cả thư mục Folder.Files, Hợp nhất nhiều Sheet không đồng nhất, Nối dọc Append & 6 kiểu kết nối ngang Merge (Left/Inner/Anti-Join) | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt rõ `Duplicate` và `Reference` trong bảng điều hướng truy vấn để xây dựng luồng biến đổi sạch, rõ nhánh phụ thuộc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Tự Động Gom Hàng Trăm Tệp Báo Cáo Tháng Trong Thư Mục Với `Folder.Files`: Lọc Bỏ Tệp Tạm `~$`, Giữ Lại Tên Tệp Gốc Làm Cột Kỳ Báo Cáo): Thiết lập đường ống chỉ cần thả thêm tệp tháng mới vào thư mục và bấm làm mới là toàn bộ biểu đồ cập; Day 8 (Đọc Toàn Bộ Các `Sheet` Và `Table` Trong Nhiều Sổ Tính Bằng `Excel.Workbook(..., true)` Mà Không Bị Lặp Dữ Liệu Giữa `Sheet` Và Defined Name): Lọc chính xác loại đối tượng `Kind = "Table"` hoặc các trang tính mang tiền tố quy định trước khi mở; Day 9 (Làm Chủ Sáu Kiểu Kết Nối Ngang `Table.NestedJoin` (`Left`, `Inner`, `Full`, Left Anti, Right Anti): Đối Soát Chênh Lệch Hóa Đơn Thuế ↔ Sổ Nội Bộ): Sử dụng `Left Anti` và `Right Anti Join` để lọc ra trong 1 giây danh sách các hóa đơn có trên cổng t; Day 10 (Kết Nối Gần Đúng Chuỗi Tên Viết Khác Nhau (`Fuzzy Merge` Có Bảng Ánh Xạ Từ Đồng Nghĩa) & Tra Cứu Bảng Giá Có Khoảng Ngày Hiệu Lực (`ValidFrom..ValidTo`)): Ghép chính xác đơn giá vốn theo đúng khoảng ngày hiệu lực của từng lô hàng bằng kỹ thuật lọc bảng co
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Gỡ Bẫy Nhân Bản Dòng (`Row Explosion / Fan-out`) Khi `Merge` Vào Bảng Danh Mục Bị Trùng Khóa Làm Sai Lệch Tổng Tiền Báo Cáo (Cài bước kiểm tra hoặc khử trùng có chủ đích `Table.Distinct` kèm cảnh báo số dòng trước – sau bước `Expand` để bảo toàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ phụ thuộc truy vấn 3 tầng chuẩn mực `pq_layered_staging_arch.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ phụ thuộc truy vấn 3 tầng chuẩn mực `pq_layered_staging_arch.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt rõ `Duplicate` và `Reference` trong bảng điều hướng truy vấn để xây dựng luồng biến đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổ Chức Kiến Trúc Truy Vấn Nhiều Tầng (`Raw Connection` → `Staging Transform` → `Final Mart`) Chống Tải Lặp Cùng Một Tệp Nguồn Nhiều Lần
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt rõ `Duplicate` và `Reference` trong bảng điều hướng truy vấn để xây dựng luồng biến đổi sạch, rõ nhánh phụ thuộc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ phụ thuộc truy vấn 3 tầng chuẩn mực `pq_layered_staging_arch.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ phụ thuộc truy vấn 3 tầng chuẩn mực `pq_layered_staging_arch.xlsx`

**Tags:** #off2_power_query_dax_bi #day11 #staging_queries_pq #reference_vs_duplicate #query_dependencies

---

## Day 12 — Gỡ Bẫy Nhân Bản Dòng (`Row Explosion / Fan-out`) Khi `Merge` Vào Bảng Danh Mục Bị Trùng Khóa Làm Sai Lệch Tổng Tiền Báo Cáo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Gộp tự động cả thư mục Folder.Files, Hợp nhất nhiều Sheet không đồng nhất, Nối dọc Append & 6 kiểu kết nối ngang Merge (Left/Inner/Anti-Join) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cài bước kiểm tra hoặc khử trùng có chủ đích `Table.Distinct` kèm cảnh báo số dòng trước – sau bước `Expand` để bảo toàn tổng số tiền.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Đọc Toàn Bộ Các `Sheet` Và `Table` Trong Nhiều Sổ Tính Bằng `Excel.Workbook(..., true)` Mà Không Bị Lặp Dữ Liệu Giữa `Sheet` Và Defined Name): Lọc chính xác loại đối tượng `Kind = "Table"` hoặc các trang tính mang tiền tố quy định trước khi mở; Day 9 (Làm Chủ Sáu Kiểu Kết Nối Ngang `Table.NestedJoin` (`Left`, `Inner`, `Full`, Left Anti, Right Anti): Đối Soát Chênh Lệch Hóa Đơn Thuế ↔ Sổ Nội Bộ): Sử dụng `Left Anti` và `Right Anti Join` để lọc ra trong 1 giây danh sách các hóa đơn có trên cổng t; Day 10 (Kết Nối Gần Đúng Chuỗi Tên Viết Khác Nhau (`Fuzzy Merge` Có Bảng Ánh Xạ Từ Đồng Nghĩa) & Tra Cứu Bảng Giá Có Khoảng Ngày Hiệu Lực (`ValidFrom..ValidTo`)): Ghép chính xác đơn giá vốn theo đúng khoảng ngày hiệu lực của từng lô hàng bằng kỹ thuật lọc bảng co; Day 11 (Tổ Chức Kiến Trúc Truy Vấn Nhiều Tầng (`Raw Connection` → `Staging Transform` → `Final Mart`) Chống Tải Lặp Cùng Một Tệp Nguồn Nhiều Lần): Phân biệt rõ `Duplicate` và `Reference` trong bảng điều hướng truy vấn để xây dựng luồng biến đổi sạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `let...in`, `Unpivot` Hai Tầng, Gom Thư Mục `Folder.Files` & Đối Soát Lệch Bằng `Anti-Join` (Tổng hợp quy trình tự động hóa thu thập và chuẩn hóa dữ liệu đa tệp trước khi tiến sâu vào lập trình ngôn ngữ M.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm soát toàn vẹn tổng tiền trước và sau khi ghép bảng `pq_join_fanout_guard.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm soát toàn vẹn tổng tiền trước và sau khi ghép bảng `pq_join_fanout_guard.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cài bước kiểm tra hoặc khử trùng có chủ đích `Table.Distinct` kèm cảnh báo số dòng trước – sau
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Nhân Bản Dòng (`Row Explosion / Fan-out`) Khi `Merge` Vào Bảng Danh Mục Bị Trùng Khóa Làm Sai Lệch Tổng Tiền Báo Cáo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài bước kiểm tra hoặc khử trùng có chủ đích `Table.Distinct` kèm cảnh báo số dòng trước – sau bước `Expand` để bảo toàn tổng số tiền.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm soát toàn vẹn tổng tiền trước và sau khi ghép bảng `pq_join_fanout_guard.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm soát toàn vẹn tổng tiền trước và sau khi ghép bảng `pq_join_fanout_guard.xlsx`

**Tags:** #off2_power_query_dax_bi #day12 #merge_row_explosion #table_distinct_trap #row_count_audit_pq

---

## Day 13 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `let...in`, `Unpivot` Hai Tầng, Gom Thư Mục `Folder.Files` & Đối Soát Lệch Bằng `Anti-Join`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` | Unit: Gộp tự động cả thư mục Folder.Files, Hợp nhất nhiều Sheet không đồng nhất, Nối dọc Append & 6 kiểu kết nối ngang Merge (Left/Inner/Anti-Join) | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp quy trình tự động hóa thu thập và chuẩn hóa dữ liệu đa tệp trước khi tiến sâu vào lập trình ngôn ngữ M.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Làm Chủ Sáu Kiểu Kết Nối Ngang `Table.NestedJoin` (`Left`, `Inner`, `Full`, Left Anti, Right Anti): Đối Soát Chênh Lệch Hóa Đơn Thuế ↔ Sổ Nội Bộ): Sử dụng `Left Anti` và `Right Anti Join` để lọc ra trong 1 giây danh sách các hóa đơn có trên cổng t; Day 10 (Kết Nối Gần Đúng Chuỗi Tên Viết Khác Nhau (`Fuzzy Merge` Có Bảng Ánh Xạ Từ Đồng Nghĩa) & Tra Cứu Bảng Giá Có Khoảng Ngày Hiệu Lực (`ValidFrom..ValidTo`)): Ghép chính xác đơn giá vốn theo đúng khoảng ngày hiệu lực của từng lô hàng bằng kỹ thuật lọc bảng co; Day 11 (Tổ Chức Kiến Trúc Truy Vấn Nhiều Tầng (`Raw Connection` → `Staging Transform` → `Final Mart`) Chống Tải Lặp Cùng Một Tệp Nguồn Nhiều Lần): Phân biệt rõ `Duplicate` và `Reference` trong bảng điều hướng truy vấn để xây dựng luồng biến đổi sạ; Day 12 (Gỡ Bẫy Nhân Bản Dòng (`Row Explosion / Fan-out`) Khi `Merge` Vào Bảng Danh Mục Bị Trùng Khóa Làm Sai Lệch Tổng Tiền Báo Cáo): Cài bước kiểm tra hoặc khử trùng có chủ đích `Table.Distinct` kèm cảnh báo số dòng trước – sau bước 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống hợp nhất và đối soát dữ liệu bán lẻ đa cửa hàng `ch01_pq_etl_master_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống hợp nhất và đối soát dữ liệu bán lẻ đa cửa hàng `ch01_pq_etl_master_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp quy trình tự động hóa thu thập và chuẩn hóa dữ liệu đa tệp trước khi tiến sâu vào lập
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `let...in`, `Unpivot` Hai Tầng, Gom Thư Mục `Folder.Files` & Đối Soát Lệch Bằng `Anti-Join`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp quy trình tự động hóa thu thập và chuẩn hóa dữ liệu đa tệp trước khi tiến sâu vào lập trình ngôn ngữ M.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống hợp nhất và đối soát dữ liệu bán lẻ đa cửa hàng `ch01_pq_etl_master_pack`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống hợp nhất và đối soát dữ liệu bán lẻ đa cửa hàng `ch01_pq_etl_master_pack`

**Tags:** #off2_power_query_dax_bi #day13 #review #power_query_m #unpivot_folder #anti_join_reconcile

---

# Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding`

## Day 14 — Ba Cấu Trúc Dữ Liệu Xương Sống Của Ngôn Ngữ `M`: Khởi Tạo & Truy Xuất Trực Tiếp `List { }`, `Record [ ]` Và `Table #table(...)` Không Qua Giao Diện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Hệ thống kiểu Record/List/Table trong M, Tham số đường dẫn động từ ô Excel, Viết hàm tự tạo (x)=>..., List.Generate/List.Accumulate & Bẫy lỗi try...otherwise | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng toán tử truy cập an toàn `?` (`Record[Field]?`) trả về `null` thay vì quăng lỗi sập truy vấn khi trường tùy chọn không xuất hiện.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Truyền Tham Số Động Từ Bảng Cấu Hình Trên Trang Tính (`fnGetParam`) Vào `Power Query`: Đổi Thư Mục Nguồn & Kỳ Lọc Không Cần Mở `Editor` (Giúp người dùng văn phòng chuyển tệp báo cáo sang máy tính khác chỉ cần dán đường dẫn thư mục mới vào ô cấu hình trên tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ mẫu thao tác `List`, `Record` và bảng khởi tạo bằng mã `M` `m_core_structures_lab.pq`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ mẫu thao tác `List`, `Record` và bảng khởi tạo bằng mã `M` `m_core_structures_lab.pq`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng toán tử truy cập an toàn `?` (`Record[Field]?`) trả về `null` thay vì quăng lỗi sập tru
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ba Cấu Trúc Dữ Liệu Xương Sống Của Ngôn Ngữ `M`: Khởi Tạo & Truy Xuất Trực Tiếp `List { }`, `Record [ ]` Và `Table #table(...)` Không Qua Giao Diện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng toán tử truy cập an toàn `?` (`Record[Field]?`) trả về `null` thay vì quăng lỗi sập truy vấn khi trường tùy chọn không xuất hiện.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ mẫu thao tác `List`, `Record` và bảng khởi tạo bằng mã `M` `m_core_structures_lab.pq`
- Sản phẩm đầu ra tự kiểm chứng: Bộ mẫu thao tác `List`, `Record` và bảng khởi tạo bằng mã `M` `m_core_structures_lab.pq`

**Tags:** #off2_power_query_dax_bi #day14 #m_list_record_table #optional_field_lookup #sharp_table_literal

---

## Day 15 — Truyền Tham Số Động Từ Bảng Cấu Hình Trên Trang Tính (`fnGetParam`) Vào `Power Query`: Đổi Thư Mục Nguồn & Kỳ Lọc Không Cần Mở `Editor`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Hệ thống kiểu Record/List/Table trong M, Tham số đường dẫn động từ ô Excel, Viết hàm tự tạo (x)=>..., List.Generate/List.Accumulate & Bẫy lỗi try...otherwise | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp người dùng văn phòng chuyển tệp báo cáo sang máy tính khác chỉ cần dán đường dẫn thư mục mới vào ô cấu hình trên trang đầu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Ba Cấu Trúc Dữ Liệu Xương Sống Của Ngôn Ngữ `M`: Khởi Tạo & Truy Xuất Trực Tiếp `List { }`, `Record [ ]` Và `Table #table(...)` Không Qua Giao Diện): Sử dụng toán tử truy cập an toàn `?` (`Record[Field]?`) trả về `null` thay vì quăng lỗi sập truy vấn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Xây Dựng Thư Viện Hàm Tự Tạo Trong `M` (`(input as text, optional mode as nullable number) as text => ...`) Kèm Siêu Dữ Liệu Tài Liệu Hướng Dẫn (Gắn `Value.ReplaceType` và `Documentation.Name / Examples` để hàm riêng hiển thị hộp hướng dẫn trực quan ngay trong giao)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung sổ tính cấu hình đường dẫn động chống lỗi chuyển máy `pq_dynamic_path_config.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung sổ tính cấu hình đường dẫn động chống lỗi chuyển máy `pq_dynamic_path_config.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp người dùng văn phòng chuyển tệp báo cáo sang máy tính khác chỉ cần dán đường dẫn thư mục m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truyền Tham Số Động Từ Bảng Cấu Hình Trên Trang Tính (`fnGetParam`) Vào `Power Query`: Đổi Thư Mục Nguồn & Kỳ Lọc Không Cần Mở `Editor`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp người dùng văn phòng chuyển tệp báo cáo sang máy tính khác chỉ cần dán đường dẫn thư mục mới vào ô cấu hình trên trang đầu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung sổ tính cấu hình đường dẫn động chống lỗi chuyển máy `pq_dynamic_path_config.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Khung sổ tính cấu hình đường dẫn động chống lỗi chuyển máy `pq_dynamic_path_config.xlsx`

**Tags:** #off2_power_query_dax_bi #day15 #excel_currentworkbook #fn_get_parameter #portable_pq_filepath

---

## Day 16 — Xây Dựng Thư Viện Hàm Tự Tạo Trong `M` (`(input as text, optional mode as nullable number) as text => ...`) Kèm Siêu Dữ Liệu Tài Liệu Hướng Dẫn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Hệ thống kiểu Record/List/Table trong M, Tham số đường dẫn động từ ô Excel, Viết hàm tự tạo (x)=>..., List.Generate/List.Accumulate & Bẫy lỗi try...otherwise | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gắn `Value.ReplaceType` và `Documentation.Name / Examples` để hàm riêng hiển thị hộp hướng dẫn trực quan ngay trong giao diện Power Query.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Ba Cấu Trúc Dữ Liệu Xương Sống Của Ngôn Ngữ `M`: Khởi Tạo & Truy Xuất Trực Tiếp `List { }`, `Record [ ]` Và `Table #table(...)` Không Qua Giao Diện): Sử dụng toán tử truy cập an toàn `?` (`Record[Field]?`) trả về `null` thay vì quăng lỗi sập truy vấn; Day 15 (Truyền Tham Số Động Từ Bảng Cấu Hình Trên Trang Tính (`fnGetParam`) Vào `Power Query`: Đổi Thư Mục Nguồn & Kỳ Lọc Không Cần Mở `Editor`): Giúp người dùng văn phòng chuyển tệp báo cáo sang máy tính khác chỉ cần dán đường dẫn thư mục mới và
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Lập Trình Hàm Bậc Cao Trong `M`: Vòng Lặp Trạng Thái Với `List.Generate`, Cộng Dồn `List.Accumulate` & Thay Thế Hàng Loạt Từ Điển Chuỗi Cùng Lúc (Dùng `List.Accumulate` duyệt qua bảng từ điển 100 cặp viết tắt để chuẩn hóa tên địa danh trong một bước duy nhất thay vì)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện 8 hàm làm sạch dữ liệu chuẩn hóa có tài liệu đi kèm `m_reusable_fn_library.pq`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện 8 hàm làm sạch dữ liệu chuẩn hóa có tài liệu đi kèm `m_reusable_fn_library.pq`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gắn `Value.ReplaceType` và `Documentation.Name / Examples` để hàm riêng hiển thị hộp hướng dẫn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Thư Viện Hàm Tự Tạo Trong `M` (`(input as text, optional mode as nullable number) as text => ...`) Kèm Siêu Dữ Liệu Tài Liệu Hướng Dẫn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn `Value.ReplaceType` và `Documentation.Name / Examples` để hàm riêng hiển thị hộp hướng dẫn trực quan ngay trong giao diện Power Query.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện 8 hàm làm sạch dữ liệu chuẩn hóa có tài liệu đi kèm `m_reusable_fn_library.pq`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện 8 hàm làm sạch dữ liệu chuẩn hóa có tài liệu đi kèm `m_reusable_fn_library.pq`

**Tags:** #off2_power_query_dax_bi #day16 #m_custom_functions #documentation_metadata #value_replacetype

---

## Day 17 — Lập Trình Hàm Bậc Cao Trong `M`: Vòng Lặp Trạng Thái Với `List.Generate`, Cộng Dồn `List.Accumulate` & Thay Thế Hàng Loạt Từ Điển Chuỗi Cùng Lúc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Hệ thống kiểu Record/List/Table trong M, Tham số đường dẫn động từ ô Excel, Viết hàm tự tạo (x)=>..., List.Generate/List.Accumulate & Bẫy lỗi try...otherwise | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng `List.Accumulate` duyệt qua bảng từ điển 100 cặp viết tắt để chuẩn hóa tên địa danh trong một bước duy nhất thay vì 100 bước `ReplaceValue`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Ba Cấu Trúc Dữ Liệu Xương Sống Của Ngôn Ngữ `M`: Khởi Tạo & Truy Xuất Trực Tiếp `List { }`, `Record [ ]` Và `Table #table(...)` Không Qua Giao Diện): Sử dụng toán tử truy cập an toàn `?` (`Record[Field]?`) trả về `null` thay vì quăng lỗi sập truy vấn; Day 15 (Truyền Tham Số Động Từ Bảng Cấu Hình Trên Trang Tính (`fnGetParam`) Vào `Power Query`: Đổi Thư Mục Nguồn & Kỳ Lọc Không Cần Mở `Editor`): Giúp người dùng văn phòng chuyển tệp báo cáo sang máy tính khác chỉ cần dán đường dẫn thư mục mới và; Day 16 (Xây Dựng Thư Viện Hàm Tự Tạo Trong `M` (`(input as text, optional mode as nullable number) as text => ...`) Kèm Siêu Dữ Liệu Tài Liệu Hướng Dẫn): Gắn `Value.ReplaceType` và `Documentation.Name / Examples` để hàm riêng hiển thị hộp hướng dẫn trực 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Kiến Trúc Xử Lý Lỗi Cấp Sản Xuất Với `try ... otherwise`: Tách Riêng Các Dòng Hỏng Ra Bảng Cách Ly (`Error Quarantine Table`) Không Chặn Báo Cáo Chính (Bắt chi tiết `Error[Reason]` và `Error[Message]` của từng ô lỗi để xuất trang cảnh báo cho người nhập liệu sửa mà luồng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Động cơ chuẩn hóa danh mục hàng hóa bằng từ điển ánh xạ `m_bulk_dict_replacer.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Động cơ chuẩn hóa danh mục hàng hóa bằng từ điển ánh xạ `m_bulk_dict_replacer.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng `List.Accumulate` duyệt qua bảng từ điển 100 cặp viết tắt để chuẩn hóa tên địa danh trong
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình Hàm Bậc Cao Trong `M`: Vòng Lặp Trạng Thái Với `List.Generate`, Cộng Dồn `List.Accumulate` & Thay Thế Hàng Loạt Từ Điển Chuỗi Cùng Lúc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `List.Accumulate` duyệt qua bảng từ điển 100 cặp viết tắt để chuẩn hóa tên địa danh trong một bước duy nhất thay vì 100 bước `ReplaceValue`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Động cơ chuẩn hóa danh mục hàng hóa bằng từ điển ánh xạ `m_bulk_dict_replacer.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Động cơ chuẩn hóa danh mục hàng hóa bằng từ điển ánh xạ `m_bulk_dict_replacer.xlsx`

**Tags:** #off2_power_query_dax_bi #day17 #list_accumulate_m #list_generate_loop #dictionary_text_clean

---

## Day 18 — Kiến Trúc Xử Lý Lỗi Cấp Sản Xuất Với `try ... otherwise`: Tách Riêng Các Dòng Hỏng Ra Bảng Cách Ly (`Error Quarantine Table`) Không Chặn Báo Cáo Chính
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Hệ thống kiểu Record/List/Table trong M, Tham số đường dẫn động từ ô Excel, Viết hàm tự tạo (x)=>..., List.Generate/List.Accumulate & Bẫy lỗi try...otherwise | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bắt chi tiết `Error[Reason]` và `Error[Message]` của từng ô lỗi để xuất trang cảnh báo cho người nhập liệu sửa mà luồng làm tươi vẫn chạy mượt 100%.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Ba Cấu Trúc Dữ Liệu Xương Sống Của Ngôn Ngữ `M`: Khởi Tạo & Truy Xuất Trực Tiếp `List { }`, `Record [ ]` Và `Table #table(...)` Không Qua Giao Diện): Sử dụng toán tử truy cập an toàn `?` (`Record[Field]?`) trả về `null` thay vì quăng lỗi sập truy vấn; Day 15 (Truyền Tham Số Động Từ Bảng Cấu Hình Trên Trang Tính (`fnGetParam`) Vào `Power Query`: Đổi Thư Mục Nguồn & Kỳ Lọc Không Cần Mở `Editor`): Giúp người dùng văn phòng chuyển tệp báo cáo sang máy tính khác chỉ cần dán đường dẫn thư mục mới và; Day 16 (Xây Dựng Thư Viện Hàm Tự Tạo Trong `M` (`(input as text, optional mode as nullable number) as text => ...`) Kèm Siêu Dữ Liệu Tài Liệu Hướng Dẫn): Gắn `Value.ReplaceType` và `Documentation.Name / Examples` để hàm riêng hiển thị hộp hướng dẫn trực ; Day 17 (Lập Trình Hàm Bậc Cao Trong `M`: Vòng Lặp Trạng Thái Với `List.Generate`, Cộng Dồn `List.Accumulate` & Thay Thế Hàng Loạt Từ Điển Chuỗi Cùng Lúc): Dùng `List.Accumulate` duyệt qua bảng từ điển 100 cặp viết tắt để chuẩn hóa tên địa danh trong một b
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống ETL không bao giờ gãy kèm trang báo cáo dòng lỗi `pq_error_quarantine_suite.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống ETL không bao giờ gãy kèm trang báo cáo dòng lỗi `pq_error_quarantine_suite.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bắt chi tiết `Error[Reason]` và `Error[Message]` của từng ô lỗi để xuất trang cảnh báo cho ngườ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Xử Lý Lỗi Cấp Sản Xuất Với `try ... otherwise`: Tách Riêng Các Dòng Hỏng Ra Bảng Cách Ly (`Error Quarantine Table`) Không Chặn Báo Cáo Chính
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bắt chi tiết `Error[Reason]` và `Error[Message]` của từng ô lỗi để xuất trang cảnh báo cho người nhập liệu sửa mà luồng làm tươi vẫn chạy mượt 100%.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống ETL không bao giờ gãy kèm trang báo cáo dòng lỗi `pq_error_quarantine_suite.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống ETL không bao giờ gãy kèm trang báo cáo dòng lỗi `pq_error_quarantine_suite.xlsx`

**Tags:** #off2_power_query_dax_bi #day18 #m_try_otherwise #error_record_fields #quarantine_bad_rows

---

## Day 19 — Khai Thác `REST API` Chuyên Nghiệp Với `Web.Contents`: Sử Dụng `RelativePath` + `Query` & Vòng Lặp Phân Trang Tự Động (List.Generate / Cursor)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Gọi REST API với Web.Contents (RelativePath/Query), Phân trang tự động Pagination, Bóc tách JSON đa tầng, SharePoint/SQL & Tối ưu Query Folding / Buffer | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết bộ thu thập dữ liệu đơn hàng nhiều trang tự động dừng khi hết trang và tuân thủ cấu trúc URL tĩnh để lên lịch làm mới đám mây không bị chặn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Giải Nén Cấu Trúc `JSON / XML` Lồng Nhiều Tầng Bất Đối Xứng & Kết Nối Chuẩn Mực Với Thư Viện Tệp `SharePoint.Contents` / `Sql.Database` (Xử lý an toàn trường JSON lúc là `Record`, lúc là `List`, lúc là `null` bằng `Value.Is` và dùng `SharePoint.Contents` nh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kết nối `REST API` tự động phân trang và xử lý mã trạng thái `m_paginated_api_client.pq`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kết nối `REST API` tự động phân trang và xử lý mã trạng thái `m_paginated_api_client.pq`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết bộ thu thập dữ liệu đơn hàng nhiều trang tự động dừng khi hết trang và tuân thủ cấu trúc U
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khai Thác `REST API` Chuyên Nghiệp Với `Web.Contents`: Sử Dụng `RelativePath` + `Query` & Vòng Lặp Phân Trang Tự Động (List.Generate / Cursor)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết bộ thu thập dữ liệu đơn hàng nhiều trang tự động dừng khi hết trang và tuân thủ cấu trúc URL tĩnh để lên lịch làm mới đám mây không bị chặn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kết nối `REST API` tự động phân trang và xử lý mã trạng thái `m_paginated_api_client.pq`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kết nối `REST API` tự động phân trang và xử lý mã trạng thái `m_paginated_api_client.pq`

**Tags:** #off2_power_query_dax_bi #day19 #web_contents_relative #api_cursor_pagination #cloud_refresh_safe

---

## Day 20 — Giải Nén Cấu Trúc `JSON / XML` Lồng Nhiều Tầng Bất Đối Xứng & Kết Nối Chuẩn Mực Với Thư Viện Tệp `SharePoint.Contents` / `Sql.Database`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Gọi REST API với Web.Contents (RelativePath/Query), Phân trang tự động Pagination, Bóc tách JSON đa tầng, SharePoint/SQL & Tối ưu Query Folding / Buffer | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý an toàn trường JSON lúc là `Record`, lúc là `List`, lúc là `null` bằng `Value.Is` và dùng `SharePoint.Contents` nhanh gấp 10 lần `SharePoint.Files`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Khai Thác `REST API` Chuyên Nghiệp Với `Web.Contents`: Sử Dụng `RelativePath` + `Query` & Vòng Lặp Phân Trang Tự Động (List.Generate / Cursor)): Viết bộ thu thập dữ liệu đơn hàng nhiều trang tự động dừng khi hết trang và tuân thủ cấu trúc URL tĩ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Bí Quyết Sống Còn Về Hiệu Năng `Query Folding`: Kiểm Tra `View Native Query`, Thứ Tự Bước Giữ Nguyên `Folding` & Các Thao Tác Làm Gãy Đẩy Truy Vấn (Đảm bảo phép lọc ngày, gom nhóm và kết nối bảng được dịch thành câu lệnh SQL chạy ngay trên máy chủ CSDL thay vì kéo hàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun bóc tách `JSON` đa hình và đồng bộ thư mục `SharePoint` `m_json_sharepoint_connector.pq`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun bóc tách `JSON` đa hình và đồng bộ thư mục `SharePoint` `m_json_sharepoint_connector.pq`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý an toàn trường JSON lúc là `Record`, lúc là `List`, lúc là `null` bằng `Value.Is` và dùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Nén Cấu Trúc `JSON / XML` Lồng Nhiều Tầng Bất Đối Xứng & Kết Nối Chuẩn Mực Với Thư Viện Tệp `SharePoint.Contents` / `Sql.Database`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý an toàn trường JSON lúc là `Record`, lúc là `List`, lúc là `null` bằng `Value.Is` và dùng `SharePoint.Contents` nhanh gấp 10 lần `SharePoint.Files`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun bóc tách `JSON` đa hình và đồng bộ thư mục `SharePoint` `m_json_sharepoint_connector.pq`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun bóc tách `JSON` đa hình và đồng bộ thư mục `SharePoint` `m_json_sharepoint_connector.pq`

**Tags:** #off2_power_query_dax_bi #day20 #json_document_nested #sharepoint_contents_fast #polymorphic_json_m

---

## Day 21 — Bí Quyết Sống Còn Về Hiệu Năng `Query Folding`: Kiểm Tra `View Native Query`, Thứ Tự Bước Giữ Nguyên `Folding` & Các Thao Tác Làm Gãy Đẩy Truy Vấn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Gọi REST API với Web.Contents (RelativePath/Query), Phân trang tự động Pagination, Bóc tách JSON đa tầng, SharePoint/SQL & Tối ưu Query Folding / Buffer | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo phép lọc ngày, gom nhóm và kết nối bảng được dịch thành câu lệnh SQL chạy ngay trên máy chủ CSDL thay vì kéo hàng triệu dòng về máy trạm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Khai Thác `REST API` Chuyên Nghiệp Với `Web.Contents`: Sử Dụng `RelativePath` + `Query` & Vòng Lặp Phân Trang Tự Động (List.Generate / Cursor)): Viết bộ thu thập dữ liệu đơn hàng nhiều trang tự động dừng khi hết trang và tuân thủ cấu trúc URL tĩ; Day 20 (Giải Nén Cấu Trúc `JSON / XML` Lồng Nhiều Tầng Bất Đối Xứng & Kết Nối Chuẩn Mực Với Thư Viện Tệp `SharePoint.Contents` / `Sql.Database`): Xử lý an toàn trường JSON lúc là `Record`, lúc là `List`, lúc là `null` bằng `Value.Is` và dùng `Sha
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Hiểu Thấu Cơ Chế Tính Toán Lười (`Lazy Evaluation` / `Streaming`), Khi Nào Dùng Hoặc Cấm Dùng `Table.Buffer` / `List.Buffer` & Đọc Query Diagnostics (Sử dụng đúng `List.Buffer` cho danh sách khóa tra cứu nhỏ để chặn đọc lặp tệp nguồn mà không nhồi cả bảng lớn vào RAM gâ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực hành tối ưu hóa `Query Folding` giảm thời gian tải từ 3 phút xuống 2 giây `pq_query_folding_lab.pq`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực hành tối ưu hóa `Query Folding` giảm thời gian tải từ 3 phút xuống 2 giây `pq_query_folding_lab.pq`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo phép lọc ngày, gom nhóm và kết nối bảng được dịch thành câu lệnh SQL chạy ngay trên máy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bí Quyết Sống Còn Về Hiệu Năng `Query Folding`: Kiểm Tra `View Native Query`, Thứ Tự Bước Giữ Nguyên `Folding` & Các Thao Tác Làm Gãy Đẩy Truy Vấn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo phép lọc ngày, gom nhóm và kết nối bảng được dịch thành câu lệnh SQL chạy ngay trên máy chủ CSDL thay vì kéo hàng triệu dòng về máy trạm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực hành tối ưu hóa `Query Folding` giảm thời gian tải từ 3 phút xuống 2 giây `pq_query_folding_lab.pq`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực hành tối ưu hóa `Query Folding` giảm thời gian tải từ 3 phút xuống 2 giây `pq_query_folding_lab.pq`

**Tags:** #off2_power_query_dax_bi #day21 #query_folding_sql #view_native_query #folding_breakers

---

## Day 22 — Hiểu Thấu Cơ Chế Tính Toán Lười (`Lazy Evaluation` / `Streaming`), Khi Nào Dùng Hoặc Cấm Dùng `Table.Buffer` / `List.Buffer` & Đọc Query Diagnostics
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Gọi REST API với Web.Contents (RelativePath/Query), Phân trang tự động Pagination, Bóc tách JSON đa tầng, SharePoint/SQL & Tối ưu Query Folding / Buffer | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng đúng `List.Buffer` cho danh sách khóa tra cứu nhỏ để chặn đọc lặp tệp nguồn mà không nhồi cả bảng lớn vào RAM gây tràn bộ nhớ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Khai Thác `REST API` Chuyên Nghiệp Với `Web.Contents`: Sử Dụng `RelativePath` + `Query` & Vòng Lặp Phân Trang Tự Động (List.Generate / Cursor)): Viết bộ thu thập dữ liệu đơn hàng nhiều trang tự động dừng khi hết trang và tuân thủ cấu trúc URL tĩ; Day 20 (Giải Nén Cấu Trúc `JSON / XML` Lồng Nhiều Tầng Bất Đối Xứng & Kết Nối Chuẩn Mực Với Thư Viện Tệp `SharePoint.Contents` / `Sql.Database`): Xử lý an toàn trường JSON lúc là `Record`, lúc là `List`, lúc là `null` bằng `Value.Is` và dùng `Sha; Day 21 (Bí Quyết Sống Còn Về Hiệu Năng `Query Folding`: Kiểm Tra `View Native Query`, Thứ Tự Bước Giữ Nguyên `Folding` & Các Thao Tác Làm Gãy Đẩy Truy Vấn): Đảm bảo phép lọc ngày, gom nhóm và kết nối bảng được dịch thành câu lệnh SQL chạy ngay trên máy chủ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Gỡ Bẫy `Formula.Firewall: Query references other queries or steps` Khi Kết Hợp Tệp Cục Bộ Với `Web API` / `SQL` Mà Không Tắt Bảo Mật Bừa Bãi (Cấu trúc lại luồng dàn dựng dữ liệu (`Staging`) và đóng gói tham số cục bộ đúng chuẩn kiến trúc cô lập vùng bảo mật của )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo đo kiểm trước – sau tối ưu hóa luồng đánh giá `M` `pq_diagnostics_benchmark.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo đo kiểm trước – sau tối ưu hóa luồng đánh giá `M` `pq_diagnostics_benchmark.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng đúng `List.Buffer` cho danh sách khóa tra cứu nhỏ để chặn đọc lặp tệp nguồn mà không nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hiểu Thấu Cơ Chế Tính Toán Lười (`Lazy Evaluation` / `Streaming`), Khi Nào Dùng Hoặc Cấm Dùng `Table.Buffer` / `List.Buffer` & Đọc Query Diagnostics
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng đúng `List.Buffer` cho danh sách khóa tra cứu nhỏ để chặn đọc lặp tệp nguồn mà không nhồi cả bảng lớn vào RAM gây tràn bộ nhớ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo đo kiểm trước – sau tối ưu hóa luồng đánh giá `M` `pq_diagnostics_benchmark.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo đo kiểm trước – sau tối ưu hóa luồng đánh giá `M` `pq_diagnostics_benchmark.xlsx`

**Tags:** #off2_power_query_dax_bi #day22 #lazy_streaming_eval #table_list_buffer #query_diagnostics

---

## Day 23 — Gỡ Bẫy `Formula.Firewall: Query references other queries or steps` Khi Kết Hợp Tệp Cục Bộ Với `Web API` / `SQL` Mà Không Tắt Bảo Mật Bừa Bãi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Gọi REST API với Web.Contents (RelativePath/Query), Phân trang tự động Pagination, Bóc tách JSON đa tầng, SharePoint/SQL & Tối ưu Query Folding / Buffer | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu trúc lại luồng dàn dựng dữ liệu (`Staging`) và đóng gói tham số cục bộ đúng chuẩn kiến trúc cô lập vùng bảo mật của động cơ Mashup.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Khai Thác `REST API` Chuyên Nghiệp Với `Web.Contents`: Sử Dụng `RelativePath` + `Query` & Vòng Lặp Phân Trang Tự Động (List.Generate / Cursor)): Viết bộ thu thập dữ liệu đơn hàng nhiều trang tự động dừng khi hết trang và tuân thủ cấu trúc URL tĩ; Day 20 (Giải Nén Cấu Trúc `JSON / XML` Lồng Nhiều Tầng Bất Đối Xứng & Kết Nối Chuẩn Mực Với Thư Viện Tệp `SharePoint.Contents` / `Sql.Database`): Xử lý an toàn trường JSON lúc là `Record`, lúc là `List`, lúc là `null` bằng `Value.Is` và dùng `Sha; Day 21 (Bí Quyết Sống Còn Về Hiệu Năng `Query Folding`: Kiểm Tra `View Native Query`, Thứ Tự Bước Giữ Nguyên `Folding` & Các Thao Tác Làm Gãy Đẩy Truy Vấn): Đảm bảo phép lọc ngày, gom nhóm và kết nối bảng được dịch thành câu lệnh SQL chạy ngay trên máy chủ ; Day 22 (Hiểu Thấu Cơ Chế Tính Toán Lười (`Lazy Evaluation` / `Streaming`), Khi Nào Dùng Hoặc Cấm Dùng `Table.Buffer` / `List.Buffer` & Đọc Query Diagnostics): Sử dụng đúng `List.Buffer` cho danh sách khóa tra cứu nhỏ để chặn đọc lặp tệp nguồn mà không nhồi cả
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Hàm `M` Tái Dùng, Cách Ly Lỗi `try...otherwise`, Phân Trang `Web.Contents` & Tối Ưu `Query Folding` (Hệ thống hóa kỹ năng lập trình ngôn ngữ M chuyên sâu sẵn sàng nạp dữ liệu sạch vào mô hình Star Schema.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu thiết kế ghép nối nguồn hỗn hợp sạch lỗi `Formula.Firewall` `pq_firewall_compliant_etl.pq`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu thiết kế ghép nối nguồn hỗn hợp sạch lỗi `Formula.Firewall` `pq_firewall_compliant_etl.pq`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu trúc lại luồng dàn dựng dữ liệu (`Staging`) và đóng gói tham số cục bộ đúng chuẩn kiến trúc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `Formula.Firewall: Query references other queries or steps` Khi Kết Hợp Tệp Cục Bộ Với `Web API` / `SQL` Mà Không Tắt Bảo Mật Bừa Bãi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu trúc lại luồng dàn dựng dữ liệu (`Staging`) và đóng gói tham số cục bộ đúng chuẩn kiến trúc cô lập vùng bảo mật của động cơ Mashup.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu thiết kế ghép nối nguồn hỗn hợp sạch lỗi `Formula.Firewall` `pq_firewall_compliant_etl.pq`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu thiết kế ghép nối nguồn hỗn hợp sạch lỗi `Formula.Firewall` `pq_firewall_compliant_etl.pq`

**Tags:** #off2_power_query_dax_bi #day23 #formula_firewall_fix #data_privacy_levels #mashup_isolation

---

## Day 24 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Hàm `M` Tái Dùng, Cách Ly Lỗi `try...otherwise`, Phân Trang `Web.Contents` & Tối Ưu `Query Folding`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` | Unit: Gọi REST API với Web.Contents (RelativePath/Query), Phân trang tự động Pagination, Bóc tách JSON đa tầng, SharePoint/SQL & Tối ưu Query Folding / Buffer | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa kỹ năng lập trình ngôn ngữ M chuyên sâu sẵn sàng nạp dữ liệu sạch vào mô hình Star Schema.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Giải Nén Cấu Trúc `JSON / XML` Lồng Nhiều Tầng Bất Đối Xứng & Kết Nối Chuẩn Mực Với Thư Viện Tệp `SharePoint.Contents` / `Sql.Database`): Xử lý an toàn trường JSON lúc là `Record`, lúc là `List`, lúc là `null` bằng `Value.Is` và dùng `Sha; Day 21 (Bí Quyết Sống Còn Về Hiệu Năng `Query Folding`: Kiểm Tra `View Native Query`, Thứ Tự Bước Giữ Nguyên `Folding` & Các Thao Tác Làm Gãy Đẩy Truy Vấn): Đảm bảo phép lọc ngày, gom nhóm và kết nối bảng được dịch thành câu lệnh SQL chạy ngay trên máy chủ ; Day 22 (Hiểu Thấu Cơ Chế Tính Toán Lười (`Lazy Evaluation` / `Streaming`), Khi Nào Dùng Hoặc Cấm Dùng `Table.Buffer` / `List.Buffer` & Đọc Query Diagnostics): Sử dụng đúng `List.Buffer` cho danh sách khóa tra cứu nhỏ để chặn đọc lặp tệp nguồn mà không nhồi cả; Day 23 (Gỡ Bẫy `Formula.Firewall: Query references other queries or steps` Khi Kết Hợp Tệp Cục Bộ Với `Web API` / `SQL` Mà Không Tắt Bảo Mật Bừa Bãi): Cấu trúc lại luồng dàn dựng dữ liệu (`Staging`) và đóng gói tham số cục bộ đúng chuẩn kiến trúc cô l
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung thư viện `M` doanh nghiệp quản lý bằng tệp `.pq` trên `Git` `ch02_m_engineering_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung thư viện `M` doanh nghiệp quản lý bằng tệp `.pq` trên `Git` `ch02_m_engineering_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa kỹ năng lập trình ngôn ngữ M chuyên sâu sẵn sàng nạp dữ liệu sạch vào mô hình Star
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Hàm `M` Tái Dùng, Cách Ly Lỗi `try...otherwise`, Phân Trang `Web.Contents` & Tối Ưu `Query Folding`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa kỹ năng lập trình ngôn ngữ M chuyên sâu sẵn sàng nạp dữ liệu sạch vào mô hình Star Schema.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung thư viện `M` doanh nghiệp quản lý bằng tệp `.pq` trên `Git` `ch02_m_engineering_pack`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung thư viện `M` doanh nghiệp quản lý bằng tệp `.pq` trên `Git` `ch02_m_engineering_pack`

**Tags:** #off2_power_query_dax_bi #day24 #review #m_custom_func #rest_api_pq #query_folding

---

# Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh

## Day 25 — Tại Sao Bảng Phẳng Nhiều Cột Thất Bại Trong `BI`? Nguyên Lý Thiết Kế `Star Schema` Tách Biệt Bảng Sự Kiện (`Fact`) Và Bảng Chiều (`Dimension`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Thiết kế Star Schema (Fact vs Dimension), Động cơ nén cột VertiPaq, Bảng lịch chuẩn DimDate, Quan hệ 1-N một chiều & Bẫy quan hệ 2 chiều | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuyển đổi bảng báo cáo phẳng 40 cột sang mô hình 1 bảng `FactSales` gọn nhẹ nối với `DimProduct`, `DimCustomer`, `DimBranch` và `DimDate`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Giải Phẫu Động Cơ Lưu Trữ Nén Theo Cột `VertiPaq`: Tách Cột `DateTime` Thành Ngày + Giờ Riêng & Loại Bỏ Cột Độ Phân Tán Cao (`High Cardinality`) (Giảm 75% dung lượng bộ nhớ của mô hình 2 triệu dòng bằng cách lược bỏ các cột mã giao dịch văn bản dài không dùng để thố)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình `Star Schema` chuẩn hóa trong `Excel Data Model` `retail_star_schema_model.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình `Star Schema` chuẩn hóa trong `Excel Data Model` `retail_star_schema_model.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuyển đổi bảng báo cáo phẳng 40 cột sang mô hình 1 bảng `FactSales` gọn nhẹ nối với `DimProduc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tại Sao Bảng Phẳng Nhiều Cột Thất Bại Trong `BI`? Nguyên Lý Thiết Kế `Star Schema` Tách Biệt Bảng Sự Kiện (`Fact`) Và Bảng Chiều (`Dimension`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển đổi bảng báo cáo phẳng 40 cột sang mô hình 1 bảng `FactSales` gọn nhẹ nối với `DimProduct`, `DimCustomer`, `DimBranch` và `DimDate`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình `Star Schema` chuẩn hóa trong `Excel Data Model` `retail_star_schema_model.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình `Star Schema` chuẩn hóa trong `Excel Data Model` `retail_star_schema_model.xlsx`

**Tags:** #off2_power_query_dax_bi #day25 #star_schema_design #fact_vs_dimension #surrogate_business_keys

---

## Day 26 — Giải Phẫu Động Cơ Lưu Trữ Nén Theo Cột `VertiPaq`: Tách Cột `DateTime` Thành Ngày + Giờ Riêng & Loại Bỏ Cột Độ Phân Tán Cao (`High Cardinality`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Thiết kế Star Schema (Fact vs Dimension), Động cơ nén cột VertiPaq, Bảng lịch chuẩn DimDate, Quan hệ 1-N một chiều & Bẫy quan hệ 2 chiều | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giảm 75% dung lượng bộ nhớ của mô hình 2 triệu dòng bằng cách lược bỏ các cột mã giao dịch văn bản dài không dùng để thống kê.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Tại Sao Bảng Phẳng Nhiều Cột Thất Bại Trong `BI`? Nguyên Lý Thiết Kế `Star Schema` Tách Biệt Bảng Sự Kiện (`Fact`) Và Bảng Chiều (`Dimension`)): Chuyển đổi bảng báo cáo phẳng 40 cột sang mô hình 1 bảng `FactSales` gọn nhẹ nối với `DimProduct`, `
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Xây Dựng Bảng Lịch Chuẩn Doanh Nghiệp (`DimDate`) Bằng `Power Query M`: Đầy Đủ Năm Tài Chính, Quý, Tuần `ISO`, Ngày Làm Việc & Cờ Kỳ Hiện Hành (Đánh dấu bảng ngày chính thức (`Mark as Date Table`) và thiết lập cột sắp xếp tên tháng (`Sort by Column`) để biểu đồ lu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực hành tối ưu hóa dung lượng nén `VertiPaq` cho mô hình lớn `vertipaq_memory_slim.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực hành tối ưu hóa dung lượng nén `VertiPaq` cho mô hình lớn `vertipaq_memory_slim.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giảm 75% dung lượng bộ nhớ của mô hình 2 triệu dòng bằng cách lược bỏ các cột mã giao dịch văn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Động Cơ Lưu Trữ Nén Theo Cột `VertiPaq`: Tách Cột `DateTime` Thành Ngày + Giờ Riêng & Loại Bỏ Cột Độ Phân Tán Cao (`High Cardinality`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm 75% dung lượng bộ nhớ của mô hình 2 triệu dòng bằng cách lược bỏ các cột mã giao dịch văn bản dài không dùng để thống kê.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực hành tối ưu hóa dung lượng nén `VertiPaq` cho mô hình lớn `vertipaq_memory_slim.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực hành tối ưu hóa dung lượng nén `VertiPaq` cho mô hình lớn `vertipaq_memory_slim.xlsx`

**Tags:** #off2_power_query_dax_bi #day26 #vertipaq_columnar #column_cardinality #datetime_split_opt

---

## Day 27 — Xây Dựng Bảng Lịch Chuẩn Doanh Nghiệp (`DimDate`) Bằng `Power Query M`: Đầy Đủ Năm Tài Chính, Quý, Tuần `ISO`, Ngày Làm Việc & Cờ Kỳ Hiện Hành
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Thiết kế Star Schema (Fact vs Dimension), Động cơ nén cột VertiPaq, Bảng lịch chuẩn DimDate, Quan hệ 1-N một chiều & Bẫy quan hệ 2 chiều | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đánh dấu bảng ngày chính thức (`Mark as Date Table`) và thiết lập cột sắp xếp tên tháng (`Sort by Column`) để biểu đồ luôn xếp đúng thứ tự thời gian.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Tại Sao Bảng Phẳng Nhiều Cột Thất Bại Trong `BI`? Nguyên Lý Thiết Kế `Star Schema` Tách Biệt Bảng Sự Kiện (`Fact`) Và Bảng Chiều (`Dimension`)): Chuyển đổi bảng báo cáo phẳng 40 cột sang mô hình 1 bảng `FactSales` gọn nhẹ nối với `DimProduct`, `; Day 26 (Giải Phẫu Động Cơ Lưu Trữ Nén Theo Cột `VertiPaq`: Tách Cột `DateTime` Thành Ngày + Giờ Riêng & Loại Bỏ Cột Độ Phân Tán Cao (`High Cardinality`)): Giảm 75% dung lượng bộ nhớ của mô hình 2 triệu dòng bằng cách lược bỏ các cột mã giao dịch văn bản d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Quản Lý Quan Hệ `1-to-Many` Một Chiều Lọc, Xử Lý Cặp Bảng `Header – Detail` & Lý Do Phải Tránh Bật Lọc Hai Chiều (`Bi-Directional`) Tràn Lan (Tránh hiện tượng mơ hồ đường dẫn lọc (`Ambiguous Paths`) giữa nhiều bảng sự kiện như Bán hàng, Chỉ tiêu Ngân sách và Hàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun sinh bảng lịch tài chính đa năng tái dùng mọi dự án `master_dimdate_generator.pq`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun sinh bảng lịch tài chính đa năng tái dùng mọi dự án `master_dimdate_generator.pq`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đánh dấu bảng ngày chính thức (`Mark as Date Table`) và thiết lập cột sắp xếp tên tháng (`Sort
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Bảng Lịch Chuẩn Doanh Nghiệp (`DimDate`) Bằng `Power Query M`: Đầy Đủ Năm Tài Chính, Quý, Tuần `ISO`, Ngày Làm Việc & Cờ Kỳ Hiện Hành
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đánh dấu bảng ngày chính thức (`Mark as Date Table`) và thiết lập cột sắp xếp tên tháng (`Sort by Column`) để biểu đồ luôn xếp đúng thứ tự thời gian.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun sinh bảng lịch tài chính đa năng tái dùng mọi dự án `master_dimdate_generator.pq`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun sinh bảng lịch tài chính đa năng tái dùng mọi dự án `master_dimdate_generator.pq`

**Tags:** #off2_power_query_dax_bi #day27 #dimdate_calendar_table #mark_as_date_table #sort_by_column_dax

---

## Day 28 — Quản Lý Quan Hệ `1-to-Many` Một Chiều Lọc, Xử Lý Cặp Bảng `Header – Detail` & Lý Do Phải Tránh Bật Lọc Hai Chiều (`Bi-Directional`) Tràn Lan
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Thiết kế Star Schema (Fact vs Dimension), Động cơ nén cột VertiPaq, Bảng lịch chuẩn DimDate, Quan hệ 1-N một chiều & Bẫy quan hệ 2 chiều | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tránh hiện tượng mơ hồ đường dẫn lọc (`Ambiguous Paths`) giữa nhiều bảng sự kiện như Bán hàng, Chỉ tiêu Ngân sách và Hàng trả lại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Tại Sao Bảng Phẳng Nhiều Cột Thất Bại Trong `BI`? Nguyên Lý Thiết Kế `Star Schema` Tách Biệt Bảng Sự Kiện (`Fact`) Và Bảng Chiều (`Dimension`)): Chuyển đổi bảng báo cáo phẳng 40 cột sang mô hình 1 bảng `FactSales` gọn nhẹ nối với `DimProduct`, `; Day 26 (Giải Phẫu Động Cơ Lưu Trữ Nén Theo Cột `VertiPaq`: Tách Cột `DateTime` Thành Ngày + Giờ Riêng & Loại Bỏ Cột Độ Phân Tán Cao (`High Cardinality`)): Giảm 75% dung lượng bộ nhớ của mô hình 2 triệu dòng bằng cách lược bỏ các cột mã giao dịch văn bản d; Day 27 (Xây Dựng Bảng Lịch Chuẩn Doanh Nghiệp (`DimDate`) Bằng `Power Query M`: Đầy Đủ Năm Tài Chính, Quý, Tuần `ISO`, Ngày Làm Việc & Cờ Kỳ Hiện Hành): Đánh dấu bảng ngày chính thức (`Mark as Date Table`) và thiết lập cột sắp xếp tên tháng (`Sort by Co
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình đa bảng sự kiện (`FactSales` + `FactBudget` + `FactReturns`) dùng chung chiều `shared_conformed_dims.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình đa bảng sự kiện (`FactSales` + `FactBudget` + `FactReturns`) dùng chung chiều `shared_conformed_dims.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tránh hiện tượng mơ hồ đường dẫn lọc (`Ambiguous Paths`) giữa nhiều bảng sự kiện như Bán hàng,
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Quan Hệ `1-to-Many` Một Chiều Lọc, Xử Lý Cặp Bảng `Header – Detail` & Lý Do Phải Tránh Bật Lọc Hai Chiều (`Bi-Directional`) Tràn Lan
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh hiện tượng mơ hồ đường dẫn lọc (`Ambiguous Paths`) giữa nhiều bảng sự kiện như Bán hàng, Chỉ tiêu Ngân sách và Hàng trả lại.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình đa bảng sự kiện (`FactSales` + `FactBudget` + `FactReturns`) dùng chung chiều `shared_conformed_dims.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình đa bảng sự kiện (`FactSales` + `FactBudget` + `FactReturns`) dùng chung chiều `shared_conformed_dims.xlsx`

**Tags:** #off2_power_query_dax_bi #day28 #conformed_dimensions #one_to_many_filter #bidirectional_hazard

---

## Day 29 — Phân Biệt Cốt Tử `Calculated Column` (`Row Context` Tĩnh Tốn RAM) Với `Explicit Measure` (`Filter Context` Động) — Tại Sao Tỷ Lệ % Phải Luôn Là Measure?
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Calculated Column vs Measure, Row Context vs Filter Context, Hàm lặp SUMX/RANKX, Trái tim CALCULATE + ALL/REMOVEFILTERS/KEEPFILTERS & Biến VAR | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh lỗi cộng sai phần trăm biên lợi nhuận ở dòng Grand Total khi dùng cột tính sẵn và sửa triệt để bằng `DIVIDE([LoiNhuan], [DoanhThu])`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Nhóm Hàm Duyệt Từng Dòng `Iterator` (`SUMX`, `AVERAGEX`, `MINX`, MAXX, RANKX): Tính Doanh Thu Từ Số Lượng × Đơn Giá Không Cần Tạo Cột Phụ (Xếp hạng khách hàng động theo doanh thu bằng `RANKX(ALLSELECTED(DimCustomer), [TotalSales])` xử lý mượt các dòng đồng hạ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ bài tập đối chiếu ngữ cảnh dòng và ngữ cảnh lọc `dax_context_fundamentals.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ bài tập đối chiếu ngữ cảnh dòng và ngữ cảnh lọc `dax_context_fundamentals.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh lỗi cộng sai phần trăm biên lợi nhuận ở dòng Grand Total khi dùng cột tính sẵn và sử
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Biệt Cốt Tử `Calculated Column` (`Row Context` Tĩnh Tốn RAM) Với `Explicit Measure` (`Filter Context` Động) — Tại Sao Tỷ Lệ % Phải Luôn Là Measure?
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh lỗi cộng sai phần trăm biên lợi nhuận ở dòng Grand Total khi dùng cột tính sẵn và sửa triệt để bằng `DIVIDE([LoiNhuan], [DoanhThu])`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ bài tập đối chiếu ngữ cảnh dòng và ngữ cảnh lọc `dax_context_fundamentals.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ bài tập đối chiếu ngữ cảnh dòng và ngữ cảnh lọc `dax_context_fundamentals.xlsx`

**Tags:** #off2_power_query_dax_bi #day29 #row_vs_filter_context #explicit_dax_measures #safe_divide_dax

---

## Day 30 — Nhóm Hàm Duyệt Từng Dòng `Iterator` (`SUMX`, `AVERAGEX`, `MINX`, MAXX, RANKX): Tính Doanh Thu Từ Số Lượng × Đơn Giá Không Cần Tạo Cột Phụ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Calculated Column vs Measure, Row Context vs Filter Context, Hàm lặp SUMX/RANKX, Trái tim CALCULATE + ALL/REMOVEFILTERS/KEEPFILTERS & Biến VAR | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xếp hạng khách hàng động theo doanh thu bằng `RANKX(ALLSELECTED(DimCustomer), [TotalSales])` xử lý mượt các dòng đồng hạng và dòng tổng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Phân Biệt Cốt Tử `Calculated Column` (`Row Context` Tĩnh Tốn RAM) Với `Explicit Measure` (`Filter Context` Động) — Tại Sao Tỷ Lệ % Phải Luôn Là Measure?): Chứng minh lỗi cộng sai phần trăm biên lợi nhuận ở dòng Grand Total khi dùng cột tính sẵn và sửa tri
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Trái Tim Của `DAX` — Hàm `CALCULATE` & Cơ Chế Chuyển Đổi Ngữ Cảnh (`Context Transition` Khi Gọi `Measure` Bên Trong Một Vòng Lặp Dòng) (Hiểu thấu tại sao `MAXX(DimCustomer, [TotalSales])` trả kết quả đúng trong khi `MAXX(DimCustomer, SUM(FactSales[Amount]))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng xếp hạng sản phẩm & nhân viên bán hàng động bằng `SUMX/RANKX` `dax_iterators_ranking.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng xếp hạng sản phẩm & nhân viên bán hàng động bằng `SUMX/RANKX` `dax_iterators_ranking.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xếp hạng khách hàng động theo doanh thu bằng `RANKX(ALLSELECTED(DimCustomer), [TotalSales])` xử
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nhóm Hàm Duyệt Từng Dòng `Iterator` (`SUMX`, `AVERAGEX`, `MINX`, MAXX, RANKX): Tính Doanh Thu Từ Số Lượng × Đơn Giá Không Cần Tạo Cột Phụ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xếp hạng khách hàng động theo doanh thu bằng `RANKX(ALLSELECTED(DimCustomer), [TotalSales])` xử lý mượt các dòng đồng hạng và dòng tổng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng xếp hạng sản phẩm & nhân viên bán hàng động bằng `SUMX/RANKX` `dax_iterators_ranking.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng xếp hạng sản phẩm & nhân viên bán hàng động bằng `SUMX/RANKX` `dax_iterators_ranking.xlsx`

**Tags:** #off2_power_query_dax_bi #day30 #sumx_iterator_dax #rankx_allselected #virtual_row_calc

---

## Day 31 — Trái Tim Của `DAX` — Hàm `CALCULATE` & Cơ Chế Chuyển Đổi Ngữ Cảnh (`Context Transition` Khi Gọi `Measure` Bên Trong Một Vòng Lặp Dòng)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Calculated Column vs Measure, Row Context vs Filter Context, Hàm lặp SUMX/RANKX, Trái tim CALCULATE + ALL/REMOVEFILTERS/KEEPFILTERS & Biến VAR | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu thấu tại sao `MAXX(DimCustomer, [TotalSales])` trả kết quả đúng trong khi `MAXX(DimCustomer, SUM(FactSales[Amount]))` trả cùng một số mọi dòng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Phân Biệt Cốt Tử `Calculated Column` (`Row Context` Tĩnh Tốn RAM) Với `Explicit Measure` (`Filter Context` Động) — Tại Sao Tỷ Lệ % Phải Luôn Là Measure?): Chứng minh lỗi cộng sai phần trăm biên lợi nhuận ở dòng Grand Total khi dùng cột tính sẵn và sửa tri; Day 30 (Nhóm Hàm Duyệt Từng Dòng `Iterator` (`SUMX`, `AVERAGEX`, `MINX`, MAXX, RANKX): Tính Doanh Thu Từ Số Lượng × Đơn Giá Không Cần Tạo Cột Phụ): Xếp hạng khách hàng động theo doanh thu bằng `RANKX(ALLSELECTED(DimCustomer), [TotalSales])` xử lý m
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Điều Khiển Tinh Vi Bộ Lọc Với `REMOVEFILTERS`, `ALL`, `ALLSELECTED`, `ALLEXCEPT` & Giữ Ngữ Cảnh Giao Thoa Bằng KEEPFILTERS (Viết chuẩn xác 3 loại tỷ trọng doanh thu khác nhau: `% trên Tổng Toàn Công Ty`, `% trên Các Mục Đang Lọc Slicer` và `% t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phòng thí nghiệm giải mã chuyển đổi ngữ cảnh trong `CALCULATE` `dax_calculate_transition.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phòng thí nghiệm giải mã chuyển đổi ngữ cảnh trong `CALCULATE` `dax_calculate_transition.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu thấu tại sao `MAXX(DimCustomer, [TotalSales])` trả kết quả đúng trong khi `MAXX(DimCustome
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Trái Tim Của `DAX` — Hàm `CALCULATE` & Cơ Chế Chuyển Đổi Ngữ Cảnh (`Context Transition` Khi Gọi `Measure` Bên Trong Một Vòng Lặp Dòng)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu thấu tại sao `MAXX(DimCustomer, [TotalSales])` trả kết quả đúng trong khi `MAXX(DimCustomer, SUM(FactSales[Amount]))` trả cùng một số mọi dòng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phòng thí nghiệm giải mã chuyển đổi ngữ cảnh trong `CALCULATE` `dax_calculate_transition.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Phòng thí nghiệm giải mã chuyển đổi ngữ cảnh trong `CALCULATE` `dax_calculate_transition.xlsx`

**Tags:** #off2_power_query_dax_bi #day31 #dax_calculate_engine #context_transition #filter_modification

---

## Day 32 — Điều Khiển Tinh Vi Bộ Lọc Với `REMOVEFILTERS`, `ALL`, `ALLSELECTED`, `ALLEXCEPT` & Giữ Ngữ Cảnh Giao Thoa Bằng KEEPFILTERS
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Calculated Column vs Measure, Row Context vs Filter Context, Hàm lặp SUMX/RANKX, Trái tim CALCULATE + ALL/REMOVEFILTERS/KEEPFILTERS & Biến VAR | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết chuẩn xác 3 loại tỷ trọng doanh thu khác nhau: `% trên Tổng Toàn Công Ty`, `% trên Các Mục Đang Lọc Slicer` và `% trên Nhóm Hàng Cha`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Phân Biệt Cốt Tử `Calculated Column` (`Row Context` Tĩnh Tốn RAM) Với `Explicit Measure` (`Filter Context` Động) — Tại Sao Tỷ Lệ % Phải Luôn Là Measure?): Chứng minh lỗi cộng sai phần trăm biên lợi nhuận ở dòng Grand Total khi dùng cột tính sẵn và sửa tri; Day 30 (Nhóm Hàm Duyệt Từng Dòng `Iterator` (`SUMX`, `AVERAGEX`, `MINX`, MAXX, RANKX): Tính Doanh Thu Từ Số Lượng × Đơn Giá Không Cần Tạo Cột Phụ): Xếp hạng khách hàng động theo doanh thu bằng `RANKX(ALLSELECTED(DimCustomer), [TotalSales])` xử lý m; Day 31 (Trái Tim Của `DAX` — Hàm `CALCULATE` & Cơ Chế Chuyển Đổi Ngữ Cảnh (`Context Transition` Khi Gọi `Measure` Bên Trong Một Vòng Lặp Dòng)): Hiểu thấu tại sao `MAXX(DimCustomer, [TotalSales])` trả kết quả đúng trong khi `MAXX(DimCustomer, SU
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Kích Hoạt Quan Hệ Ngủ Đông Bằng `USERELATIONSHIP` (Ngày Đặt Hàng vs Ngày Xuất Hóa Đơn), Quan Hệ Ảo Chiều Khác Độ Hạt `TREATAS` & Biến `VAR ... RETURN` (Phân bổ ngân sách tháng (độ hạt Tháng × Nhóm hàng) xuống so sánh trực tiếp với doanh số thực tế phát sinh từng ngày mà k)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ma trận phân tích tỷ trọng đa tầng bằng `REMOVEFILTERS/ALLSELECTED` `dax_share_of_total.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ma trận phân tích tỷ trọng đa tầng bằng `REMOVEFILTERS/ALLSELECTED` `dax_share_of_total.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết chuẩn xác 3 loại tỷ trọng doanh thu khác nhau: `% trên Tổng Toàn Công Ty`, `% trên Các Mục
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Điều Khiển Tinh Vi Bộ Lọc Với `REMOVEFILTERS`, `ALL`, `ALLSELECTED`, `ALLEXCEPT` & Giữ Ngữ Cảnh Giao Thoa Bằng KEEPFILTERS
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết chuẩn xác 3 loại tỷ trọng doanh thu khác nhau: `% trên Tổng Toàn Công Ty`, `% trên Các Mục Đang Lọc Slicer` và `% trên Nhóm Hàng Cha`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ma trận phân tích tỷ trọng đa tầng bằng `REMOVEFILTERS/ALLSELECTED` `dax_share_of_total.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Ma trận phân tích tỷ trọng đa tầng bằng `REMOVEFILTERS/ALLSELECTED` `dax_share_of_total.xlsx`

**Tags:** #off2_power_query_dax_bi #day32 #removefilters_allselected #keepfilters_safety #hierarchy_percent_dax

---

## Day 33 — Kích Hoạt Quan Hệ Ngủ Đông Bằng `USERELATIONSHIP` (Ngày Đặt Hàng vs Ngày Xuất Hóa Đơn), Quan Hệ Ảo Chiều Khác Độ Hạt `TREATAS` & Biến `VAR ... RETURN`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Calculated Column vs Measure, Row Context vs Filter Context, Hàm lặp SUMX/RANKX, Trái tim CALCULATE + ALL/REMOVEFILTERS/KEEPFILTERS & Biến VAR | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân bổ ngân sách tháng (độ hạt Tháng × Nhóm hàng) xuống so sánh trực tiếp với doanh số thực tế phát sinh từng ngày mà không cần nối bảng vật lý phức tạp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Phân Biệt Cốt Tử `Calculated Column` (`Row Context` Tĩnh Tốn RAM) Với `Explicit Measure` (`Filter Context` Động) — Tại Sao Tỷ Lệ % Phải Luôn Là Measure?): Chứng minh lỗi cộng sai phần trăm biên lợi nhuận ở dòng Grand Total khi dùng cột tính sẵn và sửa tri; Day 30 (Nhóm Hàm Duyệt Từng Dòng `Iterator` (`SUMX`, `AVERAGEX`, `MINX`, MAXX, RANKX): Tính Doanh Thu Từ Số Lượng × Đơn Giá Không Cần Tạo Cột Phụ): Xếp hạng khách hàng động theo doanh thu bằng `RANKX(ALLSELECTED(DimCustomer), [TotalSales])` xử lý m; Day 31 (Trái Tim Của `DAX` — Hàm `CALCULATE` & Cơ Chế Chuyển Đổi Ngữ Cảnh (`Context Transition` Khi Gọi `Measure` Bên Trong Một Vòng Lặp Dòng)): Hiểu thấu tại sao `MAXX(DimCustomer, [TotalSales])` trả kết quả đúng trong khi `MAXX(DimCustomer, SU; Day 32 (Điều Khiển Tinh Vi Bộ Lọc Với `REMOVEFILTERS`, `ALL`, `ALLSELECTED`, `ALLEXCEPT` & Giữ Ngữ Cảnh Giao Thoa Bằng KEEPFILTERS): Viết chuẩn xác 3 loại tỷ trọng doanh thu khác nhau: `% trên Tổng Toàn Công Ty`, `% trên Các Mục Đang
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Gỡ Bẫy Kinh Điển Trong `DAX`: Dòng Tổng Cộng `Grand Total` Không Bằng Tổng Các Dòng Con (`HASONEVALUE` / `SUMX(VALUES(...))`) & Lọc Trực Tiếp Bảng Fact (Chấm dứt thói quen viết `FILTER(FactSales, ...)` siêu chậm bằng cách chỉ đặt điều kiện lọc trên cột thuộc tính hoặc bảng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình đối chiếu Thực hiện vs Ngân sách đa độ hạt bằng `TREATAS` `dax_budget_vs_actual.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình đối chiếu Thực hiện vs Ngân sách đa độ hạt bằng `TREATAS` `dax_budget_vs_actual.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân bổ ngân sách tháng (độ hạt Tháng × Nhóm hàng) xuống so sánh trực tiếp với doanh số thực tế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kích Hoạt Quan Hệ Ngủ Đông Bằng `USERELATIONSHIP` (Ngày Đặt Hàng vs Ngày Xuất Hóa Đơn), Quan Hệ Ảo Chiều Khác Độ Hạt `TREATAS` & Biến `VAR ... RETURN`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân bổ ngân sách tháng (độ hạt Tháng × Nhóm hàng) xuống so sánh trực tiếp với doanh số thực tế phát sinh từng ngày mà không cần nối bảng vật lý phức tạp.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình đối chiếu Thực hiện vs Ngân sách đa độ hạt bằng `TREATAS` `dax_budget_vs_actual.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình đối chiếu Thực hiện vs Ngân sách đa độ hạt bằng `TREATAS` `dax_budget_vs_actual.xlsx`

**Tags:** #off2_power_query_dax_bi #day33 #userelationship_roleplay #treatas_virtual_rel #dax_var_return

---

## Day 34 — Gỡ Bẫy Kinh Điển Trong `DAX`: Dòng Tổng Cộng `Grand Total` Không Bằng Tổng Các Dòng Con (`HASONEVALUE` / `SUMX(VALUES(...))`) & Lọc Trực Tiếp Bảng Fact
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Calculated Column vs Measure, Row Context vs Filter Context, Hàm lặp SUMX/RANKX, Trái tim CALCULATE + ALL/REMOVEFILTERS/KEEPFILTERS & Biến VAR | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chấm dứt thói quen viết `FILTER(FactSales, ...)` siêu chậm bằng cách chỉ đặt điều kiện lọc trên cột thuộc tính hoặc bảng `Dimension` nhỏ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 30 (Nhóm Hàm Duyệt Từng Dòng `Iterator` (`SUMX`, `AVERAGEX`, `MINX`, MAXX, RANKX): Tính Doanh Thu Từ Số Lượng × Đơn Giá Không Cần Tạo Cột Phụ): Xếp hạng khách hàng động theo doanh thu bằng `RANKX(ALLSELECTED(DimCustomer), [TotalSales])` xử lý m; Day 31 (Trái Tim Của `DAX` — Hàm `CALCULATE` & Cơ Chế Chuyển Đổi Ngữ Cảnh (`Context Transition` Khi Gọi `Measure` Bên Trong Một Vòng Lặp Dòng)): Hiểu thấu tại sao `MAXX(DimCustomer, [TotalSales])` trả kết quả đúng trong khi `MAXX(DimCustomer, SU; Day 32 (Điều Khiển Tinh Vi Bộ Lọc Với `REMOVEFILTERS`, `ALL`, `ALLSELECTED`, `ALLEXCEPT` & Giữ Ngữ Cảnh Giao Thoa Bằng KEEPFILTERS): Viết chuẩn xác 3 loại tỷ trọng doanh thu khác nhau: `% trên Tổng Toàn Công Ty`, `% trên Các Mục Đang; Day 33 (Kích Hoạt Quan Hệ Ngủ Đông Bằng `USERELATIONSHIP` (Ngày Đặt Hàng vs Ngày Xuất Hóa Đơn), Quan Hệ Ảo Chiều Khác Độ Hạt `TREATAS` & Biến `VAR ... RETURN`): Phân bổ ngân sách tháng (độ hạt Tháng × Nhóm hàng) xuống so sánh trực tiếp với doanh số thực tế phát
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `Star Schema`, Bảng `DimDate`, Hàm Lặp `SUMX/RANKX`, `CALCULATE` & TREATAS (Hệ thống hóa nền tảng mô hình dữ liệu và tư duy ngữ cảnh lọc vững chắc trước khi xây dựng các chỉ số thời gian và báo cá)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ sưu tập 6 mẫu sửa lỗi dòng tổng cộng và tăng tốc công thức `DAX` `dax_antipattern_fixes.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ sưu tập 6 mẫu sửa lỗi dòng tổng cộng và tăng tốc công thức `DAX` `dax_antipattern_fixes.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chấm dứt thói quen viết `FILTER(FactSales, ...)` siêu chậm bằng cách chỉ đặt điều kiện lọc trên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Kinh Điển Trong `DAX`: Dòng Tổng Cộng `Grand Total` Không Bằng Tổng Các Dòng Con (`HASONEVALUE` / `SUMX(VALUES(...))`) & Lọc Trực Tiếp Bảng Fact
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chấm dứt thói quen viết `FILTER(FactSales, ...)` siêu chậm bằng cách chỉ đặt điều kiện lọc trên cột thuộc tính hoặc bảng `Dimension` nhỏ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ sưu tập 6 mẫu sửa lỗi dòng tổng cộng và tăng tốc công thức `DAX` `dax_antipattern_fixes.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ sưu tập 6 mẫu sửa lỗi dòng tổng cộng và tăng tốc công thức `DAX` `dax_antipattern_fixes.xlsx`

**Tags:** #off2_power_query_dax_bi #day34 #grand_total_mismatch #filter_table_antipattern #hasonevalue_isfiltered

---

## Day 35 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `Star Schema`, Bảng `DimDate`, Hàm Lặp `SUMX/RANKX`, `CALCULATE` & TREATAS
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh | Unit: Calculated Column vs Measure, Row Context vs Filter Context, Hàm lặp SUMX/RANKX, Trái tim CALCULATE + ALL/REMOVEFILTERS/KEEPFILTERS & Biến VAR | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa nền tảng mô hình dữ liệu và tư duy ngữ cảnh lọc vững chắc trước khi xây dựng các chỉ số thời gian và báo cáo tài chính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Trái Tim Của `DAX` — Hàm `CALCULATE` & Cơ Chế Chuyển Đổi Ngữ Cảnh (`Context Transition` Khi Gọi `Measure` Bên Trong Một Vòng Lặp Dòng)): Hiểu thấu tại sao `MAXX(DimCustomer, [TotalSales])` trả kết quả đúng trong khi `MAXX(DimCustomer, SU; Day 32 (Điều Khiển Tinh Vi Bộ Lọc Với `REMOVEFILTERS`, `ALL`, `ALLSELECTED`, `ALLEXCEPT` & Giữ Ngữ Cảnh Giao Thoa Bằng KEEPFILTERS): Viết chuẩn xác 3 loại tỷ trọng doanh thu khác nhau: `% trên Tổng Toàn Công Ty`, `% trên Các Mục Đang; Day 33 (Kích Hoạt Quan Hệ Ngủ Đông Bằng `USERELATIONSHIP` (Ngày Đặt Hàng vs Ngày Xuất Hóa Đơn), Quan Hệ Ảo Chiều Khác Độ Hạt `TREATAS` & Biến `VAR ... RETURN`): Phân bổ ngân sách tháng (độ hạt Tháng × Nhóm hàng) xuống so sánh trực tiếp với doanh số thực tế phát; Day 34 (Gỡ Bẫy Kinh Điển Trong `DAX`: Dòng Tổng Cộng `Grand Total` Không Bằng Tổng Các Dòng Con (`HASONEVALUE` / `SUMX(VALUES(...))`) & Lọc Trực Tiếp Bảng Fact): Chấm dứt thói quen viết `FILTER(FactSales, ...)` siêu chậm bằng cách chỉ đặt điều kiện lọc trên cột 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài kiểm định thiết kế mô hình & 20 chỉ số `DAX` cốt lõi `ch03_star_dax_certified.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài kiểm định thiết kế mô hình & 20 chỉ số `DAX` cốt lõi `ch03_star_dax_certified.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa nền tảng mô hình dữ liệu và tư duy ngữ cảnh lọc vững chắc trước khi xây dựng các c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `Star Schema`, Bảng `DimDate`, Hàm Lặp `SUMX/RANKX`, `CALCULATE` & TREATAS
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa nền tảng mô hình dữ liệu và tư duy ngữ cảnh lọc vững chắc trước khi xây dựng các chỉ số thời gian và báo cáo tài chính.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài kiểm định thiết kế mô hình & 20 chỉ số `DAX` cốt lõi `ch03_star_dax_certified.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bài kiểm định thiết kế mô hình & 20 chỉ số `DAX` cốt lõi `ch03_star_dax_certified.xlsx`

**Tags:** #off2_power_query_dax_bi #day35 #review #star_schema #dax_calculate #treatas_sumx

---

# Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2

## Day 36 — Bộ Chỉ Số Biến Động Thời Gian Chuẩn: Lũy Kế Đầu Năm `TOTALYTD`, Cùng Kỳ Năm Trước `SAMEPERIODLASTYEAR`, Tăng Trưởng `YoY%` & Trượt 12 Tháng `MAT`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Time Intelligence chuẩn & Lịch tài chính tùy chỉnh (YTD/YoY/Rolling 12M), Phân tích ABC Pareto 80/20 & Giữ chân khách hàng, Hàm CUBEVALUE & RLS/Dataflows | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cài đặt chốt chặn ẩn kết quả tăng trưởng cho các tháng tương lai chưa có dữ liệu phát sinh để biểu đồ đường không bị cắm đầu xuống 0.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Thời Gian Nâng Cao: Số Dư Bán Cộng Tính (`Semi-Additive` Tồn Kho / Số Dư Tiền Cuối Kỳ `LASTNONBLANKVALUE`) & Lịch Tuần Bán Lẻ `4-4-5` Không Chuẩn (Đảm bảo số dư tồn kho của cả Quý lấy đúng lượng tồn ngày cuối quý chứ không cộng dồn tồn kho của cả 3 tháng lại với nhau)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chỉ số tăng trưởng thời gian tự chặn tháng tương lai `dax_time_intelligence_pack.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chỉ số tăng trưởng thời gian tự chặn tháng tương lai `dax_time_intelligence_pack.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cài đặt chốt chặn ẩn kết quả tăng trưởng cho các tháng tương lai chưa có dữ liệu phát sinh để b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bộ Chỉ Số Biến Động Thời Gian Chuẩn: Lũy Kế Đầu Năm `TOTALYTD`, Cùng Kỳ Năm Trước `SAMEPERIODLASTYEAR`, Tăng Trưởng `YoY%` & Trượt 12 Tháng `MAT`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài đặt chốt chặn ẩn kết quả tăng trưởng cho các tháng tương lai chưa có dữ liệu phát sinh để biểu đồ đường không bị cắm đầu xuống 0.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chỉ số tăng trưởng thời gian tự chặn tháng tương lai `dax_time_intelligence_pack.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ chỉ số tăng trưởng thời gian tự chặn tháng tương lai `dax_time_intelligence_pack.xlsx`

**Tags:** #off2_power_query_dax_bi #day36 #totalytd_sameperiod #rolling_12m_mat #future_dates_guard

---

## Day 37 — Thời Gian Nâng Cao: Số Dư Bán Cộng Tính (`Semi-Additive` Tồn Kho / Số Dư Tiền Cuối Kỳ `LASTNONBLANKVALUE`) & Lịch Tuần Bán Lẻ `4-4-5` Không Chuẩn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Time Intelligence chuẩn & Lịch tài chính tùy chỉnh (YTD/YoY/Rolling 12M), Phân tích ABC Pareto 80/20 & Giữ chân khách hàng, Hàm CUBEVALUE & RLS/Dataflows | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo số dư tồn kho của cả Quý lấy đúng lượng tồn ngày cuối quý chứ không cộng dồn tồn kho của cả 3 tháng lại với nhau.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Bộ Chỉ Số Biến Động Thời Gian Chuẩn: Lũy Kế Đầu Năm `TOTALYTD`, Cùng Kỳ Năm Trước `SAMEPERIODLASTYEAR`, Tăng Trưởng `YoY%` & Trượt 12 Tháng `MAT`): Cài đặt chốt chặn ẩn kết quả tăng trưởng cho các tháng tương lai chưa có dữ liệu phát sinh để biểu đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Phân Tích Động `ABC / Pareto 80-20` Tập Sản Phẩm Chủ Lực, Khách Hàng Mới vs Quay Lại (`New vs Returning`) & Giỏ Hàng Mua Kèm (`Basket Analysis`) (Xác định động nhóm 20% mặt hàng tạo ra 80% lợi nhuận gộp thay đổi linh hoạt theo từng khu vực và từng quý người xem đang)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình theo dõi tồn kho cuối kỳ và vòng quay hàng tồn bằng `DAX` `dax_semiadditive_inventory.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình theo dõi tồn kho cuối kỳ và vòng quay hàng tồn bằng `DAX` `dax_semiadditive_inventory.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo số dư tồn kho của cả Quý lấy đúng lượng tồn ngày cuối quý chứ không cộng dồn tồn kho củ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thời Gian Nâng Cao: Số Dư Bán Cộng Tính (`Semi-Additive` Tồn Kho / Số Dư Tiền Cuối Kỳ `LASTNONBLANKVALUE`) & Lịch Tuần Bán Lẻ `4-4-5` Không Chuẩn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo số dư tồn kho của cả Quý lấy đúng lượng tồn ngày cuối quý chứ không cộng dồn tồn kho của cả 3 tháng lại với nhau.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình theo dõi tồn kho cuối kỳ và vòng quay hàng tồn bằng `DAX` `dax_semiadditive_inventory.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình theo dõi tồn kho cuối kỳ và vòng quay hàng tồn bằng `DAX` `dax_semiadditive_inventory.xlsx`

**Tags:** #off2_power_query_dax_bi #day37 #semi_additive_balance #lastnonblankvalue #custom_fiscal_calendar

---

## Day 38 — Phân Tích Động `ABC / Pareto 80-20` Tập Sản Phẩm Chủ Lực, Khách Hàng Mới vs Quay Lại (`New vs Returning`) & Giỏ Hàng Mua Kèm (`Basket Analysis`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Time Intelligence chuẩn & Lịch tài chính tùy chỉnh (YTD/YoY/Rolling 12M), Phân tích ABC Pareto 80/20 & Giữ chân khách hàng, Hàm CUBEVALUE & RLS/Dataflows | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác định động nhóm 20% mặt hàng tạo ra 80% lợi nhuận gộp thay đổi linh hoạt theo từng khu vực và từng quý người xem đang bấm chọn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Bộ Chỉ Số Biến Động Thời Gian Chuẩn: Lũy Kế Đầu Năm `TOTALYTD`, Cùng Kỳ Năm Trước `SAMEPERIODLASTYEAR`, Tăng Trưởng `YoY%` & Trượt 12 Tháng `MAT`): Cài đặt chốt chặn ẩn kết quả tăng trưởng cho các tháng tương lai chưa có dữ liệu phát sinh để biểu đ; Day 37 (Thời Gian Nâng Cao: Số Dư Bán Cộng Tính (`Semi-Additive` Tồn Kho / Số Dư Tiền Cuối Kỳ `LASTNONBLANKVALUE`) & Lịch Tuần Bán Lẻ `4-4-5` Không Chuẩn): Đảm bảo số dư tồn kho của cả Quý lấy đúng lượng tồn ngày cuối quý chứ không cộng dồn tồn kho của cả 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Giải Phóng Bố Cục Khỏi Khung `PivotTable` Bằng Bộ Hàm `CUBEMEMBER`, `CUBEVALUE`, `CUBESET`: Trình Bày Báo Cáo Tài Chính Chuẩn TT200/IFRS 2025–2026 (Hút trực tiếp số đo DAX từ Data Model triệu dòng vào từng ô của mẫu Báo cáo KQKD có dòng trống, tiêu đề nghiêng mà vẫn đ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo phân hạng `ABC Pareto` và giữ chân khách hàng động `dax_pareto_cohort_suite.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo phân hạng `ABC Pareto` và giữ chân khách hàng động `dax_pareto_cohort_suite.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác định động nhóm 20% mặt hàng tạo ra 80% lợi nhuận gộp thay đổi linh hoạt theo từng khu vực v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tích Động `ABC / Pareto 80-20` Tập Sản Phẩm Chủ Lực, Khách Hàng Mới vs Quay Lại (`New vs Returning`) & Giỏ Hàng Mua Kèm (`Basket Analysis`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định động nhóm 20% mặt hàng tạo ra 80% lợi nhuận gộp thay đổi linh hoạt theo từng khu vực và từng quý người xem đang bấm chọn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo phân hạng `ABC Pareto` và giữ chân khách hàng động `dax_pareto_cohort_suite.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo phân hạng `ABC Pareto` và giữ chân khách hàng động `dax_pareto_cohort_suite.xlsx`

**Tags:** #off2_power_query_dax_bi #day38 #dynamic_abc_pareto #customer_retention_dax #market_basket_analysis

---

## Day 39 — Giải Phóng Bố Cục Khỏi Khung `PivotTable` Bằng Bộ Hàm `CUBEMEMBER`, `CUBEVALUE`, `CUBESET`: Trình Bày Báo Cáo Tài Chính Chuẩn TT200/IFRS 2025–2026
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Time Intelligence chuẩn & Lịch tài chính tùy chỉnh (YTD/YoY/Rolling 12M), Phân tích ABC Pareto 80/20 & Giữ chân khách hàng, Hàm CUBEVALUE & RLS/Dataflows | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hút trực tiếp số đo DAX từ Data Model triệu dòng vào từng ô của mẫu Báo cáo KQKD có dòng trống, tiêu đề nghiêng mà vẫn điều khiển mượt bằng `Slicer`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Bộ Chỉ Số Biến Động Thời Gian Chuẩn: Lũy Kế Đầu Năm `TOTALYTD`, Cùng Kỳ Năm Trước `SAMEPERIODLASTYEAR`, Tăng Trưởng `YoY%` & Trượt 12 Tháng `MAT`): Cài đặt chốt chặn ẩn kết quả tăng trưởng cho các tháng tương lai chưa có dữ liệu phát sinh để biểu đ; Day 37 (Thời Gian Nâng Cao: Số Dư Bán Cộng Tính (`Semi-Additive` Tồn Kho / Số Dư Tiền Cuối Kỳ `LASTNONBLANKVALUE`) & Lịch Tuần Bán Lẻ `4-4-5` Không Chuẩn): Đảm bảo số dư tồn kho của cả Quý lấy đúng lượng tồn ngày cuối quý chứ không cộng dồn tồn kho của cả ; Day 38 (Phân Tích Động `ABC / Pareto 80-20` Tập Sản Phẩm Chủ Lực, Khách Hàng Mới vs Quay Lại (`New vs Returning`) & Giỏ Hàng Mua Kèm (`Basket Analysis`)): Xác định động nhóm 20% mặt hàng tạo ra 80% lợi nhuận gộp thay đổi linh hoạt theo từng khu vực và từn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Kiến Trúc Triển Khai Nhóm Doanh Nghiệp: Dùng Chung Tầng Chuẩn Hóa Với `Dataflows`, Phân Quyền Từng Dòng `Row-Level Security (RLS)` & Chẩn Đoán `DAX Studio` (Thiết lập quy tắc phân quyền để mỗi Giám đốc Vùng mở cùng một báo cáo chỉ nhìn thấy số liệu của vùng mình phụ trách và đ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo KQKD chuẩn kế toán kết nối trực tiếp `Data Model` qua `CUBEVALUE` `cube_financial_report_2026.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo KQKD chuẩn kế toán kết nối trực tiếp `Data Model` qua `CUBEVALUE` `cube_financial_report_2026.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hút trực tiếp số đo DAX từ Data Model triệu dòng vào từng ô của mẫu Báo cáo KQKD có dòng trống,
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phóng Bố Cục Khỏi Khung `PivotTable` Bằng Bộ Hàm `CUBEMEMBER`, `CUBEVALUE`, `CUBESET`: Trình Bày Báo Cáo Tài Chính Chuẩn TT200/IFRS 2025–2026
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hút trực tiếp số đo DAX từ Data Model triệu dòng vào từng ô của mẫu Báo cáo KQKD có dòng trống, tiêu đề nghiêng mà vẫn điều khiển mượt bằng `Slicer`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo KQKD chuẩn kế toán kết nối trực tiếp `Data Model` qua `CUBEVALUE` `cube_financial_report_2026.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo KQKD chuẩn kế toán kết nối trực tiếp `Data Model` qua `CUBEVALUE` `cube_financial_report_2026.xlsx`

**Tags:** #off2_power_query_dax_bi #day39 #cubevalue_cubemember #asymmetric_pl_layout #slicer_connected_cells

---

## Day 40 — Kiến Trúc Triển Khai Nhóm Doanh Nghiệp: Dùng Chung Tầng Chuẩn Hóa Với `Dataflows`, Phân Quyền Từng Dòng `Row-Level Security (RLS)` & Chẩn Đoán `DAX Studio`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Time Intelligence chuẩn & Lịch tài chính tùy chỉnh (YTD/YoY/Rolling 12M), Phân tích ABC Pareto 80/20 & Giữ chân khách hàng, Hàm CUBEVALUE & RLS/Dataflows | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy tắc phân quyền để mỗi Giám đốc Vùng mở cùng một báo cáo chỉ nhìn thấy số liệu của vùng mình phụ trách và đo truy vấn chậm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Bộ Chỉ Số Biến Động Thời Gian Chuẩn: Lũy Kế Đầu Năm `TOTALYTD`, Cùng Kỳ Năm Trước `SAMEPERIODLASTYEAR`, Tăng Trưởng `YoY%` & Trượt 12 Tháng `MAT`): Cài đặt chốt chặn ẩn kết quả tăng trưởng cho các tháng tương lai chưa có dữ liệu phát sinh để biểu đ; Day 37 (Thời Gian Nâng Cao: Số Dư Bán Cộng Tính (`Semi-Additive` Tồn Kho / Số Dư Tiền Cuối Kỳ `LASTNONBLANKVALUE`) & Lịch Tuần Bán Lẻ `4-4-5` Không Chuẩn): Đảm bảo số dư tồn kho của cả Quý lấy đúng lượng tồn ngày cuối quý chứ không cộng dồn tồn kho của cả ; Day 38 (Phân Tích Động `ABC / Pareto 80-20` Tập Sản Phẩm Chủ Lực, Khách Hàng Mới vs Quay Lại (`New vs Returning`) & Giỏ Hàng Mua Kèm (`Basket Analysis`)): Xác định động nhóm 20% mặt hàng tạo ra 80% lợi nhuận gộp thay đổi linh hoạt theo từng khu vực và từn; Day 39 (Giải Phóng Bố Cục Khỏi Khung `PivotTable` Bằng Bộ Hàm `CUBEMEMBER`, `CUBEVALUE`, `CUBESET`: Trình Bày Báo Cáo Tài Chính Chuẩn TT200/IFRS 2025–2026): Hút trực tiếp số đo DAX từ Data Model triệu dòng vào từng ô của mẫu Báo cáo KQKD có dòng trống, tiêu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đường Ống `Power Query M` → `Star Schema` → `DAX Time/Pareto` → Báo Cáo `CUBEVALUE` (Hệ thống hóa trọn vẹn quy trình xây dựng giải pháp Business Intelligence tự động hóa đầu-cuối cho doanh nghiệp.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thiết kế kiến trúc `Dataflow`, quy tắc `RLS` và kịch bản đo `DAX` `bi_governance_rls_spec.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thiết kế kiến trúc `Dataflow`, quy tắc `RLS` và kịch bản đo `DAX` `bi_governance_rls_spec.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy tắc phân quyền để mỗi Giám đốc Vùng mở cùng một báo cáo chỉ nhìn thấy số liệu của
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Triển Khai Nhóm Doanh Nghiệp: Dùng Chung Tầng Chuẩn Hóa Với `Dataflows`, Phân Quyền Từng Dòng `Row-Level Security (RLS)` & Chẩn Đoán `DAX Studio`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy tắc phân quyền để mỗi Giám đốc Vùng mở cùng một báo cáo chỉ nhìn thấy số liệu của vùng mình phụ trách và đo truy vấn chậm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thiết kế kiến trúc `Dataflow`, quy tắc `RLS` và kịch bản đo `DAX` `bi_governance_rls_spec.md`
- Sản phẩm đầu ra tự kiểm chứng: Thiết kế kiến trúc `Dataflow`, quy tắc `RLS` và kịch bản đo `DAX` `bi_governance_rls_spec.md`

**Tags:** #off2_power_query_dax_bi #day40 #powerbi_dataflows #row_level_security_rls #dax_performance_trace

---

## Day 41 — Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đường Ống `Power Query M` → `Star Schema` → `DAX Time/Pareto` → Báo Cáo `CUBEVALUE`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Time Intelligence chuẩn & Lịch tài chính tùy chỉnh (YTD/YoY/Rolling 12M), Phân tích ABC Pareto 80/20 & Giữ chân khách hàng, Hàm CUBEVALUE & RLS/Dataflows | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa trọn vẹn quy trình xây dựng giải pháp Business Intelligence tự động hóa đầu-cuối cho doanh nghiệp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Thời Gian Nâng Cao: Số Dư Bán Cộng Tính (`Semi-Additive` Tồn Kho / Số Dư Tiền Cuối Kỳ `LASTNONBLANKVALUE`) & Lịch Tuần Bán Lẻ `4-4-5` Không Chuẩn): Đảm bảo số dư tồn kho của cả Quý lấy đúng lượng tồn ngày cuối quý chứ không cộng dồn tồn kho của cả ; Day 38 (Phân Tích Động `ABC / Pareto 80-20` Tập Sản Phẩm Chủ Lực, Khách Hàng Mới vs Quay Lại (`New vs Returning`) & Giỏ Hàng Mua Kèm (`Basket Analysis`)): Xác định động nhóm 20% mặt hàng tạo ra 80% lợi nhuận gộp thay đổi linh hoạt theo từng khu vực và từn; Day 39 (Giải Phóng Bố Cục Khỏi Khung `PivotTable` Bằng Bộ Hàm `CUBEMEMBER`, `CUBEVALUE`, `CUBESET`: Trình Bày Báo Cáo Tài Chính Chuẩn TT200/IFRS 2025–2026): Hút trực tiếp số đo DAX từ Data Model triệu dòng vào từng ô của mẫu Báo cáo KQKD có dòng trống, tiêu; Day 40 (Kiến Trúc Triển Khai Nhóm Doanh Nghiệp: Dùng Chung Tầng Chuẩn Hóa Với `Dataflows`, Phân Quyền Từng Dòng `Row-Level Security (RLS)` & Chẩn Đoán `DAX Studio`): Thiết lập quy tắc phân quyền để mỗi Giám đốc Vùng mở cùng một báo cáo chỉ nhìn thấy số liệu của vùng
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cẩm nang kiến trúc giải pháp `Excel Power BI` doanh nghiệp `ch04_bi_architect_guide.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cẩm nang kiến trúc giải pháp `Excel Power BI` doanh nghiệp `ch04_bi_architect_guide.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa trọn vẹn quy trình xây dựng giải pháp Business Intelligence tự động hóa đầu-cuối c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đường Ống `Power Query M` → `Star Schema` → `DAX Time/Pareto` → Báo Cáo `CUBEVALUE`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa trọn vẹn quy trình xây dựng giải pháp Business Intelligence tự động hóa đầu-cuối cho doanh nghiệp.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cẩm nang kiến trúc giải pháp `Excel Power BI` doanh nghiệp `ch04_bi_architect_guide.md`
- Sản phẩm đầu ra tự kiểm chứng: Cẩm nang kiến trúc giải pháp `Excel Power BI` doanh nghiệp `ch04_bi_architect_guide.md`

**Tags:** #off2_power_query_dax_bi #day41 #review #time_intelligence #cube_functions #abc_pareto_rls

---

## Day 42 — Capstone Khóa 2 (Ngày 1/5): Xây Dựng Tầng `Power Query Staging` Hút Tự Động Thư Mục Nhật Ký Bán Hàng, Sổ Nhập Xuất Kho, Tỷ Giá API & Bảng Cách Ly Lỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Hệ thống BI Tự động Hợp nhất Bán hàng – Tồn kho – Lợi nhuận & Đối chiếu Ngân sách Đa Chi nhánh | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập tham số đường dẫn động trên trang cấu hình, gộp toàn bộ tệp phát sinh theo tháng, xoay bảng ngân sách ngang bằng `Unpivot` và bắt sạch dòng lỗi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Capstone Khóa 2 (Ngày 2/5): Kiến Tạo Mô Hình `Star Schema` Đa Bảng Sự Kiện (`FactSales`, `FactInventory`, `FactBudget`) Nối Chung 5 Bảng Chiều & DimDate (Chuẩn hóa khóa kết nối, tối ưu dung lượng nén cột `VertiPaq` và kiểm chứng 0 khóa mồ côi giữa các bảng giao dịch với dan)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tầng đường ống `ETL` đa nguồn có bảng cách ly lỗi `cap2_d1_resilient_pq_etl`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tầng đường ống `ETL` đa nguồn có bảng cách ly lỗi `cap2_d1_resilient_pq_etl`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập tham số đường dẫn động trên trang cấu hình, gộp toàn bộ tệp phát sinh theo tháng, xoa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 1/5): Xây Dựng Tầng `Power Query Staging` Hút Tự Động Thư Mục Nhật Ký Bán Hàng, Sổ Nhập Xuất Kho, Tỷ Giá API & Bảng Cách Ly Lỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập tham số đường dẫn động trên trang cấu hình, gộp toàn bộ tệp phát sinh theo tháng, xoay bảng ngân sách ngang bằng `Unpivot` và bắt sạch dòng lỗi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tầng đường ống `ETL` đa nguồn có bảng cách ly lỗi `cap2_d1_resilient_pq_etl`
- Sản phẩm đầu ra tự kiểm chứng: Tầng đường ống `ETL` đa nguồn có bảng cách ly lỗi `cap2_d1_resilient_pq_etl`

**Tags:** #off2_power_query_dax_bi #day42 #folder_api_ingestion #budget_unpivot_m #etl_quarantine_log

---

## Day 43 — Capstone Khóa 2 (Ngày 2/5): Kiến Tạo Mô Hình `Star Schema` Đa Bảng Sự Kiện (`FactSales`, `FactInventory`, `FactBudget`) Nối Chung 5 Bảng Chiều & DimDate
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Hệ thống BI Tự động Hợp nhất Bán hàng – Tồn kho – Lợi nhuận & Đối chiếu Ngân sách Đa Chi nhánh | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuẩn hóa khóa kết nối, tối ưu dung lượng nén cột `VertiPaq` và kiểm chứng 0 khóa mồ côi giữa các bảng giao dịch với danh mục gốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Capstone Khóa 2 (Ngày 1/5): Xây Dựng Tầng `Power Query Staging` Hút Tự Động Thư Mục Nhật Ký Bán Hàng, Sổ Nhập Xuất Kho, Tỷ Giá API & Bảng Cách Ly Lỗi): Thiết lập tham số đường dẫn động trên trang cấu hình, gộp toàn bộ tệp phát sinh theo tháng, xoay bản
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Capstone Khóa 2 (Ngày 3/5): Phát Triển Bộ 25 Chỉ Số `DAX` Lõi: Doanh Thu Thuần, Giá Vốn, Lãi Gộp, `YTD / YoY%`, Thực Hiện vs Ngân Sách (`TREATAS`) & Tồn Kho Cuối Kỳ (Đảm bảo mọi chỉ số tài chính (theo chuẩn ghi nhận doanh thu 2025–2026) hiển thị chính xác tuyệt đối ở cả cấp mặt hàng lẻ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô hình dữ liệu đa sự kiện tối ưu bộ nhớ `cap2_d2_enterprise_star_model`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô hình dữ liệu đa sự kiện tối ưu bộ nhớ `cap2_d2_enterprise_star_model`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuẩn hóa khóa kết nối, tối ưu dung lượng nén cột `VertiPaq` và kiểm chứng 0 khóa mồ côi giữa c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 2/5): Kiến Tạo Mô Hình `Star Schema` Đa Bảng Sự Kiện (`FactSales`, `FactInventory`, `FactBudget`) Nối Chung 5 Bảng Chiều & DimDate
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuẩn hóa khóa kết nối, tối ưu dung lượng nén cột `VertiPaq` và kiểm chứng 0 khóa mồ côi giữa các bảng giao dịch với danh mục gốc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô hình dữ liệu đa sự kiện tối ưu bộ nhớ `cap2_d2_enterprise_star_model`
- Sản phẩm đầu ra tự kiểm chứng: Mô hình dữ liệu đa sự kiện tối ưu bộ nhớ `cap2_d2_enterprise_star_model`

**Tags:** #off2_power_query_dax_bi #day43 #multi_fact_star_schema #orphan_key_validation #fiscal_dimdate_link

---

## Day 44 — Capstone Khóa 2 (Ngày 3/5): Phát Triển Bộ 25 Chỉ Số `DAX` Lõi: Doanh Thu Thuần, Giá Vốn, Lãi Gộp, `YTD / YoY%`, Thực Hiện vs Ngân Sách (`TREATAS`) & Tồn Kho Cuối Kỳ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Hệ thống BI Tự động Hợp nhất Bán hàng – Tồn kho – Lợi nhuận & Đối chiếu Ngân sách Đa Chi nhánh | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo mọi chỉ số tài chính (theo chuẩn ghi nhận doanh thu 2025–2026) hiển thị chính xác tuyệt đối ở cả cấp mặt hàng lẻ lẫn dòng tổng cộng toàn tập đoàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Capstone Khóa 2 (Ngày 1/5): Xây Dựng Tầng `Power Query Staging` Hút Tự Động Thư Mục Nhật Ký Bán Hàng, Sổ Nhập Xuất Kho, Tỷ Giá API & Bảng Cách Ly Lỗi): Thiết lập tham số đường dẫn động trên trang cấu hình, gộp toàn bộ tệp phát sinh theo tháng, xoay bản; Day 43 (Capstone Khóa 2 (Ngày 2/5): Kiến Tạo Mô Hình `Star Schema` Đa Bảng Sự Kiện (`FactSales`, `FactInventory`, `FactBudget`) Nối Chung 5 Bảng Chiều & DimDate): Chuẩn hóa khóa kết nối, tối ưu dung lượng nén cột `VertiPaq` và kiểm chứng 0 khóa mồ côi giữa các bả
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Capstone Khóa 2 (Ngày 4/5): Phân Tích Biến Động Lợi Nhuận Theo 3 Nhân Tố (`Price – Volume – Mix Variance`) & Phân Hạng `ABC Pareto` Sản Phẩm / Khách Hàng (Bóc tách rõ lợi nhuận tăng/giảm do tăng giá bán, do tăng sản lượng hay do dịch chuyển cơ cấu mặt hàng biên lãi cao để tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện 25 thước đo `DAX` tài chính – vận hành chuẩn xác `cap2_d3_dax_measure_vault`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện 25 thước đo `DAX` tài chính – vận hành chuẩn xác `cap2_d3_dax_measure_vault`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo mọi chỉ số tài chính (theo chuẩn ghi nhận doanh thu 2025–2026) hiển thị chính xác tuyệt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 3/5): Phát Triển Bộ 25 Chỉ Số `DAX` Lõi: Doanh Thu Thuần, Giá Vốn, Lãi Gộp, `YTD / YoY%`, Thực Hiện vs Ngân Sách (`TREATAS`) & Tồn Kho Cuối Kỳ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo mọi chỉ số tài chính (theo chuẩn ghi nhận doanh thu 2025–2026) hiển thị chính xác tuyệt đối ở cả cấp mặt hàng lẻ lẫn dòng tổng cộng toàn tập đoàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện 25 thước đo `DAX` tài chính – vận hành chuẩn xác `cap2_d3_dax_measure_vault`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện 25 thước đo `DAX` tài chính – vận hành chuẩn xác `cap2_d3_dax_measure_vault`

**Tags:** #off2_power_query_dax_bi #day44 #gross_margin_measures #budget_variance_dax #closing_stock_dax

---

## Day 45 — Capstone Khóa 2 (Ngày 4/5): Phân Tích Biến Động Lợi Nhuận Theo 3 Nhân Tố (`Price – Volume – Mix Variance`) & Phân Hạng `ABC Pareto` Sản Phẩm / Khách Hàng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Hệ thống BI Tự động Hợp nhất Bán hàng – Tồn kho – Lợi nhuận & Đối chiếu Ngân sách Đa Chi nhánh | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bóc tách rõ lợi nhuận tăng/giảm do tăng giá bán, do tăng sản lượng hay do dịch chuyển cơ cấu mặt hàng biên lãi cao để trình bày Ban giám đốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Capstone Khóa 2 (Ngày 1/5): Xây Dựng Tầng `Power Query Staging` Hút Tự Động Thư Mục Nhật Ký Bán Hàng, Sổ Nhập Xuất Kho, Tỷ Giá API & Bảng Cách Ly Lỗi): Thiết lập tham số đường dẫn động trên trang cấu hình, gộp toàn bộ tệp phát sinh theo tháng, xoay bản; Day 43 (Capstone Khóa 2 (Ngày 2/5): Kiến Tạo Mô Hình `Star Schema` Đa Bảng Sự Kiện (`FactSales`, `FactInventory`, `FactBudget`) Nối Chung 5 Bảng Chiều & DimDate): Chuẩn hóa khóa kết nối, tối ưu dung lượng nén cột `VertiPaq` và kiểm chứng 0 khóa mồ côi giữa các bả; Day 44 (Capstone Khóa 2 (Ngày 3/5): Phát Triển Bộ 25 Chỉ Số `DAX` Lõi: Doanh Thu Thuần, Giá Vốn, Lãi Gộp, `YTD / YoY%`, Thực Hiện vs Ngân Sách (`TREATAS`) & Tồn Kho Cuối Kỳ): Đảm bảo mọi chỉ số tài chính (theo chuẩn ghi nhận doanh thu 2025–2026) hiển thị chính xác tuyệt đối 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Capstone Khóa 2 (Ngày 5/5): Hoàn Thiện Báo Cáo Tài Chính `CUBEVALUE` + `Executive BI Cockpit` Đa Trang, Kiểm Chứng Hiệu Năng Làm Mới `< 5 Giây` & Bàn Giao (Gắn kết toàn bộ hệ thống bộ lọc Slicer xuyên trang, xuất tệp mã nguồn `.pq` lưu trữ phiên bản và hoàn tất hồ sơ nghiệm t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun phân tích cầu nối `Price-Volume-Mix` và `Pareto` động `cap2_d4_pvm_pareto_analytics`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun phân tích cầu nối `Price-Volume-Mix` và `Pareto` động `cap2_d4_pvm_pareto_analytics`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bóc tách rõ lợi nhuận tăng/giảm do tăng giá bán, do tăng sản lượng hay do dịch chuyển cơ cấu mặ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 4/5): Phân Tích Biến Động Lợi Nhuận Theo 3 Nhân Tố (`Price – Volume – Mix Variance`) & Phân Hạng `ABC Pareto` Sản Phẩm / Khách Hàng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bóc tách rõ lợi nhuận tăng/giảm do tăng giá bán, do tăng sản lượng hay do dịch chuyển cơ cấu mặt hàng biên lãi cao để trình bày Ban giám đốc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun phân tích cầu nối `Price-Volume-Mix` và `Pareto` động `cap2_d4_pvm_pareto_analytics`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun phân tích cầu nối `Price-Volume-Mix` và `Pareto` động `cap2_d4_pvm_pareto_analytics`

**Tags:** #off2_power_query_dax_bi #day45 #price_volume_mix_dax #dynamic_abc_segments #margin_bridge_calc

---

## Day 46 — Capstone Khóa 2 (Ngày 5/5): Hoàn Thiện Báo Cáo Tài Chính `CUBEVALUE` + `Executive BI Cockpit` Đa Trang, Kiểm Chứng Hiệu Năng Làm Mới `< 5 Giây` & Bàn Giao
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence | Chương: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Hệ thống BI Tự động Hợp nhất Bán hàng – Tồn kho – Lợi nhuận & Đối chiếu Ngân sách Đa Chi nhánh | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gắn kết toàn bộ hệ thống bộ lọc Slicer xuyên trang, xuất tệp mã nguồn `.pq` lưu trữ phiên bản và hoàn tất hồ sơ nghiệm thu giải pháp BI.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Capstone Khóa 2 (Ngày 1/5): Xây Dựng Tầng `Power Query Staging` Hút Tự Động Thư Mục Nhật Ký Bán Hàng, Sổ Nhập Xuất Kho, Tỷ Giá API & Bảng Cách Ly Lỗi): Thiết lập tham số đường dẫn động trên trang cấu hình, gộp toàn bộ tệp phát sinh theo tháng, xoay bản; Day 43 (Capstone Khóa 2 (Ngày 2/5): Kiến Tạo Mô Hình `Star Schema` Đa Bảng Sự Kiện (`FactSales`, `FactInventory`, `FactBudget`) Nối Chung 5 Bảng Chiều & DimDate): Chuẩn hóa khóa kết nối, tối ưu dung lượng nén cột `VertiPaq` và kiểm chứng 0 khóa mồ côi giữa các bả; Day 44 (Capstone Khóa 2 (Ngày 3/5): Phát Triển Bộ 25 Chỉ Số `DAX` Lõi: Doanh Thu Thuần, Giá Vốn, Lãi Gộp, `YTD / YoY%`, Thực Hiện vs Ngân Sách (`TREATAS`) & Tồn Kho Cuối Kỳ): Đảm bảo mọi chỉ số tài chính (theo chuẩn ghi nhận doanh thu 2025–2026) hiển thị chính xác tuyệt đối ; Day 45 (Capstone Khóa 2 (Ngày 4/5): Phân Tích Biến Động Lợi Nhuận Theo 3 Nhân Tố (`Price – Volume – Mix Variance`) & Phân Hạng `ABC Pareto` Sản Phẩm / Khách Hàng): Bóc tách rõ lợi nhuận tăng/giảm do tăng giá bán, do tăng sản lượng hay do dịch chuyển cơ cấu mặt hàn
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống `Multi-Branch Sales & Inventory BI Suite v1.0` hoàn chỉnh `cap2_bi_suite_v1.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống `Multi-Branch Sales & Inventory BI Suite v1.0` hoàn chỉnh `cap2_bi_suite_v1.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gắn kết toàn bộ hệ thống bộ lọc Slicer xuyên trang, xuất tệp mã nguồn `.pq` lưu trữ phiên bản v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 5/5): Hoàn Thiện Báo Cáo Tài Chính `CUBEVALUE` + `Executive BI Cockpit` Đa Trang, Kiểm Chứng Hiệu Năng Làm Mới `< 5 Giây` & Bàn Giao
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn kết toàn bộ hệ thống bộ lọc Slicer xuyên trang, xuất tệp mã nguồn `.pq` lưu trữ phiên bản và hoàn tất hồ sơ nghiệm thu giải pháp BI.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ thống `Multi-Branch Sales & Inventory BI Suite v1.0` hoàn chỉnh `cap2_bi_suite_v1.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống `Multi-Branch Sales & Inventory BI Suite v1.0` hoàn chỉnh `cap2_bi_suite_v1.xlsx`

**Tags:** #off2_power_query_dax_bi #day46 #cube_pl_statement #interactive_bi_cockpit #sub5sec_refresh_verified

---
