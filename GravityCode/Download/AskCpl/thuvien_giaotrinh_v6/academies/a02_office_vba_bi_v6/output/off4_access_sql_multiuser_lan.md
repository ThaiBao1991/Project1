# Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng

> **Mã khóa:** `off4_access_sql_multiuser_lan` · **Tổng số ngày:** 50 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** off1_excel_dynamic_financial, off3_excel_vba_automation
> **Mục tiêu:** Nâng cấp toàn diện lộ trình Access/VBA thành khóa kỹ nghệ CSDL doanh nghiệp thực chiến (50 ngày): chuẩn hóa 3NF, làm chủ Access SQL (Non-Equi Join, EXISTS, TRANSFORM/PIVOT cố định cột, SARGable), thiết kế Main/Subform gõ phím nhanh, in chứng từ đọc tiền chữ Việt & xuất PDF hàng loạt, giao dịch DAO nguyên tử có Audit Trail, và triển khai tách FE/BE mạng LAN đa người dùng siêu tốc kèm Auto-Updater.

> **Lưu ý môi trường / an toàn:** Thực hành trên máy tính Windows cài Microsoft Access (Microsoft 365 / Office 2019–2024 hoặc Access Runtime miễn phí để kiểm thử máy trạm).

# Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu

## Day 1 — Khi Nào Sổ Tính `Excel` Vỡ Trận Và Bắt Buộc Chuyển Sang Cơ Sở Dữ Liệu Quan Hệ `Access / SQL`: Đa Người Nhập Đồng Thời, Trùng Lặp Danh Mục & Lệch Công Thức Giữa Chừng!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Phân tích thực thể ERD, Chuẩn hóa 1NF -> 2NF -> 3NF, Khóa tự nhiên vs Surrogate Key, Kiểu dữ liệu ACE Engine, Chỉ mục kết hợp, Toàn vẹn tham chiếu & Cấm Lookup Field cấp bảng | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân tích ranh giới kiến trúc: Dùng `Access/SQL` lưu trữ giao dịch nguồn (`System of Record`), dùng `Excel/BI` phân tích báo cáo (`System of Insight`)
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Thực Hành Chuẩn Hóa Lược Đồ Từ `0NF → 1NF → 2NF → 3NF`: Xóa Cột Lặp `Tháng 1..12`, Tách Phụ Thuộc Bộ Phận Khóa Kép & Triệt Tiêu Phụ Thuộc Bắc Cầu! (Biến 1 bảng theo dõi đơn hàng khổng lồ 45 cột thành 6 bảng chuẩn (`Customers, Products, Warehouses, PriceLists, Orders, )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản đánh giá kiểm toán 5 tệp Excel phòng ban chuyển sang mô hình thực thể `ERD` `erd_assessment_blueprint.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản đánh giá kiểm toán 5 tệp Excel phòng ban chuyển sang mô hình thực thể `ERD` `erd_assessment_blueprint.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân tích ranh giới kiến trúc: Dùng `Access/SQL` lưu trữ giao dịch nguồn (`System of Record`),
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khi Nào Sổ Tính `Excel` Vỡ Trận Và Bắt Buộc Chuyển Sang Cơ Sở Dữ Liệu Quan Hệ `Access / SQL`: Đa Người Nhập Đồng Thời, Trùng Lặp Danh Mục & Lệch Công Thức Giữa Chừng!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích ranh giới kiến trúc: Dùng `Access/SQL` lưu trữ giao dịch nguồn (`System of Record`), dùng `Excel/BI` phân tích báo cáo (`System of Insight`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản đánh giá kiểm toán 5 tệp Excel phòng ban chuyển sang mô hình thực thể `ERD` `erd_assessment_blueprint.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản đánh giá kiểm toán 5 tệp Excel phòng ban chuyển sang mô hình thực thể `ERD` `erd_assessment_blueprint.md`

**Tags:** #off4_access_sql_multiuser_lan #day1 #excel_vs_relational_db #entity_relationship_erd

---

## Day 2 — Thực Hành Chuẩn Hóa Lược Đồ Từ `0NF → 1NF → 2NF → 3NF`: Xóa Cột Lặp `Tháng 1..12`, Tách Phụ Thuộc Bộ Phận Khóa Kép & Triệt Tiêu Phụ Thuộc Bắc Cầu!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Phân tích thực thể ERD, Chuẩn hóa 1NF -> 2NF -> 3NF, Khóa tự nhiên vs Surrogate Key, Kiểu dữ liệu ACE Engine, Chỉ mục kết hợp, Toàn vẹn tham chiếu & Cấm Lookup Field cấp bảng | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biến 1 bảng theo dõi đơn hàng khổng lồ 45 cột thành 6 bảng chuẩn (`Customers, Products, Warehouses, PriceLists, Orders, OrderLines`)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Khi Nào Sổ Tính `Excel` Vỡ Trận Và Bắt Buộc Chuyển Sang Cơ Sở Dữ Liệu Quan Hệ `Access / SQL`: Đa Người Nhập Đồng Thời, Trùng Lặp Danh Mục & Lệch Công Thức Giữa Chừng!): Phân tích ranh giới kiến trúc: Dùng `Access/SQL` lưu trữ giao dịch nguồn (`System of Record`), dùng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Chiến Lược Chọn Khóa Chính: Khóa Thay Thế `AutoNumber (Long Integer Surrogate Key)` Kết Hợp Chỉ Mục Duy Nhất Trên Mã Nghiệp Vụ (`Unique Business Code: KH0001, VT0001`)! (Nếu khách hàng đổi mã số thuế hoặc sửa mã vật tư mà dùng khóa tự nhiên nối khắp 20 bảng thì rất dễ kẹt — `Surrogate ID` )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tệp cơ sở dữ liệu chuẩn hóa 8 bảng nghiệp vụ thương mại `schema_trading_3nf.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tệp cơ sở dữ liệu chuẩn hóa 8 bảng nghiệp vụ thương mại `schema_trading_3nf.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biến 1 bảng theo dõi đơn hàng khổng lồ 45 cột thành 6 bảng chuẩn (`Customers, Products, Warehou
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Chuẩn Hóa Lược Đồ Từ `0NF → 1NF → 2NF → 3NF`: Xóa Cột Lặp `Tháng 1..12`, Tách Phụ Thuộc Bộ Phận Khóa Kép & Triệt Tiêu Phụ Thuộc Bắc Cầu!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến 1 bảng theo dõi đơn hàng khổng lồ 45 cột thành 6 bảng chuẩn (`Customers, Products, Warehouses, PriceLists, Orders, OrderLines`)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tệp cơ sở dữ liệu chuẩn hóa 8 bảng nghiệp vụ thương mại `schema_trading_3nf.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Tệp cơ sở dữ liệu chuẩn hóa 8 bảng nghiệp vụ thương mại `schema_trading_3nf.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day2 #database_normalization_3nf #transitive_dependency_fix

---

## Day 3 — Chiến Lược Chọn Khóa Chính: Khóa Thay Thế `AutoNumber (Long Integer Surrogate Key)` Kết Hợp Chỉ Mục Duy Nhất Trên Mã Nghiệp Vụ (`Unique Business Code: KH0001, VT0001`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Phân tích thực thể ERD, Chuẩn hóa 1NF -> 2NF -> 3NF, Khóa tự nhiên vs Surrogate Key, Kiểu dữ liệu ACE Engine, Chỉ mục kết hợp, Toàn vẹn tham chiếu & Cấm Lookup Field cấp bảng | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu khách hàng đổi mã số thuế hoặc sửa mã vật tư mà dùng khóa tự nhiên nối khắp 20 bảng thì rất dễ kẹt — `Surrogate ID` nội bộ giải quyết êm đẹp!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Khi Nào Sổ Tính `Excel` Vỡ Trận Và Bắt Buộc Chuyển Sang Cơ Sở Dữ Liệu Quan Hệ `Access / SQL`: Đa Người Nhập Đồng Thời, Trùng Lặp Danh Mục & Lệch Công Thức Giữa Chừng!): Phân tích ranh giới kiến trúc: Dùng `Access/SQL` lưu trữ giao dịch nguồn (`System of Record`), dùng ; Day 2 (Thực Hành Chuẩn Hóa Lược Đồ Từ `0NF → 1NF → 2NF → 3NF`: Xóa Cột Lặp `Tháng 1..12`, Tách Phụ Thuộc Bộ Phận Khóa Kép & Triệt Tiêu Phụ Thuộc Bắc Cầu!): Biến 1 bảng theo dõi đơn hàng khổng lồ 45 cột thành 6 bảng chuẩn (`Customers, Products, Warehouses, 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Làm Chủ Kiểu Dữ Liệu Động Cơ `ACE` (`Currency` Dấu Phẩy Tĩnh 4 Chữ Số Không Sai Số Làm Tròn!, `Decimal`, `Short/Long Text`, Date/Time Extended) & Quy Tắc Kiểm Tra Mức Bảng Table Validation Rule! (Tuyệt đối dùng `Currency` thay cho `Double` khi tính tiền tệ/thuế (theo chuẩn kế toán TT200 2025–2026) để cộng 1 triệu d)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thiết kế chuẩn khóa kép (ID nội bộ + Mã nghiệp vụ không trùng) cho danh mục cốt lõi `surrogate_business_keys.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thiết kế chuẩn khóa kép (ID nội bộ + Mã nghiệp vụ không trùng) cho danh mục cốt lõi `surrogate_business_keys.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu khách hàng đổi mã số thuế hoặc sửa mã vật tư mà dùng khóa tự nhiên nối khắp 20 bảng thì rất
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chiến Lược Chọn Khóa Chính: Khóa Thay Thế `AutoNumber (Long Integer Surrogate Key)` Kết Hợp Chỉ Mục Duy Nhất Trên Mã Nghiệp Vụ (`Unique Business Code: KH0001, VT0001`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu khách hàng đổi mã số thuế hoặc sửa mã vật tư mà dùng khóa tự nhiên nối khắp 20 bảng thì rất dễ kẹt — `Surrogate ID` nội bộ giải quyết êm đẹp!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thiết kế chuẩn khóa kép (ID nội bộ + Mã nghiệp vụ không trùng) cho danh mục cốt lõi `surrogate_business_keys.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Thiết kế chuẩn khóa kép (ID nội bộ + Mã nghiệp vụ không trùng) cho danh mục cốt lõi `surrogate_business_keys.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day3 #surrogate_vs_natural_key #unique_business_code_idx

---

## Day 4 — Làm Chủ Kiểu Dữ Liệu Động Cơ `ACE` (`Currency` Dấu Phẩy Tĩnh 4 Chữ Số Không Sai Số Làm Tròn!, `Decimal`, `Short/Long Text`, Date/Time Extended) & Quy Tắc Kiểm Tra Mức Bảng Table Validation Rule!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Phân tích thực thể ERD, Chuẩn hóa 1NF -> 2NF -> 3NF, Khóa tự nhiên vs Surrogate Key, Kiểu dữ liệu ACE Engine, Chỉ mục kết hợp, Toàn vẹn tham chiếu & Cấm Lookup Field cấp bảng | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tuyệt đối dùng `Currency` thay cho `Double` khi tính tiền tệ/thuế (theo chuẩn kế toán TT200 2025–2026) để cộng 1 triệu dòng không lệch 1 đồng!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Khi Nào Sổ Tính `Excel` Vỡ Trận Và Bắt Buộc Chuyển Sang Cơ Sở Dữ Liệu Quan Hệ `Access / SQL`: Đa Người Nhập Đồng Thời, Trùng Lặp Danh Mục & Lệch Công Thức Giữa Chừng!): Phân tích ranh giới kiến trúc: Dùng `Access/SQL` lưu trữ giao dịch nguồn (`System of Record`), dùng ; Day 2 (Thực Hành Chuẩn Hóa Lược Đồ Từ `0NF → 1NF → 2NF → 3NF`: Xóa Cột Lặp `Tháng 1..12`, Tách Phụ Thuộc Bộ Phận Khóa Kép & Triệt Tiêu Phụ Thuộc Bắc Cầu!): Biến 1 bảng theo dõi đơn hàng khổng lồ 45 cột thành 6 bảng chuẩn (`Customers, Products, Warehouses, ; Day 3 (Chiến Lược Chọn Khóa Chính: Khóa Thay Thế `AutoNumber (Long Integer Surrogate Key)` Kết Hợp Chỉ Mục Duy Nhất Trên Mã Nghiệp Vụ (`Unique Business Code: KH0001, VT0001`)!): Nếu khách hàng đổi mã số thuế hoặc sửa mã vật tư mà dùng khóa tự nhiên nối khắp 20 bảng thì rất dễ k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Cơ Chế Cây Chỉ Mục `B-Tree Index` Trong Access: Thiết Kế Chỉ Mục Kết Hợp Đa Cột (`Composite Index: NgayChungTu + KhoID`) Tăng Tốc Lọc Từ 8 Giây Xuống `5 Mili-Giây`! (Hiểu thứ tự cột từ trái sang phải trong chỉ mục ghép và tránh tạo thừa 15 chỉ mục trên bảng ghi liên tục làm chậm `INSER)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ bảng danh mục và chứng từ có ràng buộc chặn số âm & ngày khóa sổ mức Engine `ace_table_constraints.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ bảng danh mục và chứng từ có ràng buộc chặn số âm & ngày khóa sổ mức Engine `ace_table_constraints.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tuyệt đối dùng `Currency` thay cho `Double` khi tính tiền tệ/thuế (theo chuẩn kế toán TT200 202
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Làm Chủ Kiểu Dữ Liệu Động Cơ `ACE` (`Currency` Dấu Phẩy Tĩnh 4 Chữ Số Không Sai Số Làm Tròn!, `Decimal`, `Short/Long Text`, Date/Time Extended) & Quy Tắc Kiểm Tra Mức Bảng Table Validation Rule!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tuyệt đối dùng `Currency` thay cho `Double` khi tính tiền tệ/thuế (theo chuẩn kế toán TT200 2025–2026) để cộng 1 triệu dòng không lệch 1 đồng!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ bảng danh mục và chứng từ có ràng buộc chặn số âm & ngày khóa sổ mức Engine `ace_table_constraints.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Bộ bảng danh mục và chứng từ có ràng buộc chặn số âm & ngày khóa sổ mức Engine `ace_table_constraints.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day4 #ace_currency_fixed_point #record_level_validation

---

## Day 5 — Cơ Chế Cây Chỉ Mục `B-Tree Index` Trong Access: Thiết Kế Chỉ Mục Kết Hợp Đa Cột (`Composite Index: NgayChungTu + KhoID`) Tăng Tốc Lọc Từ 8 Giây Xuống `5 Mili-Giây`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Phân tích thực thể ERD, Chuẩn hóa 1NF -> 2NF -> 3NF, Khóa tự nhiên vs Surrogate Key, Kiểu dữ liệu ACE Engine, Chỉ mục kết hợp, Toàn vẹn tham chiếu & Cấm Lookup Field cấp bảng | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu thứ tự cột từ trái sang phải trong chỉ mục ghép và tránh tạo thừa 15 chỉ mục trên bảng ghi liên tục làm chậm `INSERT`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Khi Nào Sổ Tính `Excel` Vỡ Trận Và Bắt Buộc Chuyển Sang Cơ Sở Dữ Liệu Quan Hệ `Access / SQL`: Đa Người Nhập Đồng Thời, Trùng Lặp Danh Mục & Lệch Công Thức Giữa Chừng!): Phân tích ranh giới kiến trúc: Dùng `Access/SQL` lưu trữ giao dịch nguồn (`System of Record`), dùng ; Day 2 (Thực Hành Chuẩn Hóa Lược Đồ Từ `0NF → 1NF → 2NF → 3NF`: Xóa Cột Lặp `Tháng 1..12`, Tách Phụ Thuộc Bộ Phận Khóa Kép & Triệt Tiêu Phụ Thuộc Bắc Cầu!): Biến 1 bảng theo dõi đơn hàng khổng lồ 45 cột thành 6 bảng chuẩn (`Customers, Products, Warehouses, ; Day 3 (Chiến Lược Chọn Khóa Chính: Khóa Thay Thế `AutoNumber (Long Integer Surrogate Key)` Kết Hợp Chỉ Mục Duy Nhất Trên Mã Nghiệp Vụ (`Unique Business Code: KH0001, VT0001`)!): Nếu khách hàng đổi mã số thuế hoặc sửa mã vật tư mà dùng khóa tự nhiên nối khắp 20 bảng thì rất dễ k; Day 4 (Làm Chủ Kiểu Dữ Liệu Động Cơ `ACE` (`Currency` Dấu Phẩy Tĩnh 4 Chữ Số Không Sai Số Làm Tròn!, `Decimal`, `Short/Long Text`, Date/Time Extended) & Quy Tắc Kiểm Tra Mức Bảng Table Validation Rule!): Tuyệt đối dùng `Currency` thay cho `Double` khi tính tiền tệ/thuế (theo chuẩn kế toán TT200 2025–202
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Thiết Lập Quan Hệ `1-N`, Bảng Cầu Nối Quan Hệ Nhiều–Nhiều (`N-N Junction Table`), Bắt Buộc Toàn Vẹn Tham Chiếu (`Enforce Referential Integrity`) & Tại Sao Cấm Bật `Cascade Delete` Trên Chứng Từ! (Xóa nhầm 1 khách hàng mà bật `Cascade Delete` sẽ thổi bay toàn bộ lịch sử hóa đơn 5 năm — phải dùng cờ ngừng giao dịch `)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực nghiệm đo tốc độ truy vấn trên 500.000 dòng trước và sau khi đánh chỉ mục chuẩn `composite_index_bench.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực nghiệm đo tốc độ truy vấn trên 500.000 dòng trước và sau khi đánh chỉ mục chuẩn `composite_index_bench.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu thứ tự cột từ trái sang phải trong chỉ mục ghép và tránh tạo thừa 15 chỉ mục trên bảng ghi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cơ Chế Cây Chỉ Mục `B-Tree Index` Trong Access: Thiết Kế Chỉ Mục Kết Hợp Đa Cột (`Composite Index: NgayChungTu + KhoID`) Tăng Tốc Lọc Từ 8 Giây Xuống `5 Mili-Giây`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu thứ tự cột từ trái sang phải trong chỉ mục ghép và tránh tạo thừa 15 chỉ mục trên bảng ghi liên tục làm chậm `INSERT`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực nghiệm đo tốc độ truy vấn trên 500.000 dòng trước và sau khi đánh chỉ mục chuẩn `composite_index_bench.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực nghiệm đo tốc độ truy vấn trên 500.000 dòng trước và sau khi đánh chỉ mục chuẩn `composite_index_bench.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day5 #access_composite_index #btree_index_selectivity

---

## Day 6 — Thiết Lập Quan Hệ `1-N`, Bảng Cầu Nối Quan Hệ Nhiều–Nhiều (`N-N Junction Table`), Bắt Buộc Toàn Vẹn Tham Chiếu (`Enforce Referential Integrity`) & Tại Sao Cấm Bật `Cascade Delete` Trên Chứng Từ!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Phân tích thực thể ERD, Chuẩn hóa 1NF -> 2NF -> 3NF, Khóa tự nhiên vs Surrogate Key, Kiểu dữ liệu ACE Engine, Chỉ mục kết hợp, Toàn vẹn tham chiếu & Cấm Lookup Field cấp bảng | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xóa nhầm 1 khách hàng mà bật `Cascade Delete` sẽ thổi bay toàn bộ lịch sử hóa đơn 5 năm — phải dùng cờ ngừng giao dịch `IsActive = False`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Thực Hành Chuẩn Hóa Lược Đồ Từ `0NF → 1NF → 2NF → 3NF`: Xóa Cột Lặp `Tháng 1..12`, Tách Phụ Thuộc Bộ Phận Khóa Kép & Triệt Tiêu Phụ Thuộc Bắc Cầu!): Biến 1 bảng theo dõi đơn hàng khổng lồ 45 cột thành 6 bảng chuẩn (`Customers, Products, Warehouses, ; Day 3 (Chiến Lược Chọn Khóa Chính: Khóa Thay Thế `AutoNumber (Long Integer Surrogate Key)` Kết Hợp Chỉ Mục Duy Nhất Trên Mã Nghiệp Vụ (`Unique Business Code: KH0001, VT0001`)!): Nếu khách hàng đổi mã số thuế hoặc sửa mã vật tư mà dùng khóa tự nhiên nối khắp 20 bảng thì rất dễ k; Day 4 (Làm Chủ Kiểu Dữ Liệu Động Cơ `ACE` (`Currency` Dấu Phẩy Tĩnh 4 Chữ Số Không Sai Số Làm Tròn!, `Decimal`, `Short/Long Text`, Date/Time Extended) & Quy Tắc Kiểm Tra Mức Bảng Table Validation Rule!): Tuyệt đối dùng `Currency` thay cho `Double` khi tính tiền tệ/thuế (theo chuẩn kế toán TT200 2025–202; Day 5 (Cơ Chế Cây Chỉ Mục `B-Tree Index` Trong Access: Thiết Kế Chỉ Mục Kết Hợp Đa Cột (`Composite Index: NgayChungTu + KhoID`) Tăng Tốc Lọc Từ 8 Giây Xuống `5 Mili-Giây`!): Hiểu thứ tự cột từ trái sang phải trong chỉ mục ghép và tránh tạo thừa 15 chỉ mục trên bảng ghi liên
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Gỡ Bẫy Thiết Kế Nguy Hiểm Số 1 Của Người Mới Học Access — Cấm Tuyệt Đối Tạo `Lookup Wizard` Ngay Trong Thiết Kế `Table` (Chỉ Đặt `ComboBox` Ở Tầng `Form` & Attachment Thay Bằng Đường Dẫn Tệp)! (Lưu ảnh đính kèm trực tiếp vào `.accdb` làm nổ tung giới hạn `2GB` trong 1 tháng! Thay bằng lưu đường dẫn tương đối trên)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cửa sổ `Relationships` hoàn chỉnh cho 12 bảng Mua – Bán – Kho – Quỹ `referential_integrity_core.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cửa sổ `Relationships` hoàn chỉnh cho 12 bảng Mua – Bán – Kho – Quỹ `referential_integrity_core.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xóa nhầm 1 khách hàng mà bật `Cascade Delete` sẽ thổi bay toàn bộ lịch sử hóa đơn 5 năm — phải
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Lập Quan Hệ `1-N`, Bảng Cầu Nối Quan Hệ Nhiều–Nhiều (`N-N Junction Table`), Bắt Buộc Toàn Vẹn Tham Chiếu (`Enforce Referential Integrity`) & Tại Sao Cấm Bật `Cascade Delete` Trên Chứng Từ!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xóa nhầm 1 khách hàng mà bật `Cascade Delete` sẽ thổi bay toàn bộ lịch sử hóa đơn 5 năm — phải dùng cờ ngừng giao dịch `IsActive = False`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cửa sổ `Relationships` hoàn chỉnh cho 12 bảng Mua – Bán – Kho – Quỹ `referential_integrity_core.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Cửa sổ `Relationships` hoàn chỉnh cho 12 bảng Mua – Bán – Kho – Quỹ `referential_integrity_core.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day6 #enforce_referential_int #soft_delete_isactive_flag

---

## Day 7 — Gỡ Bẫy Thiết Kế Nguy Hiểm Số 1 Của Người Mới Học Access — Cấm Tuyệt Đối Tạo `Lookup Wizard` Ngay Trong Thiết Kế `Table` (Chỉ Đặt `ComboBox` Ở Tầng `Form` & Attachment Thay Bằng Đường Dẫn Tệp)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Phân tích thực thể ERD, Chuẩn hóa 1NF -> 2NF -> 3NF, Khóa tự nhiên vs Surrogate Key, Kiểu dữ liệu ACE Engine, Chỉ mục kết hợp, Toàn vẹn tham chiếu & Cấm Lookup Field cấp bảng | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu ảnh đính kèm trực tiếp vào `.accdb` làm nổ tung giới hạn `2GB` trong 1 tháng! Thay bằng lưu đường dẫn tương đối trên thư mục mạng LAN!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Chiến Lược Chọn Khóa Chính: Khóa Thay Thế `AutoNumber (Long Integer Surrogate Key)` Kết Hợp Chỉ Mục Duy Nhất Trên Mã Nghiệp Vụ (`Unique Business Code: KH0001, VT0001`)!): Nếu khách hàng đổi mã số thuế hoặc sửa mã vật tư mà dùng khóa tự nhiên nối khắp 20 bảng thì rất dễ k; Day 4 (Làm Chủ Kiểu Dữ Liệu Động Cơ `ACE` (`Currency` Dấu Phẩy Tĩnh 4 Chữ Số Không Sai Số Làm Tròn!, `Decimal`, `Short/Long Text`, Date/Time Extended) & Quy Tắc Kiểm Tra Mức Bảng Table Validation Rule!): Tuyệt đối dùng `Currency` thay cho `Double` khi tính tiền tệ/thuế (theo chuẩn kế toán TT200 2025–202; Day 5 (Cơ Chế Cây Chỉ Mục `B-Tree Index` Trong Access: Thiết Kế Chỉ Mục Kết Hợp Đa Cột (`Composite Index: NgayChungTu + KhoID`) Tăng Tốc Lọc Từ 8 Giây Xuống `5 Mili-Giây`!): Hiểu thứ tự cột từ trái sang phải trong chỉ mục ghép và tránh tạo thừa 15 chỉ mục trên bảng ghi liên; Day 6 (Thiết Lập Quan Hệ `1-N`, Bảng Cầu Nối Quan Hệ Nhiều–Nhiều (`N-N Junction Table`), Bắt Buộc Toàn Vẹn Tham Chiếu (`Enforce Referential Integrity`) & Tại Sao Cấm Bật `Cascade Delete` Trên Chứng Từ!): Xóa nhầm 1 khách hàng mà bật `Cascade Delete` sẽ thổi bay toàn bộ lịch sử hóa đơn 5 năm — phải dùng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Ôn Tập Nửa Đầu Chương 1: Kiểm Tra Chuẩn Hóa `3NF`, Kiểu Tiền Tệ `Currency`, Chỉ Mục Ghép & Toàn Vẹn Tham Chiếu 0 Bản Ghi Mồ Côi (Đảm bảo lược đồ dữ liệu đạt chuẩn công nghiệp sẵn sàng viết các truy vấn phân tích phức tạp)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực hành gỡ bỏ trường Lookup/Attachment sai lầm sang kiến trúc sạch bền vững `clean_table_antipatterns.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực hành gỡ bỏ trường Lookup/Attachment sai lầm sang kiến trúc sạch bền vững `clean_table_antipatterns.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu ảnh đính kèm trực tiếp vào `.accdb` làm nổ tung giới hạn `2GB` trong 1 tháng! Thay bằng lưu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Thiết Kế Nguy Hiểm Số 1 Của Người Mới Học Access — Cấm Tuyệt Đối Tạo `Lookup Wizard` Ngay Trong Thiết Kế `Table` (Chỉ Đặt `ComboBox` Ở Tầng `Form` & Attachment Thay Bằng Đường Dẫn Tệp)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu ảnh đính kèm trực tiếp vào `.accdb` làm nổ tung giới hạn `2GB` trong 1 tháng! Thay bằng lưu đường dẫn tương đối trên thư mục mạng LAN!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực hành gỡ bỏ trường Lookup/Attachment sai lầm sang kiến trúc sạch bền vững `clean_table_antipatterns.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực hành gỡ bỏ trường Lookup/Attachment sai lầm sang kiến trúc sạch bền vững `clean_table_antipatterns.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day7 #no_table_lookup_fields #external_file_path_link

---

## Day 8 — Ôn Tập Nửa Đầu Chương 1: Kiểm Tra Chuẩn Hóa `3NF`, Kiểu Tiền Tệ `Currency`, Chỉ Mục Ghép & Toàn Vẹn Tham Chiếu 0 Bản Ghi Mồ Côi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Phân tích thực thể ERD, Chuẩn hóa 1NF -> 2NF -> 3NF, Khóa tự nhiên vs Surrogate Key, Kiểu dữ liệu ACE Engine, Chỉ mục kết hợp, Toàn vẹn tham chiếu & Cấm Lookup Field cấp bảng | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo lược đồ dữ liệu đạt chuẩn công nghiệp sẵn sàng viết các truy vấn phân tích phức tạp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Làm Chủ Kiểu Dữ Liệu Động Cơ `ACE` (`Currency` Dấu Phẩy Tĩnh 4 Chữ Số Không Sai Số Làm Tròn!, `Decimal`, `Short/Long Text`, Date/Time Extended) & Quy Tắc Kiểm Tra Mức Bảng Table Validation Rule!): Tuyệt đối dùng `Currency` thay cho `Double` khi tính tiền tệ/thuế (theo chuẩn kế toán TT200 2025–202; Day 5 (Cơ Chế Cây Chỉ Mục `B-Tree Index` Trong Access: Thiết Kế Chỉ Mục Kết Hợp Đa Cột (`Composite Index: NgayChungTu + KhoID`) Tăng Tốc Lọc Từ 8 Giây Xuống `5 Mili-Giây`!): Hiểu thứ tự cột từ trái sang phải trong chỉ mục ghép và tránh tạo thừa 15 chỉ mục trên bảng ghi liên; Day 6 (Thiết Lập Quan Hệ `1-N`, Bảng Cầu Nối Quan Hệ Nhiều–Nhiều (`N-N Junction Table`), Bắt Buộc Toàn Vẹn Tham Chiếu (`Enforce Referential Integrity`) & Tại Sao Cấm Bật `Cascade Delete` Trên Chứng Từ!): Xóa nhầm 1 khách hàng mà bật `Cascade Delete` sẽ thổi bay toàn bộ lịch sử hóa đơn 5 năm — phải dùng ; Day 7 (Gỡ Bẫy Thiết Kế Nguy Hiểm Số 1 Của Người Mới Học Access — Cấm Tuyệt Đối Tạo `Lookup Wizard` Ngay Trong Thiết Kế `Table` (Chỉ Đặt `ComboBox` Ở Tầng `Form` & Attachment Thay Bằng Đường Dẫn Tệp)!): Lưu ảnh đính kèm trực tiếp vào `.accdb` làm nổ tung giới hạn `2GB` trong 1 tháng! Thay bằng lưu đườn
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lược đồ chuẩn `3NF` cho bài toán Quản lý Sản xuất & Định mức Nguyên vật liệu (`BOM`) `u01_manufacturing_bom_3nf.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lược đồ chuẩn `3NF` cho bài toán Quản lý Sản xuất & Định mức Nguyên vật liệu (`BOM`) `u01_manufacturing_bom_3nf.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo lược đồ dữ liệu đạt chuẩn công nghiệp sẵn sàng viết các truy vấn phân tích phức tạp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Nửa Đầu Chương 1: Kiểm Tra Chuẩn Hóa `3NF`, Kiểu Tiền Tệ `Currency`, Chỉ Mục Ghép & Toàn Vẹn Tham Chiếu 0 Bản Ghi Mồ Côi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo lược đồ dữ liệu đạt chuẩn công nghiệp sẵn sàng viết các truy vấn phân tích phức tạp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lược đồ chuẩn `3NF` cho bài toán Quản lý Sản xuất & Định mức Nguyên vật liệu (`BOM`) `u01_manufacturing_bom_3nf.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Lược đồ chuẩn `3NF` cho bài toán Quản lý Sản xuất & Định mức Nguyên vật liệu (`BOM`) `u01_manufacturing_bom_3nf.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day8 #review #3nf_currency_indexes #bom_relational_schema

---

## Day 9 — Quy Tắc Ngoặc Đơn Bắt Buộc Của `Access SQL` Khi Nối Từ 3 Bảng Trở Lên (`((A INNER JOIN B ON ...) LEFT JOIN C ON ...)`) & Truy Vấn Tìm Chứng Từ Lệch / Chưa Khớp (`Anti-Join Is Null`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Cú pháp đặc thù Access SQL: Đóng ngoặc nối >=3 bảng, LEFT JOIN tìm chênh lệch đối soát, Self-Join, Correlated Subquery thẻ kho lũy kế, TRANSFORM/PIVOT Crosstab cố định cột, UNION ALL & Truy vấn hành động có PARAMETERS | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tìm ngay trong 1 giây danh sách Phiếu xuất kho đã giao hàng nhưng cuối tháng chưa xuất Hóa đơn tài chính!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Kỹ Thuật Nối Bảng Theo Khoảng Giá Trị (`Non-Equi Join: BETWEEN MinQty AND MaxQty` Trên Màn Hình SQL View): Tự Động Tra Bậc Chiết Khấu Lũy Tiến, Biểu Thuế & Tuổi Nợ Không Cần Hàm `IIf` Lồng 10 Tầng! (Lưới kéo thả của Access chỉ cho nối dấu `=`, nhưng gõ trong cửa sổ SQL cho phép nối `>= AND <=` cực kỳ thanh lịch và nha)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 12 truy vấn đối soát chéo Đơn hàng – Xuất kho – Hóa đơn – Thu tiền `qry_four_way_audit.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 12 truy vấn đối soát chéo Đơn hàng – Xuất kho – Hóa đơn – Thu tiền `qry_four_way_audit.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tìm ngay trong 1 giây danh sách Phiếu xuất kho đã giao hàng nhưng cuối tháng chưa xuất Hóa đơn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Tắc Ngoặc Đơn Bắt Buộc Của `Access SQL` Khi Nối Từ 3 Bảng Trở Lên (`((A INNER JOIN B ON ...) LEFT JOIN C ON ...)`) & Truy Vấn Tìm Chứng Từ Lệch / Chưa Khớp (`Anti-Join Is Null`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tìm ngay trong 1 giây danh sách Phiếu xuất kho đã giao hàng nhưng cuối tháng chưa xuất Hóa đơn tài chính!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 12 truy vấn đối soát chéo Đơn hàng – Xuất kho – Hóa đơn – Thu tiền `qry_four_way_audit.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ 12 truy vấn đối soát chéo Đơn hàng – Xuất kho – Hóa đơn – Thu tiền `qry_four_way_audit.sql`

**Tags:** #off4_access_sql_multiuser_lan #day9 #access_nested_join_parens #left_join_anti_join_audit

---

## Day 10 — Kỹ Thuật Nối Bảng Theo Khoảng Giá Trị (`Non-Equi Join: BETWEEN MinQty AND MaxQty` Trên Màn Hình SQL View): Tự Động Tra Bậc Chiết Khấu Lũy Tiến, Biểu Thuế & Tuổi Nợ Không Cần Hàm `IIf` Lồng 10 Tầng!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Cú pháp đặc thù Access SQL: Đóng ngoặc nối >=3 bảng, LEFT JOIN tìm chênh lệch đối soát, Self-Join, Correlated Subquery thẻ kho lũy kế, TRANSFORM/PIVOT Crosstab cố định cột, UNION ALL & Truy vấn hành động có PARAMETERS | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưới kéo thả của Access chỉ cho nối dấu `=`, nhưng gõ trong cửa sổ SQL cho phép nối `>= AND <=` cực kỳ thanh lịch và nhanh!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Quy Tắc Ngoặc Đơn Bắt Buộc Của `Access SQL` Khi Nối Từ 3 Bảng Trở Lên (`((A INNER JOIN B ON ...) LEFT JOIN C ON ...)`) & Truy Vấn Tìm Chứng Từ Lệch / Chưa Khớp (`Anti-Join Is Null`)): Tìm ngay trong 1 giây danh sách Phiếu xuất kho đã giao hàng nhưng cuối tháng chưa xuất Hóa đơn tài c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Tự Nối Chính Bảng Đó (`Self-Join` Với Bí Danh `Emp AS Staff LEFT JOIN Emp AS Manager`) Cho Cơ Cấu Tổ Chức Quản Lý, Hệ Thống Tài Khoản Cấp 1–2–3 & Định Mức `BOM` (Hiển thị cây tài khoản kế toán tổng hợp – chi tiết và người phê duyệt trực tiếp trên cùng một dòng kết quả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Truy vấn tính thưởng doanh số bậc thang và phân nhóm tuổi nợ `30/60/90/180 ngày` `qry_non_equi_aging_tiers.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Truy vấn tính thưởng doanh số bậc thang và phân nhóm tuổi nợ `30/60/90/180 ngày` `qry_non_equi_aging_tiers.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưới kéo thả của Access chỉ cho nối dấu `=`, nhưng gõ trong cửa sổ SQL cho phép nối `>= AND <=`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Nối Bảng Theo Khoảng Giá Trị (`Non-Equi Join: BETWEEN MinQty AND MaxQty` Trên Màn Hình SQL View): Tự Động Tra Bậc Chiết Khấu Lũy Tiến, Biểu Thuế & Tuổi Nợ Không Cần Hàm `IIf` Lồng 10 Tầng!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưới kéo thả của Access chỉ cho nối dấu `=`, nhưng gõ trong cửa sổ SQL cho phép nối `>= AND <=` cực kỳ thanh lịch và nhanh!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Truy vấn tính thưởng doanh số bậc thang và phân nhóm tuổi nợ `30/60/90/180 ngày` `qry_non_equi_aging_tiers.sql`
- Sản phẩm đầu ra tự kiểm chứng: Truy vấn tính thưởng doanh số bậc thang và phân nhóm tuổi nợ `30/60/90/180 ngày` `qry_non_equi_aging_tiers.sql`

**Tags:** #off4_access_sql_multiuser_lan #day10 #non_equi_join_between #ar_aging_buckets_sql

---

## Day 11 — Tự Nối Chính Bảng Đó (`Self-Join` Với Bí Danh `Emp AS Staff LEFT JOIN Emp AS Manager`) Cho Cơ Cấu Tổ Chức Quản Lý, Hệ Thống Tài Khoản Cấp 1–2–3 & Định Mức `BOM`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Cú pháp đặc thù Access SQL: Đóng ngoặc nối >=3 bảng, LEFT JOIN tìm chênh lệch đối soát, Self-Join, Correlated Subquery thẻ kho lũy kế, TRANSFORM/PIVOT Crosstab cố định cột, UNION ALL & Truy vấn hành động có PARAMETERS | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiển thị cây tài khoản kế toán tổng hợp – chi tiết và người phê duyệt trực tiếp trên cùng một dòng kết quả
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Quy Tắc Ngoặc Đơn Bắt Buộc Của `Access SQL` Khi Nối Từ 3 Bảng Trở Lên (`((A INNER JOIN B ON ...) LEFT JOIN C ON ...)`) & Truy Vấn Tìm Chứng Từ Lệch / Chưa Khớp (`Anti-Join Is Null`)): Tìm ngay trong 1 giây danh sách Phiếu xuất kho đã giao hàng nhưng cuối tháng chưa xuất Hóa đơn tài c; Day 10 (Kỹ Thuật Nối Bảng Theo Khoảng Giá Trị (`Non-Equi Join: BETWEEN MinQty AND MaxQty` Trên Màn Hình SQL View): Tự Động Tra Bậc Chiết Khấu Lũy Tiến, Biểu Thuế & Tuổi Nợ Không Cần Hàm `IIf` Lồng 10 Tầng!): Lưới kéo thả của Access chỉ cho nối dấu `=`, nhưng gõ trong cửa sổ SQL cho phép nối `>= AND <=` cực 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Truy Vấn Con Tương Quan (`Correlated Subquery`) & `EXISTS / NOT EXISTS`: Tính Tồn Kho Lũy Kế Sau Từng Giao Dịch & Lấy Đơn Giá Nhập Gần Nhất Của Từng Vật Tư! (Dùng `EXISTS` nhanh gấp nhiều lần `IN (SELECT ...)` và không bị chết đứng khi tập con tình cờ có chứa giá trị `Null` (`N)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Truy vấn phân cấp Hệ thống Tài khoản kế toán TT200 và cây quản lý nhân sự `qry_coa_hierarchy.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Truy vấn phân cấp Hệ thống Tài khoản kế toán TT200 và cây quản lý nhân sự `qry_coa_hierarchy.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiển thị cây tài khoản kế toán tổng hợp – chi tiết và người phê duyệt trực tiếp trên cùng một d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Nối Chính Bảng Đó (`Self-Join` Với Bí Danh `Emp AS Staff LEFT JOIN Emp AS Manager`) Cho Cơ Cấu Tổ Chức Quản Lý, Hệ Thống Tài Khoản Cấp 1–2–3 & Định Mức `BOM`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị cây tài khoản kế toán tổng hợp – chi tiết và người phê duyệt trực tiếp trên cùng một dòng kết quả
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Truy vấn phân cấp Hệ thống Tài khoản kế toán TT200 và cây quản lý nhân sự `qry_coa_hierarchy.sql`
- Sản phẩm đầu ra tự kiểm chứng: Truy vấn phân cấp Hệ thống Tài khoản kế toán TT200 và cây quản lý nhân sự `qry_coa_hierarchy.sql`

**Tags:** #off4_access_sql_multiuser_lan #day11 #self_join_alias_access #chart_of_accounts_tree

---

## Day 12 — Truy Vấn Con Tương Quan (`Correlated Subquery`) & `EXISTS / NOT EXISTS`: Tính Tồn Kho Lũy Kế Sau Từng Giao Dịch & Lấy Đơn Giá Nhập Gần Nhất Của Từng Vật Tư!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Cú pháp đặc thù Access SQL: Đóng ngoặc nối >=3 bảng, LEFT JOIN tìm chênh lệch đối soát, Self-Join, Correlated Subquery thẻ kho lũy kế, TRANSFORM/PIVOT Crosstab cố định cột, UNION ALL & Truy vấn hành động có PARAMETERS | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng `EXISTS` nhanh gấp nhiều lần `IN (SELECT ...)` và không bị chết đứng khi tập con tình cờ có chứa giá trị `Null` (`NOT IN` gặp `Null` trả về 0 dòng!)!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Quy Tắc Ngoặc Đơn Bắt Buộc Của `Access SQL` Khi Nối Từ 3 Bảng Trở Lên (`((A INNER JOIN B ON ...) LEFT JOIN C ON ...)`) & Truy Vấn Tìm Chứng Từ Lệch / Chưa Khớp (`Anti-Join Is Null`)): Tìm ngay trong 1 giây danh sách Phiếu xuất kho đã giao hàng nhưng cuối tháng chưa xuất Hóa đơn tài c; Day 10 (Kỹ Thuật Nối Bảng Theo Khoảng Giá Trị (`Non-Equi Join: BETWEEN MinQty AND MaxQty` Trên Màn Hình SQL View): Tự Động Tra Bậc Chiết Khấu Lũy Tiến, Biểu Thuế & Tuổi Nợ Không Cần Hàm `IIf` Lồng 10 Tầng!): Lưới kéo thả của Access chỉ cho nối dấu `=`, nhưng gõ trong cửa sổ SQL cho phép nối `>= AND <=` cực ; Day 11 (Tự Nối Chính Bảng Đó (`Self-Join` Với Bí Danh `Emp AS Staff LEFT JOIN Emp AS Manager`) Cho Cơ Cấu Tổ Chức Quản Lý, Hệ Thống Tài Khoản Cấp 1–2–3 & Định Mức `BOM`): Hiển thị cây tài khoản kế toán tổng hợp – chi tiết và người phê duyệt trực tiếp trên cùng một dòng k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Sức Mạnh Độc Chiêu Của Access — Truy Vấn Xoay Chiều `TRANSFORM Sum(...) SELECT ... PIVOT Format([Ngay],"mm") IN ("01".."12")`: Khóa Cố Định 12 Cột Tháng Không Bao Giờ Lỗi Báo Cáo! (Nếu không khai báo mệnh đề `IN ("01",...,"12")`, đầu năm mới chỉ có tháng 1–2 sẽ làm Form/Report gắn cột tháng 3..12 báo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Truy vấn Thẻ kho chi tiết tính số dư lũy kế và giá nhập mới nhất `qry_running_stock_card.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Truy vấn Thẻ kho chi tiết tính số dư lũy kế và giá nhập mới nhất `qry_running_stock_card.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng `EXISTS` nhanh gấp nhiều lần `IN (SELECT ...)` và không bị chết đứng khi tập con tình cờ c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Vấn Con Tương Quan (`Correlated Subquery`) & `EXISTS / NOT EXISTS`: Tính Tồn Kho Lũy Kế Sau Từng Giao Dịch & Lấy Đơn Giá Nhập Gần Nhất Của Từng Vật Tư!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `EXISTS` nhanh gấp nhiều lần `IN (SELECT ...)` và không bị chết đứng khi tập con tình cờ có chứa giá trị `Null` (`NOT IN` gặp `Null` trả về 0 dòng!)!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Truy vấn Thẻ kho chi tiết tính số dư lũy kế và giá nhập mới nhất `qry_running_stock_card.sql`
- Sản phẩm đầu ra tự kiểm chứng: Truy vấn Thẻ kho chi tiết tính số dư lũy kế và giá nhập mới nhất `qry_running_stock_card.sql`

**Tags:** #off4_access_sql_multiuser_lan #day12 #exists_vs_not_in_null_trap #running_balance_subquery

---

## Day 13 — Sức Mạnh Độc Chiêu Của Access — Truy Vấn Xoay Chiều `TRANSFORM Sum(...) SELECT ... PIVOT Format([Ngay],"mm") IN ("01".."12")`: Khóa Cố Định 12 Cột Tháng Không Bao Giờ Lỗi Báo Cáo!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Cú pháp đặc thù Access SQL: Đóng ngoặc nối >=3 bảng, LEFT JOIN tìm chênh lệch đối soát, Self-Join, Correlated Subquery thẻ kho lũy kế, TRANSFORM/PIVOT Crosstab cố định cột, UNION ALL & Truy vấn hành động có PARAMETERS | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu không khai báo mệnh đề `IN ("01",...,"12")`, đầu năm mới chỉ có tháng 1–2 sẽ làm Form/Report gắn cột tháng 3..12 báo lỗi `#Name?`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Quy Tắc Ngoặc Đơn Bắt Buộc Của `Access SQL` Khi Nối Từ 3 Bảng Trở Lên (`((A INNER JOIN B ON ...) LEFT JOIN C ON ...)`) & Truy Vấn Tìm Chứng Từ Lệch / Chưa Khớp (`Anti-Join Is Null`)): Tìm ngay trong 1 giây danh sách Phiếu xuất kho đã giao hàng nhưng cuối tháng chưa xuất Hóa đơn tài c; Day 10 (Kỹ Thuật Nối Bảng Theo Khoảng Giá Trị (`Non-Equi Join: BETWEEN MinQty AND MaxQty` Trên Màn Hình SQL View): Tự Động Tra Bậc Chiết Khấu Lũy Tiến, Biểu Thuế & Tuổi Nợ Không Cần Hàm `IIf` Lồng 10 Tầng!): Lưới kéo thả của Access chỉ cho nối dấu `=`, nhưng gõ trong cửa sổ SQL cho phép nối `>= AND <=` cực ; Day 11 (Tự Nối Chính Bảng Đó (`Self-Join` Với Bí Danh `Emp AS Staff LEFT JOIN Emp AS Manager`) Cho Cơ Cấu Tổ Chức Quản Lý, Hệ Thống Tài Khoản Cấp 1–2–3 & Định Mức `BOM`): Hiển thị cây tài khoản kế toán tổng hợp – chi tiết và người phê duyệt trực tiếp trên cùng một dòng k; Day 12 (Truy Vấn Con Tương Quan (`Correlated Subquery`) & `EXISTS / NOT EXISTS`: Tính Tồn Kho Lũy Kế Sau Từng Giao Dịch & Lấy Đơn Giá Nhập Gần Nhất Của Từng Vật Tư!): Dùng `EXISTS` nhanh gấp nhiều lần `IN (SELECT ...)` và không bị chết đứng khi tập con tình cờ có chứ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Hợp Nhất Dữ Liệu Đa Nguồn Bằng `UNION ALL` (Nhanh Hơn `UNION` Vì Không Sắp Xếp Khử Trùng Vô Ích!): Ghép Số Dư Đầu Kỳ + Phát Sinh Nhập + Phát Sinh Xuất Thành Sổ Cái / Sổ Kho Hoàn Chỉnh! (Mẹo kỹ thuật tạo báo cáo Nhập – Xuất – Tồn chuẩn mực chỉ trong 1 truy vấn hợp nhất duy nhất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo ma trận Doanh thu – Chi phí 12 tháng cố định cột chuẩn in ấn `qry_fixed_12month_crosstab.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo ma trận Doanh thu – Chi phí 12 tháng cố định cột chuẩn in ấn `qry_fixed_12month_crosstab.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu không khai báo mệnh đề `IN ("01",...,"12")`, đầu năm mới chỉ có tháng 1–2 sẽ làm Form/Repor
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Sức Mạnh Độc Chiêu Của Access — Truy Vấn Xoay Chiều `TRANSFORM Sum(...) SELECT ... PIVOT Format([Ngay],"mm") IN ("01".."12")`: Khóa Cố Định 12 Cột Tháng Không Bao Giờ Lỗi Báo Cáo!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu không khai báo mệnh đề `IN ("01",...,"12")`, đầu năm mới chỉ có tháng 1–2 sẽ làm Form/Report gắn cột tháng 3..12 báo lỗi `#Name?`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo ma trận Doanh thu – Chi phí 12 tháng cố định cột chuẩn in ấn `qry_fixed_12month_crosstab.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo ma trận Doanh thu – Chi phí 12 tháng cố định cột chuẩn in ấn `qry_fixed_12month_crosstab.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day13 #transform_pivot_crosstab #fixed_in_clause_columns

---

## Day 14 — Hợp Nhất Dữ Liệu Đa Nguồn Bằng `UNION ALL` (Nhanh Hơn `UNION` Vì Không Sắp Xếp Khử Trùng Vô Ích!): Ghép Số Dư Đầu Kỳ + Phát Sinh Nhập + Phát Sinh Xuất Thành Sổ Cái / Sổ Kho Hoàn Chỉnh!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Cú pháp đặc thù Access SQL: Đóng ngoặc nối >=3 bảng, LEFT JOIN tìm chênh lệch đối soát, Self-Join, Correlated Subquery thẻ kho lũy kế, TRANSFORM/PIVOT Crosstab cố định cột, UNION ALL & Truy vấn hành động có PARAMETERS | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mẹo kỹ thuật tạo báo cáo Nhập – Xuất – Tồn chuẩn mực chỉ trong 1 truy vấn hợp nhất duy nhất
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Kỹ Thuật Nối Bảng Theo Khoảng Giá Trị (`Non-Equi Join: BETWEEN MinQty AND MaxQty` Trên Màn Hình SQL View): Tự Động Tra Bậc Chiết Khấu Lũy Tiến, Biểu Thuế & Tuổi Nợ Không Cần Hàm `IIf` Lồng 10 Tầng!): Lưới kéo thả của Access chỉ cho nối dấu `=`, nhưng gõ trong cửa sổ SQL cho phép nối `>= AND <=` cực ; Day 11 (Tự Nối Chính Bảng Đó (`Self-Join` Với Bí Danh `Emp AS Staff LEFT JOIN Emp AS Manager`) Cho Cơ Cấu Tổ Chức Quản Lý, Hệ Thống Tài Khoản Cấp 1–2–3 & Định Mức `BOM`): Hiển thị cây tài khoản kế toán tổng hợp – chi tiết và người phê duyệt trực tiếp trên cùng một dòng k; Day 12 (Truy Vấn Con Tương Quan (`Correlated Subquery`) & `EXISTS / NOT EXISTS`: Tính Tồn Kho Lũy Kế Sau Từng Giao Dịch & Lấy Đơn Giá Nhập Gần Nhất Của Từng Vật Tư!): Dùng `EXISTS` nhanh gấp nhiều lần `IN (SELECT ...)` và không bị chết đứng khi tập con tình cờ có chứ; Day 13 (Sức Mạnh Độc Chiêu Của Access — Truy Vấn Xoay Chiều `TRANSFORM Sum(...) SELECT ... PIVOT Format([Ngay],"mm") IN ("01".."12")`: Khóa Cố Định 12 Cột Tháng Không Bao Giờ Lỗi Báo Cáo!): Nếu không khai báo mệnh đề `IN ("01",...,"12")`, đầu năm mới chỉ có tháng 1–2 sẽ làm Form/Report gắn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Truy Vấn Hành Động An Toàn (`INSERT INTO, UPDATE, DELETE` & Tạo Bảng Đệm Báo Cáo `SELECT INTO`) Có Khai Báo Kiểu `PARAMETERS` Chống Lệch Ngày Tháng `DD/MM vs MM/DD`! (Trong SQL Engine của Access, hằng ngày tháng luôn hiểu ngầm chuẩn Mỹ `#yyyy-mm-dd#` — truyền tham số định kiểu xóa sạch )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Truy vấn tổng hợp Nhập – Xuất – Tồn toàn kho đa kỳ từ bảng giao dịch `qry_nxt_summary_union.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Truy vấn tổng hợp Nhập – Xuất – Tồn toàn kho đa kỳ từ bảng giao dịch `qry_nxt_summary_union.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mẹo kỹ thuật tạo báo cáo Nhập – Xuất – Tồn chuẩn mực chỉ trong 1 truy vấn hợp nhất duy nhất
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hợp Nhất Dữ Liệu Đa Nguồn Bằng `UNION ALL` (Nhanh Hơn `UNION` Vì Không Sắp Xếp Khử Trùng Vô Ích!): Ghép Số Dư Đầu Kỳ + Phát Sinh Nhập + Phát Sinh Xuất Thành Sổ Cái / Sổ Kho Hoàn Chỉnh!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mẹo kỹ thuật tạo báo cáo Nhập – Xuất – Tồn chuẩn mực chỉ trong 1 truy vấn hợp nhất duy nhất
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Truy vấn tổng hợp Nhập – Xuất – Tồn toàn kho đa kỳ từ bảng giao dịch `qry_nxt_summary_union.sql`
- Sản phẩm đầu ra tự kiểm chứng: Truy vấn tổng hợp Nhập – Xuất – Tồn toàn kho đa kỳ từ bảng giao dịch `qry_nxt_summary_union.sql`

**Tags:** #off4_access_sql_multiuser_lan #day14 #union_all_ledger_merge #inventory_nxt_movement

---

## Day 15 — Truy Vấn Hành Động An Toàn (`INSERT INTO, UPDATE, DELETE` & Tạo Bảng Đệm Báo Cáo `SELECT INTO`) Có Khai Báo Kiểu `PARAMETERS` Chống Lệch Ngày Tháng `DD/MM vs MM/DD`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Cú pháp đặc thù Access SQL: Đóng ngoặc nối >=3 bảng, LEFT JOIN tìm chênh lệch đối soát, Self-Join, Correlated Subquery thẻ kho lũy kế, TRANSFORM/PIVOT Crosstab cố định cột, UNION ALL & Truy vấn hành động có PARAMETERS | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trong SQL Engine của Access, hằng ngày tháng luôn hiểu ngầm chuẩn Mỹ `#yyyy-mm-dd#` — truyền tham số định kiểu xóa sạch lỗi đảo ngày 05/11 thành 11/05!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Tự Nối Chính Bảng Đó (`Self-Join` Với Bí Danh `Emp AS Staff LEFT JOIN Emp AS Manager`) Cho Cơ Cấu Tổ Chức Quản Lý, Hệ Thống Tài Khoản Cấp 1–2–3 & Định Mức `BOM`): Hiển thị cây tài khoản kế toán tổng hợp – chi tiết và người phê duyệt trực tiếp trên cùng một dòng k; Day 12 (Truy Vấn Con Tương Quan (`Correlated Subquery`) & `EXISTS / NOT EXISTS`: Tính Tồn Kho Lũy Kế Sau Từng Giao Dịch & Lấy Đơn Giá Nhập Gần Nhất Của Từng Vật Tư!): Dùng `EXISTS` nhanh gấp nhiều lần `IN (SELECT ...)` và không bị chết đứng khi tập con tình cờ có chứ; Day 13 (Sức Mạnh Độc Chiêu Của Access — Truy Vấn Xoay Chiều `TRANSFORM Sum(...) SELECT ... PIVOT Format([Ngay],"mm") IN ("01".."12")`: Khóa Cố Định 12 Cột Tháng Không Bao Giờ Lỗi Báo Cáo!): Nếu không khai báo mệnh đề `IN ("01",...,"12")`, đầu năm mới chỉ có tháng 1–2 sẽ làm Form/Report gắn; Day 14 (Hợp Nhất Dữ Liệu Đa Nguồn Bằng `UNION ALL` (Nhanh Hơn `UNION` Vì Không Sắp Xếp Khử Trùng Vô Ích!): Ghép Số Dư Đầu Kỳ + Phát Sinh Nhập + Phát Sinh Xuất Thành Sổ Cái / Sổ Kho Hoàn Chỉnh!): Mẹo kỹ thuật tạo báo cáo Nhập – Xuất – Tồn chuẩn mực chỉ trong 1 truy vấn hợp nhất duy nhất
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Gỡ Bẫy Truy Vấn Chậm Như Rùa Trên 500.000 Dòng: Bật `Jet ShowPlan` Đọc Kế Hoạch Thực Thi & Khử Lỗi Bọc Hàm Quanh Cột Chỉ Mục (`Year([Ngay]) = 2026` Phá Hỏng Index → Đổi Sang `>= #2026-01-01# AND < #2027-01-01#`!) + Cấm `DSum/DLookup` Trong Truy Vấn! (Gọi hàm `DLookup` trên truy vấn 50.000 dòng tương đương chạy 50.000 truy vấn con độc lập làm đơ máy 10 phút — đổi sang `)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình khóa sổ cuối kỳ và kết chuyển số dư sang kỳ mới bằng bộ Action Queries chuẩn `qry_period_end_closing.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình khóa sổ cuối kỳ và kết chuyển số dư sang kỳ mới bằng bộ Action Queries chuẩn `qry_period_end_closing.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trong SQL Engine của Access, hằng ngày tháng luôn hiểu ngầm chuẩn Mỹ `#yyyy-mm-dd#` — truyền th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Vấn Hành Động An Toàn (`INSERT INTO, UPDATE, DELETE` & Tạo Bảng Đệm Báo Cáo `SELECT INTO`) Có Khai Báo Kiểu `PARAMETERS` Chống Lệch Ngày Tháng `DD/MM vs MM/DD`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trong SQL Engine của Access, hằng ngày tháng luôn hiểu ngầm chuẩn Mỹ `#yyyy-mm-dd#` — truyền tham số định kiểu xóa sạch lỗi đảo ngày 05/11 thành 11/05!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình khóa sổ cuối kỳ và kết chuyển số dư sang kỳ mới bằng bộ Action Queries chuẩn `qry_period_end_closing.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình khóa sổ cuối kỳ và kết chuyển số dư sang kỳ mới bằng bộ Action Queries chuẩn `qry_period_end_closing.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day15 #typed_parameters_clause #iso_date_literal_access

---

## Day 16 — Gỡ Bẫy Truy Vấn Chậm Như Rùa Trên 500.000 Dòng: Bật `Jet ShowPlan` Đọc Kế Hoạch Thực Thi & Khử Lỗi Bọc Hàm Quanh Cột Chỉ Mục (`Year([Ngay]) = 2026` Phá Hỏng Index → Đổi Sang `>= #2026-01-01# AND < #2027-01-01#`!) + Cấm `DSum/DLookup` Trong Truy Vấn!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Cú pháp đặc thù Access SQL: Đóng ngoặc nối >=3 bảng, LEFT JOIN tìm chênh lệch đối soát, Self-Join, Correlated Subquery thẻ kho lũy kế, TRANSFORM/PIVOT Crosstab cố định cột, UNION ALL & Truy vấn hành động có PARAMETERS | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gọi hàm `DLookup` trên truy vấn 50.000 dòng tương đương chạy 50.000 truy vấn con độc lập làm đơ máy 10 phút — đổi sang `LEFT JOIN` chạy trong 0.05 giây!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Truy Vấn Con Tương Quan (`Correlated Subquery`) & `EXISTS / NOT EXISTS`: Tính Tồn Kho Lũy Kế Sau Từng Giao Dịch & Lấy Đơn Giá Nhập Gần Nhất Của Từng Vật Tư!): Dùng `EXISTS` nhanh gấp nhiều lần `IN (SELECT ...)` và không bị chết đứng khi tập con tình cờ có chứ; Day 13 (Sức Mạnh Độc Chiêu Của Access — Truy Vấn Xoay Chiều `TRANSFORM Sum(...) SELECT ... PIVOT Format([Ngay],"mm") IN ("01".."12")`: Khóa Cố Định 12 Cột Tháng Không Bao Giờ Lỗi Báo Cáo!): Nếu không khai báo mệnh đề `IN ("01",...,"12")`, đầu năm mới chỉ có tháng 1–2 sẽ làm Form/Report gắn; Day 14 (Hợp Nhất Dữ Liệu Đa Nguồn Bằng `UNION ALL` (Nhanh Hơn `UNION` Vì Không Sắp Xếp Khử Trùng Vô Ích!): Ghép Số Dư Đầu Kỳ + Phát Sinh Nhập + Phát Sinh Xuất Thành Sổ Cái / Sổ Kho Hoàn Chỉnh!): Mẹo kỹ thuật tạo báo cáo Nhập – Xuất – Tồn chuẩn mực chỉ trong 1 truy vấn hợp nhất duy nhất; Day 15 (Truy Vấn Hành Động An Toàn (`INSERT INTO, UPDATE, DELETE` & Tạo Bảng Đệm Báo Cáo `SELECT INTO`) Có Khai Báo Kiểu `PARAMETERS` Chống Lệch Ngày Tháng `DD/MM vs MM/DD`!): Trong SQL Engine của Access, hằng ngày tháng luôn hiểu ngầm chuẩn Mỹ `#yyyy-mm-dd#` — truyền tham số
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Lược Đồ `3NF`, `Non-Equi Join`, `EXISTS`, `TRANSFORM PIVOT` & Tối Ưu Truy Vấn SARGable (Chứng minh mọi báo cáo tổng hợp trên 300.000 dòng chi tiết đều trả kết quả dưới 0.3 giây)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phòng khám tối ưu hóa 8 truy vấn chậm giảm thời gian chạy đi 200 lần `sql_sargable_clinic.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phòng khám tối ưu hóa 8 truy vấn chậm giảm thời gian chạy đi 200 lần `sql_sargable_clinic.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gọi hàm `DLookup` trên truy vấn 50.000 dòng tương đương chạy 50.000 truy vấn con độc lập làm đơ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Truy Vấn Chậm Như Rùa Trên 500.000 Dòng: Bật `Jet ShowPlan` Đọc Kế Hoạch Thực Thi & Khử Lỗi Bọc Hàm Quanh Cột Chỉ Mục (`Year([Ngay]) = 2026` Phá Hỏng Index → Đổi Sang `>= #2026-01-01# AND < #2027-01-01#`!) + Cấm `DSum/DLookup` Trong Truy Vấn!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gọi hàm `DLookup` trên truy vấn 50.000 dòng tương đương chạy 50.000 truy vấn con độc lập làm đơ máy 10 phút — đổi sang `LEFT JOIN` chạy trong 0.05 giây!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phòng khám tối ưu hóa 8 truy vấn chậm giảm thời gian chạy đi 200 lần `sql_sargable_clinic.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Phòng khám tối ưu hóa 8 truy vấn chậm giảm thời gian chạy đi 200 lần `sql_sargable_clinic.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day16 #sargable_date_range_sql #ban_dlookup_in_queries

---

## Day 17 — Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Lược Đồ `3NF`, `Non-Equi Join`, `EXISTS`, `TRANSFORM PIVOT` & Tối Ưu Truy Vấn SARGable
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 1: Thiết Kế Lược Đồ Quan Hệ Chuẩn `3NF`, Toàn Vẹn Tham Chiếu & Truy Vấn `Access Jet/ACE SQL` Chuyên Sâu | Unit: Cú pháp đặc thù Access SQL: Đóng ngoặc nối >=3 bảng, LEFT JOIN tìm chênh lệch đối soát, Self-Join, Correlated Subquery thẻ kho lũy kế, TRANSFORM/PIVOT Crosstab cố định cột, UNION ALL & Truy vấn hành động có PARAMETERS | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh mọi báo cáo tổng hợp trên 300.000 dòng chi tiết đều trả kết quả dưới 0.3 giây
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Sức Mạnh Độc Chiêu Của Access — Truy Vấn Xoay Chiều `TRANSFORM Sum(...) SELECT ... PIVOT Format([Ngay],"mm") IN ("01".."12")`: Khóa Cố Định 12 Cột Tháng Không Bao Giờ Lỗi Báo Cáo!): Nếu không khai báo mệnh đề `IN ("01",...,"12")`, đầu năm mới chỉ có tháng 1–2 sẽ làm Form/Report gắn; Day 14 (Hợp Nhất Dữ Liệu Đa Nguồn Bằng `UNION ALL` (Nhanh Hơn `UNION` Vì Không Sắp Xếp Khử Trùng Vô Ích!): Ghép Số Dư Đầu Kỳ + Phát Sinh Nhập + Phát Sinh Xuất Thành Sổ Cái / Sổ Kho Hoàn Chỉnh!): Mẹo kỹ thuật tạo báo cáo Nhập – Xuất – Tồn chuẩn mực chỉ trong 1 truy vấn hợp nhất duy nhất; Day 15 (Truy Vấn Hành Động An Toàn (`INSERT INTO, UPDATE, DELETE` & Tạo Bảng Đệm Báo Cáo `SELECT INTO`) Có Khai Báo Kiểu `PARAMETERS` Chống Lệch Ngày Tháng `DD/MM vs MM/DD`!): Trong SQL Engine của Access, hằng ngày tháng luôn hiểu ngầm chuẩn Mỹ `#yyyy-mm-dd#` — truyền tham số; Day 16 (Gỡ Bẫy Truy Vấn Chậm Như Rùa Trên 500.000 Dòng: Bật `Jet ShowPlan` Đọc Kế Hoạch Thực Thi & Khử Lỗi Bọc Hàm Quanh Cột Chỉ Mục (`Year([Ngay]) = 2026` Phá Hỏng Index → Đổi Sang `>= #2026-01-01# AND < #2027-01-01#`!) + Cấm `DSum/DLookup` Trong Truy Vấn!): Gọi hàm `DLookup` trên truy vấn 50.000 dòng tương đương chạy 50.000 truy vấn con độc lập làm đơ máy 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ đề kiểm định thiết kế CSDL và truy vấn kiểm toán tài chính – kho vận `ch01_access_sql_mastery.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ đề kiểm định thiết kế CSDL và truy vấn kiểm toán tài chính – kho vận `ch01_access_sql_mastery.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh mọi báo cáo tổng hợp trên 300.000 dòng chi tiết đều trả kết quả dưới 0.3 giây
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Lược Đồ `3NF`, `Non-Equi Join`, `EXISTS`, `TRANSFORM PIVOT` & Tối Ưu Truy Vấn SARGable
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh mọi báo cáo tổng hợp trên 300.000 dòng chi tiết đều trả kết quả dưới 0.3 giây
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ đề kiểm định thiết kế CSDL và truy vấn kiểm toán tài chính – kho vận `ch01_access_sql_mastery.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Bộ đề kiểm định thiết kế CSDL và truy vấn kiểm toán tài chính – kho vận `ch01_access_sql_mastery.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day17 #review #sargable_sql_crosstab #nxt_union_reconciliation

---

# Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày)

## Day 18 — Thiết Kế Biểu Mẫu Nhập Chứng Từ 2 Tầng (`Main Form` Đầu Phiếu + `Continuous Subform` Dòng Hàng) Tối Ưu Gõ Phím 100% Không Cần Cầm Chuột (`Tab Order, Auto-Expand ComboBox, Phím Tắt`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu lại `DonGiaBan` tại thời điểm lập hóa đơn vào bảng chi tiết (không nối động vào giá danh mục vì tháng sau tăng giá sẽ làm sai lịch sử hóa đơn cũ!)
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Vòng Đời Sự Kiện Biểu Mẫu Access & Trạm Gác Cổng Duy Nhất Đáng Tin Cậy — `Form_BeforeUpdate(Cancel As Integer)`: Kiểm Tra Đủ Trường, Hạn Mức Công Nợ & Không Trùng Số Chứng Từ Trước Khi Ghi Đĩa! (Đặt mã kiểm tra ở `LostFocus / AfterUpdate` của từng ô sẽ bị lọt khi người dùng bỏ qua ô đó bấm Đóng cửa sổ ngay — chỉ `)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biểu mẫu lập Đơn hàng / Phiếu xuất kho 2 tầng tốc độ nhập liệu cao `frm_MasterDetail_Order.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biểu mẫu lập Đơn hàng / Phiếu xuất kho 2 tầng tốc độ nhập liệu cao `frm_MasterDetail_Order.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu lại `DonGiaBan` tại thời điểm lập hóa đơn vào bảng chi tiết (không nối động vào giá danh mụ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Biểu Mẫu Nhập Chứng Từ 2 Tầng (`Main Form` Đầu Phiếu + `Continuous Subform` Dòng Hàng) Tối Ưu Gõ Phím 100% Không Cần Cầm Chuột (`Tab Order, Auto-Expand ComboBox, Phím Tắt`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu lại `DonGiaBan` tại thời điểm lập hóa đơn vào bảng chi tiết (không nối động vào giá danh mục vì tháng sau tăng giá sẽ làm sai lịch sử hóa đơn cũ!)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biểu mẫu lập Đơn hàng / Phiếu xuất kho 2 tầng tốc độ nhập liệu cao `frm_MasterDetail_Order.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Biểu mẫu lập Đơn hàng / Phiếu xuất kho 2 tầng tốc độ nhập liệu cao `frm_MasterDetail_Order.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day18 #snapshot_historical_price #keyboard_first_subform_ux

---

## Day 19 — Vòng Đời Sự Kiện Biểu Mẫu Access & Trạm Gác Cổng Duy Nhất Đáng Tin Cậy — `Form_BeforeUpdate(Cancel As Integer)`: Kiểm Tra Đủ Trường, Hạn Mức Công Nợ & Không Trùng Số Chứng Từ Trước Khi Ghi Đĩa!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đặt mã kiểm tra ở `LostFocus / AfterUpdate` của từng ô sẽ bị lọt khi người dùng bỏ qua ô đó bấm Đóng cửa sổ ngay — chỉ `Form_BeforeUpdate` chặn được 100%!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Thiết Kế Biểu Mẫu Nhập Chứng Từ 2 Tầng (`Main Form` Đầu Phiếu + `Continuous Subform` Dòng Hàng) Tối Ưu Gõ Phím 100% Không Cần Cầm Chuột (`Tab Order, Auto-Expand ComboBox, Phím Tắt`)!): Lưu lại `DonGiaBan` tại thời điểm lập hóa đơn vào bảng chi tiết (không nối động vào giá danh mục vì 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Xây Dựng Màn Hình Trung Tâm Quản Lý & Tìm Kiếm Đa Tiêu Chí Động (`Dynamic Search & Filter Hub`): Lọc Tức Thời Theo Từ Khóa Mờ, Khoảng Ngày, Kho, Nhân Viên & Xuất Nhanh Ra Excel! (Chỉ nối vào mệnh đề `WHERE 1=1` những ô lọc người dùng thực sự có nhập giá trị, chạy mượt có tận dụng chỉ mục)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kiểm tra hợp lệ nghiệp vụ tập trung tại `BeforeUpdate` `modFormValidationGate.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kiểm tra hợp lệ nghiệp vụ tập trung tại `BeforeUpdate` `modFormValidationGate.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đặt mã kiểm tra ở `LostFocus / AfterUpdate` của từng ô sẽ bị lọt khi người dùng bỏ qua ô đó bấm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Vòng Đời Sự Kiện Biểu Mẫu Access & Trạm Gác Cổng Duy Nhất Đáng Tin Cậy — `Form_BeforeUpdate(Cancel As Integer)`: Kiểm Tra Đủ Trường, Hạn Mức Công Nợ & Không Trùng Số Chứng Từ Trước Khi Ghi Đĩa!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặt mã kiểm tra ở `LostFocus / AfterUpdate` của từng ô sẽ bị lọt khi người dùng bỏ qua ô đó bấm Đóng cửa sổ ngay — chỉ `Form_BeforeUpdate` chặn được 100%!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kiểm tra hợp lệ nghiệp vụ tập trung tại `BeforeUpdate` `modFormValidationGate.bas`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kiểm tra hợp lệ nghiệp vụ tập trung tại `BeforeUpdate` `modFormValidationGate.bas`

**Tags:** #off4_access_sql_multiuser_lan #day19 #form_beforeupdate_event #centralized_entry_guard

---

## Day 20 — Xây Dựng Màn Hình Trung Tâm Quản Lý & Tìm Kiếm Đa Tiêu Chí Động (`Dynamic Search & Filter Hub`): Lọc Tức Thời Theo Từ Khóa Mờ, Khoảng Ngày, Kho, Nhân Viên & Xuất Nhanh Ra Excel!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ nối vào mệnh đề `WHERE 1=1` những ô lọc người dùng thực sự có nhập giá trị, chạy mượt có tận dụng chỉ mục
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Thiết Kế Biểu Mẫu Nhập Chứng Từ 2 Tầng (`Main Form` Đầu Phiếu + `Continuous Subform` Dòng Hàng) Tối Ưu Gõ Phím 100% Không Cần Cầm Chuột (`Tab Order, Auto-Expand ComboBox, Phím Tắt`)!): Lưu lại `DonGiaBan` tại thời điểm lập hóa đơn vào bảng chi tiết (không nối động vào giá danh mục vì ; Day 19 (Vòng Đời Sự Kiện Biểu Mẫu Access & Trạm Gác Cổng Duy Nhất Đáng Tin Cậy — `Form_BeforeUpdate(Cancel As Integer)`: Kiểm Tra Đủ Trường, Hạn Mức Công Nợ & Không Trùng Số Chứng Từ Trước Khi Ghi Đĩa!): Đặt mã kiểm tra ở `LostFocus / AfterUpdate` của từng ô sẽ bị lọt khi người dùng bỏ qua ô đó bấm Đóng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Kiến Trúc Biểu Mẫu Không Gắn Trực Tiếp Bảng (`Unbound Form`) Cho Quy Trình Phê Duyệt Nhạy Cảm, Đổi Mật Khẩu & Nhập Chuyển Kho Hai Đầu! (Tránh hiện tượng Access tự động lưu bản ghi ngay khi con trỏ nhảy sang Subform hoặc đóng cửa sổ ngoài ý muốn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình trung tâm tra cứu, lọc và mở chi tiết chứng từ `frm_DocumentSearchHub.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình trung tâm tra cứu, lọc và mở chi tiết chứng từ `frm_DocumentSearchHub.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ nối vào mệnh đề `WHERE 1=1` những ô lọc người dùng thực sự có nhập giá trị, chạy mượt có tậ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Màn Hình Trung Tâm Quản Lý & Tìm Kiếm Đa Tiêu Chí Động (`Dynamic Search & Filter Hub`): Lọc Tức Thời Theo Từ Khóa Mờ, Khoảng Ngày, Kho, Nhân Viên & Xuất Nhanh Ra Excel!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ nối vào mệnh đề `WHERE 1=1` những ô lọc người dùng thực sự có nhập giá trị, chạy mượt có tận dụng chỉ mục
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình trung tâm tra cứu, lọc và mở chi tiết chứng từ `frm_DocumentSearchHub.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình trung tâm tra cứu, lọc và mở chi tiết chứng từ `frm_DocumentSearchHub.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day20 #dynamic_where_builder_vba #instant_list_filtering

---

## Day 21 — Kiến Trúc Biểu Mẫu Không Gắn Trực Tiếp Bảng (`Unbound Form`) Cho Quy Trình Phê Duyệt Nhạy Cảm, Đổi Mật Khẩu & Nhập Chuyển Kho Hai Đầu!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tránh hiện tượng Access tự động lưu bản ghi ngay khi con trỏ nhảy sang Subform hoặc đóng cửa sổ ngoài ý muốn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Thiết Kế Biểu Mẫu Nhập Chứng Từ 2 Tầng (`Main Form` Đầu Phiếu + `Continuous Subform` Dòng Hàng) Tối Ưu Gõ Phím 100% Không Cần Cầm Chuột (`Tab Order, Auto-Expand ComboBox, Phím Tắt`)!): Lưu lại `DonGiaBan` tại thời điểm lập hóa đơn vào bảng chi tiết (không nối động vào giá danh mục vì ; Day 19 (Vòng Đời Sự Kiện Biểu Mẫu Access & Trạm Gác Cổng Duy Nhất Đáng Tin Cậy — `Form_BeforeUpdate(Cancel As Integer)`: Kiểm Tra Đủ Trường, Hạn Mức Công Nợ & Không Trùng Số Chứng Từ Trước Khi Ghi Đĩa!): Đặt mã kiểm tra ở `LostFocus / AfterUpdate` của từng ô sẽ bị lọt khi người dùng bỏ qua ô đó bấm Đóng; Day 20 (Xây Dựng Màn Hình Trung Tâm Quản Lý & Tìm Kiếm Đa Tiêu Chí Động (`Dynamic Search & Filter Hub`): Lọc Tức Thời Theo Từ Khóa Mờ, Khoảng Ngày, Kho, Nhân Viên & Xuất Nhanh Ra Excel!): Chỉ nối vào mệnh đề `WHERE 1=1` những ô lọc người dùng thực sự có nhập giá trị, chạy mượt có tận dụn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Thiết Kế `Access Report` In Chứng Từ Kế Toán – Kho Sắc Nét Chuẩn Doanh Nghiệp (Phiếu Thu/Chi, Nhập/Xuất, Bảng Kê Công Nợ, Đọc Số Tiền Thành Chữ Tiếng Việt `Một Trăm Hai Mươi Triệu Đồng Chẵn`!) (Tích hợp hàm VBA đọc số tiền lớn ra chữ tiếng Việt chuẩn ngữ pháp (xử lý `lẻ / mốt / tư / lăm`) và in dòng 'Cộng mang sa)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biểu mẫu lập lệnh điều chuyển kho nội bộ xác nhận tường minh bằng `Unbound Form` `frm_UnboundTransfer.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biểu mẫu lập lệnh điều chuyển kho nội bộ xác nhận tường minh bằng `Unbound Form` `frm_UnboundTransfer.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tránh hiện tượng Access tự động lưu bản ghi ngay khi con trỏ nhảy sang Subform hoặc đóng cửa sổ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Biểu Mẫu Không Gắn Trực Tiếp Bảng (`Unbound Form`) Cho Quy Trình Phê Duyệt Nhạy Cảm, Đổi Mật Khẩu & Nhập Chuyển Kho Hai Đầu!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh hiện tượng Access tự động lưu bản ghi ngay khi con trỏ nhảy sang Subform hoặc đóng cửa sổ ngoài ý muốn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biểu mẫu lập lệnh điều chuyển kho nội bộ xác nhận tường minh bằng `Unbound Form` `frm_UnboundTransfer.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Biểu mẫu lập lệnh điều chuyển kho nội bộ xác nhận tường minh bằng `Unbound Form` `frm_UnboundTransfer.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day21 #unbound_transactional_form #prevent_accidental_autosave

---

## Day 22 — Thiết Kế `Access Report` In Chứng Từ Kế Toán – Kho Sắc Nét Chuẩn Doanh Nghiệp (Phiếu Thu/Chi, Nhập/Xuất, Bảng Kê Công Nợ, Đọc Số Tiền Thành Chữ Tiếng Việt `Một Trăm Hai Mươi Triệu Đồng Chẵn`!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tích hợp hàm VBA đọc số tiền lớn ra chữ tiếng Việt chuẩn ngữ pháp (xử lý `lẻ / mốt / tư / lăm`) và in dòng 'Cộng mang sang trang sau' theo mẫu TT200 2025–2026
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Thiết Kế Biểu Mẫu Nhập Chứng Từ 2 Tầng (`Main Form` Đầu Phiếu + `Continuous Subform` Dòng Hàng) Tối Ưu Gõ Phím 100% Không Cần Cầm Chuột (`Tab Order, Auto-Expand ComboBox, Phím Tắt`)!): Lưu lại `DonGiaBan` tại thời điểm lập hóa đơn vào bảng chi tiết (không nối động vào giá danh mục vì ; Day 19 (Vòng Đời Sự Kiện Biểu Mẫu Access & Trạm Gác Cổng Duy Nhất Đáng Tin Cậy — `Form_BeforeUpdate(Cancel As Integer)`: Kiểm Tra Đủ Trường, Hạn Mức Công Nợ & Không Trùng Số Chứng Từ Trước Khi Ghi Đĩa!): Đặt mã kiểm tra ở `LostFocus / AfterUpdate` của từng ô sẽ bị lọt khi người dùng bỏ qua ô đó bấm Đóng; Day 20 (Xây Dựng Màn Hình Trung Tâm Quản Lý & Tìm Kiếm Đa Tiêu Chí Động (`Dynamic Search & Filter Hub`): Lọc Tức Thời Theo Từ Khóa Mờ, Khoảng Ngày, Kho, Nhân Viên & Xuất Nhanh Ra Excel!): Chỉ nối vào mệnh đề `WHERE 1=1` những ô lọc người dùng thực sự có nhập giá trị, chạy mượt có tận dụn; Day 21 (Kiến Trúc Biểu Mẫu Không Gắn Trực Tiếp Bảng (`Unbound Form`) Cho Quy Trình Phê Duyệt Nhạy Cảm, Đổi Mật Khẩu & Nhập Chuyển Kho Hai Đầu!): Tránh hiện tượng Access tự động lưu bản ghi ngay khi con trỏ nhảy sang Subform hoặc đóng cửa sổ ngoà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Tự Động Xuất Hàng Loạt Báo Cáo Công Nợ / Phiếu Lương Từng Khách Hàng Thành Tệp `PDF` Riêng Biệt Có Đặt Tên Chuẩn (`DoCmd.OutputTo acOutputReport`) Chỉ Bằng 1 Cú Nhấp! (Lọc động từng khách hàng phát sinh nợ trong kỳ, kết xuất tệp PDF sắc nét vào thư mục kỳ kế toán sẵn sàng gửi đối chiếu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ mẫu in 6 loại chứng từ doanh nghiệp kèm hàm đọc tiền chữ Việt `rpt_VietnameseVouchers.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ mẫu in 6 loại chứng từ doanh nghiệp kèm hàm đọc tiền chữ Việt `rpt_VietnameseVouchers.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tích hợp hàm VBA đọc số tiền lớn ra chữ tiếng Việt chuẩn ngữ pháp (xử lý `lẻ / mốt / tư / lăm`)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế `Access Report` In Chứng Từ Kế Toán – Kho Sắc Nét Chuẩn Doanh Nghiệp (Phiếu Thu/Chi, Nhập/Xuất, Bảng Kê Công Nợ, Đọc Số Tiền Thành Chữ Tiếng Việt `Một Trăm Hai Mươi Triệu Đồng Chẵn`!)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp hàm VBA đọc số tiền lớn ra chữ tiếng Việt chuẩn ngữ pháp (xử lý `lẻ / mốt / tư / lăm`) và in dòng 'Cộng mang sang trang sau' theo mẫu TT200 2025–2026
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ mẫu in 6 loại chứng từ doanh nghiệp kèm hàm đọc tiền chữ Việt `rpt_VietnameseVouchers.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Bộ mẫu in 6 loại chứng từ doanh nghiệp kèm hàm đọc tiền chữ Việt `rpt_VietnameseVouchers.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day22 #vietnamese_amount_in_words #corporate_voucher_reports

---

## Day 23 — Tự Động Xuất Hàng Loạt Báo Cáo Công Nợ / Phiếu Lương Từng Khách Hàng Thành Tệp `PDF` Riêng Biệt Có Đặt Tên Chuẩn (`DoCmd.OutputTo acOutputReport`) Chỉ Bằng 1 Cú Nhấp!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lọc động từng khách hàng phát sinh nợ trong kỳ, kết xuất tệp PDF sắc nét vào thư mục kỳ kế toán sẵn sàng gửi đối chiếu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Vòng Đời Sự Kiện Biểu Mẫu Access & Trạm Gác Cổng Duy Nhất Đáng Tin Cậy — `Form_BeforeUpdate(Cancel As Integer)`: Kiểm Tra Đủ Trường, Hạn Mức Công Nợ & Không Trùng Số Chứng Từ Trước Khi Ghi Đĩa!): Đặt mã kiểm tra ở `LostFocus / AfterUpdate` của từng ô sẽ bị lọt khi người dùng bỏ qua ô đó bấm Đóng; Day 20 (Xây Dựng Màn Hình Trung Tâm Quản Lý & Tìm Kiếm Đa Tiêu Chí Động (`Dynamic Search & Filter Hub`): Lọc Tức Thời Theo Từ Khóa Mờ, Khoảng Ngày, Kho, Nhân Viên & Xuất Nhanh Ra Excel!): Chỉ nối vào mệnh đề `WHERE 1=1` những ô lọc người dùng thực sự có nhập giá trị, chạy mượt có tận dụn; Day 21 (Kiến Trúc Biểu Mẫu Không Gắn Trực Tiếp Bảng (`Unbound Form`) Cho Quy Trình Phê Duyệt Nhạy Cảm, Đổi Mật Khẩu & Nhập Chuyển Kho Hai Đầu!): Tránh hiện tượng Access tự động lưu bản ghi ngay khi con trỏ nhảy sang Subform hoặc đóng cửa sổ ngoà; Day 22 (Thiết Kế `Access Report` In Chứng Từ Kế Toán – Kho Sắc Nét Chuẩn Doanh Nghiệp (Phiếu Thu/Chi, Nhập/Xuất, Bảng Kê Công Nợ, Đọc Số Tiền Thành Chữ Tiếng Việt `Một Trăm Hai Mươi Triệu Đồng Chẵn`!)): Tích hợp hàm VBA đọc số tiền lớn ra chữ tiếng Việt chuẩn ngữ pháp (xử lý `lẻ / mốt / tư / lăm`) và i
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Lập Trình Tầng Dữ Liệu Chuẩn Với `DAO.Database` & `DAO.QueryDef` Tham Số Hóa (`qdf.Execute dbFailOnError`): Miễn Nhiễm Hoàn Toàn Với Lỗi Dấu Nháy Đơn Trong Tên Công Ty & `SQL Injection`! (Quên cờ `dbFailOnError` khi gọi `.Execute` sẽ làm Access âm thầm bỏ qua lỗi vi phạm khóa ngoại mà không báo một tiếng nà)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ kết xuất hàng loạt 200 thông báo đối chiếu công nợ PDF trong 15 giây `modBatchPdfExporter.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ kết xuất hàng loạt 200 thông báo đối chiếu công nợ PDF trong 15 giây `modBatchPdfExporter.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lọc động từng khách hàng phát sinh nợ trong kỳ, kết xuất tệp PDF sắc nét vào thư mục kỳ kế toán
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Xuất Hàng Loạt Báo Cáo Công Nợ / Phiếu Lương Từng Khách Hàng Thành Tệp `PDF` Riêng Biệt Có Đặt Tên Chuẩn (`DoCmd.OutputTo acOutputReport`) Chỉ Bằng 1 Cú Nhấp!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lọc động từng khách hàng phát sinh nợ trong kỳ, kết xuất tệp PDF sắc nét vào thư mục kỳ kế toán sẵn sàng gửi đối chiếu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ kết xuất hàng loạt 200 thông báo đối chiếu công nợ PDF trong 15 giây `modBatchPdfExporter.bas`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ kết xuất hàng loạt 200 thông báo đối chiếu công nợ PDF trong 15 giây `modBatchPdfExporter.bas`

**Tags:** #off4_access_sql_multiuser_lan #day23 #batch_filtered_pdf_export #automated_statement_gen

---

## Day 24 — Lập Trình Tầng Dữ Liệu Chuẩn Với `DAO.Database` & `DAO.QueryDef` Tham Số Hóa (`qdf.Execute dbFailOnError`): Miễn Nhiễm Hoàn Toàn Với Lỗi Dấu Nháy Đơn Trong Tên Công Ty & `SQL Injection`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quên cờ `dbFailOnError` khi gọi `.Execute` sẽ làm Access âm thầm bỏ qua lỗi vi phạm khóa ngoại mà không báo một tiếng nào cho mã VBA!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Xây Dựng Màn Hình Trung Tâm Quản Lý & Tìm Kiếm Đa Tiêu Chí Động (`Dynamic Search & Filter Hub`): Lọc Tức Thời Theo Từ Khóa Mờ, Khoảng Ngày, Kho, Nhân Viên & Xuất Nhanh Ra Excel!): Chỉ nối vào mệnh đề `WHERE 1=1` những ô lọc người dùng thực sự có nhập giá trị, chạy mượt có tận dụn; Day 21 (Kiến Trúc Biểu Mẫu Không Gắn Trực Tiếp Bảng (`Unbound Form`) Cho Quy Trình Phê Duyệt Nhạy Cảm, Đổi Mật Khẩu & Nhập Chuyển Kho Hai Đầu!): Tránh hiện tượng Access tự động lưu bản ghi ngay khi con trỏ nhảy sang Subform hoặc đóng cửa sổ ngoà; Day 22 (Thiết Kế `Access Report` In Chứng Từ Kế Toán – Kho Sắc Nét Chuẩn Doanh Nghiệp (Phiếu Thu/Chi, Nhập/Xuất, Bảng Kê Công Nợ, Đọc Số Tiền Thành Chữ Tiếng Việt `Một Trăm Hai Mươi Triệu Đồng Chẵn`!)): Tích hợp hàm VBA đọc số tiền lớn ra chữ tiếng Việt chuẩn ngữ pháp (xử lý `lẻ / mốt / tư / lăm`) và i; Day 23 (Tự Động Xuất Hàng Loạt Báo Cáo Công Nợ / Phiếu Lương Từng Khách Hàng Thành Tệp `PDF` Riêng Biệt Có Đặt Tên Chuẩn (`DoCmd.OutputTo acOutputReport`) Chỉ Bằng 1 Cú Nhấp!): Lọc động từng khách hàng phát sinh nợ trong kỳ, kết xuất tệp PDF sắc nét vào thư mục kỳ kế toán sẵn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Giao Dịch Nguyên Tử Đa Bảng Với `DBEngine.Workspaces(0)` (`BeginTrans → CommitTrans / Rollback`): Đảm Bảo Ghi Đơn Hàng + Trừ Tồn Kho + Ghi Sổ Công Nợ Luôn Thành Công Cùng Nhau Hoặc Hủy Sạch Cùng Nhau! (Dùng biến cờ `inTrans = True` kết hợp nhãn `ErrHandler:` để chắc chắn dù có lỗi chia cho 0 giữa chừng cũng luôn gọi `ws.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện lớp bọc truy cập dữ liệu `DAO` an toàn có bắt mã lỗi chi tiết `clsDaoRepository.cls`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện lớp bọc truy cập dữ liệu `DAO` an toàn có bắt mã lỗi chi tiết `clsDaoRepository.cls`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quên cờ `dbFailOnError` khi gọi `.Execute` sẽ làm Access âm thầm bỏ qua lỗi vi phạm khóa ngoại
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình Tầng Dữ Liệu Chuẩn Với `DAO.Database` & `DAO.QueryDef` Tham Số Hóa (`qdf.Execute dbFailOnError`): Miễn Nhiễm Hoàn Toàn Với Lỗi Dấu Nháy Đơn Trong Tên Công Ty & `SQL Injection`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quên cờ `dbFailOnError` khi gọi `.Execute` sẽ làm Access âm thầm bỏ qua lỗi vi phạm khóa ngoại mà không báo một tiếng nào cho mã VBA!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện lớp bọc truy cập dữ liệu `DAO` an toàn có bắt mã lỗi chi tiết `clsDaoRepository.cls`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện lớp bọc truy cập dữ liệu `DAO` an toàn có bắt mã lỗi chi tiết `clsDaoRepository.cls`

**Tags:** #off4_access_sql_multiuser_lan #day24 #dao_dbfailonerror_rule #parameterized_querydef

---

## Day 25 — Giao Dịch Nguyên Tử Đa Bảng Với `DBEngine.Workspaces(0)` (`BeginTrans → CommitTrans / Rollback`): Đảm Bảo Ghi Đơn Hàng + Trừ Tồn Kho + Ghi Sổ Công Nợ Luôn Thành Công Cùng Nhau Hoặc Hủy Sạch Cùng Nhau!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng biến cờ `inTrans = True` kết hợp nhãn `ErrHandler:` để chắc chắn dù có lỗi chia cho 0 giữa chừng cũng luôn gọi `ws.Rollback` không làm treo khóa bảng!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Kiến Trúc Biểu Mẫu Không Gắn Trực Tiếp Bảng (`Unbound Form`) Cho Quy Trình Phê Duyệt Nhạy Cảm, Đổi Mật Khẩu & Nhập Chuyển Kho Hai Đầu!): Tránh hiện tượng Access tự động lưu bản ghi ngay khi con trỏ nhảy sang Subform hoặc đóng cửa sổ ngoà; Day 22 (Thiết Kế `Access Report` In Chứng Từ Kế Toán – Kho Sắc Nét Chuẩn Doanh Nghiệp (Phiếu Thu/Chi, Nhập/Xuất, Bảng Kê Công Nợ, Đọc Số Tiền Thành Chữ Tiếng Việt `Một Trăm Hai Mươi Triệu Đồng Chẵn`!)): Tích hợp hàm VBA đọc số tiền lớn ra chữ tiếng Việt chuẩn ngữ pháp (xử lý `lẻ / mốt / tư / lăm`) và i; Day 23 (Tự Động Xuất Hàng Loạt Báo Cáo Công Nợ / Phiếu Lương Từng Khách Hàng Thành Tệp `PDF` Riêng Biệt Có Đặt Tên Chuẩn (`DoCmd.OutputTo acOutputReport`) Chỉ Bằng 1 Cú Nhấp!): Lọc động từng khách hàng phát sinh nợ trong kỳ, kết xuất tệp PDF sắc nét vào thư mục kỳ kế toán sẵn ; Day 24 (Lập Trình Tầng Dữ Liệu Chuẩn Với `DAO.Database` & `DAO.QueryDef` Tham Số Hóa (`qdf.Execute dbFailOnError`): Miễn Nhiễm Hoàn Toàn Với Lỗi Dấu Nháy Đơn Trong Tên Công Ty & `SQL Injection`!): Quên cờ `dbFailOnError` khi gọi `.Execute` sẽ làm Access âm thầm bỏ qua lỗi vi phạm khóa ngoại mà kh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Xây Dựng Hệ Thống Nhật Ký Kiểm Toán Nội Bộ (`Field-Level Audit Trail`): Tự Động Ghi Lại `Ai Sửa – Máy Trạm Nào – Lúc Mấy Giờ – Trường Nào – Giá Trị Cũ (.OldValue) → Giá Trị Mới`! (Phát hiện ngay mọi hành vi sửa lùi ngày chứng từ, sửa chiết khấu hoặc xóa dòng hàng sau khi đã in phiếu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Động cơ hạch toán chứng từ nguyên tử chống lệch kho–sổ cái `modAtomicLedgerPost.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Động cơ hạch toán chứng từ nguyên tử chống lệch kho–sổ cái `modAtomicLedgerPost.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng biến cờ `inTrans = True` kết hợp nhãn `ErrHandler:` để chắc chắn dù có lỗi chia cho 0 giữa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giao Dịch Nguyên Tử Đa Bảng Với `DBEngine.Workspaces(0)` (`BeginTrans → CommitTrans / Rollback`): Đảm Bảo Ghi Đơn Hàng + Trừ Tồn Kho + Ghi Sổ Công Nợ Luôn Thành Công Cùng Nhau Hoặc Hủy Sạch Cùng Nhau!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng biến cờ `inTrans = True` kết hợp nhãn `ErrHandler:` để chắc chắn dù có lỗi chia cho 0 giữa chừng cũng luôn gọi `ws.Rollback` không làm treo khóa bảng!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Động cơ hạch toán chứng từ nguyên tử chống lệch kho–sổ cái `modAtomicLedgerPost.bas`
- Sản phẩm đầu ra tự kiểm chứng: Động cơ hạch toán chứng từ nguyên tử chống lệch kho–sổ cái `modAtomicLedgerPost.bas`

**Tags:** #off4_access_sql_multiuser_lan #day25 #dao_atomic_transactions #rollback_on_error_pattern

---

## Day 26 — Xây Dựng Hệ Thống Nhật Ký Kiểm Toán Nội Bộ (`Field-Level Audit Trail`): Tự Động Ghi Lại `Ai Sửa – Máy Trạm Nào – Lúc Mấy Giờ – Trường Nào – Giá Trị Cũ (.OldValue) → Giá Trị Mới`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát hiện ngay mọi hành vi sửa lùi ngày chứng từ, sửa chiết khấu hoặc xóa dòng hàng sau khi đã in phiếu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Thiết Kế `Access Report` In Chứng Từ Kế Toán – Kho Sắc Nét Chuẩn Doanh Nghiệp (Phiếu Thu/Chi, Nhập/Xuất, Bảng Kê Công Nợ, Đọc Số Tiền Thành Chữ Tiếng Việt `Một Trăm Hai Mươi Triệu Đồng Chẵn`!)): Tích hợp hàm VBA đọc số tiền lớn ra chữ tiếng Việt chuẩn ngữ pháp (xử lý `lẻ / mốt / tư / lăm`) và i; Day 23 (Tự Động Xuất Hàng Loạt Báo Cáo Công Nợ / Phiếu Lương Từng Khách Hàng Thành Tệp `PDF` Riêng Biệt Có Đặt Tên Chuẩn (`DoCmd.OutputTo acOutputReport`) Chỉ Bằng 1 Cú Nhấp!): Lọc động từng khách hàng phát sinh nợ trong kỳ, kết xuất tệp PDF sắc nét vào thư mục kỳ kế toán sẵn ; Day 24 (Lập Trình Tầng Dữ Liệu Chuẩn Với `DAO.Database` & `DAO.QueryDef` Tham Số Hóa (`qdf.Execute dbFailOnError`): Miễn Nhiễm Hoàn Toàn Với Lỗi Dấu Nháy Đơn Trong Tên Công Ty & `SQL Injection`!): Quên cờ `dbFailOnError` khi gọi `.Execute` sẽ làm Access âm thầm bỏ qua lỗi vi phạm khóa ngoại mà kh; Day 25 (Giao Dịch Nguyên Tử Đa Bảng Với `DBEngine.Workspaces(0)` (`BeginTrans → CommitTrans / Rollback`): Đảm Bảo Ghi Đơn Hàng + Trừ Tồn Kho + Ghi Sổ Công Nợ Luôn Thành Công Cùng Nhau Hoặc Hủy Sạch Cùng Nhau!): Dùng biến cờ `inTrans = True` kết hợp nhãn `ErrHandler:` để chắc chắn dù có lỗi chia cho 0 giữa chừn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Phòng Khám Lỗi `DAO / ADODB VBA`: Rò Rỉ Kết Nối Ngăn Đóng Ứng Dụng, Đếm Sai `rs.RecordCount = 1` Khi Chưa `.MoveLast`, Bẫy `EOF/BOF` Trên Tập Rỗng & Khóa Chết Khi Lồng Transaction! (Mẫu chuẩn kiểm tra `If Not (rs.BOF And rs.EOF) Then` trước mọi thao tác đọc Recordset)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kiểm toán thay đổi cấp trường tự động gắn cho mọi biểu mẫu `modAuditTrailLogger.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kiểm toán thay đổi cấp trường tự động gắn cho mọi biểu mẫu `modAuditTrailLogger.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát hiện ngay mọi hành vi sửa lùi ngày chứng từ, sửa chiết khấu hoặc xóa dòng hàng sau khi đã
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Hệ Thống Nhật Ký Kiểm Toán Nội Bộ (`Field-Level Audit Trail`): Tự Động Ghi Lại `Ai Sửa – Máy Trạm Nào – Lúc Mấy Giờ – Trường Nào – Giá Trị Cũ (.OldValue) → Giá Trị Mới`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện ngay mọi hành vi sửa lùi ngày chứng từ, sửa chiết khấu hoặc xóa dòng hàng sau khi đã in phiếu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kiểm toán thay đổi cấp trường tự động gắn cho mọi biểu mẫu `modAuditTrailLogger.bas`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kiểm toán thay đổi cấp trường tự động gắn cho mọi biểu mẫu `modAuditTrailLogger.bas`

**Tags:** #off4_access_sql_multiuser_lan #day26 #field_oldvalue_audit_log #tamper_evident_history

---

## Day 27 — Phòng Khám Lỗi `DAO / ADODB VBA`: Rò Rỉ Kết Nối Ngăn Đóng Ứng Dụng, Đếm Sai `rs.RecordCount = 1` Khi Chưa `.MoveLast`, Bẫy `EOF/BOF` Trên Tập Rỗng & Khóa Chết Khi Lồng Transaction!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mẫu chuẩn kiểm tra `If Not (rs.BOF And rs.EOF) Then` trước mọi thao tác đọc Recordset
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Tự Động Xuất Hàng Loạt Báo Cáo Công Nợ / Phiếu Lương Từng Khách Hàng Thành Tệp `PDF` Riêng Biệt Có Đặt Tên Chuẩn (`DoCmd.OutputTo acOutputReport`) Chỉ Bằng 1 Cú Nhấp!): Lọc động từng khách hàng phát sinh nợ trong kỳ, kết xuất tệp PDF sắc nét vào thư mục kỳ kế toán sẵn ; Day 24 (Lập Trình Tầng Dữ Liệu Chuẩn Với `DAO.Database` & `DAO.QueryDef` Tham Số Hóa (`qdf.Execute dbFailOnError`): Miễn Nhiễm Hoàn Toàn Với Lỗi Dấu Nháy Đơn Trong Tên Công Ty & `SQL Injection`!): Quên cờ `dbFailOnError` khi gọi `.Execute` sẽ làm Access âm thầm bỏ qua lỗi vi phạm khóa ngoại mà kh; Day 25 (Giao Dịch Nguyên Tử Đa Bảng Với `DBEngine.Workspaces(0)` (`BeginTrans → CommitTrans / Rollback`): Đảm Bảo Ghi Đơn Hàng + Trừ Tồn Kho + Ghi Sổ Công Nợ Luôn Thành Công Cùng Nhau Hoặc Hủy Sạch Cùng Nhau!): Dùng biến cờ `inTrans = True` kết hợp nhãn `ErrHandler:` để chắc chắn dù có lỗi chia cho 0 giữa chừn; Day 26 (Xây Dựng Hệ Thống Nhật Ký Kiểm Toán Nội Bộ (`Field-Level Audit Trail`): Tự Động Ghi Lại `Ai Sửa – Máy Trạm Nào – Lúc Mấy Giờ – Trường Nào – Giá Trị Cũ (.OldValue) → Giá Trị Mới`!): Phát hiện ngay mọi hành vi sửa lùi ngày chứng từ, sửa chiết khấu hoặc xóa dòng hàng sau khi đã in ph
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Ôn Tập Giữa Chương 2: Kiểm Tra Luồng Khép Kín Nhập Liệu `Main/Subform` → Kiểm Tra `BeforeUpdate` → Hạch Toán `BeginTrans` → Ghi `Audit` → Xuất Chứng Từ PDF (Xác nhận trải nghiệm người dùng mượt mà và số liệu cân đối tuyệt đối)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm chứng quản lý vòng đời đối tượng dữ liệu sạch 100% tài nguyên `dao_lifecycle_clinic.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm chứng quản lý vòng đời đối tượng dữ liệu sạch 100% tài nguyên `dao_lifecycle_clinic.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mẫu chuẩn kiểm tra `If Not (rs.BOF And rs.EOF) Then` trước mọi thao tác đọc Recordset
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Khám Lỗi `DAO / ADODB VBA`: Rò Rỉ Kết Nối Ngăn Đóng Ứng Dụng, Đếm Sai `rs.RecordCount = 1` Khi Chưa `.MoveLast`, Bẫy `EOF/BOF` Trên Tập Rỗng & Khóa Chết Khi Lồng Transaction!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mẫu chuẩn kiểm tra `If Not (rs.BOF And rs.EOF) Then` trước mọi thao tác đọc Recordset
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm chứng quản lý vòng đời đối tượng dữ liệu sạch 100% tài nguyên `dao_lifecycle_clinic.bas`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm chứng quản lý vòng đời đối tượng dữ liệu sạch 100% tài nguyên `dao_lifecycle_clinic.bas`

**Tags:** #off4_access_sql_multiuser_lan #day27 #bof_eof_recordcount_trap #clean_object_teardown_vba

---

## Day 28 — Ôn Tập Giữa Chương 2: Kiểm Tra Luồng Khép Kín Nhập Liệu `Main/Subform` → Kiểm Tra `BeforeUpdate` → Hạch Toán `BeginTrans` → Ghi `Audit` → Xuất Chứng Từ PDF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Main Form – Continuous Subform nhập liệu không dùng chuột, Sự kiện Form_BeforeUpdate, Màn hình lọc động, Access Report cộng mang sang trang & xuất PDF, DAO.QueryDef tham số hóa, Giao dịch BeginTrans/Rollback & Nhật ký Audit Trail | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác nhận trải nghiệm người dùng mượt mà và số liệu cân đối tuyệt đối
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Lập Trình Tầng Dữ Liệu Chuẩn Với `DAO.Database` & `DAO.QueryDef` Tham Số Hóa (`qdf.Execute dbFailOnError`): Miễn Nhiễm Hoàn Toàn Với Lỗi Dấu Nháy Đơn Trong Tên Công Ty & `SQL Injection`!): Quên cờ `dbFailOnError` khi gọi `.Execute` sẽ làm Access âm thầm bỏ qua lỗi vi phạm khóa ngoại mà kh; Day 25 (Giao Dịch Nguyên Tử Đa Bảng Với `DBEngine.Workspaces(0)` (`BeginTrans → CommitTrans / Rollback`): Đảm Bảo Ghi Đơn Hàng + Trừ Tồn Kho + Ghi Sổ Công Nợ Luôn Thành Công Cùng Nhau Hoặc Hủy Sạch Cùng Nhau!): Dùng biến cờ `inTrans = True` kết hợp nhãn `ErrHandler:` để chắc chắn dù có lỗi chia cho 0 giữa chừn; Day 26 (Xây Dựng Hệ Thống Nhật Ký Kiểm Toán Nội Bộ (`Field-Level Audit Trail`): Tự Động Ghi Lại `Ai Sửa – Máy Trạm Nào – Lúc Mấy Giờ – Trường Nào – Giá Trị Cũ (.OldValue) → Giá Trị Mới`!): Phát hiện ngay mọi hành vi sửa lùi ngày chứng từ, sửa chiết khấu hoặc xóa dòng hàng sau khi đã in ph; Day 27 (Phòng Khám Lỗi `DAO / ADODB VBA`: Rò Rỉ Kết Nối Ngăn Đóng Ứng Dụng, Đếm Sai `rs.RecordCount = 1` Khi Chưa `.MoveLast`, Bẫy `EOF/BOF` Trên Tập Rỗng & Khóa Chết Khi Lồng Transaction!): Mẫu chuẩn kiểm tra `If Not (rs.BOF And rs.EOF) Then` trước mọi thao tác đọc Recordset
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ Quản lý Quỹ Tiền mặt & Ngân hàng hoàn chỉnh `u03_cashbook_transactional.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ Quản lý Quỹ Tiền mặt & Ngân hàng hoàn chỉnh `u03_cashbook_transactional.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác nhận trải nghiệm người dùng mượt mà và số liệu cân đối tuyệt đối
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Giữa Chương 2: Kiểm Tra Luồng Khép Kín Nhập Liệu `Main/Subform` → Kiểm Tra `BeforeUpdate` → Hạch Toán `BeginTrans` → Ghi `Audit` → Xuất Chứng Từ PDF
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác nhận trải nghiệm người dùng mượt mà và số liệu cân đối tuyệt đối
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ Quản lý Quỹ Tiền mặt & Ngân hàng hoàn chỉnh `u03_cashbook_transactional.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ Quản lý Quỹ Tiền mặt & Ngân hàng hoàn chỉnh `u03_cashbook_transactional.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day28 #review #beforeupdate_dao_tx_audit #voucher_pdf_generation

---

## Day 29 — Luật Bắt Buộc Số 1 Khi Chạy Đa Người Dùng — Tách `Back-End (_be.accdb Chỉ Chứa Bảng Trên Server LAN)` Và `Front-End (Bản Riêng Trên Ổ C: Của Từng Nhân Viên)` Kèm Mã Tự Nối Đường Dẫn `UNC (\\Server\Share\...)`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu 5 người cùng mở trực tiếp 1 tệp `.accdb` trên ổ mạng chung, tệp chắc chắn sẽ hỏng (`Corrupted`) trong tuần đầu tiên!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Bí Quyết Vàng Tăng Tốc Mở Biểu Mẫu Mạng `LAN` Nhanh Gấp `10 Lần` — Giữ Một Kết Nối Ngầm Thường Trực (`Persistent Connection` Tới `tblDummy 1 Dòng`) Ngăn Windows SMB Tạo/Xóa Tệp Khóa .laccdb Liên Tục! (Chỉ 1 biểu mẫu ẩn giữ mở `Recordset` tới bảng 1 dòng suốt phiên làm việc đã biến ứng dụng mạng LAN chậm ì ạch thành nhan)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kiểm tra kết nối và nối lại toàn bộ `Linked Tables` bằng đường dẫn UNC lúc khởi động `modUncAutoRelinker.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kiểm tra kết nối và nối lại toàn bộ `Linked Tables` bằng đường dẫn UNC lúc khởi động `modUncAutoRelinker.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu 5 người cùng mở trực tiếp 1 tệp `.accdb` trên ổ mạng chung, tệp chắc chắn sẽ hỏng (`Corrupt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Luật Bắt Buộc Số 1 Khi Chạy Đa Người Dùng — Tách `Back-End (_be.accdb Chỉ Chứa Bảng Trên Server LAN)` Và `Front-End (Bản Riêng Trên Ổ C: Của Từng Nhân Viên)` Kèm Mã Tự Nối Đường Dẫn `UNC (\\Server\Share\...)`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu 5 người cùng mở trực tiếp 1 tệp `.accdb` trên ổ mạng chung, tệp chắc chắn sẽ hỏng (`Corrupted`) trong tuần đầu tiên!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kiểm tra kết nối và nối lại toàn bộ `Linked Tables` bằng đường dẫn UNC lúc khởi động `modUncAutoRelinker.bas`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kiểm tra kết nối và nối lại toàn bộ `Linked Tables` bằng đường dẫn UNC lúc khởi động `modUncAutoRelinker.bas`

**Tags:** #off4_access_sql_multiuser_lan #day29 #split_fe_be_architecture #unc_network_relinking

---

## Day 30 — Bí Quyết Vàng Tăng Tốc Mở Biểu Mẫu Mạng `LAN` Nhanh Gấp `10 Lần` — Giữ Một Kết Nối Ngầm Thường Trực (`Persistent Connection` Tới `tblDummy 1 Dòng`) Ngăn Windows SMB Tạo/Xóa Tệp Khóa .laccdb Liên Tục!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ 1 biểu mẫu ẩn giữ mở `Recordset` tới bảng 1 dòng suốt phiên làm việc đã biến ứng dụng mạng LAN chậm ì ạch thành nhanh tức thì như chạy ổ cứng cục bộ!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Luật Bắt Buộc Số 1 Khi Chạy Đa Người Dùng — Tách `Back-End (_be.accdb Chỉ Chứa Bảng Trên Server LAN)` Và `Front-End (Bản Riêng Trên Ổ C: Của Từng Nhân Viên)` Kèm Mã Tự Nối Đường Dẫn `UNC (\\Server\Share\...)`!): Nếu 5 người cùng mở trực tiếp 1 tệp `.accdb` trên ổ mạng chung, tệp chắc chắn sẽ hỏng (`Corrupted`) 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Thuật Toán Sinh Số Chứng Từ Tự Động Theo Tháng (`PXK-202611-0001`) Không Bao Giờ Bị Trùng Số Khi 5 Nhân Viên Bấm Nút 'Lưu Đơn' Đúng Cùng Một Mili-Giây Trên Mạng LAN! (Nếu chỉ dùng `DMax() + 1` ngây thơ, 2 máy cùng đọc ra số `0009` sẽ cùng sinh trùng `0010`! Phải dùng bảng bộ đếm riêng k)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kỹ thuật biểu mẫu ẩn giữ kết nối thường trực và trình đọc danh sách máy trạm từ `.laccdb` `modPersistentLanBoost.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kỹ thuật biểu mẫu ẩn giữ kết nối thường trực và trình đọc danh sách máy trạm từ `.laccdb` `modPersistentLanBoost.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ 1 biểu mẫu ẩn giữ mở `Recordset` tới bảng 1 dòng suốt phiên làm việc đã biến ứng dụng mạng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bí Quyết Vàng Tăng Tốc Mở Biểu Mẫu Mạng `LAN` Nhanh Gấp `10 Lần` — Giữ Một Kết Nối Ngầm Thường Trực (`Persistent Connection` Tới `tblDummy 1 Dòng`) Ngăn Windows SMB Tạo/Xóa Tệp Khóa .laccdb Liên Tục!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ 1 biểu mẫu ẩn giữ mở `Recordset` tới bảng 1 dòng suốt phiên làm việc đã biến ứng dụng mạng LAN chậm ì ạch thành nhanh tức thì như chạy ổ cứng cục bộ!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kỹ thuật biểu mẫu ẩn giữ kết nối thường trực và trình đọc danh sách máy trạm từ `.laccdb` `modPersistentLanBoost.bas`
- Sản phẩm đầu ra tự kiểm chứng: Kỹ thuật biểu mẫu ẩn giữ kết nối thường trực và trình đọc danh sách máy trạm từ `.laccdb` `modPersistentLanBoost.bas`

**Tags:** #off4_access_sql_multiuser_lan #day30 #persistent_connection_lan #smb_laccdb_overhead_fix

---

## Day 31 — Thuật Toán Sinh Số Chứng Từ Tự Động Theo Tháng (`PXK-202611-0001`) Không Bao Giờ Bị Trùng Số Khi 5 Nhân Viên Bấm Nút 'Lưu Đơn' Đúng Cùng Một Mili-Giây Trên Mạng LAN!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu chỉ dùng `DMax() + 1` ngây thơ, 2 máy cùng đọc ra số `0009` sẽ cùng sinh trùng `0010`! Phải dùng bảng bộ đếm riêng khóa dòng `dbDenyWrite` cực ngắn trong tích tắc cấp số!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Luật Bắt Buộc Số 1 Khi Chạy Đa Người Dùng — Tách `Back-End (_be.accdb Chỉ Chứa Bảng Trên Server LAN)` Và `Front-End (Bản Riêng Trên Ổ C: Của Từng Nhân Viên)` Kèm Mã Tự Nối Đường Dẫn `UNC (\\Server\Share\...)`!): Nếu 5 người cùng mở trực tiếp 1 tệp `.accdb` trên ổ mạng chung, tệp chắc chắn sẽ hỏng (`Corrupted`) ; Day 30 (Bí Quyết Vàng Tăng Tốc Mở Biểu Mẫu Mạng `LAN` Nhanh Gấp `10 Lần` — Giữ Một Kết Nối Ngầm Thường Trực (`Persistent Connection` Tới `tblDummy 1 Dòng`) Ngăn Windows SMB Tạo/Xóa Tệp Khóa .laccdb Liên Tục!): Chỉ 1 biểu mẫu ẩn giữ mở `Recordset` tới bảng 1 dòng suốt phiên làm việc đã biến ứng dụng mạng LAN c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Cấu Hình Khóa Mức Bản Ghi (`Open databases by using record-level locking` Thay Vì Khóa Cả Trang `4KB Page Lock`!) & Xử Lý Êm Ái Hộp Thoại Xung Đột Sửa Đồng Thời `Write Conflict (Error 7787 / 3197)` (Ngăn cảnh nhân viên A đang sửa dòng 1 làm khóa lây sang nhân viên B đang sửa dòng 2 nằm chung trang nhớ 4KB)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ cấp số chứng từ tuần tự chống đụng độ đa máy trạm `modSequenceGeneratorLan.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ cấp số chứng từ tuần tự chống đụng độ đa máy trạm `modSequenceGeneratorLan.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu chỉ dùng `DMax() + 1` ngây thơ, 2 máy cùng đọc ra số `0009` sẽ cùng sinh trùng `0010`! Phải
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thuật Toán Sinh Số Chứng Từ Tự Động Theo Tháng (`PXK-202611-0001`) Không Bao Giờ Bị Trùng Số Khi 5 Nhân Viên Bấm Nút 'Lưu Đơn' Đúng Cùng Một Mili-Giây Trên Mạng LAN!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu chỉ dùng `DMax() + 1` ngây thơ, 2 máy cùng đọc ra số `0009` sẽ cùng sinh trùng `0010`! Phải dùng bảng bộ đếm riêng khóa dòng `dbDenyWrite` cực ngắn trong tích tắc cấp số!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ cấp số chứng từ tuần tự chống đụng độ đa máy trạm `modSequenceGeneratorLan.bas`
- Sản phẩm đầu ra tự kiểm chứng: Bộ cấp số chứng từ tuần tự chống đụng độ đa máy trạm `modSequenceGeneratorLan.bas`

**Tags:** #off4_access_sql_multiuser_lan #day31 #concurrent_sequence_number #pessimistic_counter_lock

---

## Day 32 — Cấu Hình Khóa Mức Bản Ghi (`Open databases by using record-level locking` Thay Vì Khóa Cả Trang `4KB Page Lock`!) & Xử Lý Êm Ái Hộp Thoại Xung Đột Sửa Đồng Thời `Write Conflict (Error 7787 / 3197)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngăn cảnh nhân viên A đang sửa dòng 1 làm khóa lây sang nhân viên B đang sửa dòng 2 nằm chung trang nhớ 4KB
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Luật Bắt Buộc Số 1 Khi Chạy Đa Người Dùng — Tách `Back-End (_be.accdb Chỉ Chứa Bảng Trên Server LAN)` Và `Front-End (Bản Riêng Trên Ổ C: Của Từng Nhân Viên)` Kèm Mã Tự Nối Đường Dẫn `UNC (\\Server\Share\...)`!): Nếu 5 người cùng mở trực tiếp 1 tệp `.accdb` trên ổ mạng chung, tệp chắc chắn sẽ hỏng (`Corrupted`) ; Day 30 (Bí Quyết Vàng Tăng Tốc Mở Biểu Mẫu Mạng `LAN` Nhanh Gấp `10 Lần` — Giữ Một Kết Nối Ngầm Thường Trực (`Persistent Connection` Tới `tblDummy 1 Dòng`) Ngăn Windows SMB Tạo/Xóa Tệp Khóa .laccdb Liên Tục!): Chỉ 1 biểu mẫu ẩn giữ mở `Recordset` tới bảng 1 dòng suốt phiên làm việc đã biến ứng dụng mạng LAN c; Day 31 (Thuật Toán Sinh Số Chứng Từ Tự Động Theo Tháng (`PXK-202611-0001`) Không Bao Giờ Bị Trùng Số Khi 5 Nhân Viên Bấm Nút 'Lưu Đơn' Đúng Cùng Một Mili-Giây Trên Mạng LAN!): Nếu chỉ dùng `DMax() + 1` ngây thơ, 2 máy cùng đọc ra số `0009` sẽ cùng sinh trùng `0010`! Phải dùng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Thiết Kế Hệ Thống Đăng Nhập Nội Bộ, Băm Mật Khẩu Có Muối `Salted SHA-256` (Qua `CryptoAPI /BCrypt`, Không Lưu Mật Khẩu Chữ Thường Trong Bảng!) & Phân Quyền Theo Vai Trò `RBAC` (Xem / Thêm / Sửa / Duyệt / Khóa Kỳ)! (Tự động ẩn/khóa nút sửa giá vốn đối với nhân viên bán hàng và chỉ mở nút Khóa kỳ cho Kế toán trưởng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun bắt sự kiện `Form_Error` giải quyết xung đột ghi đồng thời thân thiện cho người dùng `modWriteConflictHandler.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun bắt sự kiện `Form_Error` giải quyết xung đột ghi đồng thời thân thiện cho người dùng `modWriteConflictHandler.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngăn cảnh nhân viên A đang sửa dòng 1 làm khóa lây sang nhân viên B đang sửa dòng 2 nằm chung t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Khóa Mức Bản Ghi (`Open databases by using record-level locking` Thay Vì Khóa Cả Trang `4KB Page Lock`!) & Xử Lý Êm Ái Hộp Thoại Xung Đột Sửa Đồng Thời `Write Conflict (Error 7787 / 3197)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn cảnh nhân viên A đang sửa dòng 1 làm khóa lây sang nhân viên B đang sửa dòng 2 nằm chung trang nhớ 4KB
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun bắt sự kiện `Form_Error` giải quyết xung đột ghi đồng thời thân thiện cho người dùng `modWriteConflictHandler.bas`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun bắt sự kiện `Form_Error` giải quyết xung đột ghi đồng thời thân thiện cho người dùng `modWriteConflictHandler.bas`

**Tags:** #off4_access_sql_multiuser_lan #day32 #record_vs_page_locking #write_conflict_resolution

---

## Day 33 — Thiết Kế Hệ Thống Đăng Nhập Nội Bộ, Băm Mật Khẩu Có Muối `Salted SHA-256` (Qua `CryptoAPI /BCrypt`, Không Lưu Mật Khẩu Chữ Thường Trong Bảng!) & Phân Quyền Theo Vai Trò `RBAC` (Xem / Thêm / Sửa / Duyệt / Khóa Kỳ)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động ẩn/khóa nút sửa giá vốn đối với nhân viên bán hàng và chỉ mở nút Khóa kỳ cho Kế toán trưởng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Luật Bắt Buộc Số 1 Khi Chạy Đa Người Dùng — Tách `Back-End (_be.accdb Chỉ Chứa Bảng Trên Server LAN)` Và `Front-End (Bản Riêng Trên Ổ C: Của Từng Nhân Viên)` Kèm Mã Tự Nối Đường Dẫn `UNC (\\Server\Share\...)`!): Nếu 5 người cùng mở trực tiếp 1 tệp `.accdb` trên ổ mạng chung, tệp chắc chắn sẽ hỏng (`Corrupted`) ; Day 30 (Bí Quyết Vàng Tăng Tốc Mở Biểu Mẫu Mạng `LAN` Nhanh Gấp `10 Lần` — Giữ Một Kết Nối Ngầm Thường Trực (`Persistent Connection` Tới `tblDummy 1 Dòng`) Ngăn Windows SMB Tạo/Xóa Tệp Khóa .laccdb Liên Tục!): Chỉ 1 biểu mẫu ẩn giữ mở `Recordset` tới bảng 1 dòng suốt phiên làm việc đã biến ứng dụng mạng LAN c; Day 31 (Thuật Toán Sinh Số Chứng Từ Tự Động Theo Tháng (`PXK-202611-0001`) Không Bao Giờ Bị Trùng Số Khi 5 Nhân Viên Bấm Nút 'Lưu Đơn' Đúng Cùng Một Mili-Giây Trên Mạng LAN!): Nếu chỉ dùng `DMax() + 1` ngây thơ, 2 máy cùng đọc ra số `0009` sẽ cùng sinh trùng `0010`! Phải dùng; Day 32 (Cấu Hình Khóa Mức Bản Ghi (`Open databases by using record-level locking` Thay Vì Khóa Cả Trang `4KB Page Lock`!) & Xử Lý Êm Ái Hộp Thoại Xung Đột Sửa Đồng Thời `Write Conflict (Error 7787 / 3197)`): Ngăn cảnh nhân viên A đang sửa dòng 1 làm khóa lây sang nhân viên B đang sửa dòng 2 nằm chung trang 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Đóng Gói Bảo Vệ Mã Nguồn Cho Người Dùng Cuối: Biên Dịch Tệp Nhị Phân `.accde` (Ẩn Hoàn Toàn Mã VBA & Thiết Kế Form/Report), Khóa Phím Tắt Giữ `Shift` (`AllowBypassKey = False`), Ẩn Navigation Pane & Tùy Biến `Ribbon XML`! (Lưu ý luôn giữ kỹ tệp gốc `.accdb` của lập trình viên ở kho riêng trước khi xuất `.accde` và chạy mượt trên cả máy cài `)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ quản trị người dùng, băm mật khẩu `SHA-256` và phân quyền màn hình `modRbacSecurity.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ quản trị người dùng, băm mật khẩu `SHA-256` và phân quyền màn hình `modRbacSecurity.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động ẩn/khóa nút sửa giá vốn đối với nhân viên bán hàng và chỉ mở nút Khóa kỳ cho Kế toán tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Hệ Thống Đăng Nhập Nội Bộ, Băm Mật Khẩu Có Muối `Salted SHA-256` (Qua `CryptoAPI /BCrypt`, Không Lưu Mật Khẩu Chữ Thường Trong Bảng!) & Phân Quyền Theo Vai Trò `RBAC` (Xem / Thêm / Sửa / Duyệt / Khóa Kỳ)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động ẩn/khóa nút sửa giá vốn đối với nhân viên bán hàng và chỉ mở nút Khóa kỳ cho Kế toán trưởng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ quản trị người dùng, băm mật khẩu `SHA-256` và phân quyền màn hình `modRbacSecurity.bas`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ quản trị người dùng, băm mật khẩu `SHA-256` và phân quyền màn hình `modRbacSecurity.bas`

**Tags:** #off4_access_sql_multiuser_lan #day33 #salted_sha256_vba_auth #role_based_form_security

---

## Day 34 — Đóng Gói Bảo Vệ Mã Nguồn Cho Người Dùng Cuối: Biên Dịch Tệp Nhị Phân `.accde` (Ẩn Hoàn Toàn Mã VBA & Thiết Kế Form/Report), Khóa Phím Tắt Giữ `Shift` (`AllowBypassKey = False`), Ẩn Navigation Pane & Tùy Biến `Ribbon XML`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu ý luôn giữ kỹ tệp gốc `.accdb` của lập trình viên ở kho riêng trước khi xuất `.accde` và chạy mượt trên cả máy cài `Access Runtime` miễn phí!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 30 (Bí Quyết Vàng Tăng Tốc Mở Biểu Mẫu Mạng `LAN` Nhanh Gấp `10 Lần` — Giữ Một Kết Nối Ngầm Thường Trực (`Persistent Connection` Tới `tblDummy 1 Dòng`) Ngăn Windows SMB Tạo/Xóa Tệp Khóa .laccdb Liên Tục!): Chỉ 1 biểu mẫu ẩn giữ mở `Recordset` tới bảng 1 dòng suốt phiên làm việc đã biến ứng dụng mạng LAN c; Day 31 (Thuật Toán Sinh Số Chứng Từ Tự Động Theo Tháng (`PXK-202611-0001`) Không Bao Giờ Bị Trùng Số Khi 5 Nhân Viên Bấm Nút 'Lưu Đơn' Đúng Cùng Một Mili-Giây Trên Mạng LAN!): Nếu chỉ dùng `DMax() + 1` ngây thơ, 2 máy cùng đọc ra số `0009` sẽ cùng sinh trùng `0010`! Phải dùng; Day 32 (Cấu Hình Khóa Mức Bản Ghi (`Open databases by using record-level locking` Thay Vì Khóa Cả Trang `4KB Page Lock`!) & Xử Lý Êm Ái Hộp Thoại Xung Đột Sửa Đồng Thời `Write Conflict (Error 7787 / 3197)`): Ngăn cảnh nhân viên A đang sửa dòng 1 làm khóa lây sang nhân viên B đang sửa dòng 2 nằm chung trang ; Day 33 (Thiết Kế Hệ Thống Đăng Nhập Nội Bộ, Băm Mật Khẩu Có Muối `Salted SHA-256` (Qua `CryptoAPI /BCrypt`, Không Lưu Mật Khẩu Chữ Thường Trong Bảng!) & Phân Quyền Theo Vai Trò `RBAC` (Xem / Thêm / Sửa / Duyệt / Khóa Kỳ)!): Tự động ẩn/khóa nút sửa giá vốn đối với nhân viên bán hàng và chỉ mở nút Khóa kỳ cho Kế toán trưởng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Chấm Dứt Cảnh Đi Từng Bàn Copy File Mới — Xây Dựng Trình Khởi Chạy Tự Động Cập Nhật Phiên Bản Mới Trên Mạng LAN (`VBScript / Lightweight Launcher`: Kiểm Tra `tblAppVersion`, Tải Bản `.accde` Mới Về `%LOCALAPPDATA%` Rồi Khởi Động)! (Lập trình viên chỉ cần thả bản `.accde` mới lên thư mục phát hành trên Server, sáng hôm sau 30 nhân viên bấm biểu tượng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ tự động đóng gói phát hành bản `.accde` có khóa bảo vệ và thanh Ribbon riêng `modReleaseAccdeBuilder.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ tự động đóng gói phát hành bản `.accde` có khóa bảo vệ và thanh Ribbon riêng `modReleaseAccdeBuilder.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu ý luôn giữ kỹ tệp gốc `.accdb` của lập trình viên ở kho riêng trước khi xuất `.accde` và ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đóng Gói Bảo Vệ Mã Nguồn Cho Người Dùng Cuối: Biên Dịch Tệp Nhị Phân `.accde` (Ẩn Hoàn Toàn Mã VBA & Thiết Kế Form/Report), Khóa Phím Tắt Giữ `Shift` (`AllowBypassKey = False`), Ẩn Navigation Pane & Tùy Biến `Ribbon XML`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu ý luôn giữ kỹ tệp gốc `.accdb` của lập trình viên ở kho riêng trước khi xuất `.accde` và chạy mượt trên cả máy cài `Access Runtime` miễn phí!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ tự động đóng gói phát hành bản `.accde` có khóa bảo vệ và thanh Ribbon riêng `modReleaseAccdeBuilder.bas`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ tự động đóng gói phát hành bản `.accde` có khóa bảo vệ và thanh Ribbon riêng `modReleaseAccdeBuilder.bas`

**Tags:** #off4_access_sql_multiuser_lan #day34 #accde_compiled_deployment #disable_shift_bypass_key

---

## Day 35 — Chấm Dứt Cảnh Đi Từng Bàn Copy File Mới — Xây Dựng Trình Khởi Chạy Tự Động Cập Nhật Phiên Bản Mới Trên Mạng LAN (`VBScript / Lightweight Launcher`: Kiểm Tra `tblAppVersion`, Tải Bản `.accde` Mới Về `%LOCALAPPDATA%` Rồi Khởi Động)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lập trình viên chỉ cần thả bản `.accde` mới lên thư mục phát hành trên Server, sáng hôm sau 30 nhân viên bấm biểu tượng ngoài Desktop tự động nhận bản mới nhất trong 2 giây!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Thuật Toán Sinh Số Chứng Từ Tự Động Theo Tháng (`PXK-202611-0001`) Không Bao Giờ Bị Trùng Số Khi 5 Nhân Viên Bấm Nút 'Lưu Đơn' Đúng Cùng Một Mili-Giây Trên Mạng LAN!): Nếu chỉ dùng `DMax() + 1` ngây thơ, 2 máy cùng đọc ra số `0009` sẽ cùng sinh trùng `0010`! Phải dùng; Day 32 (Cấu Hình Khóa Mức Bản Ghi (`Open databases by using record-level locking` Thay Vì Khóa Cả Trang `4KB Page Lock`!) & Xử Lý Êm Ái Hộp Thoại Xung Đột Sửa Đồng Thời `Write Conflict (Error 7787 / 3197)`): Ngăn cảnh nhân viên A đang sửa dòng 1 làm khóa lây sang nhân viên B đang sửa dòng 2 nằm chung trang ; Day 33 (Thiết Kế Hệ Thống Đăng Nhập Nội Bộ, Băm Mật Khẩu Có Muối `Salted SHA-256` (Qua `CryptoAPI /BCrypt`, Không Lưu Mật Khẩu Chữ Thường Trong Bảng!) & Phân Quyền Theo Vai Trò `RBAC` (Xem / Thêm / Sửa / Duyệt / Khóa Kỳ)!): Tự động ẩn/khóa nút sửa giá vốn đối với nhân viên bán hàng và chỉ mở nút Khóa kỳ cho Kế toán trưởng; Day 34 (Đóng Gói Bảo Vệ Mã Nguồn Cho Người Dùng Cuối: Biên Dịch Tệp Nhị Phân `.accde` (Ẩn Hoàn Toàn Mã VBA & Thiết Kế Form/Report), Khóa Phím Tắt Giữ `Shift` (`AllowBypassKey = False`), Ẩn Navigation Pane & Tùy Biến `Ribbon XML`!): Lưu ý luôn giữ kỹ tệp gốc `.accdb` của lập trình viên ở kho riêng trước khi xuất `.accde` và chạy mư
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Cơ Chế 'Thông Báo & Tự Động Đóng Ứng Dụng Từ Xa Sau 5 Phút (`Graceful Admin Kick-Out`)' Khi Quản Trị Viên Cần Bảo Trì Nén Cơ Sở Dữ Liệu Mà Có Nhân Viên Quên Tắt Máy Đi Ăn Trưa! (Biểu mẫu ẩn kiểm tra cờ `tblMaintenanceMode` mỗi 60 giây: hiện đồng hồ đếm ngược lịch sự, lưu an toàn trạng thái đang dở)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ trình khởi chạy tự cập nhật phiên bản máy trạm không cần quyền Admin `lan_auto_updater_kit/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ trình khởi chạy tự cập nhật phiên bản máy trạm không cần quyền Admin `lan_auto_updater_kit/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lập trình viên chỉ cần thả bản `.accde` mới lên thư mục phát hành trên Server, sáng hôm sau 30
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chấm Dứt Cảnh Đi Từng Bàn Copy File Mới — Xây Dựng Trình Khởi Chạy Tự Động Cập Nhật Phiên Bản Mới Trên Mạng LAN (`VBScript / Lightweight Launcher`: Kiểm Tra `tblAppVersion`, Tải Bản `.accde` Mới Về `%LOCALAPPDATA%` Rồi Khởi Động)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lập trình viên chỉ cần thả bản `.accde` mới lên thư mục phát hành trên Server, sáng hôm sau 30 nhân viên bấm biểu tượng ngoài Desktop tự động nhận bản mới nhất trong 2 giây!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ trình khởi chạy tự cập nhật phiên bản máy trạm không cần quyền Admin `lan_auto_updater_kit/`
- Sản phẩm đầu ra tự kiểm chứng: Bộ trình khởi chạy tự cập nhật phiên bản máy trạm không cần quyền Admin `lan_auto_updater_kit/`

**Tags:** #off4_access_sql_multiuser_lan #day35 #zero_touch_lan_updater #localappdata_fe_deployment

---

## Day 36 — Cơ Chế 'Thông Báo & Tự Động Đóng Ứng Dụng Từ Xa Sau 5 Phút (`Graceful Admin Kick-Out`)' Khi Quản Trị Viên Cần Bảo Trì Nén Cơ Sở Dữ Liệu Mà Có Nhân Viên Quên Tắt Máy Đi Ăn Trưa!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biểu mẫu ẩn kiểm tra cờ `tblMaintenanceMode` mỗi 60 giây: hiện đồng hồ đếm ngược lịch sự, lưu an toàn trạng thái đang dở rồi tự `Application.Quit` giải phóng khóa `.laccdb`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Cấu Hình Khóa Mức Bản Ghi (`Open databases by using record-level locking` Thay Vì Khóa Cả Trang `4KB Page Lock`!) & Xử Lý Êm Ái Hộp Thoại Xung Đột Sửa Đồng Thời `Write Conflict (Error 7787 / 3197)`): Ngăn cảnh nhân viên A đang sửa dòng 1 làm khóa lây sang nhân viên B đang sửa dòng 2 nằm chung trang ; Day 33 (Thiết Kế Hệ Thống Đăng Nhập Nội Bộ, Băm Mật Khẩu Có Muối `Salted SHA-256` (Qua `CryptoAPI /BCrypt`, Không Lưu Mật Khẩu Chữ Thường Trong Bảng!) & Phân Quyền Theo Vai Trò `RBAC` (Xem / Thêm / Sửa / Duyệt / Khóa Kỳ)!): Tự động ẩn/khóa nút sửa giá vốn đối với nhân viên bán hàng và chỉ mở nút Khóa kỳ cho Kế toán trưởng; Day 34 (Đóng Gói Bảo Vệ Mã Nguồn Cho Người Dùng Cuối: Biên Dịch Tệp Nhị Phân `.accde` (Ẩn Hoàn Toàn Mã VBA & Thiết Kế Form/Report), Khóa Phím Tắt Giữ `Shift` (`AllowBypassKey = False`), Ẩn Navigation Pane & Tùy Biến `Ribbon XML`!): Lưu ý luôn giữ kỹ tệp gốc `.accdb` của lập trình viên ở kho riêng trước khi xuất `.accde` và chạy mư; Day 35 (Chấm Dứt Cảnh Đi Từng Bàn Copy File Mới — Xây Dựng Trình Khởi Chạy Tự Động Cập Nhật Phiên Bản Mới Trên Mạng LAN (`VBScript / Lightweight Launcher`: Kiểm Tra `tblAppVersion`, Tải Bản `.accde` Mới Về `%LOCALAPPDATA%` Rồi Khởi Động)!): Lập trình viên chỉ cần thả bản `.accde` mới lên thư mục phát hành trên Server, sáng hôm sau 30 nhân 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Phòng Chống Hỏng Tệp `Back-End` Tuyệt Đối: Tại Sao Cấm Tuyệt Đối Chạy Access Đa Người Dùng Qua `Wi-Fi Yếu` Hoặc Trong Thư Mục Đang Đồng Bộ `OneDrive / Google Drive / Dropbox`! + Kịch Bản Sao Lưu Xoay Vòng & `CompactDatabase` Đêm! (Nếu nhân viên kết nối qua Wi-Fi chập chờn rớt gói SMB giữa lúc đang ghi trang chỉ mục sẽ gây lỗi hỏng tệp — quy chuẩn tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun hẹn giờ đóng ứng dụng từ xa phục vụ bảo trì mạng LAN `modRemoteMaintenanceShutdown.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun hẹn giờ đóng ứng dụng từ xa phục vụ bảo trì mạng LAN `modRemoteMaintenanceShutdown.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biểu mẫu ẩn kiểm tra cờ `tblMaintenanceMode` mỗi 60 giây: hiện đồng hồ đếm ngược lịch sự, lưu a
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cơ Chế 'Thông Báo & Tự Động Đóng Ứng Dụng Từ Xa Sau 5 Phút (`Graceful Admin Kick-Out`)' Khi Quản Trị Viên Cần Bảo Trì Nén Cơ Sở Dữ Liệu Mà Có Nhân Viên Quên Tắt Máy Đi Ăn Trưa!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biểu mẫu ẩn kiểm tra cờ `tblMaintenanceMode` mỗi 60 giây: hiện đồng hồ đếm ngược lịch sự, lưu an toàn trạng thái đang dở rồi tự `Application.Quit` giải phóng khóa `.laccdb`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun hẹn giờ đóng ứng dụng từ xa phục vụ bảo trì mạng LAN `modRemoteMaintenanceShutdown.bas`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun hẹn giờ đóng ứng dụng từ xa phục vụ bảo trì mạng LAN `modRemoteMaintenanceShutdown.bas`

**Tags:** #off4_access_sql_multiuser_lan #day36 #graceful_client_kickout #unattended_lan_maintenance

---

## Day 37 — Phòng Chống Hỏng Tệp `Back-End` Tuyệt Đối: Tại Sao Cấm Tuyệt Đối Chạy Access Đa Người Dùng Qua `Wi-Fi Yếu` Hoặc Trong Thư Mục Đang Đồng Bộ `OneDrive / Google Drive / Dropbox`! + Kịch Bản Sao Lưu Xoay Vòng & `CompactDatabase` Đêm!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu nhân viên kết nối qua Wi-Fi chập chờn rớt gói SMB giữa lúc đang ghi trang chỉ mục sẽ gây lỗi hỏng tệp — quy chuẩn triển khai mạng dây Ethernet / Remote Desktop!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Thiết Kế Hệ Thống Đăng Nhập Nội Bộ, Băm Mật Khẩu Có Muối `Salted SHA-256` (Qua `CryptoAPI /BCrypt`, Không Lưu Mật Khẩu Chữ Thường Trong Bảng!) & Phân Quyền Theo Vai Trò `RBAC` (Xem / Thêm / Sửa / Duyệt / Khóa Kỳ)!): Tự động ẩn/khóa nút sửa giá vốn đối với nhân viên bán hàng và chỉ mở nút Khóa kỳ cho Kế toán trưởng; Day 34 (Đóng Gói Bảo Vệ Mã Nguồn Cho Người Dùng Cuối: Biên Dịch Tệp Nhị Phân `.accde` (Ẩn Hoàn Toàn Mã VBA & Thiết Kế Form/Report), Khóa Phím Tắt Giữ `Shift` (`AllowBypassKey = False`), Ẩn Navigation Pane & Tùy Biến `Ribbon XML`!): Lưu ý luôn giữ kỹ tệp gốc `.accdb` của lập trình viên ở kho riêng trước khi xuất `.accde` và chạy mư; Day 35 (Chấm Dứt Cảnh Đi Từng Bàn Copy File Mới — Xây Dựng Trình Khởi Chạy Tự Động Cập Nhật Phiên Bản Mới Trên Mạng LAN (`VBScript / Lightweight Launcher`: Kiểm Tra `tblAppVersion`, Tải Bản `.accde` Mới Về `%LOCALAPPDATA%` Rồi Khởi Động)!): Lập trình viên chỉ cần thả bản `.accde` mới lên thư mục phát hành trên Server, sáng hôm sau 30 nhân ; Day 36 (Cơ Chế 'Thông Báo & Tự Động Đóng Ứng Dụng Từ Xa Sau 5 Phút (`Graceful Admin Kick-Out`)' Khi Quản Trị Viên Cần Bảo Trì Nén Cơ Sở Dữ Liệu Mà Có Nhân Viên Quên Tắt Máy Đi Ăn Trưa!): Biểu mẫu ẩn kiểm tra cờ `tblMaintenanceMode` mỗi 60 giây: hiện đồng hồ đếm ngược lịch sự, lưu an toà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Kết Nối `Excel Power Query / PivotTable` Đọc Trực Tiếp Từ `Access Back-End` Ở Chế Độ Chỉ Đọc Không Tranh Chấp Khóa (`Mode=Read` / `Share Deny None`): Ban Giám Đốc Xem Báo Cáo Mà Không Gây Khóa Nhân Viên Nhập Liệu! (Nếu mở kết nối mặc định sai chế độ, một người mở file Excel báo cáo vô tình khóa độc quyền cả tệp `_be.accdb` khiến cả p)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tiện ích sao lưu kiểm tra rảnh khóa `.laccdb`, nén kiểm tra lỗi và giữ 30 bản sao lưu theo ngày `modSafeBackupCompact.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tiện ích sao lưu kiểm tra rảnh khóa `.laccdb`, nén kiểm tra lỗi và giữ 30 bản sao lưu theo ngày `modSafeBackupCompact.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu nhân viên kết nối qua Wi-Fi chập chờn rớt gói SMB giữa lúc đang ghi trang chỉ mục sẽ gây lỗ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Chống Hỏng Tệp `Back-End` Tuyệt Đối: Tại Sao Cấm Tuyệt Đối Chạy Access Đa Người Dùng Qua `Wi-Fi Yếu` Hoặc Trong Thư Mục Đang Đồng Bộ `OneDrive / Google Drive / Dropbox`! + Kịch Bản Sao Lưu Xoay Vòng & `CompactDatabase` Đêm!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu nhân viên kết nối qua Wi-Fi chập chờn rớt gói SMB giữa lúc đang ghi trang chỉ mục sẽ gây lỗi hỏng tệp — quy chuẩn triển khai mạng dây Ethernet / Remote Desktop!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tiện ích sao lưu kiểm tra rảnh khóa `.laccdb`, nén kiểm tra lỗi và giữ 30 bản sao lưu theo ngày `modSafeBackupCompact.bas`
- Sản phẩm đầu ra tự kiểm chứng: Tiện ích sao lưu kiểm tra rảnh khóa `.laccdb`, nén kiểm tra lỗi và giữ 30 bản sao lưu theo ngày `modSafeBackupCompact.bas`

**Tags:** #off4_access_sql_multiuser_lan #day37 #ban_wifi_cloudsync_lan_be #automated_nightly_compact

---

## Day 38 — Kết Nối `Excel Power Query / PivotTable` Đọc Trực Tiếp Từ `Access Back-End` Ở Chế Độ Chỉ Đọc Không Tranh Chấp Khóa (`Mode=Read` / `Share Deny None`): Ban Giám Đốc Xem Báo Cáo Mà Không Gây Khóa Nhân Viên Nhập Liệu!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu mở kết nối mặc định sai chế độ, một người mở file Excel báo cáo vô tình khóa độc quyền cả tệp `_be.accdb` khiến cả phòng không vào được!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Đóng Gói Bảo Vệ Mã Nguồn Cho Người Dùng Cuối: Biên Dịch Tệp Nhị Phân `.accde` (Ẩn Hoàn Toàn Mã VBA & Thiết Kế Form/Report), Khóa Phím Tắt Giữ `Shift` (`AllowBypassKey = False`), Ẩn Navigation Pane & Tùy Biến `Ribbon XML`!): Lưu ý luôn giữ kỹ tệp gốc `.accdb` của lập trình viên ở kho riêng trước khi xuất `.accde` và chạy mư; Day 35 (Chấm Dứt Cảnh Đi Từng Bàn Copy File Mới — Xây Dựng Trình Khởi Chạy Tự Động Cập Nhật Phiên Bản Mới Trên Mạng LAN (`VBScript / Lightweight Launcher`: Kiểm Tra `tblAppVersion`, Tải Bản `.accde` Mới Về `%LOCALAPPDATA%` Rồi Khởi Động)!): Lập trình viên chỉ cần thả bản `.accde` mới lên thư mục phát hành trên Server, sáng hôm sau 30 nhân ; Day 36 (Cơ Chế 'Thông Báo & Tự Động Đóng Ứng Dụng Từ Xa Sau 5 Phút (`Graceful Admin Kick-Out`)' Khi Quản Trị Viên Cần Bảo Trì Nén Cơ Sở Dữ Liệu Mà Có Nhân Viên Quên Tắt Máy Đi Ăn Trưa!): Biểu mẫu ẩn kiểm tra cờ `tblMaintenanceMode` mỗi 60 giây: hiện đồng hồ đếm ngược lịch sự, lưu an toà; Day 37 (Phòng Chống Hỏng Tệp `Back-End` Tuyệt Đối: Tại Sao Cấm Tuyệt Đối Chạy Access Đa Người Dùng Qua `Wi-Fi Yếu` Hoặc Trong Thư Mục Đang Đồng Bộ `OneDrive / Google Drive / Dropbox`! + Kịch Bản Sao Lưu Xoay Vòng & `CompactDatabase` Đêm!): Nếu nhân viên kết nối qua Wi-Fi chập chờn rớt gói SMB giữa lúc đang ghi trang chỉ mục sẽ gây lỗi hỏn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Quy Trình Nhập Lô Hàng Nghìn Dòng Bảng Giá / Kiểm Kê Từ `Excel` Vào `Access` Qua 'Bảng Đệm Cách Ly (`tblStaging_Import`)' Để Kiểm Tra Sạch Lỗi 100% Trước Khi Đẩy Vào Bảng Chính Thức! (Không bao giờ `DoCmd.TransferSpreadsheet` đổ thẳng dữ liệu thô người dùng gõ tay vào bảng danh mục/chứng từ gốc!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chuỗi kết nối `OLEDB Mode=Read` an toàn cho bảng điều khiển quản trị Excel đọc từ Access `live_readonly_bi_connector.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chuỗi kết nối `OLEDB Mode=Read` an toàn cho bảng điều khiển quản trị Excel đọc từ Access `live_readonly_bi_connector.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu mở kết nối mặc định sai chế độ, một người mở file Excel báo cáo vô tình khóa độc quyền cả t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Nối `Excel Power Query / PivotTable` Đọc Trực Tiếp Từ `Access Back-End` Ở Chế Độ Chỉ Đọc Không Tranh Chấp Khóa (`Mode=Read` / `Share Deny None`): Ban Giám Đốc Xem Báo Cáo Mà Không Gây Khóa Nhân Viên Nhập Liệu!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu mở kết nối mặc định sai chế độ, một người mở file Excel báo cáo vô tình khóa độc quyền cả tệp `_be.accdb` khiến cả phòng không vào được!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chuỗi kết nối `OLEDB Mode=Read` an toàn cho bảng điều khiển quản trị Excel đọc từ Access `live_readonly_bi_connector.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Chuỗi kết nối `OLEDB Mode=Read` an toàn cho bảng điều khiển quản trị Excel đọc từ Access `live_readonly_bi_connector.xlsx`

**Tags:** #off4_access_sql_multiuser_lan #day38 #oledb_readonly_share_mode #excel_bi_over_access_be

---

## Day 39 — Quy Trình Nhập Lô Hàng Nghìn Dòng Bảng Giá / Kiểm Kê Từ `Excel` Vào `Access` Qua 'Bảng Đệm Cách Ly (`tblStaging_Import`)' Để Kiểm Tra Sạch Lỗi 100% Trước Khi Đẩy Vào Bảng Chính Thức!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không bao giờ `DoCmd.TransferSpreadsheet` đổ thẳng dữ liệu thô người dùng gõ tay vào bảng danh mục/chứng từ gốc!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Chấm Dứt Cảnh Đi Từng Bàn Copy File Mới — Xây Dựng Trình Khởi Chạy Tự Động Cập Nhật Phiên Bản Mới Trên Mạng LAN (`VBScript / Lightweight Launcher`: Kiểm Tra `tblAppVersion`, Tải Bản `.accde` Mới Về `%LOCALAPPDATA%` Rồi Khởi Động)!): Lập trình viên chỉ cần thả bản `.accde` mới lên thư mục phát hành trên Server, sáng hôm sau 30 nhân ; Day 36 (Cơ Chế 'Thông Báo & Tự Động Đóng Ứng Dụng Từ Xa Sau 5 Phút (`Graceful Admin Kick-Out`)' Khi Quản Trị Viên Cần Bảo Trì Nén Cơ Sở Dữ Liệu Mà Có Nhân Viên Quên Tắt Máy Đi Ăn Trưa!): Biểu mẫu ẩn kiểm tra cờ `tblMaintenanceMode` mỗi 60 giây: hiện đồng hồ đếm ngược lịch sự, lưu an toà; Day 37 (Phòng Chống Hỏng Tệp `Back-End` Tuyệt Đối: Tại Sao Cấm Tuyệt Đối Chạy Access Đa Người Dùng Qua `Wi-Fi Yếu` Hoặc Trong Thư Mục Đang Đồng Bộ `OneDrive / Google Drive / Dropbox`! + Kịch Bản Sao Lưu Xoay Vòng & `CompactDatabase` Đêm!): Nếu nhân viên kết nối qua Wi-Fi chập chờn rớt gói SMB giữa lúc đang ghi trang chỉ mục sẽ gây lỗi hỏn; Day 38 (Kết Nối `Excel Power Query / PivotTable` Đọc Trực Tiếp Từ `Access Back-End` Ở Chế Độ Chỉ Đọc Không Tranh Chấp Khóa (`Mode=Read` / `Share Deny None`): Ban Giám Đốc Xem Báo Cáo Mà Không Gây Khóa Nhân Viên Nhập Liệu!): Nếu mở kết nối mặc định sai chế độ, một người mở file Excel báo cáo vô tình khóa độc quyền cả tệp `_
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt 18 Tiêu Chuẩn Kiến Trúc `Access Mạng LAN Đa Người Dùng` (`3NF + DAO BeginTrans + Persistent .laccdb + Bộ Đếm Không Trùng + RBAC + Auto-Updater`) (Sẵn sàng xây dựng trọn gói Hệ thống Quản lý Mua – Bán – Kho – Công nợ Mạng LAN `TradeWarehouse Pro` trong 10 ngày Capsto)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình hướng dẫn nhập Excel qua bảng tạm kèm báo cáo dòng lỗi chi tiết `frm_StagingExcelImporter.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình hướng dẫn nhập Excel qua bảng tạm kèm báo cáo dòng lỗi chi tiết `frm_StagingExcelImporter.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không bao giờ `DoCmd.TransferSpreadsheet` đổ thẳng dữ liệu thô người dùng gõ tay vào bảng danh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Trình Nhập Lô Hàng Nghìn Dòng Bảng Giá / Kiểm Kê Từ `Excel` Vào `Access` Qua 'Bảng Đệm Cách Ly (`tblStaging_Import`)' Để Kiểm Tra Sạch Lỗi 100% Trước Khi Đẩy Vào Bảng Chính Thức!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không bao giờ `DoCmd.TransferSpreadsheet` đổ thẳng dữ liệu thô người dùng gõ tay vào bảng danh mục/chứng từ gốc!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình hướng dẫn nhập Excel qua bảng tạm kèm báo cáo dòng lỗi chi tiết `frm_StagingExcelImporter.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Trình hướng dẫn nhập Excel qua bảng tạm kèm báo cáo dòng lỗi chi tiết `frm_StagingExcelImporter.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day39 #staging_table_validation #safe_excel_bulk_import

---

## Day 40 — Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt 18 Tiêu Chuẩn Kiến Trúc `Access Mạng LAN Đa Người Dùng` (`3NF + DAO BeginTrans + Persistent .laccdb + Bộ Đếm Không Trùng + RBAC + Auto-Updater`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sẵn sàng xây dựng trọn gói Hệ thống Quản lý Mua – Bán – Kho – Công nợ Mạng LAN `TradeWarehouse Pro` trong 10 ngày Capstone
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Cơ Chế 'Thông Báo & Tự Động Đóng Ứng Dụng Từ Xa Sau 5 Phút (`Graceful Admin Kick-Out`)' Khi Quản Trị Viên Cần Bảo Trì Nén Cơ Sở Dữ Liệu Mà Có Nhân Viên Quên Tắt Máy Đi Ăn Trưa!): Biểu mẫu ẩn kiểm tra cờ `tblMaintenanceMode` mỗi 60 giây: hiện đồng hồ đếm ngược lịch sự, lưu an toà; Day 37 (Phòng Chống Hỏng Tệp `Back-End` Tuyệt Đối: Tại Sao Cấm Tuyệt Đối Chạy Access Đa Người Dùng Qua `Wi-Fi Yếu` Hoặc Trong Thư Mục Đang Đồng Bộ `OneDrive / Google Drive / Dropbox`! + Kịch Bản Sao Lưu Xoay Vòng & `CompactDatabase` Đêm!): Nếu nhân viên kết nối qua Wi-Fi chập chờn rớt gói SMB giữa lúc đang ghi trang chỉ mục sẽ gây lỗi hỏn; Day 38 (Kết Nối `Excel Power Query / PivotTable` Đọc Trực Tiếp Từ `Access Back-End` Ở Chế Độ Chỉ Đọc Không Tranh Chấp Khóa (`Mode=Read` / `Share Deny None`): Ban Giám Đốc Xem Báo Cáo Mà Không Gây Khóa Nhân Viên Nhập Liệu!): Nếu mở kết nối mặc định sai chế độ, một người mở file Excel báo cáo vô tình khóa độc quyền cả tệp `_; Day 39 (Quy Trình Nhập Lô Hàng Nghìn Dòng Bảng Giá / Kiểm Kê Từ `Excel` Vào `Access` Qua 'Bảng Đệm Cách Ly (`tblStaging_Import`)' Để Kiểm Tra Sạch Lỗi 100% Trước Khi Đẩy Vào Bảng Chính Thức!): Không bao giờ `DoCmd.TransferSpreadsheet` đổ thẳng dữ liệu thô người dùng gõ tay vào bảng danh mục/c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Capstone Khóa 4 (Ngày 1/10): Xây Dựng `TradeWarehouse_be.accdb` Chuẩn `3NF` Gồm 14 Bảng (Danh Mục, Kho, Bảng Giá, Đơn Mua/Bán, Xuất Nhập, Thu Chi, Bộ Đếm Số Phiếu, Người Dùng, Audit, Bảo Trì) (Thiết lập đầy đủ khóa ngoại, chỉ mục kết hợp tối ưu và kiểu `Currency` chính xác theo chuẩn TT200 2025–2026)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản đặc tả kiến trúc và phân quyền hệ thống `TradeWarehouse Pro` `tradewarehouse_lan_spec.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản đặc tả kiến trúc và phân quyền hệ thống `TradeWarehouse Pro` `tradewarehouse_lan_spec.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sẵn sàng xây dựng trọn gói Hệ thống Quản lý Mua – Bán – Kho – Công nợ Mạng LAN `TradeWarehouse
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt 18 Tiêu Chuẩn Kiến Trúc `Access Mạng LAN Đa Người Dùng` (`3NF + DAO BeginTrans + Persistent .laccdb + Bộ Đếm Không Trùng + RBAC + Auto-Updater`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sẵn sàng xây dựng trọn gói Hệ thống Quản lý Mua – Bán – Kho – Công nợ Mạng LAN `TradeWarehouse Pro` trong 10 ngày Capstone
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản đặc tả kiến trúc và phân quyền hệ thống `TradeWarehouse Pro` `tradewarehouse_lan_spec.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản đặc tả kiến trúc và phân quyền hệ thống `TradeWarehouse Pro` `tradewarehouse_lan_spec.md`

**Tags:** #off4_access_sql_multiuser_lan #day40 #review #enterprise_access_lan_gate #tradewarehouse_blueprint

---

## Day 41 — Capstone Khóa 4 (Ngày 1/10): Xây Dựng `TradeWarehouse_be.accdb` Chuẩn `3NF` Gồm 14 Bảng (Danh Mục, Kho, Bảng Giá, Đơn Mua/Bán, Xuất Nhập, Thu Chi, Bộ Đếm Số Phiếu, Người Dùng, Audit, Bảo Trì)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập đầy đủ khóa ngoại, chỉ mục kết hợp tối ưu và kiểu `Currency` chính xác theo chuẩn TT200 2025–2026
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Phòng Chống Hỏng Tệp `Back-End` Tuyệt Đối: Tại Sao Cấm Tuyệt Đối Chạy Access Đa Người Dùng Qua `Wi-Fi Yếu` Hoặc Trong Thư Mục Đang Đồng Bộ `OneDrive / Google Drive / Dropbox`! + Kịch Bản Sao Lưu Xoay Vòng & `CompactDatabase` Đêm!): Nếu nhân viên kết nối qua Wi-Fi chập chờn rớt gói SMB giữa lúc đang ghi trang chỉ mục sẽ gây lỗi hỏn; Day 38 (Kết Nối `Excel Power Query / PivotTable` Đọc Trực Tiếp Từ `Access Back-End` Ở Chế Độ Chỉ Đọc Không Tranh Chấp Khóa (`Mode=Read` / `Share Deny None`): Ban Giám Đốc Xem Báo Cáo Mà Không Gây Khóa Nhân Viên Nhập Liệu!): Nếu mở kết nối mặc định sai chế độ, một người mở file Excel báo cáo vô tình khóa độc quyền cả tệp `_; Day 39 (Quy Trình Nhập Lô Hàng Nghìn Dòng Bảng Giá / Kiểm Kê Từ `Excel` Vào `Access` Qua 'Bảng Đệm Cách Ly (`tblStaging_Import`)' Để Kiểm Tra Sạch Lỗi 100% Trước Khi Đẩy Vào Bảng Chính Thức!): Không bao giờ `DoCmd.TransferSpreadsheet` đổ thẳng dữ liệu thô người dùng gõ tay vào bảng danh mục/c; Day 40 (Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt 18 Tiêu Chuẩn Kiến Trúc `Access Mạng LAN Đa Người Dùng` (`3NF + DAO BeginTrans + Persistent .laccdb + Bộ Đếm Không Trùng + RBAC + Auto-Updater`)): Sẵn sàng xây dựng trọn gói Hệ thống Quản lý Mua – Bán – Kho – Công nợ Mạng LAN `TradeWarehouse Pro` 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Capstone Khóa 4 (Ngày 2/10): Dựng Khung `Front-End` — Tự Nối Đường Dẫn `UNC`, Giữ Kết Nối Thường Trực `.laccdb`, Đăng Nhập Băm `SHA-256`, Phân Quyền RBAC & Đóng Từ Xa Bảo Trì (Khởi động và mở màn hình chính dưới 1 giây trên mạng nội bộ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cơ sở dữ liệu hậu phương `TradeWarehouse_be.accdb` hoàn chỉnh
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cơ sở dữ liệu hậu phương `TradeWarehouse_be.accdb` hoàn chỉnh; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập đầy đủ khóa ngoại, chỉ mục kết hợp tối ưu và kiểu `Currency` chính xác theo chuẩn TT2
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 1/10): Xây Dựng `TradeWarehouse_be.accdb` Chuẩn `3NF` Gồm 14 Bảng (Danh Mục, Kho, Bảng Giá, Đơn Mua/Bán, Xuất Nhập, Thu Chi, Bộ Đếm Số Phiếu, Người Dùng, Audit, Bảo Trì)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập đầy đủ khóa ngoại, chỉ mục kết hợp tối ưu và kiểu `Currency` chính xác theo chuẩn TT200 2025–2026
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cơ sở dữ liệu hậu phương `TradeWarehouse_be.accdb` hoàn chỉnh
- Sản phẩm đầu ra tự kiểm chứng: Cơ sở dữ liệu hậu phương `TradeWarehouse_be.accdb` hoàn chỉnh

**Tags:** #off4_access_sql_multiuser_lan #day41 #capstone #tradewarehouse_3nf_be

---

## Day 42 — Capstone Khóa 4 (Ngày 2/10): Dựng Khung `Front-End` — Tự Nối Đường Dẫn `UNC`, Giữ Kết Nối Thường Trực `.laccdb`, Đăng Nhập Băm `SHA-256`, Phân Quyền RBAC & Đóng Từ Xa Bảo Trì
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khởi động và mở màn hình chính dưới 1 giây trên mạng nội bộ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Kết Nối `Excel Power Query / PivotTable` Đọc Trực Tiếp Từ `Access Back-End` Ở Chế Độ Chỉ Đọc Không Tranh Chấp Khóa (`Mode=Read` / `Share Deny None`): Ban Giám Đốc Xem Báo Cáo Mà Không Gây Khóa Nhân Viên Nhập Liệu!): Nếu mở kết nối mặc định sai chế độ, một người mở file Excel báo cáo vô tình khóa độc quyền cả tệp `_; Day 39 (Quy Trình Nhập Lô Hàng Nghìn Dòng Bảng Giá / Kiểm Kê Từ `Excel` Vào `Access` Qua 'Bảng Đệm Cách Ly (`tblStaging_Import`)' Để Kiểm Tra Sạch Lỗi 100% Trước Khi Đẩy Vào Bảng Chính Thức!): Không bao giờ `DoCmd.TransferSpreadsheet` đổ thẳng dữ liệu thô người dùng gõ tay vào bảng danh mục/c; Day 40 (Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt 18 Tiêu Chuẩn Kiến Trúc `Access Mạng LAN Đa Người Dùng` (`3NF + DAO BeginTrans + Persistent .laccdb + Bộ Đếm Không Trùng + RBAC + Auto-Updater`)): Sẵn sàng xây dựng trọn gói Hệ thống Quản lý Mua – Bán – Kho – Công nợ Mạng LAN `TradeWarehouse Pro` ; Day 41 (Capstone Khóa 4 (Ngày 1/10): Xây Dựng `TradeWarehouse_be.accdb` Chuẩn `3NF` Gồm 14 Bảng (Danh Mục, Kho, Bảng Giá, Đơn Mua/Bán, Xuất Nhập, Thu Chi, Bộ Đếm Số Phiếu, Người Dùng, Audit, Bảo Trì)): Thiết lập đầy đủ khóa ngoại, chỉ mục kết hợp tối ưu và kiểu `Currency` chính xác theo chuẩn TT200 20
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Capstone Khóa 4 (Ngày 3/10): Phân Hệ Quản Lý Danh Mục Vật Tư – Khách Hàng – Nhà Cung Cấp – Kho Bãi Kèm Công Cụ Nhập Lô Bảng Giá Từ Excel Qua Bảng Tạm Kiểm Lỗi (Tích hợp khóa mềm `IsActive` bảo toàn lịch sử giao dịch cũ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung ứng dụng nền tảng và bảo mật trong `TradeWarehouse_fe.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung ứng dụng nền tảng và bảo mật trong `TradeWarehouse_fe.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khởi động và mở màn hình chính dưới 1 giây trên mạng nội bộ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 2/10): Dựng Khung `Front-End` — Tự Nối Đường Dẫn `UNC`, Giữ Kết Nối Thường Trực `.laccdb`, Đăng Nhập Băm `SHA-256`, Phân Quyền RBAC & Đóng Từ Xa Bảo Trì
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi động và mở màn hình chính dưới 1 giây trên mạng nội bộ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung ứng dụng nền tảng và bảo mật trong `TradeWarehouse_fe.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Khung ứng dụng nền tảng và bảo mật trong `TradeWarehouse_fe.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day42 #capstone #lan_shell_rbac_persistent

---

## Day 43 — Capstone Khóa 4 (Ngày 3/10): Phân Hệ Quản Lý Danh Mục Vật Tư – Khách Hàng – Nhà Cung Cấp – Kho Bãi Kèm Công Cụ Nhập Lô Bảng Giá Từ Excel Qua Bảng Tạm Kiểm Lỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tích hợp khóa mềm `IsActive` bảo toàn lịch sử giao dịch cũ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Quy Trình Nhập Lô Hàng Nghìn Dòng Bảng Giá / Kiểm Kê Từ `Excel` Vào `Access` Qua 'Bảng Đệm Cách Ly (`tblStaging_Import`)' Để Kiểm Tra Sạch Lỗi 100% Trước Khi Đẩy Vào Bảng Chính Thức!): Không bao giờ `DoCmd.TransferSpreadsheet` đổ thẳng dữ liệu thô người dùng gõ tay vào bảng danh mục/c; Day 40 (Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt 18 Tiêu Chuẩn Kiến Trúc `Access Mạng LAN Đa Người Dùng` (`3NF + DAO BeginTrans + Persistent .laccdb + Bộ Đếm Không Trùng + RBAC + Auto-Updater`)): Sẵn sàng xây dựng trọn gói Hệ thống Quản lý Mua – Bán – Kho – Công nợ Mạng LAN `TradeWarehouse Pro` ; Day 41 (Capstone Khóa 4 (Ngày 1/10): Xây Dựng `TradeWarehouse_be.accdb` Chuẩn `3NF` Gồm 14 Bảng (Danh Mục, Kho, Bảng Giá, Đơn Mua/Bán, Xuất Nhập, Thu Chi, Bộ Đếm Số Phiếu, Người Dùng, Audit, Bảo Trì)): Thiết lập đầy đủ khóa ngoại, chỉ mục kết hợp tối ưu và kiểu `Currency` chính xác theo chuẩn TT200 20; Day 42 (Capstone Khóa 4 (Ngày 2/10): Dựng Khung `Front-End` — Tự Nối Đường Dẫn `UNC`, Giữ Kết Nối Thường Trực `.laccdb`, Đăng Nhập Băm `SHA-256`, Phân Quyền RBAC & Đóng Từ Xa Bảo Trì): Khởi động và mở màn hình chính dưới 1 giây trên mạng nội bộ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Capstone Khóa 4 (Ngày 4/10): Phân Hệ Mua Hàng & Nhập Kho 2 Tầng (`Main/Subform`), Cấp Số Phiếu Không Trùng Đa Máy & Giao Dịch Nguyên Tử Cập Nhật Giá Vốn Bình Quân Gia Quyền! (Tính lại giá vốn bình quân tức thời ngay trong khối `BeginTrans ... CommitTrans`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ danh mục và nhập lô kiểm chứng dữ liệu trong `TradeWarehouse_fe.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ danh mục và nhập lô kiểm chứng dữ liệu trong `TradeWarehouse_fe.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tích hợp khóa mềm `IsActive` bảo toàn lịch sử giao dịch cũ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 3/10): Phân Hệ Quản Lý Danh Mục Vật Tư – Khách Hàng – Nhà Cung Cấp – Kho Bãi Kèm Công Cụ Nhập Lô Bảng Giá Từ Excel Qua Bảng Tạm Kiểm Lỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp khóa mềm `IsActive` bảo toàn lịch sử giao dịch cũ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ danh mục và nhập lô kiểm chứng dữ liệu trong `TradeWarehouse_fe.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ danh mục và nhập lô kiểm chứng dữ liệu trong `TradeWarehouse_fe.accdb`

**Tags:** #off4_access_sql_multiuser_lan #day43 #capstone #master_data_excel_staging

---

## Day 44 — Capstone Khóa 4 (Ngày 4/10): Phân Hệ Mua Hàng & Nhập Kho 2 Tầng (`Main/Subform`), Cấp Số Phiếu Không Trùng Đa Máy & Giao Dịch Nguyên Tử Cập Nhật Giá Vốn Bình Quân Gia Quyền!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính lại giá vốn bình quân tức thời ngay trong khối `BeginTrans ... CommitTrans`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Ôn Tập Trước Capstone Khóa 4: Tổng Duyệt 18 Tiêu Chuẩn Kiến Trúc `Access Mạng LAN Đa Người Dùng` (`3NF + DAO BeginTrans + Persistent .laccdb + Bộ Đếm Không Trùng + RBAC + Auto-Updater`)): Sẵn sàng xây dựng trọn gói Hệ thống Quản lý Mua – Bán – Kho – Công nợ Mạng LAN `TradeWarehouse Pro` ; Day 41 (Capstone Khóa 4 (Ngày 1/10): Xây Dựng `TradeWarehouse_be.accdb` Chuẩn `3NF` Gồm 14 Bảng (Danh Mục, Kho, Bảng Giá, Đơn Mua/Bán, Xuất Nhập, Thu Chi, Bộ Đếm Số Phiếu, Người Dùng, Audit, Bảo Trì)): Thiết lập đầy đủ khóa ngoại, chỉ mục kết hợp tối ưu và kiểu `Currency` chính xác theo chuẩn TT200 20; Day 42 (Capstone Khóa 4 (Ngày 2/10): Dựng Khung `Front-End` — Tự Nối Đường Dẫn `UNC`, Giữ Kết Nối Thường Trực `.laccdb`, Đăng Nhập Băm `SHA-256`, Phân Quyền RBAC & Đóng Từ Xa Bảo Trì): Khởi động và mở màn hình chính dưới 1 giây trên mạng nội bộ; Day 43 (Capstone Khóa 4 (Ngày 3/10): Phân Hệ Quản Lý Danh Mục Vật Tư – Khách Hàng – Nhà Cung Cấp – Kho Bãi Kèm Công Cụ Nhập Lô Bảng Giá Từ Excel Qua Bảng Tạm Kiểm Lỗi): Tích hợp khóa mềm `IsActive` bảo toàn lịch sử giao dịch cũ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Capstone Khóa 4 (Ngày 5/10): Phân Hệ Bán Hàng & Xuất Kho: Kiểm Tra Chặn Vượt Hạn Mức Nợ Khách Hàng, Chặn Xuất Âm Tồn Kho Thực Tế & Ghi Vết `Audit Trail` Mọi Chỉnh Sửa Đơn Giá! (Xử lý êm ái trường hợp 2 nhân viên bán cùng 1 mặt hàng chỉ còn số lượng ít trong kho)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ Nhập mua và tính giá vốn bình quân nguyên tử
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ Nhập mua và tính giá vốn bình quân nguyên tử; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính lại giá vốn bình quân tức thời ngay trong khối `BeginTrans ... CommitTrans`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 4/10): Phân Hệ Mua Hàng & Nhập Kho 2 Tầng (`Main/Subform`), Cấp Số Phiếu Không Trùng Đa Máy & Giao Dịch Nguyên Tử Cập Nhật Giá Vốn Bình Quân Gia Quyền!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính lại giá vốn bình quân tức thời ngay trong khối `BeginTrans ... CommitTrans`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ Nhập mua và tính giá vốn bình quân nguyên tử
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ Nhập mua và tính giá vốn bình quân nguyên tử

**Tags:** #off4_access_sql_multiuser_lan #day44 #capstone #atomic_weighted_avg_cost

---

## Day 45 — Capstone Khóa 4 (Ngày 5/10): Phân Hệ Bán Hàng & Xuất Kho: Kiểm Tra Chặn Vượt Hạn Mức Nợ Khách Hàng, Chặn Xuất Âm Tồn Kho Thực Tế & Ghi Vết `Audit Trail` Mọi Chỉnh Sửa Đơn Giá!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý êm ái trường hợp 2 nhân viên bán cùng 1 mặt hàng chỉ còn số lượng ít trong kho
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Capstone Khóa 4 (Ngày 1/10): Xây Dựng `TradeWarehouse_be.accdb` Chuẩn `3NF` Gồm 14 Bảng (Danh Mục, Kho, Bảng Giá, Đơn Mua/Bán, Xuất Nhập, Thu Chi, Bộ Đếm Số Phiếu, Người Dùng, Audit, Bảo Trì)): Thiết lập đầy đủ khóa ngoại, chỉ mục kết hợp tối ưu và kiểu `Currency` chính xác theo chuẩn TT200 20; Day 42 (Capstone Khóa 4 (Ngày 2/10): Dựng Khung `Front-End` — Tự Nối Đường Dẫn `UNC`, Giữ Kết Nối Thường Trực `.laccdb`, Đăng Nhập Băm `SHA-256`, Phân Quyền RBAC & Đóng Từ Xa Bảo Trì): Khởi động và mở màn hình chính dưới 1 giây trên mạng nội bộ; Day 43 (Capstone Khóa 4 (Ngày 3/10): Phân Hệ Quản Lý Danh Mục Vật Tư – Khách Hàng – Nhà Cung Cấp – Kho Bãi Kèm Công Cụ Nhập Lô Bảng Giá Từ Excel Qua Bảng Tạm Kiểm Lỗi): Tích hợp khóa mềm `IsActive` bảo toàn lịch sử giao dịch cũ; Day 44 (Capstone Khóa 4 (Ngày 4/10): Phân Hệ Mua Hàng & Nhập Kho 2 Tầng (`Main/Subform`), Cấp Số Phiếu Không Trùng Đa Máy & Giao Dịch Nguyên Tử Cập Nhật Giá Vốn Bình Quân Gia Quyền!): Tính lại giá vốn bình quân tức thời ngay trong khối `BeginTrans ... CommitTrans`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Capstone Khóa 4 (Ngày 6/10): Phân Hệ Quỹ Thu – Chi & Gạch Nợ Theo Từng Hóa Đơn (`AR / AP Allocation`), Khóa Kỳ Kế Toán Đã Chốt Sổ Không Cho Sửa Lùi Ngày! (Đối chiếu khớp 100% giữa Sổ quỹ chi tiết, Công nợ từng hóa đơn và Tổng hợp công nợ khách hàng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ Bán hàng – Kiểm soát công nợ & tồn kho thực thời
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ Bán hàng – Kiểm soát công nợ & tồn kho thực thời; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý êm ái trường hợp 2 nhân viên bán cùng 1 mặt hàng chỉ còn số lượng ít trong kho
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 5/10): Phân Hệ Bán Hàng & Xuất Kho: Kiểm Tra Chặn Vượt Hạn Mức Nợ Khách Hàng, Chặn Xuất Âm Tồn Kho Thực Tế & Ghi Vết `Audit Trail` Mọi Chỉnh Sửa Đơn Giá!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý êm ái trường hợp 2 nhân viên bán cùng 1 mặt hàng chỉ còn số lượng ít trong kho
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ Bán hàng – Kiểm soát công nợ & tồn kho thực thời
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ Bán hàng – Kiểm soát công nợ & tồn kho thực thời

**Tags:** #off4_access_sql_multiuser_lan #day45 #capstone #concurrent_stock_credit_guard

---

## Day 46 — Capstone Khóa 4 (Ngày 6/10): Phân Hệ Quỹ Thu – Chi & Gạch Nợ Theo Từng Hóa Đơn (`AR / AP Allocation`), Khóa Kỳ Kế Toán Đã Chốt Sổ Không Cho Sửa Lùi Ngày!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đối chiếu khớp 100% giữa Sổ quỹ chi tiết, Công nợ từng hóa đơn và Tổng hợp công nợ khách hàng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Capstone Khóa 4 (Ngày 2/10): Dựng Khung `Front-End` — Tự Nối Đường Dẫn `UNC`, Giữ Kết Nối Thường Trực `.laccdb`, Đăng Nhập Băm `SHA-256`, Phân Quyền RBAC & Đóng Từ Xa Bảo Trì): Khởi động và mở màn hình chính dưới 1 giây trên mạng nội bộ; Day 43 (Capstone Khóa 4 (Ngày 3/10): Phân Hệ Quản Lý Danh Mục Vật Tư – Khách Hàng – Nhà Cung Cấp – Kho Bãi Kèm Công Cụ Nhập Lô Bảng Giá Từ Excel Qua Bảng Tạm Kiểm Lỗi): Tích hợp khóa mềm `IsActive` bảo toàn lịch sử giao dịch cũ; Day 44 (Capstone Khóa 4 (Ngày 4/10): Phân Hệ Mua Hàng & Nhập Kho 2 Tầng (`Main/Subform`), Cấp Số Phiếu Không Trùng Đa Máy & Giao Dịch Nguyên Tử Cập Nhật Giá Vốn Bình Quân Gia Quyền!): Tính lại giá vốn bình quân tức thời ngay trong khối `BeginTrans ... CommitTrans`; Day 45 (Capstone Khóa 4 (Ngày 5/10): Phân Hệ Bán Hàng & Xuất Kho: Kiểm Tra Chặn Vượt Hạn Mức Nợ Khách Hàng, Chặn Xuất Âm Tồn Kho Thực Tế & Ghi Vết `Audit Trail` Mọi Chỉnh Sửa Đơn Giá!): Xử lý êm ái trường hợp 2 nhân viên bán cùng 1 mặt hàng chỉ còn số lượng ít trong kho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Capstone Khóa 4 (Ngày 7/10): Hệ Thống Báo Cáo Quản Trị (`Nhập–Xuất–Tồn`, `Thẻ Kho Lũy Kế`, `Tuổi Nợ Phải Thu Aging`, `Ma Trận Lãi Gộp 12 Tháng`) & In Chứng Từ Đọc Tiền Chữ + Xuất Lô PDF! (Mọi báo cáo chạy dưới 0.2 giây nhờ truy vấn `SARGable` không dùng `DSum/DLookup`)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ Thu chi và phân bổ gạch nợ hóa đơn chuẩn kế toán
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ Thu chi và phân bổ gạch nợ hóa đơn chuẩn kế toán; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đối chiếu khớp 100% giữa Sổ quỹ chi tiết, Công nợ từng hóa đơn và Tổng hợp công nợ khách hàng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 6/10): Phân Hệ Quỹ Thu – Chi & Gạch Nợ Theo Từng Hóa Đơn (`AR / AP Allocation`), Khóa Kỳ Kế Toán Đã Chốt Sổ Không Cho Sửa Lùi Ngày!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đối chiếu khớp 100% giữa Sổ quỹ chi tiết, Công nợ từng hóa đơn và Tổng hợp công nợ khách hàng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ Thu chi và phân bổ gạch nợ hóa đơn chuẩn kế toán
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ Thu chi và phân bổ gạch nợ hóa đơn chuẩn kế toán

**Tags:** #off4_access_sql_multiuser_lan #day46 #capstone #voucher_allocation_period_lock

---

## Day 47 — Capstone Khóa 4 (Ngày 7/10): Hệ Thống Báo Cáo Quản Trị (`Nhập–Xuất–Tồn`, `Thẻ Kho Lũy Kế`, `Tuổi Nợ Phải Thu Aging`, `Ma Trận Lãi Gộp 12 Tháng`) & In Chứng Từ Đọc Tiền Chữ + Xuất Lô PDF!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mọi báo cáo chạy dưới 0.2 giây nhờ truy vấn `SARGable` không dùng `DSum/DLookup`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 43 (Capstone Khóa 4 (Ngày 3/10): Phân Hệ Quản Lý Danh Mục Vật Tư – Khách Hàng – Nhà Cung Cấp – Kho Bãi Kèm Công Cụ Nhập Lô Bảng Giá Từ Excel Qua Bảng Tạm Kiểm Lỗi): Tích hợp khóa mềm `IsActive` bảo toàn lịch sử giao dịch cũ; Day 44 (Capstone Khóa 4 (Ngày 4/10): Phân Hệ Mua Hàng & Nhập Kho 2 Tầng (`Main/Subform`), Cấp Số Phiếu Không Trùng Đa Máy & Giao Dịch Nguyên Tử Cập Nhật Giá Vốn Bình Quân Gia Quyền!): Tính lại giá vốn bình quân tức thời ngay trong khối `BeginTrans ... CommitTrans`; Day 45 (Capstone Khóa 4 (Ngày 5/10): Phân Hệ Bán Hàng & Xuất Kho: Kiểm Tra Chặn Vượt Hạn Mức Nợ Khách Hàng, Chặn Xuất Âm Tồn Kho Thực Tế & Ghi Vết `Audit Trail` Mọi Chỉnh Sửa Đơn Giá!): Xử lý êm ái trường hợp 2 nhân viên bán cùng 1 mặt hàng chỉ còn số lượng ít trong kho; Day 46 (Capstone Khóa 4 (Ngày 6/10): Phân Hệ Quỹ Thu – Chi & Gạch Nợ Theo Từng Hóa Đơn (`AR / AP Allocation`), Khóa Kỳ Kế Toán Đã Chốt Sổ Không Cho Sửa Lùi Ngày!): Đối chiếu khớp 100% giữa Sổ quỹ chi tiết, Công nợ từng hóa đơn và Tổng hợp công nợ khách hàng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Capstone Khóa 4 (Ngày 8/10): Sổ Điều Hành `Excel Live BI Dashboard` Kết Nối Chỉ Đọc (`Mode=Read`) Vào `Back-End` Hiển Thị Doanh Thu – Lợi Nhuận – Tồn Kho Tức Thời Cho Giám Đốc! (Làm mới dữ liệu trong 2 giây mà không gây bất kỳ xung đột khóa nào với các máy trạm nhập liệu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống 10 báo cáo quản trị và mẫu in chứng từ doanh nghiệp
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống 10 báo cáo quản trị và mẫu in chứng từ doanh nghiệp; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mọi báo cáo chạy dưới 0.2 giây nhờ truy vấn `SARGable` không dùng `DSum/DLookup`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 7/10): Hệ Thống Báo Cáo Quản Trị (`Nhập–Xuất–Tồn`, `Thẻ Kho Lũy Kế`, `Tuổi Nợ Phải Thu Aging`, `Ma Trận Lãi Gộp 12 Tháng`) & In Chứng Từ Đọc Tiền Chữ + Xuất Lô PDF!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mọi báo cáo chạy dưới 0.2 giây nhờ truy vấn `SARGable` không dùng `DSum/DLookup`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ thống 10 báo cáo quản trị và mẫu in chứng từ doanh nghiệp
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống 10 báo cáo quản trị và mẫu in chứng từ doanh nghiệp

**Tags:** #off4_access_sql_multiuser_lan #day47 #capstone #nxt_aging_batch_pdf_suite

---

## Day 48 — Capstone Khóa 4 (Ngày 8/10): Sổ Điều Hành `Excel Live BI Dashboard` Kết Nối Chỉ Đọc (`Mode=Read`) Vào `Back-End` Hiển Thị Doanh Thu – Lợi Nhuận – Tồn Kho Tức Thời Cho Giám Đốc!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Làm mới dữ liệu trong 2 giây mà không gây bất kỳ xung đột khóa nào với các máy trạm nhập liệu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 44 (Capstone Khóa 4 (Ngày 4/10): Phân Hệ Mua Hàng & Nhập Kho 2 Tầng (`Main/Subform`), Cấp Số Phiếu Không Trùng Đa Máy & Giao Dịch Nguyên Tử Cập Nhật Giá Vốn Bình Quân Gia Quyền!): Tính lại giá vốn bình quân tức thời ngay trong khối `BeginTrans ... CommitTrans`; Day 45 (Capstone Khóa 4 (Ngày 5/10): Phân Hệ Bán Hàng & Xuất Kho: Kiểm Tra Chặn Vượt Hạn Mức Nợ Khách Hàng, Chặn Xuất Âm Tồn Kho Thực Tế & Ghi Vết `Audit Trail` Mọi Chỉnh Sửa Đơn Giá!): Xử lý êm ái trường hợp 2 nhân viên bán cùng 1 mặt hàng chỉ còn số lượng ít trong kho; Day 46 (Capstone Khóa 4 (Ngày 6/10): Phân Hệ Quỹ Thu – Chi & Gạch Nợ Theo Từng Hóa Đơn (`AR / AP Allocation`), Khóa Kỳ Kế Toán Đã Chốt Sổ Không Cho Sửa Lùi Ngày!): Đối chiếu khớp 100% giữa Sổ quỹ chi tiết, Công nợ từng hóa đơn và Tổng hợp công nợ khách hàng; Day 47 (Capstone Khóa 4 (Ngày 7/10): Hệ Thống Báo Cáo Quản Trị (`Nhập–Xuất–Tồn`, `Thẻ Kho Lũy Kế`, `Tuổi Nợ Phải Thu Aging`, `Ma Trận Lãi Gộp 12 Tháng`) & In Chứng Từ Đọc Tiền Chữ + Xuất Lô PDF!): Mọi báo cáo chạy dưới 0.2 giây nhờ truy vấn `SARGable` không dùng `DSum/DLookup`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Capstone Khóa 4 (Ngày 9/10): Biên Dịch `.accde`, Cấu Hình `Ribbon` Riêng, Trình `Auto-Updater`, Tiện Ích Sao Lưu Đêm & Kiểm Thử 5 Phiên Ghi Chứng Từ Song Song Liên Tục! (Xác minh 0 trùng số chứng từ, 0 lệch tồn kho, 0 lỗi khóa trang và khôi phục sạch từ bản sao lưu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng điều khiển Excel quản trị kết nối không khóa `TradeWarehouse_LiveBI.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng điều khiển Excel quản trị kết nối không khóa `TradeWarehouse_LiveBI.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Làm mới dữ liệu trong 2 giây mà không gây bất kỳ xung đột khóa nào với các máy trạm nhập liệu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 8/10): Sổ Điều Hành `Excel Live BI Dashboard` Kết Nối Chỉ Đọc (`Mode=Read`) Vào `Back-End` Hiển Thị Doanh Thu – Lợi Nhuận – Tồn Kho Tức Thời Cho Giám Đốc!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Làm mới dữ liệu trong 2 giây mà không gây bất kỳ xung đột khóa nào với các máy trạm nhập liệu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng điều khiển Excel quản trị kết nối không khóa `TradeWarehouse_LiveBI.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng điều khiển Excel quản trị kết nối không khóa `TradeWarehouse_LiveBI.xlsx`

**Tags:** #off4_access_sql_multiuser_lan #day48 #capstone #readonly_live_excel_bi

---

## Day 49 — Capstone Khóa 4 (Ngày 9/10): Biên Dịch `.accde`, Cấu Hình `Ribbon` Riêng, Trình `Auto-Updater`, Tiện Ích Sao Lưu Đêm & Kiểm Thử 5 Phiên Ghi Chứng Từ Song Song Liên Tục!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác minh 0 trùng số chứng từ, 0 lệch tồn kho, 0 lỗi khóa trang và khôi phục sạch từ bản sao lưu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 45 (Capstone Khóa 4 (Ngày 5/10): Phân Hệ Bán Hàng & Xuất Kho: Kiểm Tra Chặn Vượt Hạn Mức Nợ Khách Hàng, Chặn Xuất Âm Tồn Kho Thực Tế & Ghi Vết `Audit Trail` Mọi Chỉnh Sửa Đơn Giá!): Xử lý êm ái trường hợp 2 nhân viên bán cùng 1 mặt hàng chỉ còn số lượng ít trong kho; Day 46 (Capstone Khóa 4 (Ngày 6/10): Phân Hệ Quỹ Thu – Chi & Gạch Nợ Theo Từng Hóa Đơn (`AR / AP Allocation`), Khóa Kỳ Kế Toán Đã Chốt Sổ Không Cho Sửa Lùi Ngày!): Đối chiếu khớp 100% giữa Sổ quỹ chi tiết, Công nợ từng hóa đơn và Tổng hợp công nợ khách hàng; Day 47 (Capstone Khóa 4 (Ngày 7/10): Hệ Thống Báo Cáo Quản Trị (`Nhập–Xuất–Tồn`, `Thẻ Kho Lũy Kế`, `Tuổi Nợ Phải Thu Aging`, `Ma Trận Lãi Gộp 12 Tháng`) & In Chứng Từ Đọc Tiền Chữ + Xuất Lô PDF!): Mọi báo cáo chạy dưới 0.2 giây nhờ truy vấn `SARGable` không dùng `DSum/DLookup`; Day 48 (Capstone Khóa 4 (Ngày 8/10): Sổ Điều Hành `Excel Live BI Dashboard` Kết Nối Chỉ Đọc (`Mode=Read`) Vào `Back-End` Hiển Thị Doanh Thu – Lợi Nhuận – Tồn Kho Tức Thời Cho Giám Đốc!): Làm mới dữ liệu trong 2 giây mà không gây bất kỳ xung đột khóa nào với các máy trạm nhập liệu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Capstone Khóa 4 (Ngày 10/10): Đóng Gói Bàn Giao Hệ Thống `TradeWarehouse Pro LAN v1.0` & Nghiệm Thu Tốt Nghiệp Khóa 4 — Tiến Lên Di Trú Máy Chủ `SQL Server & PostgreSQL` Khóa 5 (Làm chủ hoàn toàn kỹ nghệ xây dựng phần mềm CSDL nghiệp vụ đa người dùng trên mạng nội bộ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ phát hành `.accde` + `Auto-Updater` + Biên bản kiểm thử chịu tải đa máy trạm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ phát hành `.accde` + `Auto-Updater` + Biên bản kiểm thử chịu tải đa máy trạm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác minh 0 trùng số chứng từ, 0 lệch tồn kho, 0 lỗi khóa trang và khôi phục sạch từ bản sao lưu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 9/10): Biên Dịch `.accde`, Cấu Hình `Ribbon` Riêng, Trình `Auto-Updater`, Tiện Ích Sao Lưu Đêm & Kiểm Thử 5 Phiên Ghi Chứng Từ Song Song Liên Tục!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh 0 trùng số chứng từ, 0 lệch tồn kho, 0 lỗi khóa trang và khôi phục sạch từ bản sao lưu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ phát hành `.accde` + `Auto-Updater` + Biên bản kiểm thử chịu tải đa máy trạm
- Sản phẩm đầu ra tự kiểm chứng: Bộ phát hành `.accde` + `Auto-Updater` + Biên bản kiểm thử chịu tải đa máy trạm

**Tags:** #off4_access_sql_multiuser_lan #day49 #capstone #lan_concurrent_stress_pass

---

## Day 50 — Capstone Khóa 4 (Ngày 10/10): Đóng Gói Bàn Giao Hệ Thống `TradeWarehouse Pro LAN v1.0` & Nghiệm Thu Tốt Nghiệp Khóa 4 — Tiến Lên Di Trú Máy Chủ `SQL Server & PostgreSQL` Khóa 5
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Thiết Kế CSDL Quan Hệ 3NF, Access SQL Chuyên Sâu, Form/Report Chứng Từ & Kiến Trúc Mạng LAN Đa Người Dùng | Chương: Chương 2: Thiết Kế `Form / Subform` Tốc Độ Bàn Phím, `Report` Chứng Từ In Ấn, Lập Trình `DAO` Giao Dịch Nguyên Tử, Kiến Trúc `FE/BE Mạng LAN (.laccdb)` & Capstone (33 ngày) | Unit: Kiến trúc tách Front-End / Back-End mạng LAN, Tự động nối bảng UNC TableDef.Connect, Tối ưu tốc độ gấp 10 lần bằng Persistent Connection (.laccdb), Sinh số chứng từ tuần tự không đụng độ đa máy trạm, RBAC & Mã hóa .accde, Trình Auto-Updater, Sao lưu nén tự động & Capstone TradeWarehouse LAN (22 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Làm chủ hoàn toàn kỹ nghệ xây dựng phần mềm CSDL nghiệp vụ đa người dùng trên mạng nội bộ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Capstone Khóa 4 (Ngày 6/10): Phân Hệ Quỹ Thu – Chi & Gạch Nợ Theo Từng Hóa Đơn (`AR / AP Allocation`), Khóa Kỳ Kế Toán Đã Chốt Sổ Không Cho Sửa Lùi Ngày!): Đối chiếu khớp 100% giữa Sổ quỹ chi tiết, Công nợ từng hóa đơn và Tổng hợp công nợ khách hàng; Day 47 (Capstone Khóa 4 (Ngày 7/10): Hệ Thống Báo Cáo Quản Trị (`Nhập–Xuất–Tồn`, `Thẻ Kho Lũy Kế`, `Tuổi Nợ Phải Thu Aging`, `Ma Trận Lãi Gộp 12 Tháng`) & In Chứng Từ Đọc Tiền Chữ + Xuất Lô PDF!): Mọi báo cáo chạy dưới 0.2 giây nhờ truy vấn `SARGable` không dùng `DSum/DLookup`; Day 48 (Capstone Khóa 4 (Ngày 8/10): Sổ Điều Hành `Excel Live BI Dashboard` Kết Nối Chỉ Đọc (`Mode=Read`) Vào `Back-End` Hiển Thị Doanh Thu – Lợi Nhuận – Tồn Kho Tức Thời Cho Giám Đốc!): Làm mới dữ liệu trong 2 giây mà không gây bất kỳ xung đột khóa nào với các máy trạm nhập liệu; Day 49 (Capstone Khóa 4 (Ngày 9/10): Biên Dịch `.accde`, Cấu Hình `Ribbon` Riêng, Trình `Auto-Updater`, Tiện Ích Sao Lưu Đêm & Kiểm Thử 5 Phiên Ghi Chứng Từ Song Song Liên Tục!): Xác minh 0 trùng số chứng từ, 0 lệch tồn kho, 0 lỗi khóa trang và khôi phục sạch từ bản sao lưu
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ấn bản bàn giao hoàn chỉnh `TradeWarehouse Pro LAN v1.0` kèm sổ tay quản trị hệ thống
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ấn bản bàn giao hoàn chỉnh `TradeWarehouse Pro LAN v1.0` kèm sổ tay quản trị hệ thống; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Làm chủ hoàn toàn kỹ nghệ xây dựng phần mềm CSDL nghiệp vụ đa người dùng trên mạng nội bộ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 10/10): Đóng Gói Bàn Giao Hệ Thống `TradeWarehouse Pro LAN v1.0` & Nghiệm Thu Tốt Nghiệp Khóa 4 — Tiến Lên Di Trú Máy Chủ `SQL Server & PostgreSQL` Khóa 5
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Làm chủ hoàn toàn kỹ nghệ xây dựng phần mềm CSDL nghiệp vụ đa người dùng trên mạng nội bộ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ấn bản bàn giao hoàn chỉnh `TradeWarehouse Pro LAN v1.0` kèm sổ tay quản trị hệ thống
- Sản phẩm đầu ra tự kiểm chứng: Ấn bản bàn giao hoàn chỉnh `TradeWarehouse Pro LAN v1.0` kèm sổ tay quản trị hệ thống

**Tags:** #off4_access_sql_multiuser_lan #day50 #capstone #off4_lan_erp_signoff

---
