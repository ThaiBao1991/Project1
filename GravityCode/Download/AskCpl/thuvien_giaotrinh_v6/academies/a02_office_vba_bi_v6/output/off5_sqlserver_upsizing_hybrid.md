# Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR

> **Mã khóa:** `off5_sqlserver_upsizing_hybrid` · **Tổng số ngày:** 46 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** off2_power_query_dax_bi, off4_access_sql_multiuser_lan
> **Mục tiêu:** Giải quyết triệt để bài toán mở rộng quy mô dữ liệu doanh nghiệp (46 ngày): di trú hệ thống Access/Excel từ tệp mạng LAN giới hạn 2GB lên SQL Server và PostgreSQL 17 sạch 100% lỗi #Deleted, kết nối DSN-Less tự động, đẩy tải sang máy chủ bằng Window Functions, Recursive CTE và Stored Procedures nhận gói JSON, bảo mật phân quyền EXECUTE-Only + Row-Level Security đa chi nhánh, kiểm tải 1.5 triệu dòng và khôi phục điểm thời gian PITR.

> **Lưu ý môi trường / an toàn:** Sử dụng SQL Server Express / Developer Edition miễn phí hoặc PostgreSQL 17 chạy ngay trên máy tính cá nhân Windows (RAM 8–16GB).

# Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures`

## Day 1 — Giải Phẫu Kiến Trúc `File-Server (Access SMB)` Đối Chiếu `Client-Server (SQL Server / PostgreSQL)`: Tại Sao Chạy Qua `Wi-Fi / VPN Từ Xa` Bắt Buộc Phải Dùng Máy Chủ SQL!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Kiến trúc File-Server vs Client-Server, Cài đặt SQL Server Express/Developer, Ánh xạ kiểu dữ liệu chuẩn (datetime2, decimal, bit NOT NULL, rowversion chống #Deleted), Di trú SSMA & đối soát, DSN-Less ODBC Driver 18 & SQL Views có khóa ảo | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Với Access thuần, lọc 1 dòng trong bảng 500MB vẫn kéo hàng chục MB chỉ mục qua mạng; với SQL Server, máy chủ lọc xong chỉ trả về đúng `200 Byte` kết quả!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Quy Luật Vàng Ánh Xạ Kiểu Dữ Liệu Khi Di Trú Lên SQL Server: `Date/Time → datetime2(0)`, `Currency → decimal(19,4)`, `Short Text → nvarchar` (Tiếng Việt!) & Hai Cái Bẫy Gây Lỗi `#Deleted / Write Conflict` (BIT Cho Phép NULL & Thiếu Cột rowversion)! (Access không hiểu giá trị thứ 3 `NULL` của cột `BIT` trên SQL Server nên khóa cứng dòng không cho sửa! Bắt buộc đặt `BIT)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Môi trường máy chủ `SQL Server Developer / Express` cục bộ và đo kiểm lưu lượng gói mạng `lab01_client_server_setup.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Môi trường máy chủ `SQL Server Developer / Express` cục bộ và đo kiểm lưu lượng gói mạng `lab01_client_server_setup.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Với Access thuần, lọc 1 dòng trong bảng 500MB vẫn kéo hàng chục MB chỉ mục qua mạng; với SQL Se
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Kiến Trúc `File-Server (Access SMB)` Đối Chiếu `Client-Server (SQL Server / PostgreSQL)`: Tại Sao Chạy Qua `Wi-Fi / VPN Từ Xa` Bắt Buộc Phải Dùng Máy Chủ SQL!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Với Access thuần, lọc 1 dòng trong bảng 500MB vẫn kéo hàng chục MB chỉ mục qua mạng
- Bài 2: với SQL Server, máy chủ lọc xong chỉ trả về đúng `200 Byte` kết quả!
- Sản phẩm đầu ra tự kiểm chứng: Môi trường máy chủ `SQL Server Developer / Express` cục bộ và đo kiểm lưu lượng gói mạng `lab01_client_server_setup.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day1 #client_server_vs_smb #vpn_remote_access_sql

---

## Day 2 — Quy Luật Vàng Ánh Xạ Kiểu Dữ Liệu Khi Di Trú Lên SQL Server: `Date/Time → datetime2(0)`, `Currency → decimal(19,4)`, `Short Text → nvarchar` (Tiếng Việt!) & Hai Cái Bẫy Gây Lỗi `#Deleted / Write Conflict` (BIT Cho Phép NULL & Thiếu Cột rowversion)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Kiến trúc File-Server vs Client-Server, Cài đặt SQL Server Express/Developer, Ánh xạ kiểu dữ liệu chuẩn (datetime2, decimal, bit NOT NULL, rowversion chống #Deleted), Di trú SSMA & đối soát, DSN-Less ODBC Driver 18 & SQL Views có khóa ảo | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Access không hiểu giá trị thứ 3 `NULL` của cột `BIT` trên SQL Server nên khóa cứng dòng không cho sửa! Bắt buộc đặt `BIT NOT NULL DEFAULT 0` và gắn cột `RowVer rowversion` cho mọi bảng!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Kiến Trúc `File-Server (Access SMB)` Đối Chiếu `Client-Server (SQL Server / PostgreSQL)`: Tại Sao Chạy Qua `Wi-Fi / VPN Từ Xa` Bắt Buộc Phải Dùng Máy Chủ SQL!): Với Access thuần, lọc 1 dòng trong bảng 500MB vẫn kéo hàng chục MB chỉ mục qua mạng; với SQL Server,
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Quy Trình Di Trú Bảng, Khóa Tự Tăng `IDENTITY(1,1)`, Khóa Ngoại & Dữ Liệu Bằng `SSMA (SQL Server Migration Assistant)` Kèm Kịch Bản Kiểm Toán Khớp Số Dòng – Tổng Tiền `100%`! (Không bao giờ tin mù quáng công cụ tự động; chạy truy vấn đối chiếu số lượng bản ghi, tổng phát sinh nợ/có và dấu tiếng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập lệnh T-SQL tự động kiểm tra, sửa toàn bộ cột `BIT` và gắn `rowversion` cho mọi bảng trong CSDL `02_fix_bit_and_rowversion.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập lệnh T-SQL tự động kiểm tra, sửa toàn bộ cột `BIT` và gắn `rowversion` cho mọi bảng trong CSDL `02_fix_bit_and_rowversion.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Access không hiểu giá trị thứ 3 `NULL` của cột `BIT` trên SQL Server nên khóa cứng dòng không c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Luật Vàng Ánh Xạ Kiểu Dữ Liệu Khi Di Trú Lên SQL Server: `Date/Time → datetime2(0)`, `Currency → decimal(19,4)`, `Short Text → nvarchar` (Tiếng Việt!) & Hai Cái Bẫy Gây Lỗi `#Deleted / Write Conflict` (BIT Cho Phép NULL & Thiếu Cột rowversion)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Access không hiểu giá trị thứ 3 `NULL` của cột `BIT` trên SQL Server nên khóa cứng dòng không cho sửa! Bắt buộc đặt `BIT NOT NULL DEFAULT 0` và gắn cột `RowVer rowversion` cho mọi bảng!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập lệnh T-SQL tự động kiểm tra, sửa toàn bộ cột `BIT` và gắn `rowversion` cho mọi bảng trong CSDL `02_fix_bit_and_rowversion.sql`
- Sản phẩm đầu ra tự kiểm chứng: Tập lệnh T-SQL tự động kiểm tra, sửa toàn bộ cột `BIT` và gắn `rowversion` cho mọi bảng trong CSDL `02_fix_bit_and_rowversion.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day2 #rowversion_deleted_fix #sql_bit_not_null_trap

---

## Day 3 — Quy Trình Di Trú Bảng, Khóa Tự Tăng `IDENTITY(1,1)`, Khóa Ngoại & Dữ Liệu Bằng `SSMA (SQL Server Migration Assistant)` Kèm Kịch Bản Kiểm Toán Khớp Số Dòng – Tổng Tiền `100%`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Kiến trúc File-Server vs Client-Server, Cài đặt SQL Server Express/Developer, Ánh xạ kiểu dữ liệu chuẩn (datetime2, decimal, bit NOT NULL, rowversion chống #Deleted), Di trú SSMA & đối soát, DSN-Less ODBC Driver 18 & SQL Views có khóa ảo | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không bao giờ tin mù quáng công cụ tự động; chạy truy vấn đối chiếu số lượng bản ghi, tổng phát sinh nợ/có và dấu tiếng Việt Unicode trước–sau
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Kiến Trúc `File-Server (Access SMB)` Đối Chiếu `Client-Server (SQL Server / PostgreSQL)`: Tại Sao Chạy Qua `Wi-Fi / VPN Từ Xa` Bắt Buộc Phải Dùng Máy Chủ SQL!): Với Access thuần, lọc 1 dòng trong bảng 500MB vẫn kéo hàng chục MB chỉ mục qua mạng; với SQL Server,; Day 2 (Quy Luật Vàng Ánh Xạ Kiểu Dữ Liệu Khi Di Trú Lên SQL Server: `Date/Time → datetime2(0)`, `Currency → decimal(19,4)`, `Short Text → nvarchar` (Tiếng Việt!) & Hai Cái Bẫy Gây Lỗi `#Deleted / Write Conflict` (BIT Cho Phép NULL & Thiếu Cột rowversion)!): Access không hiểu giá trị thứ 3 `NULL` của cột `BIT` trên SQL Server nên khóa cứng dòng không cho sử
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Kết Nối `DSN-Less ODBC` Hiện Đại Với `ODBC Driver 18 for SQL Server` Trong `Excel & Access VBA`: Không Phải Đi Cấu Hình `Control Panel ODBC` Thủ Công Trên 50 Máy Nhân Viên! (Quản lý chuỗi kết nối tập trung hỗ trợ cả xác thực `Windows Integrated` lẫn `SQL Auth` có mã hóa đường truyền `Encrypt=y)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản kiểm toán đối chiếu tự động hậu di trú `03_ssma_reconcile_audit.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản kiểm toán đối chiếu tự động hậu di trú `03_ssma_reconcile_audit.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không bao giờ tin mù quáng công cụ tự động; chạy truy vấn đối chiếu số lượng bản ghi, tổng phát
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Trình Di Trú Bảng, Khóa Tự Tăng `IDENTITY(1,1)`, Khóa Ngoại & Dữ Liệu Bằng `SSMA (SQL Server Migration Assistant)` Kèm Kịch Bản Kiểm Toán Khớp Số Dòng – Tổng Tiền `100%`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không bao giờ tin mù quáng công cụ tự động
- Bài 2: chạy truy vấn đối chiếu số lượng bản ghi, tổng phát sinh nợ/có và dấu tiếng Việt Unicode trước–sau
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản kiểm toán đối chiếu tự động hậu di trú `03_ssma_reconcile_audit.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day3 #ssma_migration_assistant #post_upsize_reconcile

---

## Day 4 — Kết Nối `DSN-Less ODBC` Hiện Đại Với `ODBC Driver 18 for SQL Server` Trong `Excel & Access VBA`: Không Phải Đi Cấu Hình `Control Panel ODBC` Thủ Công Trên 50 Máy Nhân Viên!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Kiến trúc File-Server vs Client-Server, Cài đặt SQL Server Express/Developer, Ánh xạ kiểu dữ liệu chuẩn (datetime2, decimal, bit NOT NULL, rowversion chống #Deleted), Di trú SSMA & đối soát, DSN-Less ODBC Driver 18 & SQL Views có khóa ảo | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quản lý chuỗi kết nối tập trung hỗ trợ cả xác thực `Windows Integrated` lẫn `SQL Auth` có mã hóa đường truyền `Encrypt=yes`
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Kiến Trúc `File-Server (Access SMB)` Đối Chiếu `Client-Server (SQL Server / PostgreSQL)`: Tại Sao Chạy Qua `Wi-Fi / VPN Từ Xa` Bắt Buộc Phải Dùng Máy Chủ SQL!): Với Access thuần, lọc 1 dòng trong bảng 500MB vẫn kéo hàng chục MB chỉ mục qua mạng; với SQL Server,; Day 2 (Quy Luật Vàng Ánh Xạ Kiểu Dữ Liệu Khi Di Trú Lên SQL Server: `Date/Time → datetime2(0)`, `Currency → decimal(19,4)`, `Short Text → nvarchar` (Tiếng Việt!) & Hai Cái Bẫy Gây Lỗi `#Deleted / Write Conflict` (BIT Cho Phép NULL & Thiếu Cột rowversion)!): Access không hiểu giá trị thứ 3 `NULL` của cột `BIT` trên SQL Server nên khóa cứng dòng không cho sử; Day 3 (Quy Trình Di Trú Bảng, Khóa Tự Tăng `IDENTITY(1,1)`, Khóa Ngoại & Dữ Liệu Bằng `SSMA (SQL Server Migration Assistant)` Kèm Kịch Bản Kiểm Toán Khớp Số Dòng – Tổng Tiền `100%`!): Không bao giờ tin mù quáng công cụ tự động; chạy truy vấn đối chiếu số lượng bản ghi, tổng phát sinh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Thiết Kế `T-SQL Views` Nối Sẵn Nhiều Bảng Trên Máy Chủ Làm Nguồn Cho Màn Hình Tra Cứu Access & Báo Cáo Excel (Kèm Thủ Thuật Gắn Chỉ Mục Khóa Ảo `CREATE UNIQUE INDEX` Bên Phía Access)! (Nếu nối bảng Linked Table tới `SQL View` mà không khai báo cột định danh duy nhất, Access sẽ chỉ cho xem mà khóa không c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun nối lại toàn bộ `Linked Tables` và `Pass-Through Queries` không cần DSN trong 2 giây `modDsnLessDriver18.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun nối lại toàn bộ `Linked Tables` và `Pass-Through Queries` không cần DSN trong 2 giây `modDsnLessDriver18.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quản lý chuỗi kết nối tập trung hỗ trợ cả xác thực `Windows Integrated` lẫn `SQL Auth` có mã hó
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Nối `DSN-Less ODBC` Hiện Đại Với `ODBC Driver 18 for SQL Server` Trong `Excel & Access VBA`: Không Phải Đi Cấu Hình `Control Panel ODBC` Thủ Công Trên 50 Máy Nhân Viên!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý chuỗi kết nối tập trung hỗ trợ cả xác thực `Windows Integrated` lẫn `SQL Auth` có mã hóa đường truyền `Encrypt=yes`
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun nối lại toàn bộ `Linked Tables` và `Pass-Through Queries` không cần DSN trong 2 giây `modDsnLessDriver18.bas`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun nối lại toàn bộ `Linked Tables` và `Pass-Through Queries` không cần DSN trong 2 giây `modDsnLessDriver18.bas`

**Tags:** #off5_sqlserver_upsizing_hybrid #day4 #dsnless_odbc_driver18 #automated_sql_relinker

---

## Day 5 — Thiết Kế `T-SQL Views` Nối Sẵn Nhiều Bảng Trên Máy Chủ Làm Nguồn Cho Màn Hình Tra Cứu Access & Báo Cáo Excel (Kèm Thủ Thuật Gắn Chỉ Mục Khóa Ảo `CREATE UNIQUE INDEX` Bên Phía Access)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Kiến trúc File-Server vs Client-Server, Cài đặt SQL Server Express/Developer, Ánh xạ kiểu dữ liệu chuẩn (datetime2, decimal, bit NOT NULL, rowversion chống #Deleted), Di trú SSMA & đối soát, DSN-Less ODBC Driver 18 & SQL Views có khóa ảo | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu nối bảng Linked Table tới `SQL View` mà không khai báo cột định danh duy nhất, Access sẽ chỉ cho xem mà khóa không cho cập nhật!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Giải Phẫu Kiến Trúc `File-Server (Access SMB)` Đối Chiếu `Client-Server (SQL Server / PostgreSQL)`: Tại Sao Chạy Qua `Wi-Fi / VPN Từ Xa` Bắt Buộc Phải Dùng Máy Chủ SQL!): Với Access thuần, lọc 1 dòng trong bảng 500MB vẫn kéo hàng chục MB chỉ mục qua mạng; với SQL Server,; Day 2 (Quy Luật Vàng Ánh Xạ Kiểu Dữ Liệu Khi Di Trú Lên SQL Server: `Date/Time → datetime2(0)`, `Currency → decimal(19,4)`, `Short Text → nvarchar` (Tiếng Việt!) & Hai Cái Bẫy Gây Lỗi `#Deleted / Write Conflict` (BIT Cho Phép NULL & Thiếu Cột rowversion)!): Access không hiểu giá trị thứ 3 `NULL` của cột `BIT` trên SQL Server nên khóa cứng dòng không cho sử; Day 3 (Quy Trình Di Trú Bảng, Khóa Tự Tăng `IDENTITY(1,1)`, Khóa Ngoại & Dữ Liệu Bằng `SSMA (SQL Server Migration Assistant)` Kèm Kịch Bản Kiểm Toán Khớp Số Dòng – Tổng Tiền `100%`!): Không bao giờ tin mù quáng công cụ tự động; chạy truy vấn đối chiếu số lượng bản ghi, tổng phát sinh; Day 4 (Kết Nối `DSN-Less ODBC` Hiện Đại Với `ODBC Driver 18 for SQL Server` Trong `Excel & Access VBA`: Không Phải Đi Cấu Hình `Control Panel ODBC` Thủ Công Trên 50 Máy Nhân Viên!): Quản lý chuỗi kết nối tập trung hỗ trợ cả xác thực `Windows Integrated` lẫn `SQL Auth` có mã hóa đườ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Gỡ Bẫy Làm Chậm Biểu Mẫu Sau Khi Lên SQL Server: Không Mở `Form` Tải Toàn Bộ 1 Triệu Dòng (`SELECT * FROM tblInvoices`) Rồi Mới Lọc Cục Bộ — Phải Mở Với `WHERE 1=0` Hoặc Chỉ Nạp Đúng 1 Đơn Hàng Cần Sửa! (Đổi một dòng `RecordSource` từ tải toàn bảng sang tải theo mã đơn hàng làm thời gian mở biểu mẫu giảm từ 12 giây xuống `)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 8 `SQL Views` nghiệp vụ tồn kho – công nợ kèm mã VBA gắn khóa ảo tự động `04_indexed_bound_views.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 8 `SQL Views` nghiệp vụ tồn kho – công nợ kèm mã VBA gắn khóa ảo tự động `04_indexed_bound_views.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu nối bảng Linked Table tới `SQL View` mà không khai báo cột định danh duy nhất, Access sẽ ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế `T-SQL Views` Nối Sẵn Nhiều Bảng Trên Máy Chủ Làm Nguồn Cho Màn Hình Tra Cứu Access & Báo Cáo Excel (Kèm Thủ Thuật Gắn Chỉ Mục Khóa Ảo `CREATE UNIQUE INDEX` Bên Phía Access)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu nối bảng Linked Table tới `SQL View` mà không khai báo cột định danh duy nhất, Access sẽ chỉ cho xem mà khóa không cho cập nhật!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 8 `SQL Views` nghiệp vụ tồn kho – công nợ kèm mã VBA gắn khóa ảo tự động `04_indexed_bound_views.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ 8 `SQL Views` nghiệp vụ tồn kho – công nợ kèm mã VBA gắn khóa ảo tự động `04_indexed_bound_views.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day5 #sql_views_for_access #virtual_unique_index_vba

---

## Day 6 — Gỡ Bẫy Làm Chậm Biểu Mẫu Sau Khi Lên SQL Server: Không Mở `Form` Tải Toàn Bộ 1 Triệu Dòng (`SELECT * FROM tblInvoices`) Rồi Mới Lọc Cục Bộ — Phải Mở Với `WHERE 1=0` Hoặc Chỉ Nạp Đúng 1 Đơn Hàng Cần Sửa!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Kiến trúc File-Server vs Client-Server, Cài đặt SQL Server Express/Developer, Ánh xạ kiểu dữ liệu chuẩn (datetime2, decimal, bit NOT NULL, rowversion chống #Deleted), Di trú SSMA & đối soát, DSN-Less ODBC Driver 18 & SQL Views có khóa ảo | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đổi một dòng `RecordSource` từ tải toàn bảng sang tải theo mã đơn hàng làm thời gian mở biểu mẫu giảm từ 12 giây xuống `15 Mili-Giây`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Quy Luật Vàng Ánh Xạ Kiểu Dữ Liệu Khi Di Trú Lên SQL Server: `Date/Time → datetime2(0)`, `Currency → decimal(19,4)`, `Short Text → nvarchar` (Tiếng Việt!) & Hai Cái Bẫy Gây Lỗi `#Deleted / Write Conflict` (BIT Cho Phép NULL & Thiếu Cột rowversion)!): Access không hiểu giá trị thứ 3 `NULL` của cột `BIT` trên SQL Server nên khóa cứng dòng không cho sử; Day 3 (Quy Trình Di Trú Bảng, Khóa Tự Tăng `IDENTITY(1,1)`, Khóa Ngoại & Dữ Liệu Bằng `SSMA (SQL Server Migration Assistant)` Kèm Kịch Bản Kiểm Toán Khớp Số Dòng – Tổng Tiền `100%`!): Không bao giờ tin mù quáng công cụ tự động; chạy truy vấn đối chiếu số lượng bản ghi, tổng phát sinh; Day 4 (Kết Nối `DSN-Less ODBC` Hiện Đại Với `ODBC Driver 18 for SQL Server` Trong `Excel & Access VBA`: Không Phải Đi Cấu Hình `Control Panel ODBC` Thủ Công Trên 50 Máy Nhân Viên!): Quản lý chuỗi kết nối tập trung hỗ trợ cả xác thực `Windows Integrated` lẫn `SQL Auth` có mã hóa đườ; Day 5 (Thiết Kế `T-SQL Views` Nối Sẵn Nhiều Bảng Trên Máy Chủ Làm Nguồn Cho Màn Hình Tra Cứu Access & Báo Cáo Excel (Kèm Thủ Thuật Gắn Chỉ Mục Khóa Ảo `CREATE UNIQUE INDEX` Bên Phía Access)!): Nếu nối bảng Linked Table tới `SQL View` mà không khai báo cột định danh duy nhất, Access sẽ chỉ cho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Lấy Lại Chính Xác Mã Khóa Chính Tự Tăng `IDENTITY` Vừa Chèn Trên SQL Server Trong `DAO` (`dbSeeChanges` Bắt Buộc!) & `T-SQL SCOPE_IDENTITY()` (Tránh Bẫy @@IDENTITY Bị Lệch Khi Bảng Có Trigger)! (Quên tham số `OpenRecordset(..., dbOpenDynaset, dbSeeChanges)` trên bảng SQL Server có cột `IDENTITY` sẽ lập tức văng lỗ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu kiến trúc biểu mẫu Tìm kiếm nhẹ → Mở biểu mẫu Chi tiết nạp đúng 1 bản ghi từ SQL Server `frm_ServerFilteredForm.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu kiến trúc biểu mẫu Tìm kiếm nhẹ → Mở biểu mẫu Chi tiết nạp đúng 1 bản ghi từ SQL Server `frm_ServerFilteredForm.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đổi một dòng `RecordSource` từ tải toàn bảng sang tải theo mã đơn hàng làm thời gian mở biểu mẫ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Làm Chậm Biểu Mẫu Sau Khi Lên SQL Server: Không Mở `Form` Tải Toàn Bộ 1 Triệu Dòng (`SELECT * FROM tblInvoices`) Rồi Mới Lọc Cục Bộ — Phải Mở Với `WHERE 1=0` Hoặc Chỉ Nạp Đúng 1 Đơn Hàng Cần Sửa!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đổi một dòng `RecordSource` từ tải toàn bảng sang tải theo mã đơn hàng làm thời gian mở biểu mẫu giảm từ 12 giây xuống `15 Mili-Giây`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu kiến trúc biểu mẫu Tìm kiếm nhẹ → Mở biểu mẫu Chi tiết nạp đúng 1 bản ghi từ SQL Server `frm_ServerFilteredForm.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu kiến trúc biểu mẫu Tìm kiếm nhẹ → Mở biểu mẫu Chi tiết nạp đúng 1 bản ghi từ SQL Server `frm_ServerFilteredForm.accdb`

**Tags:** #off5_sqlserver_upsizing_hybrid #day6 #server_side_where_clause #zero_row_initial_load

---

## Day 7 — Lấy Lại Chính Xác Mã Khóa Chính Tự Tăng `IDENTITY` Vừa Chèn Trên SQL Server Trong `DAO` (`dbSeeChanges` Bắt Buộc!) & `T-SQL SCOPE_IDENTITY()` (Tránh Bẫy @@IDENTITY Bị Lệch Khi Bảng Có Trigger)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Kiến trúc File-Server vs Client-Server, Cài đặt SQL Server Express/Developer, Ánh xạ kiểu dữ liệu chuẩn (datetime2, decimal, bit NOT NULL, rowversion chống #Deleted), Di trú SSMA & đối soát, DSN-Less ODBC Driver 18 & SQL Views có khóa ảo | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quên tham số `OpenRecordset(..., dbOpenDynaset, dbSeeChanges)` trên bảng SQL Server có cột `IDENTITY` sẽ lập tức văng lỗi Runtime `3622`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Quy Trình Di Trú Bảng, Khóa Tự Tăng `IDENTITY(1,1)`, Khóa Ngoại & Dữ Liệu Bằng `SSMA (SQL Server Migration Assistant)` Kèm Kịch Bản Kiểm Toán Khớp Số Dòng – Tổng Tiền `100%`!): Không bao giờ tin mù quáng công cụ tự động; chạy truy vấn đối chiếu số lượng bản ghi, tổng phát sinh; Day 4 (Kết Nối `DSN-Less ODBC` Hiện Đại Với `ODBC Driver 18 for SQL Server` Trong `Excel & Access VBA`: Không Phải Đi Cấu Hình `Control Panel ODBC` Thủ Công Trên 50 Máy Nhân Viên!): Quản lý chuỗi kết nối tập trung hỗ trợ cả xác thực `Windows Integrated` lẫn `SQL Auth` có mã hóa đườ; Day 5 (Thiết Kế `T-SQL Views` Nối Sẵn Nhiều Bảng Trên Máy Chủ Làm Nguồn Cho Màn Hình Tra Cứu Access & Báo Cáo Excel (Kèm Thủ Thuật Gắn Chỉ Mục Khóa Ảo `CREATE UNIQUE INDEX` Bên Phía Access)!): Nếu nối bảng Linked Table tới `SQL View` mà không khai báo cột định danh duy nhất, Access sẽ chỉ cho; Day 6 (Gỡ Bẫy Làm Chậm Biểu Mẫu Sau Khi Lên SQL Server: Không Mở `Form` Tải Toàn Bộ 1 Triệu Dòng (`SELECT * FROM tblInvoices`) Rồi Mới Lọc Cục Bộ — Phải Mở Với `WHERE 1=0` Hoặc Chỉ Nạp Đúng 1 Đơn Hàng Cần Sửa!): Đổi một dòng `RecordSource` từ tải toàn bảng sang tải theo mã đơn hàng làm thời gian mở biểu mẫu giả
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Ôn Tập Nửa Đầu Chương 1: Kiểm Tra Trọn Quy Trình Di Trú Sạch Lỗi `#Deleted`, Kết Nối `DSN-Less`, `dbSeeChanges` & Mở Biểu Mẫu Lọc Phía Máy Chủ Dưới `30ms` (Đảm bảo phần mềm hiện tại chạy trên nền SQL Server êm ái hơn hẳn lúc còn chạy tệp mạng LAN)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun chèn phiếu cha trên SQL Server lấy ngay `OrderID` mới để chèn các dòng hàng con `modDbSeeChangesIdentity.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun chèn phiếu cha trên SQL Server lấy ngay `OrderID` mới để chèn các dòng hàng con `modDbSeeChangesIdentity.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quên tham số `OpenRecordset(..., dbOpenDynaset, dbSeeChanges)` trên bảng SQL Server có cột `IDE
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lấy Lại Chính Xác Mã Khóa Chính Tự Tăng `IDENTITY` Vừa Chèn Trên SQL Server Trong `DAO` (`dbSeeChanges` Bắt Buộc!) & `T-SQL SCOPE_IDENTITY()` (Tránh Bẫy @@IDENTITY Bị Lệch Khi Bảng Có Trigger)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quên tham số `OpenRecordset(..., dbOpenDynaset, dbSeeChanges)` trên bảng SQL Server có cột `IDENTITY` sẽ lập tức văng lỗi Runtime `3622`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun chèn phiếu cha trên SQL Server lấy ngay `OrderID` mới để chèn các dòng hàng con `modDbSeeChangesIdentity.bas`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun chèn phiếu cha trên SQL Server lấy ngay `OrderID` mới để chèn các dòng hàng con `modDbSeeChangesIdentity.bas`

**Tags:** #off5_sqlserver_upsizing_hybrid #day7 #dbseechanges_identity_rule #scope_identity_vs_global

---

## Day 8 — Ôn Tập Nửa Đầu Chương 1: Kiểm Tra Trọn Quy Trình Di Trú Sạch Lỗi `#Deleted`, Kết Nối `DSN-Less`, `dbSeeChanges` & Mở Biểu Mẫu Lọc Phía Máy Chủ Dưới `30ms`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Kiến trúc File-Server vs Client-Server, Cài đặt SQL Server Express/Developer, Ánh xạ kiểu dữ liệu chuẩn (datetime2, decimal, bit NOT NULL, rowversion chống #Deleted), Di trú SSMA & đối soát, DSN-Less ODBC Driver 18 & SQL Views có khóa ảo | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo phần mềm hiện tại chạy trên nền SQL Server êm ái hơn hẳn lúc còn chạy tệp mạng LAN
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Kết Nối `DSN-Less ODBC` Hiện Đại Với `ODBC Driver 18 for SQL Server` Trong `Excel & Access VBA`: Không Phải Đi Cấu Hình `Control Panel ODBC` Thủ Công Trên 50 Máy Nhân Viên!): Quản lý chuỗi kết nối tập trung hỗ trợ cả xác thực `Windows Integrated` lẫn `SQL Auth` có mã hóa đườ; Day 5 (Thiết Kế `T-SQL Views` Nối Sẵn Nhiều Bảng Trên Máy Chủ Làm Nguồn Cho Màn Hình Tra Cứu Access & Báo Cáo Excel (Kèm Thủ Thuật Gắn Chỉ Mục Khóa Ảo `CREATE UNIQUE INDEX` Bên Phía Access)!): Nếu nối bảng Linked Table tới `SQL View` mà không khai báo cột định danh duy nhất, Access sẽ chỉ cho; Day 6 (Gỡ Bẫy Làm Chậm Biểu Mẫu Sau Khi Lên SQL Server: Không Mở `Form` Tải Toàn Bộ 1 Triệu Dòng (`SELECT * FROM tblInvoices`) Rồi Mới Lọc Cục Bộ — Phải Mở Với `WHERE 1=0` Hoặc Chỉ Nạp Đúng 1 Đơn Hàng Cần Sửa!): Đổi một dòng `RecordSource` từ tải toàn bảng sang tải theo mã đơn hàng làm thời gian mở biểu mẫu giả; Day 7 (Lấy Lại Chính Xác Mã Khóa Chính Tự Tăng `IDENTITY` Vừa Chèn Trên SQL Server Trong `DAO` (`dbSeeChanges` Bắt Buộc!) & `T-SQL SCOPE_IDENTITY()` (Tránh Bẫy @@IDENTITY Bị Lệch Khi Bảng Có Trigger)!): Quên tham số `OpenRecordset(..., dbOpenDynaset, dbSeeChanges)` trên bảng SQL Server có cột `IDENTITY
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ chuyển đổi thành công cơ sở dữ liệu mẫu lên `SQL Server` `u01_clean_upsize_lab/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ chuyển đổi thành công cơ sở dữ liệu mẫu lên `SQL Server` `u01_clean_upsize_lab/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo phần mềm hiện tại chạy trên nền SQL Server êm ái hơn hẳn lúc còn chạy tệp mạng LAN
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Nửa Đầu Chương 1: Kiểm Tra Trọn Quy Trình Di Trú Sạch Lỗi `#Deleted`, Kết Nối `DSN-Less`, `dbSeeChanges` & Mở Biểu Mẫu Lọc Phía Máy Chủ Dưới `30ms`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo phần mềm hiện tại chạy trên nền SQL Server êm ái hơn hẳn lúc còn chạy tệp mạng LAN
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ chuyển đổi thành công cơ sở dữ liệu mẫu lên `SQL Server` `u01_clean_upsize_lab/`
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ chuyển đổi thành công cơ sở dữ liệu mẫu lên `SQL Server` `u01_clean_upsize_lab/`

**Tags:** #off5_sqlserver_upsizing_hybrid #day8 #review #dsnless_rowversion_views #dbseechanges_mastery

---

## Day 9 — Vũ Khí Tăng Tốc Gấp 50 Lần — `Access Pass-Through Query`: Gửi Nguyên Văn Câu Lệnh `T-SQL` Chạy Thẳng Trên Máy Chủ Bỏ Qua Hoàn Toàn Bộ Phân Tích Trung Gian `ACE/Jet`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Truy vấn xuyên thấu Pass-Through Queries bỏ qua ACE/Jet, Sức mạnh T-SQL hiện đại (Window Functions OVER, Đệ quy CTE cho cây BOM), Stored Procedures giao dịch nguyên tử XACT_ABORT, Truyền bảng tham số TVP/JSON từ Excel/VBA & Tối ưu Execution Plan | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết hàm VBA thay đổi động thuộc tính `qdf.SQL` của `Pass-Through Query` để truyền tham số báo cáo linh hoạt và an toàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Sức Mạnh Phân Tích Đỉnh Cao Của `T-SQL Window Functions` (`SUM() OVER(PARTITION BY ... ORDER BY ... ROWS UNBOUNDED PRECEDING)`, `LAG / LEAD` So Sánh Kỳ Trước, `ROW_NUMBER / DENSE_RANK`)! (Bài toán tính tồn kho lũy kế trên Access SQL tốn truy vấn con `O(N^2)` ì ạch, nhưng lên `T-SQL SUM() OVER(...)` tính 1 t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung thực thi truy vấn `Pass-Through` động cho báo cáo lớn và danh sách ComboBox `modPassThroughEngine.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung thực thi truy vấn `Pass-Through` động cho báo cáo lớn và danh sách ComboBox `modPassThroughEngine.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết hàm VBA thay đổi động thuộc tính `qdf.SQL` của `Pass-Through Query` để truyền tham số báo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Vũ Khí Tăng Tốc Gấp 50 Lần — `Access Pass-Through Query`: Gửi Nguyên Văn Câu Lệnh `T-SQL` Chạy Thẳng Trên Máy Chủ Bỏ Qua Hoàn Toàn Bộ Phân Tích Trung Gian `ACE/Jet`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết hàm VBA thay đổi động thuộc tính `qdf.SQL` của `Pass-Through Query` để truyền tham số báo cáo linh hoạt và an toàn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung thực thi truy vấn `Pass-Through` động cho báo cáo lớn và danh sách ComboBox `modPassThroughEngine.bas`
- Sản phẩm đầu ra tự kiểm chứng: Khung thực thi truy vấn `Pass-Through` động cho báo cáo lớn và danh sách ComboBox `modPassThroughEngine.bas`

**Tags:** #off5_sqlserver_upsizing_hybrid #day9 #access_passthrough_tsql #bypass_jet_query_engine

---

## Day 10 — Sức Mạnh Phân Tích Đỉnh Cao Của `T-SQL Window Functions` (`SUM() OVER(PARTITION BY ... ORDER BY ... ROWS UNBOUNDED PRECEDING)`, `LAG / LEAD` So Sánh Kỳ Trước, `ROW_NUMBER / DENSE_RANK`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Truy vấn xuyên thấu Pass-Through Queries bỏ qua ACE/Jet, Sức mạnh T-SQL hiện đại (Window Functions OVER, Đệ quy CTE cho cây BOM), Stored Procedures giao dịch nguyên tử XACT_ABORT, Truyền bảng tham số TVP/JSON từ Excel/VBA & Tối ưu Execution Plan | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bài toán tính tồn kho lũy kế trên Access SQL tốn truy vấn con `O(N^2)` ì ạch, nhưng lên `T-SQL SUM() OVER(...)` tính 1 triệu dòng chỉ mất `0.2 Giây`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Vũ Khí Tăng Tốc Gấp 50 Lần — `Access Pass-Through Query`: Gửi Nguyên Văn Câu Lệnh `T-SQL` Chạy Thẳng Trên Máy Chủ Bỏ Qua Hoàn Toàn Bộ Phân Tích Trung Gian `ACE/Jet`!): Viết hàm VBA thay đổi động thuộc tính `qdf.SQL` của `Pass-Through Query` để truyền tham số báo cáo l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Truy Vấn Đệ Quy `WITH RecursiveCTE AS (...)` Trong `T-SQL`: Nổ Tung Cây Định Mức Nguyên Vật Liệu `BOM` Đa Cấp (Thành Phẩm → Bán Thành Phẩm → Linh Kiện → Hạt Nhựa) & Cây Tài Khoản Không Giới Hạn Độ Sâu! (Tính chính xác cần mua bao nhiêu kg nguyên liệu thô để sản xuất 5.000 sản phẩm hoàn chỉnh qua 6 tầng lắp ráp!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 10 báo cáo phân tích tồn kho lũy kế, tăng trưởng `MoM/YoY` và xếp hạng ABC bằng `Window Functions` `05_tsql_window_reports.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 10 báo cáo phân tích tồn kho lũy kế, tăng trưởng `MoM/YoY` và xếp hạng ABC bằng `Window Functions` `05_tsql_window_reports.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bài toán tính tồn kho lũy kế trên Access SQL tốn truy vấn con `O(N^2)` ì ạch, nhưng lên `T-SQL
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Sức Mạnh Phân Tích Đỉnh Cao Của `T-SQL Window Functions` (`SUM() OVER(PARTITION BY ... ORDER BY ... ROWS UNBOUNDED PRECEDING)`, `LAG / LEAD` So Sánh Kỳ Trước, `ROW_NUMBER / DENSE_RANK`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bài toán tính tồn kho lũy kế trên Access SQL tốn truy vấn con `O(N^2)` ì ạch, nhưng lên `T-SQL SUM() OVER(...)` tính 1 triệu dòng chỉ mất `0.2 Giây`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 10 báo cáo phân tích tồn kho lũy kế, tăng trưởng `MoM/YoY` và xếp hạng ABC bằng `Window Functions` `05_tsql_window_reports.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ 10 báo cáo phân tích tồn kho lũy kế, tăng trưởng `MoM/YoY` và xếp hạng ABC bằng `Window Functions` `05_tsql_window_reports.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day10 #tsql_window_functions #fast_running_total_over

---

## Day 11 — Truy Vấn Đệ Quy `WITH RecursiveCTE AS (...)` Trong `T-SQL`: Nổ Tung Cây Định Mức Nguyên Vật Liệu `BOM` Đa Cấp (Thành Phẩm → Bán Thành Phẩm → Linh Kiện → Hạt Nhựa) & Cây Tài Khoản Không Giới Hạn Độ Sâu!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Truy vấn xuyên thấu Pass-Through Queries bỏ qua ACE/Jet, Sức mạnh T-SQL hiện đại (Window Functions OVER, Đệ quy CTE cho cây BOM), Stored Procedures giao dịch nguyên tử XACT_ABORT, Truyền bảng tham số TVP/JSON từ Excel/VBA & Tối ưu Execution Plan | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính chính xác cần mua bao nhiêu kg nguyên liệu thô để sản xuất 5.000 sản phẩm hoàn chỉnh qua 6 tầng lắp ráp!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Vũ Khí Tăng Tốc Gấp 50 Lần — `Access Pass-Through Query`: Gửi Nguyên Văn Câu Lệnh `T-SQL` Chạy Thẳng Trên Máy Chủ Bỏ Qua Hoàn Toàn Bộ Phân Tích Trung Gian `ACE/Jet`!): Viết hàm VBA thay đổi động thuộc tính `qdf.SQL` của `Pass-Through Query` để truyền tham số báo cáo l; Day 10 (Sức Mạnh Phân Tích Đỉnh Cao Của `T-SQL Window Functions` (`SUM() OVER(PARTITION BY ... ORDER BY ... ROWS UNBOUNDED PRECEDING)`, `LAG / LEAD` So Sánh Kỳ Trước, `ROW_NUMBER / DENSE_RANK`)!): Bài toán tính tồn kho lũy kế trên Access SQL tốn truy vấn con `O(N^2)` ì ạch, nhưng lên `T-SQL SUM()
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Thiết Kế `T-SQL Stored Procedures` Chuẩn Mực Cho Nghiệp Vụ Tài Chính – Kho: Bật `SET NOCOUNT ON; SET XACT_ABORT ON;`, Khối `BEGIN TRY ... BEGIN TRAN ... COMMIT ... BEGIN CATCH`! (Thiếu `SET NOCOUNT ON` làm dòng thông báo `(1 row affected)` đánh lừa `ADODB` tưởng là một tập kết quả rỗng! Thiếu `XACT)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Truy vấn nổ định mức vật tư `Multi-Level BOM Explosion` và tính giá thành kế hoạch `06_recursive_bom_costing.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Truy vấn nổ định mức vật tư `Multi-Level BOM Explosion` và tính giá thành kế hoạch `06_recursive_bom_costing.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính chính xác cần mua bao nhiêu kg nguyên liệu thô để sản xuất 5.000 sản phẩm hoàn chỉnh qua 6
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Vấn Đệ Quy `WITH RecursiveCTE AS (...)` Trong `T-SQL`: Nổ Tung Cây Định Mức Nguyên Vật Liệu `BOM` Đa Cấp (Thành Phẩm → Bán Thành Phẩm → Linh Kiện → Hạt Nhựa) & Cây Tài Khoản Không Giới Hạn Độ Sâu!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính chính xác cần mua bao nhiêu kg nguyên liệu thô để sản xuất 5.000 sản phẩm hoàn chỉnh qua 6 tầng lắp ráp!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Truy vấn nổ định mức vật tư `Multi-Level BOM Explosion` và tính giá thành kế hoạch `06_recursive_bom_costing.sql`
- Sản phẩm đầu ra tự kiểm chứng: Truy vấn nổ định mức vật tư `Multi-Level BOM Explosion` và tính giá thành kế hoạch `06_recursive_bom_costing.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day11 #recursive_cte_bom_tree #manufacturing_mrp_explosion

---

## Day 12 — Thiết Kế `T-SQL Stored Procedures` Chuẩn Mực Cho Nghiệp Vụ Tài Chính – Kho: Bật `SET NOCOUNT ON; SET XACT_ABORT ON;`, Khối `BEGIN TRY ... BEGIN TRAN ... COMMIT ... BEGIN CATCH`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Truy vấn xuyên thấu Pass-Through Queries bỏ qua ACE/Jet, Sức mạnh T-SQL hiện đại (Window Functions OVER, Đệ quy CTE cho cây BOM), Stored Procedures giao dịch nguyên tử XACT_ABORT, Truyền bảng tham số TVP/JSON từ Excel/VBA & Tối ưu Execution Plan | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiếu `SET NOCOUNT ON` làm dòng thông báo `(1 row affected)` đánh lừa `ADODB` tưởng là một tập kết quả rỗng! Thiếu `XACT_ABORT ON` có thể để lọt giao dịch treo khi hết thời gian chờ!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Vũ Khí Tăng Tốc Gấp 50 Lần — `Access Pass-Through Query`: Gửi Nguyên Văn Câu Lệnh `T-SQL` Chạy Thẳng Trên Máy Chủ Bỏ Qua Hoàn Toàn Bộ Phân Tích Trung Gian `ACE/Jet`!): Viết hàm VBA thay đổi động thuộc tính `qdf.SQL` của `Pass-Through Query` để truyền tham số báo cáo l; Day 10 (Sức Mạnh Phân Tích Đỉnh Cao Của `T-SQL Window Functions` (`SUM() OVER(PARTITION BY ... ORDER BY ... ROWS UNBOUNDED PRECEDING)`, `LAG / LEAD` So Sánh Kỳ Trước, `ROW_NUMBER / DENSE_RANK`)!): Bài toán tính tồn kho lũy kế trên Access SQL tốn truy vấn con `O(N^2)` ì ạch, nhưng lên `T-SQL SUM(); Day 11 (Truy Vấn Đệ Quy `WITH RecursiveCTE AS (...)` Trong `T-SQL`: Nổ Tung Cây Định Mức Nguyên Vật Liệu `BOM` Đa Cấp (Thành Phẩm → Bán Thành Phẩm → Linh Kiện → Hạt Nhựa) & Cây Tài Khoản Không Giới Hạn Độ Sâu!): Tính chính xác cần mua bao nhiêu kg nguyên liệu thô để sản xuất 5.000 sản phẩm hoàn chỉnh qua 6 tầng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Gọi `Stored Procedures` Từ `Excel & Access VBA` Qua `ADODB.Command` Có Tham Số Đầu Vào/Đầu Ra (`adParamOutput`, Mã Trả Về & Đọc Nhiều Recordset Liên Tiếp Bằng .NextRecordset)! (Một lượt gọi mạng duy nhất trả về đồng thời cả Đầu phiếu, Danh sách dòng chi tiết và Lịch sử thanh toán về nạp lên biểu )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ `Stored Procedures` ghi sổ hóa đơn, trừ kho FIFO và khóa kỳ kế toán theo chuẩn TT200 2025–2026 `07_transactional_sprocs.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ `Stored Procedures` ghi sổ hóa đơn, trừ kho FIFO và khóa kỳ kế toán theo chuẩn TT200 2025–2026 `07_transactional_sprocs.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiếu `SET NOCOUNT ON` làm dòng thông báo `(1 row affected)` đánh lừa `ADODB` tưởng là một tập
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế `T-SQL Stored Procedures` Chuẩn Mực Cho Nghiệp Vụ Tài Chính – Kho: Bật `SET NOCOUNT ON; SET XACT_ABORT ON;`, Khối `BEGIN TRY ... BEGIN TRAN ... COMMIT ... BEGIN CATCH`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiếu `SET NOCOUNT ON` làm dòng thông báo `(1 row affected)` đánh lừa `ADODB` tưởng là một tập kết quả rỗng! Thiếu `XACT_ABORT ON` có thể để lọt giao dịch treo khi hết thời gian chờ!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ `Stored Procedures` ghi sổ hóa đơn, trừ kho FIFO và khóa kỳ kế toán theo chuẩn TT200 2025–2026 `07_transactional_sprocs.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ `Stored Procedures` ghi sổ hóa đơn, trừ kho FIFO và khóa kỳ kế toán theo chuẩn TT200 2025–2026 `07_transactional_sprocs.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day12 #set_nocount_xact_abort #tsql_try_catch_tran

---

## Day 13 — Gọi `Stored Procedures` Từ `Excel & Access VBA` Qua `ADODB.Command` Có Tham Số Đầu Vào/Đầu Ra (`adParamOutput`, Mã Trả Về & Đọc Nhiều Recordset Liên Tiếp Bằng .NextRecordset)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Truy vấn xuyên thấu Pass-Through Queries bỏ qua ACE/Jet, Sức mạnh T-SQL hiện đại (Window Functions OVER, Đệ quy CTE cho cây BOM), Stored Procedures giao dịch nguyên tử XACT_ABORT, Truyền bảng tham số TVP/JSON từ Excel/VBA & Tối ưu Execution Plan | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Một lượt gọi mạng duy nhất trả về đồng thời cả Đầu phiếu, Danh sách dòng chi tiết và Lịch sử thanh toán về nạp lên biểu mẫu!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Vũ Khí Tăng Tốc Gấp 50 Lần — `Access Pass-Through Query`: Gửi Nguyên Văn Câu Lệnh `T-SQL` Chạy Thẳng Trên Máy Chủ Bỏ Qua Hoàn Toàn Bộ Phân Tích Trung Gian `ACE/Jet`!): Viết hàm VBA thay đổi động thuộc tính `qdf.SQL` của `Pass-Through Query` để truyền tham số báo cáo l; Day 10 (Sức Mạnh Phân Tích Đỉnh Cao Của `T-SQL Window Functions` (`SUM() OVER(PARTITION BY ... ORDER BY ... ROWS UNBOUNDED PRECEDING)`, `LAG / LEAD` So Sánh Kỳ Trước, `ROW_NUMBER / DENSE_RANK`)!): Bài toán tính tồn kho lũy kế trên Access SQL tốn truy vấn con `O(N^2)` ì ạch, nhưng lên `T-SQL SUM(); Day 11 (Truy Vấn Đệ Quy `WITH RecursiveCTE AS (...)` Trong `T-SQL`: Nổ Tung Cây Định Mức Nguyên Vật Liệu `BOM` Đa Cấp (Thành Phẩm → Bán Thành Phẩm → Linh Kiện → Hạt Nhựa) & Cây Tài Khoản Không Giới Hạn Độ Sâu!): Tính chính xác cần mua bao nhiêu kg nguyên liệu thô để sản xuất 5.000 sản phẩm hoàn chỉnh qua 6 tầng; Day 12 (Thiết Kế `T-SQL Stored Procedures` Chuẩn Mực Cho Nghiệp Vụ Tài Chính – Kho: Bật `SET NOCOUNT ON; SET XACT_ABORT ON;`, Khối `BEGIN TRY ... BEGIN TRAN ... COMMIT ... BEGIN CATCH`!): Thiếu `SET NOCOUNT ON` làm dòng thông báo `(1 row affected)` đánh lừa `ADODB` tưởng là một tập kết q
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Tuyệt Chiêu Gửi Cả Hóa Đơn (Đầu Phiếu + 50 Dòng Hàng) Từ `VBA / Excel` Lên `SQL Server` Trong Đúng `1` Lượt Gọi Duy Nhất Bằng Chuỗi `JSON` + Hàm OPENJSON(...) WITH (...)! (Thay vì gọi 51 lần mạng qua lại dễ đứt nửa chừng, đóng gói thành 1 gói JSON để `Stored Procedure` bóc tách và chèn nguyê)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp bọc `clsSqlCommandRunner` gọi thủ tục lưu trữ gọn sạch không rò rỉ kết nối `clsSqlCommandRunner.cls`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp bọc `clsSqlCommandRunner` gọi thủ tục lưu trữ gọn sạch không rò rỉ kết nối `clsSqlCommandRunner.cls`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Một lượt gọi mạng duy nhất trả về đồng thời cả Đầu phiếu, Danh sách dòng chi tiết và Lịch sử th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gọi `Stored Procedures` Từ `Excel & Access VBA` Qua `ADODB.Command` Có Tham Số Đầu Vào/Đầu Ra (`adParamOutput`, Mã Trả Về & Đọc Nhiều Recordset Liên Tiếp Bằng .NextRecordset)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Một lượt gọi mạng duy nhất trả về đồng thời cả Đầu phiếu, Danh sách dòng chi tiết và Lịch sử thanh toán về nạp lên biểu mẫu!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp bọc `clsSqlCommandRunner` gọi thủ tục lưu trữ gọn sạch không rò rỉ kết nối `clsSqlCommandRunner.cls`
- Sản phẩm đầu ra tự kiểm chứng: Lớp bọc `clsSqlCommandRunner` gọi thủ tục lưu trữ gọn sạch không rò rỉ kết nối `clsSqlCommandRunner.cls`

**Tags:** #off5_sqlserver_upsizing_hybrid #day13 #adodb_command_parameters #multiple_nextrecordset_vba

---

## Day 14 — Tuyệt Chiêu Gửi Cả Hóa Đơn (Đầu Phiếu + 50 Dòng Hàng) Từ `VBA / Excel` Lên `SQL Server` Trong Đúng `1` Lượt Gọi Duy Nhất Bằng Chuỗi `JSON` + Hàm OPENJSON(...) WITH (...)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Truy vấn xuyên thấu Pass-Through Queries bỏ qua ACE/Jet, Sức mạnh T-SQL hiện đại (Window Functions OVER, Đệ quy CTE cho cây BOM), Stored Procedures giao dịch nguyên tử XACT_ABORT, Truyền bảng tham số TVP/JSON từ Excel/VBA & Tối ưu Execution Plan | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay vì gọi 51 lần mạng qua lại dễ đứt nửa chừng, đóng gói thành 1 gói JSON để `Stored Procedure` bóc tách và chèn nguyên tử trong 3 mili-giây!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Sức Mạnh Phân Tích Đỉnh Cao Của `T-SQL Window Functions` (`SUM() OVER(PARTITION BY ... ORDER BY ... ROWS UNBOUNDED PRECEDING)`, `LAG / LEAD` So Sánh Kỳ Trước, `ROW_NUMBER / DENSE_RANK`)!): Bài toán tính tồn kho lũy kế trên Access SQL tốn truy vấn con `O(N^2)` ì ạch, nhưng lên `T-SQL SUM(); Day 11 (Truy Vấn Đệ Quy `WITH RecursiveCTE AS (...)` Trong `T-SQL`: Nổ Tung Cây Định Mức Nguyên Vật Liệu `BOM` Đa Cấp (Thành Phẩm → Bán Thành Phẩm → Linh Kiện → Hạt Nhựa) & Cây Tài Khoản Không Giới Hạn Độ Sâu!): Tính chính xác cần mua bao nhiêu kg nguyên liệu thô để sản xuất 5.000 sản phẩm hoàn chỉnh qua 6 tầng; Day 12 (Thiết Kế `T-SQL Stored Procedures` Chuẩn Mực Cho Nghiệp Vụ Tài Chính – Kho: Bật `SET NOCOUNT ON; SET XACT_ABORT ON;`, Khối `BEGIN TRY ... BEGIN TRAN ... COMMIT ... BEGIN CATCH`!): Thiếu `SET NOCOUNT ON` làm dòng thông báo `(1 row affected)` đánh lừa `ADODB` tưởng là một tập kết q; Day 13 (Gọi `Stored Procedures` Từ `Excel & Access VBA` Qua `ADODB.Command` Có Tham Số Đầu Vào/Đầu Ra (`adParamOutput`, Mã Trả Về & Đọc Nhiều Recordset Liên Tiếp Bằng .NextRecordset)!): Một lượt gọi mạng duy nhất trả về đồng thời cả Đầu phiếu, Danh sách dòng chi tiết và Lịch sử thanh t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Đọc Biểu Đồ Kế Hoạch Thực Thi Thực Tế Trên `SSMS (Actual Execution Plan)`: Phân Biệt `Index Seek` (Tia Chớp) vs `Table/Index Scan` (Quét Toàn Bảng), `Key Lookup` & Chỉ Mục Bao Phủ CREATE INDEX ... INCLUDE (...)! (Thêm mệnh đề `INCLUDE (SoLuong, ThanhTien)` giúp máy chủ trả kết quả ngay từ lá chỉ mục mà không cần nhảy ngược về bảng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thủ tục `usp_SaveOrderFromJson` dùng `OPENJSON` kèm hàm đóng gói JSON mảng VBA `08_openjson_atomic_save.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thủ tục `usp_SaveOrderFromJson` dùng `OPENJSON` kèm hàm đóng gói JSON mảng VBA `08_openjson_atomic_save.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay vì gọi 51 lần mạng qua lại dễ đứt nửa chừng, đóng gói thành 1 gói JSON để `Stored Procedur
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tuyệt Chiêu Gửi Cả Hóa Đơn (Đầu Phiếu + 50 Dòng Hàng) Từ `VBA / Excel` Lên `SQL Server` Trong Đúng `1` Lượt Gọi Duy Nhất Bằng Chuỗi `JSON` + Hàm OPENJSON(...) WITH (...)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay vì gọi 51 lần mạng qua lại dễ đứt nửa chừng, đóng gói thành 1 gói JSON để `Stored Procedure` bóc tách và chèn nguyên tử trong 3 mili-giây!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thủ tục `usp_SaveOrderFromJson` dùng `OPENJSON` kèm hàm đóng gói JSON mảng VBA `08_openjson_atomic_save.sql`
- Sản phẩm đầu ra tự kiểm chứng: Thủ tục `usp_SaveOrderFromJson` dùng `OPENJSON` kèm hàm đóng gói JSON mảng VBA `08_openjson_atomic_save.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day14 #sqlserver_openjson_batch #single_roundtrip_master_detail

---

## Day 15 — Đọc Biểu Đồ Kế Hoạch Thực Thi Thực Tế Trên `SSMS (Actual Execution Plan)`: Phân Biệt `Index Seek` (Tia Chớp) vs `Table/Index Scan` (Quét Toàn Bảng), `Key Lookup` & Chỉ Mục Bao Phủ CREATE INDEX ... INCLUDE (...)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Truy vấn xuyên thấu Pass-Through Queries bỏ qua ACE/Jet, Sức mạnh T-SQL hiện đại (Window Functions OVER, Đệ quy CTE cho cây BOM), Stored Procedures giao dịch nguyên tử XACT_ABORT, Truyền bảng tham số TVP/JSON từ Excel/VBA & Tối ưu Execution Plan | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thêm mệnh đề `INCLUDE (SoLuong, ThanhTien)` giúp máy chủ trả kết quả ngay từ lá chỉ mục mà không cần nhảy ngược về bảng gốc!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Truy Vấn Đệ Quy `WITH RecursiveCTE AS (...)` Trong `T-SQL`: Nổ Tung Cây Định Mức Nguyên Vật Liệu `BOM` Đa Cấp (Thành Phẩm → Bán Thành Phẩm → Linh Kiện → Hạt Nhựa) & Cây Tài Khoản Không Giới Hạn Độ Sâu!): Tính chính xác cần mua bao nhiêu kg nguyên liệu thô để sản xuất 5.000 sản phẩm hoàn chỉnh qua 6 tầng; Day 12 (Thiết Kế `T-SQL Stored Procedures` Chuẩn Mực Cho Nghiệp Vụ Tài Chính – Kho: Bật `SET NOCOUNT ON; SET XACT_ABORT ON;`, Khối `BEGIN TRY ... BEGIN TRAN ... COMMIT ... BEGIN CATCH`!): Thiếu `SET NOCOUNT ON` làm dòng thông báo `(1 row affected)` đánh lừa `ADODB` tưởng là một tập kết q; Day 13 (Gọi `Stored Procedures` Từ `Excel & Access VBA` Qua `ADODB.Command` Có Tham Số Đầu Vào/Đầu Ra (`adParamOutput`, Mã Trả Về & Đọc Nhiều Recordset Liên Tiếp Bằng .NextRecordset)!): Một lượt gọi mạng duy nhất trả về đồng thời cả Đầu phiếu, Danh sách dòng chi tiết và Lịch sử thanh t; Day 14 (Tuyệt Chiêu Gửi Cả Hóa Đơn (Đầu Phiếu + 50 Dòng Hàng) Từ `VBA / Excel` Lên `SQL Server` Trong Đúng `1` Lượt Gọi Duy Nhất Bằng Chuỗi `JSON` + Hàm OPENJSON(...) WITH (...)!): Thay vì gọi 51 lần mạng qua lại dễ đứt nửa chừng, đóng gói thành 1 gói JSON để `Stored Procedure` bó
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Phòng Khám Lỗi Lai Ghép `Access + SQL Server`: Thảm Họa Ghép Bảng Cục Bộ `.accdb` Với `Linked SQL Table` (Kéo Cả Triệu Dòng Qua Mạng!), Lỗi Khóa Chết `Deadlock (Error 1205)` & Đọc Bẩn NOLOCK! (Dùng `WITH (NOLOCK)` bừa bãi trong báo cáo kế toán có thể đếm trùng hoặc bỏ sót dòng tiền đang di chuyển — hãy bật `READ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phòng thực hành đọc `Execution Plan` và tối ưu hóa 6 báo cáo lớn bằng `Covering Index` `09_covering_index_tuning.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phòng thực hành đọc `Execution Plan` và tối ưu hóa 6 báo cáo lớn bằng `Covering Index` `09_covering_index_tuning.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thêm mệnh đề `INCLUDE (SoLuong, ThanhTien)` giúp máy chủ trả kết quả ngay từ lá chỉ mục mà khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đọc Biểu Đồ Kế Hoạch Thực Thi Thực Tế Trên `SSMS (Actual Execution Plan)`: Phân Biệt `Index Seek` (Tia Chớp) vs `Table/Index Scan` (Quét Toàn Bảng), `Key Lookup` & Chỉ Mục Bao Phủ CREATE INDEX ... INCLUDE (...)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thêm mệnh đề `INCLUDE (SoLuong, ThanhTien)` giúp máy chủ trả kết quả ngay từ lá chỉ mục mà không cần nhảy ngược về bảng gốc!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phòng thực hành đọc `Execution Plan` và tối ưu hóa 6 báo cáo lớn bằng `Covering Index` `09_covering_index_tuning.sql`
- Sản phẩm đầu ra tự kiểm chứng: Phòng thực hành đọc `Execution Plan` và tối ưu hóa 6 báo cáo lớn bằng `Covering Index` `09_covering_index_tuning.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day15 #execution_plan_seek_scan #covering_index_include

---

## Day 16 — Phòng Khám Lỗi Lai Ghép `Access + SQL Server`: Thảm Họa Ghép Bảng Cục Bộ `.accdb` Với `Linked SQL Table` (Kéo Cả Triệu Dòng Qua Mạng!), Lỗi Khóa Chết `Deadlock (Error 1205)` & Đọc Bẩn NOLOCK!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Truy vấn xuyên thấu Pass-Through Queries bỏ qua ACE/Jet, Sức mạnh T-SQL hiện đại (Window Functions OVER, Đệ quy CTE cho cây BOM), Stored Procedures giao dịch nguyên tử XACT_ABORT, Truyền bảng tham số TVP/JSON từ Excel/VBA & Tối ưu Execution Plan | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng `WITH (NOLOCK)` bừa bãi trong báo cáo kế toán có thể đếm trùng hoặc bỏ sót dòng tiền đang di chuyển — hãy bật `READ_COMMITTED_SNAPSHOT` trên SQL Server!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Thiết Kế `T-SQL Stored Procedures` Chuẩn Mực Cho Nghiệp Vụ Tài Chính – Kho: Bật `SET NOCOUNT ON; SET XACT_ABORT ON;`, Khối `BEGIN TRY ... BEGIN TRAN ... COMMIT ... BEGIN CATCH`!): Thiếu `SET NOCOUNT ON` làm dòng thông báo `(1 row affected)` đánh lừa `ADODB` tưởng là một tập kết q; Day 13 (Gọi `Stored Procedures` Từ `Excel & Access VBA` Qua `ADODB.Command` Có Tham Số Đầu Vào/Đầu Ra (`adParamOutput`, Mã Trả Về & Đọc Nhiều Recordset Liên Tiếp Bằng .NextRecordset)!): Một lượt gọi mạng duy nhất trả về đồng thời cả Đầu phiếu, Danh sách dòng chi tiết và Lịch sử thanh t; Day 14 (Tuyệt Chiêu Gửi Cả Hóa Đơn (Đầu Phiếu + 50 Dòng Hàng) Từ `VBA / Excel` Lên `SQL Server` Trong Đúng `1` Lượt Gọi Duy Nhất Bằng Chuỗi `JSON` + Hàm OPENJSON(...) WITH (...)!): Thay vì gọi 51 lần mạng qua lại dễ đứt nửa chừng, đóng gói thành 1 gói JSON để `Stored Procedure` bó; Day 15 (Đọc Biểu Đồ Kế Hoạch Thực Thi Thực Tế Trên `SSMS (Actual Execution Plan)`: Phân Biệt `Index Seek` (Tia Chớp) vs `Table/Index Scan` (Quét Toàn Bảng), `Key Lookup` & Chỉ Mục Bao Phủ CREATE INDEX ... INCLUDE (...)!): Thêm mệnh đề `INCLUDE (SoLuong, ThanhTien)` giúp máy chủ trả kết quả ngay từ lá chỉ mục mà không cần
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Kiến Trúc `DSN-Less + Pass-Through + Window Functions + Stored Procedures OPENJSON + RCSI` (Xác nhận hệ thống vận hành mượt với hàng triệu dòng dữ liệu và 0 xung đột đọc–ghi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản bật cô lập ảnh chụp `RCSI` để người đọc không bao giờ chặn người ghi trên SQL Server `10_enable_rcsi_isolation.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản bật cô lập ảnh chụp `RCSI` để người đọc không bao giờ chặn người ghi trên SQL Server `10_enable_rcsi_isolation.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng `WITH (NOLOCK)` bừa bãi trong báo cáo kế toán có thể đếm trùng hoặc bỏ sót dòng tiền đang
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Khám Lỗi Lai Ghép `Access + SQL Server`: Thảm Họa Ghép Bảng Cục Bộ `.accdb` Với `Linked SQL Table` (Kéo Cả Triệu Dòng Qua Mạng!), Lỗi Khóa Chết `Deadlock (Error 1205)` & Đọc Bẩn NOLOCK!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `WITH (NOLOCK)` bừa bãi trong báo cáo kế toán có thể đếm trùng hoặc bỏ sót dòng tiền đang di chuyển — hãy bật `READ_COMMITTED_SNAPSHOT` trên SQL Server!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản bật cô lập ảnh chụp `RCSI` để người đọc không bao giờ chặn người ghi trên SQL Server `10_enable_rcsi_isolation.sql`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản bật cô lập ảnh chụp `RCSI` để người đọc không bao giờ chặn người ghi trên SQL Server `10_enable_rcsi_isolation.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day16 #read_committed_snapshot #heterogeneous_join_hazard

---

## Day 17 — Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Kiến Trúc `DSN-Less + Pass-Through + Window Functions + Stored Procedures OPENJSON + RCSI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 1: Kiến Trúc Lai `Access / Excel + SQL Server`, Di Trú Dữ Liệu Sạch Không Lỗi `#Deleted`, Kết Nối `DSN-Less ODBC` & Đẩy Tải `T-SQL Views / Pass-Through / Stored Procedures` | Unit: Truy vấn xuyên thấu Pass-Through Queries bỏ qua ACE/Jet, Sức mạnh T-SQL hiện đại (Window Functions OVER, Đệ quy CTE cho cây BOM), Stored Procedures giao dịch nguyên tử XACT_ABORT, Truyền bảng tham số TVP/JSON từ Excel/VBA & Tối ưu Execution Plan | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác nhận hệ thống vận hành mượt với hàng triệu dòng dữ liệu và 0 xung đột đọc–ghi
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Gọi `Stored Procedures` Từ `Excel & Access VBA` Qua `ADODB.Command` Có Tham Số Đầu Vào/Đầu Ra (`adParamOutput`, Mã Trả Về & Đọc Nhiều Recordset Liên Tiếp Bằng .NextRecordset)!): Một lượt gọi mạng duy nhất trả về đồng thời cả Đầu phiếu, Danh sách dòng chi tiết và Lịch sử thanh t; Day 14 (Tuyệt Chiêu Gửi Cả Hóa Đơn (Đầu Phiếu + 50 Dòng Hàng) Từ `VBA / Excel` Lên `SQL Server` Trong Đúng `1` Lượt Gọi Duy Nhất Bằng Chuỗi `JSON` + Hàm OPENJSON(...) WITH (...)!): Thay vì gọi 51 lần mạng qua lại dễ đứt nửa chừng, đóng gói thành 1 gói JSON để `Stored Procedure` bó; Day 15 (Đọc Biểu Đồ Kế Hoạch Thực Thi Thực Tế Trên `SSMS (Actual Execution Plan)`: Phân Biệt `Index Seek` (Tia Chớp) vs `Table/Index Scan` (Quét Toàn Bảng), `Key Lookup` & Chỉ Mục Bao Phủ CREATE INDEX ... INCLUDE (...)!): Thêm mệnh đề `INCLUDE (SoLuong, ThanhTien)` giúp máy chủ trả kết quả ngay từ lá chỉ mục mà không cần; Day 16 (Phòng Khám Lỗi Lai Ghép `Access + SQL Server`: Thảm Họa Ghép Bảng Cục Bộ `.accdb` Với `Linked SQL Table` (Kéo Cả Triệu Dòng Qua Mạng!), Lỗi Khóa Chết `Deadlock (Error 1205)` & Đọc Bẩn NOLOCK!): Dùng `WITH (NOLOCK)` bừa bãi trong báo cáo kế toán có thể đếm trùng hoặc bỏ sót dòng tiền đang di ch
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ sổ cái và kho vận chạy hoàn toàn bằng `Stored Procedures` từ giao diện Office `ch01_tsql_hybrid_hub/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ sổ cái và kho vận chạy hoàn toàn bằng `Stored Procedures` từ giao diện Office `ch01_tsql_hybrid_hub/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác nhận hệ thống vận hành mượt với hàng triệu dòng dữ liệu và 0 xung đột đọc–ghi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Toàn Chương 1: Tổng Kiểm Tra Kiến Trúc `DSN-Less + Pass-Through + Window Functions + Stored Procedures OPENJSON + RCSI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác nhận hệ thống vận hành mượt với hàng triệu dòng dữ liệu và 0 xung đột đọc–ghi
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ sổ cái và kho vận chạy hoàn toàn bằng `Stored Procedures` từ giao diện Office `ch01_tsql_hybrid_hub/`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ sổ cái và kho vận chạy hoàn toàn bằng `Stored Procedures` từ giao diện Office `ch01_tsql_hybrid_hub/`

**Tags:** #off5_sqlserver_upsizing_hybrid #day17 #review #openjson_sprocs_rcsi #window_functions_cte

---

# Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày)

## Day 18 — Bảo Mật Cốt Tử Cho Kiến Trúc Office + SQL: Thu Hồi Quyền `INSERT / UPDATE / DELETE` Trực Tiếp Trên Bảng Gốc — Chỉ Cấp Quyền `SELECT` Trên `Views` Và `EXECUTE` Trên Stored Procedures (Ownership Chaining)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngăn chặn hoàn toàn rủi ro nhân viên biết mật khẩu kết nối tự mở Excel/DBeaver nối thẳng vào máy chủ sửa trộm hoặc xóa nhầm bảng hóa đơn!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Bảo Mật Cấp Dòng Tự Động Trong Động Cơ SQL (`Row-Level Security — CREATE SECURITY POLICY` & `SESSION_CONTEXT`): Nhân Viên Chi Nhánh Đà Nẵng Chạy `SELECT * FROM Sales` Cũng Chỉ Nhìn Thấy Đúng Dữ Liệu Đà Nẵng! (Không sợ lập trình viên quên gắn `WHERE BranchID = ...` ở bất kỳ báo cáo Excel hay biểu mẫu Access nào nữa!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản thiết lập `Database Roles` phân quyền tối thiểu cho Kế toán, Bán hàng, Thủ kho `11_least_privilege_roles.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản thiết lập `Database Roles` phân quyền tối thiểu cho Kế toán, Bán hàng, Thủ kho `11_least_privilege_roles.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngăn chặn hoàn toàn rủi ro nhân viên biết mật khẩu kết nối tự mở Excel/DBeaver nối thẳng vào má
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bảo Mật Cốt Tử Cho Kiến Trúc Office + SQL: Thu Hồi Quyền `INSERT / UPDATE / DELETE` Trực Tiếp Trên Bảng Gốc — Chỉ Cấp Quyền `SELECT` Trên `Views` Và `EXECUTE` Trên Stored Procedures (Ownership Chaining)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn chặn hoàn toàn rủi ro nhân viên biết mật khẩu kết nối tự mở Excel/DBeaver nối thẳng vào máy chủ sửa trộm hoặc xóa nhầm bảng hóa đơn!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản thiết lập `Database Roles` phân quyền tối thiểu cho Kế toán, Bán hàng, Thủ kho `11_least_privilege_roles.sql`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản thiết lập `Database Roles` phân quyền tối thiểu cho Kế toán, Bán hàng, Thủ kho `11_least_privilege_roles.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day18 #ownership_chaining_sql #execute_only_permissions

---

## Day 19 — Bảo Mật Cấp Dòng Tự Động Trong Động Cơ SQL (`Row-Level Security — CREATE SECURITY POLICY` & `SESSION_CONTEXT`): Nhân Viên Chi Nhánh Đà Nẵng Chạy `SELECT * FROM Sales` Cũng Chỉ Nhìn Thấy Đúng Dữ Liệu Đà Nẵng!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Không sợ lập trình viên quên gắn `WHERE BranchID = ...` ở bất kỳ báo cáo Excel hay biểu mẫu Access nào nữa!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Bảo Mật Cốt Tử Cho Kiến Trúc Office + SQL: Thu Hồi Quyền `INSERT / UPDATE / DELETE` Trực Tiếp Trên Bảng Gốc — Chỉ Cấp Quyền `SELECT` Trên `Views` Và `EXECUTE` Trên Stored Procedures (Ownership Chaining)!): Ngăn chặn hoàn toàn rủi ro nhân viên biết mật khẩu kết nối tự mở Excel/DBeaver nối thẳng vào máy chủ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Bảng Lịch Sử Thời Gian Tự Động Của SQL Server (`System-Versioned Temporal Tables: FOR SYSTEM_TIME AS OF ...`) & `AFTER Trigger` Kiểm Toán Không Thể Tắt Bởi Máy Trạm! (Chỉ với 2 dòng cấu hình `SYSTEM_VERSIONING = ON`, bạn có thể truy vấn chính xác bảng giá hoặc công nợ tại thời điểm `16:)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cài đặt chính sách `Row-Level Security` đa chi nhánh kết hợp truyền ngữ cảnh phiên đăng nhập `12_multibranch_rls_policy.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cài đặt chính sách `Row-Level Security` đa chi nhánh kết hợp truyền ngữ cảnh phiên đăng nhập `12_multibranch_rls_policy.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Không sợ lập trình viên quên gắn `WHERE BranchID = ...` ở bất kỳ báo cáo Excel hay biểu mẫu Acc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bảo Mật Cấp Dòng Tự Động Trong Động Cơ SQL (`Row-Level Security — CREATE SECURITY POLICY` & `SESSION_CONTEXT`): Nhân Viên Chi Nhánh Đà Nẵng Chạy `SELECT * FROM Sales` Cũng Chỉ Nhìn Thấy Đúng Dữ Liệu Đà Nẵng!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Không sợ lập trình viên quên gắn `WHERE BranchID = ...` ở bất kỳ báo cáo Excel hay biểu mẫu Access nào nữa!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cài đặt chính sách `Row-Level Security` đa chi nhánh kết hợp truyền ngữ cảnh phiên đăng nhập `12_multibranch_rls_policy.sql`
- Sản phẩm đầu ra tự kiểm chứng: Cài đặt chính sách `Row-Level Security` đa chi nhánh kết hợp truyền ngữ cảnh phiên đăng nhập `12_multibranch_rls_policy.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day19 #row_level_security_policy #sp_set_session_context

---

## Day 20 — Bảng Lịch Sử Thời Gian Tự Động Của SQL Server (`System-Versioned Temporal Tables: FOR SYSTEM_TIME AS OF ...`) & `AFTER Trigger` Kiểm Toán Không Thể Tắt Bởi Máy Trạm!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ với 2 dòng cấu hình `SYSTEM_VERSIONING = ON`, bạn có thể truy vấn chính xác bảng giá hoặc công nợ tại thời điểm `16:00 ngày 15 tháng trước`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Bảo Mật Cốt Tử Cho Kiến Trúc Office + SQL: Thu Hồi Quyền `INSERT / UPDATE / DELETE` Trực Tiếp Trên Bảng Gốc — Chỉ Cấp Quyền `SELECT` Trên `Views` Và `EXECUTE` Trên Stored Procedures (Ownership Chaining)!): Ngăn chặn hoàn toàn rủi ro nhân viên biết mật khẩu kết nối tự mở Excel/DBeaver nối thẳng vào máy chủ; Day 19 (Bảo Mật Cấp Dòng Tự Động Trong Động Cơ SQL (`Row-Level Security — CREATE SECURITY POLICY` & `SESSION_CONTEXT`): Nhân Viên Chi Nhánh Đà Nẵng Chạy `SELECT * FROM Sales` Cũng Chỉ Nhìn Thấy Đúng Dữ Liệu Đà Nẵng!): Không sợ lập trình viên quên gắn `WHERE BranchID = ...` ở bất kỳ báo cáo Excel hay biểu mẫu Access n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Giải Pháp Phá Bỏ Giới Hạn `10GB` Của SQL Server Express Với `0 Đồng Bản Quyền` — Triển Khai `PostgreSQL 17` Làm Hậu Phương Cho `Excel & Access`! (SQL Server Express miễn phí nhưng giới hạn 10GB/DB và 1.4GB RAM; `PostgreSQL` hoàn toàn miễn phí cho doanh nghiệp với du)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thiết lập `Temporal Tables` cho bảng danh mục giá, hạn mức tín dụng và sổ chứng từ `13_temporal_history_tables.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thiết lập `Temporal Tables` cho bảng danh mục giá, hạn mức tín dụng và sổ chứng từ `13_temporal_history_tables.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ với 2 dòng cấu hình `SYSTEM_VERSIONING = ON`, bạn có thể truy vấn chính xác bảng giá hoặc c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bảng Lịch Sử Thời Gian Tự Động Của SQL Server (`System-Versioned Temporal Tables: FOR SYSTEM_TIME AS OF ...`) & `AFTER Trigger` Kiểm Toán Không Thể Tắt Bởi Máy Trạm!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ với 2 dòng cấu hình `SYSTEM_VERSIONING = ON`, bạn có thể truy vấn chính xác bảng giá hoặc công nợ tại thời điểm `16:00 ngày 15 tháng trước`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thiết lập `Temporal Tables` cho bảng danh mục giá, hạn mức tín dụng và sổ chứng từ `13_temporal_history_tables.sql`
- Sản phẩm đầu ra tự kiểm chứng: Thiết lập `Temporal Tables` cho bảng danh mục giá, hạn mức tín dụng và sổ chứng từ `13_temporal_history_tables.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day20 #system_versioned_temporal #time_travel_sql_queries

---

## Day 21 — Giải Pháp Phá Bỏ Giới Hạn `10GB` Của SQL Server Express Với `0 Đồng Bản Quyền` — Triển Khai `PostgreSQL 17` Làm Hậu Phương Cho `Excel & Access`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** SQL Server Express miễn phí nhưng giới hạn 10GB/DB và 1.4GB RAM; `PostgreSQL` hoàn toàn miễn phí cho doanh nghiệp với dung lượng và số nhân CPU không giới hạn!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Bảo Mật Cốt Tử Cho Kiến Trúc Office + SQL: Thu Hồi Quyền `INSERT / UPDATE / DELETE` Trực Tiếp Trên Bảng Gốc — Chỉ Cấp Quyền `SELECT` Trên `Views` Và `EXECUTE` Trên Stored Procedures (Ownership Chaining)!): Ngăn chặn hoàn toàn rủi ro nhân viên biết mật khẩu kết nối tự mở Excel/DBeaver nối thẳng vào máy chủ; Day 19 (Bảo Mật Cấp Dòng Tự Động Trong Động Cơ SQL (`Row-Level Security — CREATE SECURITY POLICY` & `SESSION_CONTEXT`): Nhân Viên Chi Nhánh Đà Nẵng Chạy `SELECT * FROM Sales` Cũng Chỉ Nhìn Thấy Đúng Dữ Liệu Đà Nẵng!): Không sợ lập trình viên quên gắn `WHERE BranchID = ...` ở bất kỳ báo cáo Excel hay biểu mẫu Access n; Day 20 (Bảng Lịch Sử Thời Gian Tự Động Của SQL Server (`System-Versioned Temporal Tables: FOR SYSTEM_TIME AS OF ...`) & `AFTER Trigger` Kiểm Toán Không Thể Tắt Bởi Máy Trạm!): Chỉ với 2 dòng cấu hình `SYSTEM_VERSIONING = ON`, bạn có thể truy vấn chính xác bảng giá hoặc công n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Cấu Hình Chuẩn `psqlODBC Unicode (x64)` Cho Access & Excel (`Row Versioning xmin = 1`, `BoolsAsChar = 0`, `MaxVarcharSize = 255`) & Viết Hàm Nghiệp Vụ Bằng PL/pgSQL! (Cột hệ thống ẩn `xmin` của PostgreSQL đóng vai trò hệt như `rowversion` giúp Access cập nhật biểu mẫu mượt mà 0 lỗi khóa)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cài đặt, cấu hình tối ưu bộ nhớ và lược đồ tiếng Việt UTF-8 trên `PostgreSQL 17` `14_postgres_enterprise_init.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cài đặt, cấu hình tối ưu bộ nhớ và lược đồ tiếng Việt UTF-8 trên `PostgreSQL 17` `14_postgres_enterprise_init.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: SQL Server Express miễn phí nhưng giới hạn 10GB/DB và 1.4GB RAM; `PostgreSQL` hoàn toàn miễn ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Pháp Phá Bỏ Giới Hạn `10GB` Của SQL Server Express Với `0 Đồng Bản Quyền` — Triển Khai `PostgreSQL 17` Làm Hậu Phương Cho `Excel & Access`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: SQL Server Express miễn phí nhưng giới hạn 10GB/DB và 1.4GB RAM
- Bài 2: `PostgreSQL` hoàn toàn miễn phí cho doanh nghiệp với dung lượng và số nhân CPU không giới hạn!
- Sản phẩm đầu ra tự kiểm chứng: Cài đặt, cấu hình tối ưu bộ nhớ và lược đồ tiếng Việt UTF-8 trên `PostgreSQL 17` `14_postgres_enterprise_init.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day21 #postgresql_vs_sqlexpress #unlimited_open_source_db

---

## Day 22 — Cấu Hình Chuẩn `psqlODBC Unicode (x64)` Cho Access & Excel (`Row Versioning xmin = 1`, `BoolsAsChar = 0`, `MaxVarcharSize = 255`) & Viết Hàm Nghiệp Vụ Bằng PL/pgSQL!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cột hệ thống ẩn `xmin` của PostgreSQL đóng vai trò hệt như `rowversion` giúp Access cập nhật biểu mẫu mượt mà 0 lỗi khóa!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Bảo Mật Cốt Tử Cho Kiến Trúc Office + SQL: Thu Hồi Quyền `INSERT / UPDATE / DELETE` Trực Tiếp Trên Bảng Gốc — Chỉ Cấp Quyền `SELECT` Trên `Views` Và `EXECUTE` Trên Stored Procedures (Ownership Chaining)!): Ngăn chặn hoàn toàn rủi ro nhân viên biết mật khẩu kết nối tự mở Excel/DBeaver nối thẳng vào máy chủ; Day 19 (Bảo Mật Cấp Dòng Tự Động Trong Động Cơ SQL (`Row-Level Security — CREATE SECURITY POLICY` & `SESSION_CONTEXT`): Nhân Viên Chi Nhánh Đà Nẵng Chạy `SELECT * FROM Sales` Cũng Chỉ Nhìn Thấy Đúng Dữ Liệu Đà Nẵng!): Không sợ lập trình viên quên gắn `WHERE BranchID = ...` ở bất kỳ báo cáo Excel hay biểu mẫu Access n; Day 20 (Bảng Lịch Sử Thời Gian Tự Động Của SQL Server (`System-Versioned Temporal Tables: FOR SYSTEM_TIME AS OF ...`) & `AFTER Trigger` Kiểm Toán Không Thể Tắt Bởi Máy Trạm!): Chỉ với 2 dòng cấu hình `SYSTEM_VERSIONING = ON`, bạn có thể truy vấn chính xác bảng giá hoặc công n; Day 21 (Giải Pháp Phá Bỏ Giới Hạn `10GB` Của SQL Server Express Với `0 Đồng Bản Quyền` — Triển Khai `PostgreSQL 17` Làm Hậu Phương Cho `Excel & Access`!): SQL Server Express miễn phí nhưng giới hạn 10GB/DB và 1.4GB RAM; `PostgreSQL` hoàn toàn miễn phí cho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Đẩy `500.000 Dòng` Ngân Sách / Sao Kê Từ `Excel` Lên `SQL Server / PostgreSQL` Trong `3 Giây`: Kết Xuất Luồng Tạm Nạp Sỉ (BULK INSERT / COPY Vào #Staging) Rồi Chạy MERGE / INSERT ... ON CONFLICT DO UPDATE! (Vòng lặp VBA chạy `INSERT` từng dòng cho 500.000 dòng mất 45 phút; nạp lô qua bảng tạm `#Staging` + `MERGE` chạy xong tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chuỗi kết nối `DSN-Less psqlODBC` chuẩn và bộ hàm giao dịch `PL/pgSQL` `modPostgresDsnLess.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chuỗi kết nối `DSN-Less psqlODBC` chuẩn và bộ hàm giao dịch `PL/pgSQL` `modPostgresDsnLess.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cột hệ thống ẩn `xmin` của PostgreSQL đóng vai trò hệt như `rowversion` giúp Access cập nhật bi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Chuẩn `psqlODBC Unicode (x64)` Cho Access & Excel (`Row Versioning xmin = 1`, `BoolsAsChar = 0`, `MaxVarcharSize = 255`) & Viết Hàm Nghiệp Vụ Bằng PL/pgSQL!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cột hệ thống ẩn `xmin` của PostgreSQL đóng vai trò hệt như `rowversion` giúp Access cập nhật biểu mẫu mượt mà 0 lỗi khóa!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chuỗi kết nối `DSN-Less psqlODBC` chuẩn và bộ hàm giao dịch `PL/pgSQL` `modPostgresDsnLess.bas`
- Sản phẩm đầu ra tự kiểm chứng: Chuỗi kết nối `DSN-Less psqlODBC` chuẩn và bộ hàm giao dịch `PL/pgSQL` `modPostgresDsnLess.bas`

**Tags:** #off5_sqlserver_upsizing_hybrid #day22 #psqlodbc_xmin_versioning #plpgsql_transactional_fn

---

## Day 23 — Đẩy `500.000 Dòng` Ngân Sách / Sao Kê Từ `Excel` Lên `SQL Server / PostgreSQL` Trong `3 Giây`: Kết Xuất Luồng Tạm Nạp Sỉ (BULK INSERT / COPY Vào #Staging) Rồi Chạy MERGE / INSERT ... ON CONFLICT DO UPDATE!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Vòng lặp VBA chạy `INSERT` từng dòng cho 500.000 dòng mất 45 phút; nạp lô qua bảng tạm `#Staging` + `MERGE` chạy xong trước khi bạn kịp nhấp ngụm cà phê!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 19 (Bảo Mật Cấp Dòng Tự Động Trong Động Cơ SQL (`Row-Level Security — CREATE SECURITY POLICY` & `SESSION_CONTEXT`): Nhân Viên Chi Nhánh Đà Nẵng Chạy `SELECT * FROM Sales` Cũng Chỉ Nhìn Thấy Đúng Dữ Liệu Đà Nẵng!): Không sợ lập trình viên quên gắn `WHERE BranchID = ...` ở bất kỳ báo cáo Excel hay biểu mẫu Access n; Day 20 (Bảng Lịch Sử Thời Gian Tự Động Của SQL Server (`System-Versioned Temporal Tables: FOR SYSTEM_TIME AS OF ...`) & `AFTER Trigger` Kiểm Toán Không Thể Tắt Bởi Máy Trạm!): Chỉ với 2 dòng cấu hình `SYSTEM_VERSIONING = ON`, bạn có thể truy vấn chính xác bảng giá hoặc công n; Day 21 (Giải Pháp Phá Bỏ Giới Hạn `10GB` Của SQL Server Express Với `0 Đồng Bản Quyền` — Triển Khai `PostgreSQL 17` Làm Hậu Phương Cho `Excel & Access`!): SQL Server Express miễn phí nhưng giới hạn 10GB/DB và 1.4GB RAM; `PostgreSQL` hoàn toàn miễn phí cho; Day 22 (Cấu Hình Chuẩn `psqlODBC Unicode (x64)` Cho Access & Excel (`Row Versioning xmin = 1`, `BoolsAsChar = 0`, `MaxVarcharSize = 255`) & Viết Hàm Nghiệp Vụ Bằng PL/pgSQL!): Cột hệ thống ẩn `xmin` của PostgreSQL đóng vai trò hệt như `rowversion` giúp Access cập nhật biểu mẫ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Kết Nối `Excel Power Query` Vào `SQL Server / PostgreSQL` Bảo Toàn `100% Query Folding` (`View Native Query`): Đảm Bảo Mọi Bước Lọc/Gom Nhóm Trong Power Query Đều Dịch Thành SQL Chạy Trên Máy Chủ! (Cảnh báo: Gõ câu SQL tùy chỉnh thẳng vào hộp đầu vào sẽ khóa cứng nhiều bước Folding phía sau — hãy nối vào `SQL View` r)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ đồng bộ dữ liệu hai chiều tốc độ cực cao giữa bảng tính Excel và máy chủ SQL `modBulkStagingUpsert.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ đồng bộ dữ liệu hai chiều tốc độ cực cao giữa bảng tính Excel và máy chủ SQL `modBulkStagingUpsert.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Vòng lặp VBA chạy `INSERT` từng dòng cho 500.000 dòng mất 45 phút; nạp lô qua bảng tạm `#Stagin
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đẩy `500.000 Dòng` Ngân Sách / Sao Kê Từ `Excel` Lên `SQL Server / PostgreSQL` Trong `3 Giây`: Kết Xuất Luồng Tạm Nạp Sỉ (BULK INSERT / COPY Vào #Staging) Rồi Chạy MERGE / INSERT ... ON CONFLICT DO UPDATE!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vòng lặp VBA chạy `INSERT` từng dòng cho 500.000 dòng mất 45 phút
- Bài 2: nạp lô qua bảng tạm `#Staging` + `MERGE` chạy xong trước khi bạn kịp nhấp ngụm cà phê!
- Sản phẩm đầu ra tự kiểm chứng: Công cụ đồng bộ dữ liệu hai chiều tốc độ cực cao giữa bảng tính Excel và máy chủ SQL `modBulkStagingUpsert.bas`

**Tags:** #off5_sqlserver_upsizing_hybrid #day23 #sql_merge_on_conflict #fast_excel_staging_load

---

## Day 24 — Kết Nối `Excel Power Query` Vào `SQL Server / PostgreSQL` Bảo Toàn `100% Query Folding` (`View Native Query`): Đảm Bảo Mọi Bước Lọc/Gom Nhóm Trong Power Query Đều Dịch Thành SQL Chạy Trên Máy Chủ!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cảnh báo: Gõ câu SQL tùy chỉnh thẳng vào hộp đầu vào sẽ khóa cứng nhiều bước Folding phía sau — hãy nối vào `SQL View` rồi lọc trên giao diện hoặc dùng `Value.NativeQuery(..., EnableFolding=true)`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Bảng Lịch Sử Thời Gian Tự Động Của SQL Server (`System-Versioned Temporal Tables: FOR SYSTEM_TIME AS OF ...`) & `AFTER Trigger` Kiểm Toán Không Thể Tắt Bởi Máy Trạm!): Chỉ với 2 dòng cấu hình `SYSTEM_VERSIONING = ON`, bạn có thể truy vấn chính xác bảng giá hoặc công n; Day 21 (Giải Pháp Phá Bỏ Giới Hạn `10GB` Của SQL Server Express Với `0 Đồng Bản Quyền` — Triển Khai `PostgreSQL 17` Làm Hậu Phương Cho `Excel & Access`!): SQL Server Express miễn phí nhưng giới hạn 10GB/DB và 1.4GB RAM; `PostgreSQL` hoàn toàn miễn phí cho; Day 22 (Cấu Hình Chuẩn `psqlODBC Unicode (x64)` Cho Access & Excel (`Row Versioning xmin = 1`, `BoolsAsChar = 0`, `MaxVarcharSize = 255`) & Viết Hàm Nghiệp Vụ Bằng PL/pgSQL!): Cột hệ thống ẩn `xmin` của PostgreSQL đóng vai trò hệt như `rowversion` giúp Access cập nhật biểu mẫ; Day 23 (Đẩy `500.000 Dòng` Ngân Sách / Sao Kê Từ `Excel` Lên `SQL Server / PostgreSQL` Trong `3 Giây`: Kết Xuất Luồng Tạm Nạp Sỉ (BULK INSERT / COPY Vào #Staging) Rồi Chạy MERGE / INSERT ... ON CONFLICT DO UPDATE!): Vòng lặp VBA chạy `INSERT` từng dòng cho 500.000 dòng mất 45 phút; nạp lô qua bảng tạm `#Staging` + 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Chiến Lược Sao Lưu Sống Còn (`Full Backup Hàng Đêm + Differential 4 Giờ + Transaction Log Mỗi 15 Phút` / `PostgreSQL WAL Archiving`) & Diễn Tập Khôi Phục Đúng Phút Giây Trước Sự Cố (`Point-in-Time Recovery — PITR`)! (Nếu lúc `10:15:30` có sự cố hỏng dữ liệu, bạn khôi phục hệ thống quay về chính xác trạng thái lúc `10:15:29` không mất d)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ phân tích tài chính triệu dòng bảo toàn `Query Folding` từ đầu đến cuối `pq_sql_folding_verified.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ phân tích tài chính triệu dòng bảo toàn `Query Folding` từ đầu đến cuối `pq_sql_folding_verified.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cảnh báo: Gõ câu SQL tùy chỉnh thẳng vào hộp đầu vào sẽ khóa cứng nhiều bước Folding phía sau —
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Nối `Excel Power Query` Vào `SQL Server / PostgreSQL` Bảo Toàn `100% Query Folding` (`View Native Query`): Đảm Bảo Mọi Bước Lọc/Gom Nhóm Trong Power Query Đều Dịch Thành SQL Chạy Trên Máy Chủ!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cảnh báo: Gõ câu SQL tùy chỉnh thẳng vào hộp đầu vào sẽ khóa cứng nhiều bước Folding phía sau — hãy nối vào `SQL View` rồi lọc trên giao diện hoặc dùng `Value.NativeQuery(..., EnableFolding=true)`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ phân tích tài chính triệu dòng bảo toàn `Query Folding` từ đầu đến cuối `pq_sql_folding_verified.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Sổ phân tích tài chính triệu dòng bảo toàn `Query Folding` từ đầu đến cuối `pq_sql_folding_verified.xlsx`

**Tags:** #off5_sqlserver_upsizing_hybrid #day24 #enable_folding_nativequery #powerquery_sql_pushdown

---

## Day 25 — Chiến Lược Sao Lưu Sống Còn (`Full Backup Hàng Đêm + Differential 4 Giờ + Transaction Log Mỗi 15 Phút` / `PostgreSQL WAL Archiving`) & Diễn Tập Khôi Phục Đúng Phút Giây Trước Sự Cố (`Point-in-Time Recovery — PITR`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu lúc `10:15:30` có sự cố hỏng dữ liệu, bạn khôi phục hệ thống quay về chính xác trạng thái lúc `10:15:29` không mất dữ liệu cả buổi sáng!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Giải Pháp Phá Bỏ Giới Hạn `10GB` Của SQL Server Express Với `0 Đồng Bản Quyền` — Triển Khai `PostgreSQL 17` Làm Hậu Phương Cho `Excel & Access`!): SQL Server Express miễn phí nhưng giới hạn 10GB/DB và 1.4GB RAM; `PostgreSQL` hoàn toàn miễn phí cho; Day 22 (Cấu Hình Chuẩn `psqlODBC Unicode (x64)` Cho Access & Excel (`Row Versioning xmin = 1`, `BoolsAsChar = 0`, `MaxVarcharSize = 255`) & Viết Hàm Nghiệp Vụ Bằng PL/pgSQL!): Cột hệ thống ẩn `xmin` của PostgreSQL đóng vai trò hệt như `rowversion` giúp Access cập nhật biểu mẫ; Day 23 (Đẩy `500.000 Dòng` Ngân Sách / Sao Kê Từ `Excel` Lên `SQL Server / PostgreSQL` Trong `3 Giây`: Kết Xuất Luồng Tạm Nạp Sỉ (BULK INSERT / COPY Vào #Staging) Rồi Chạy MERGE / INSERT ... ON CONFLICT DO UPDATE!): Vòng lặp VBA chạy `INSERT` từng dòng cho 500.000 dòng mất 45 phút; nạp lô qua bảng tạm `#Staging` + ; Day 24 (Kết Nối `Excel Power Query` Vào `SQL Server / PostgreSQL` Bảo Toàn `100% Query Folding` (`View Native Query`): Đảm Bảo Mọi Bước Lọc/Gom Nhóm Trong Power Query Đều Dịch Thành SQL Chạy Trên Máy Chủ!): Cảnh báo: Gõ câu SQL tùy chỉnh thẳng vào hộp đầu vào sẽ khóa cứng nhiều bước Folding phía sau — hãy 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Quản Trị Vận Hành Cho Kỹ Sư Không Chuyên DBA: Truy Vấn `DMVs (sys.dm_exec_query_stats)` Tìm Top 10 Câu SQL Ngốn CPU Nhất Tuần, Cập Nhật Thống Kê `UPDATE STATISTICS` & Cảnh Báo Đầy Đĩa! (Giữ cho máy chủ CSDL chạy nhanh như ngày đầu tiên suốt nhiều năm không cần thuê DBA toàn thời gian)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập lệnh tự động hóa sao lưu kiểm tra `RESTORE VERIFYONLY` và diễn tập `STOPAT` khôi phục điểm thời gian `15_pitr_disaster_recovery.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập lệnh tự động hóa sao lưu kiểm tra `RESTORE VERIFYONLY` và diễn tập `STOPAT` khôi phục điểm thời gian `15_pitr_disaster_recovery.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu lúc `10:15:30` có sự cố hỏng dữ liệu, bạn khôi phục hệ thống quay về chính xác trạng thái l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chiến Lược Sao Lưu Sống Còn (`Full Backup Hàng Đêm + Differential 4 Giờ + Transaction Log Mỗi 15 Phút` / `PostgreSQL WAL Archiving`) & Diễn Tập Khôi Phục Đúng Phút Giây Trước Sự Cố (`Point-in-Time Recovery — PITR`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu lúc `10:15:30` có sự cố hỏng dữ liệu, bạn khôi phục hệ thống quay về chính xác trạng thái lúc `10:15:29` không mất dữ liệu cả buổi sáng!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập lệnh tự động hóa sao lưu kiểm tra `RESTORE VERIFYONLY` và diễn tập `STOPAT` khôi phục điểm thời gian `15_pitr_disaster_recovery.sql`
- Sản phẩm đầu ra tự kiểm chứng: Tập lệnh tự động hóa sao lưu kiểm tra `RESTORE VERIFYONLY` và diễn tập `STOPAT` khôi phục điểm thời gian `15_pitr_disaster_recovery.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day25 #point_in_time_stopat #restore_verifyonly_drill

---

## Day 26 — Quản Trị Vận Hành Cho Kỹ Sư Không Chuyên DBA: Truy Vấn `DMVs (sys.dm_exec_query_stats)` Tìm Top 10 Câu SQL Ngốn CPU Nhất Tuần, Cập Nhật Thống Kê `UPDATE STATISTICS` & Cảnh Báo Đầy Đĩa!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ cho máy chủ CSDL chạy nhanh như ngày đầu tiên suốt nhiều năm không cần thuê DBA toàn thời gian
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Cấu Hình Chuẩn `psqlODBC Unicode (x64)` Cho Access & Excel (`Row Versioning xmin = 1`, `BoolsAsChar = 0`, `MaxVarcharSize = 255`) & Viết Hàm Nghiệp Vụ Bằng PL/pgSQL!): Cột hệ thống ẩn `xmin` của PostgreSQL đóng vai trò hệt như `rowversion` giúp Access cập nhật biểu mẫ; Day 23 (Đẩy `500.000 Dòng` Ngân Sách / Sao Kê Từ `Excel` Lên `SQL Server / PostgreSQL` Trong `3 Giây`: Kết Xuất Luồng Tạm Nạp Sỉ (BULK INSERT / COPY Vào #Staging) Rồi Chạy MERGE / INSERT ... ON CONFLICT DO UPDATE!): Vòng lặp VBA chạy `INSERT` từng dòng cho 500.000 dòng mất 45 phút; nạp lô qua bảng tạm `#Staging` + ; Day 24 (Kết Nối `Excel Power Query` Vào `SQL Server / PostgreSQL` Bảo Toàn `100% Query Folding` (`View Native Query`): Đảm Bảo Mọi Bước Lọc/Gom Nhóm Trong Power Query Đều Dịch Thành SQL Chạy Trên Máy Chủ!): Cảnh báo: Gõ câu SQL tùy chỉnh thẳng vào hộp đầu vào sẽ khóa cứng nhiều bước Folding phía sau — hãy ; Day 25 (Chiến Lược Sao Lưu Sống Còn (`Full Backup Hàng Đêm + Differential 4 Giờ + Transaction Log Mỗi 15 Phút` / `PostgreSQL WAL Archiving`) & Diễn Tập Khôi Phục Đúng Phút Giây Trước Sự Cố (`Point-in-Time Recovery — PITR`)!): Nếu lúc `10:15:30` có sự cố hỏng dữ liệu, bạn khôi phục hệ thống quay về chính xác trạng thái lúc `1
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Ôn Tập Đầu Chương 2: Kiểm Tra Phân Quyền `EXECUTE-Only`, `Row-Level Security`, `Temporal Tables`, Hậu Phương `PostgreSQL`, Nạp Lô MERGE & Phục Hồi PITR (Hoàn thiện bộ kỹ năng kiến trúc sư dữ liệu lai ghép giữa Office và Máy chủ CSDL doanh nghiệp)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng điều khiển Excel dành cho Quản trị viên theo dõi sức khỏe máy chủ SQL trực tiếp `sql_health_monitor_admin.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng điều khiển Excel dành cho Quản trị viên theo dõi sức khỏe máy chủ SQL trực tiếp `sql_health_monitor_admin.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ cho máy chủ CSDL chạy nhanh như ngày đầu tiên suốt nhiều năm không cần thuê DBA toàn thời g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Trị Vận Hành Cho Kỹ Sư Không Chuyên DBA: Truy Vấn `DMVs (sys.dm_exec_query_stats)` Tìm Top 10 Câu SQL Ngốn CPU Nhất Tuần, Cập Nhật Thống Kê `UPDATE STATISTICS` & Cảnh Báo Đầy Đĩa!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ cho máy chủ CSDL chạy nhanh như ngày đầu tiên suốt nhiều năm không cần thuê DBA toàn thời gian
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng điều khiển Excel dành cho Quản trị viên theo dõi sức khỏe máy chủ SQL trực tiếp `sql_health_monitor_admin.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng điều khiển Excel dành cho Quản trị viên theo dõi sức khỏe máy chủ SQL trực tiếp `sql_health_monitor_admin.xlsx`

**Tags:** #off5_sqlserver_upsizing_hybrid #day26 #dmv_top_slow_queries #statistics_index_maint

---

## Day 27 — Ôn Tập Đầu Chương 2: Kiểm Tra Phân Quyền `EXECUTE-Only`, `Row-Level Security`, `Temporal Tables`, Hậu Phương `PostgreSQL`, Nạp Lô MERGE & Phục Hồi PITR
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Bảo mật Least Privilege (Khóa bảng gốc, chỉ cấp quyền EXECUTE/SELECT View), Row-Level Security (Chi nhánh nào chỉ thấy dữ liệu chi nhánh đó!), Trigger kiểm toán mức máy chủ, PostgreSQL 17 + psqlODBC (xmin), Bulk Sync 500k dòng từ Excel & Sao lưu PITR | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện bộ kỹ năng kiến trúc sư dữ liệu lai ghép giữa Office và Máy chủ CSDL doanh nghiệp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Đẩy `500.000 Dòng` Ngân Sách / Sao Kê Từ `Excel` Lên `SQL Server / PostgreSQL` Trong `3 Giây`: Kết Xuất Luồng Tạm Nạp Sỉ (BULK INSERT / COPY Vào #Staging) Rồi Chạy MERGE / INSERT ... ON CONFLICT DO UPDATE!): Vòng lặp VBA chạy `INSERT` từng dòng cho 500.000 dòng mất 45 phút; nạp lô qua bảng tạm `#Staging` + ; Day 24 (Kết Nối `Excel Power Query` Vào `SQL Server / PostgreSQL` Bảo Toàn `100% Query Folding` (`View Native Query`): Đảm Bảo Mọi Bước Lọc/Gom Nhóm Trong Power Query Đều Dịch Thành SQL Chạy Trên Máy Chủ!): Cảnh báo: Gõ câu SQL tùy chỉnh thẳng vào hộp đầu vào sẽ khóa cứng nhiều bước Folding phía sau — hãy ; Day 25 (Chiến Lược Sao Lưu Sống Còn (`Full Backup Hàng Đêm + Differential 4 Giờ + Transaction Log Mỗi 15 Phút` / `PostgreSQL WAL Archiving`) & Diễn Tập Khôi Phục Đúng Phút Giây Trước Sự Cố (`Point-in-Time Recovery — PITR`)!): Nếu lúc `10:15:30` có sự cố hỏng dữ liệu, bạn khôi phục hệ thống quay về chính xác trạng thái lúc `1; Day 26 (Quản Trị Vận Hành Cho Kỹ Sư Không Chuyên DBA: Truy Vấn `DMVs (sys.dm_exec_query_stats)` Tìm Top 10 Câu SQL Ngốn CPU Nhất Tuần, Cập Nhật Thống Kê `UPDATE STATISTICS` & Cảnh Báo Đầy Đĩa!): Giữ cho máy chủ CSDL chạy nhanh như ngày đầu tiên suốt nhiều năm không cần thuê DBA toàn thời gian
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Danh mục kiểm toán bảo mật và sẵn sàng phục hồi thảm họa CSDL doanh nghiệp `u03_db_security_pitr_audit.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Danh mục kiểm toán bảo mật và sẵn sàng phục hồi thảm họa CSDL doanh nghiệp `u03_db_security_pitr_audit.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện bộ kỹ năng kiến trúc sư dữ liệu lai ghép giữa Office và Máy chủ CSDL doanh nghiệp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Đầu Chương 2: Kiểm Tra Phân Quyền `EXECUTE-Only`, `Row-Level Security`, `Temporal Tables`, Hậu Phương `PostgreSQL`, Nạp Lô MERGE & Phục Hồi PITR
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện bộ kỹ năng kiến trúc sư dữ liệu lai ghép giữa Office và Máy chủ CSDL doanh nghiệp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Danh mục kiểm toán bảo mật và sẵn sàng phục hồi thảm họa CSDL doanh nghiệp `u03_db_security_pitr_audit.md`
- Sản phẩm đầu ra tự kiểm chứng: Danh mục kiểm toán bảo mật và sẵn sàng phục hồi thảm họa CSDL doanh nghiệp `u03_db_security_pitr_audit.md`

**Tags:** #off5_sqlserver_upsizing_hybrid #day27 #review #rls_temporal_postgresql #bulk_upsert_pitr_ready

---

## Day 28 — Thực Chiến Di Trú (1/9): Viết Công Cụ VBA Quét Tự Động Tệp `_be.accdb` Cũ Phát Hiện Trước Mọi Tên Bảng/Cột Có Khoảng Trắng, Từ Khóa Dự Trữ SQL (`Order, User, Date, Group`), Ngày Tháng Rác Năm `1899/0206`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Làm sạch các ngày nhập nhầm năm `0206` (vượt ngoài miền `datetime` cũ) trước khi bấm nút di trú giúp ca nâng cấp trơn tru 100%!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Thực Chiến Di Trú (2/9): Quy Tắc Dịch Nhanh 50 Truy Vấn Phức Tạp Từ `Access SQL` Sang `T-SQL / PostgreSQL` (`Nz() → COALESCE()`, `IIf() → IIF/CASE WHEN`, Date() → CAST(SYSDATETIME() AS date), & → CONCAT(), * → %)! (Bảng ánh xạ hàm 1–1 giúp chuyển đổi hàng chục truy vấn báo cáo lên `SQL Views` chính xác không lệch kết quả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ quét tiền kiểm di trú tự động `modPreUpsizeHealthScanner.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ quét tiền kiểm di trú tự động `modPreUpsizeHealthScanner.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Làm sạch các ngày nhập nhầm năm `0206` (vượt ngoài miền `datetime` cũ) trước khi bấm nút di trú
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Di Trú (1/9): Viết Công Cụ VBA Quét Tự Động Tệp `_be.accdb` Cũ Phát Hiện Trước Mọi Tên Bảng/Cột Có Khoảng Trắng, Từ Khóa Dự Trữ SQL (`Order, User, Date, Group`), Ngày Tháng Rác Năm `1899/0206`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Làm sạch các ngày nhập nhầm năm `0206` (vượt ngoài miền `datetime` cũ) trước khi bấm nút di trú giúp ca nâng cấp trơn tru 100%!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ quét tiền kiểm di trú tự động `modPreUpsizeHealthScanner.bas`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ quét tiền kiểm di trú tự động `modPreUpsizeHealthScanner.bas`

**Tags:** #off5_sqlserver_upsizing_hybrid #day28 #pre_migration_data_hygiene #reserved_keyword_scanner

---

## Day 29 — Thực Chiến Di Trú (2/9): Quy Tắc Dịch Nhanh 50 Truy Vấn Phức Tạp Từ `Access SQL` Sang `T-SQL / PostgreSQL` (`Nz() → COALESCE()`, `IIf() → IIF/CASE WHEN`, Date() → CAST(SYSDATETIME() AS date), & → CONCAT(), * → %)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bảng ánh xạ hàm 1–1 giúp chuyển đổi hàng chục truy vấn báo cáo lên `SQL Views` chính xác không lệch kết quả
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Thực Chiến Di Trú (1/9): Viết Công Cụ VBA Quét Tự Động Tệp `_be.accdb` Cũ Phát Hiện Trước Mọi Tên Bảng/Cột Có Khoảng Trắng, Từ Khóa Dự Trữ SQL (`Order, User, Date, Group`), Ngày Tháng Rác Năm `1899/0206`!): Làm sạch các ngày nhập nhầm năm `0206` (vượt ngoài miền `datetime` cũ) trước khi bấm nút di trú giúp
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Thực Chiến Di Trú (3/9): Nâng Cấp Bộ Sinh Số Chứng Từ Lên Máy Chủ SQL Bằng `SEQUENCE` Hoặc Bảng Bộ Đếm `UPDLOCK, HOLDLOCK` Trong `Stored Procedure` Chịu Tải 100 Máy Bấm Cùng Lúc! (Đưa việc cấp số hóa đơn/phiếu kho về trung tâm máy chủ để cả Access, Excel lẫn Web App đều lấy số chung không bao giờ đụ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cẩm nang và kịch bản chuyển đổi hàm Access sang T-SQL & PostgreSQL `access_to_tsql_rosetta.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cẩm nang và kịch bản chuyển đổi hàm Access sang T-SQL & PostgreSQL `access_to_tsql_rosetta.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bảng ánh xạ hàm 1–1 giúp chuyển đổi hàng chục truy vấn báo cáo lên `SQL Views` chính xác không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Di Trú (2/9): Quy Tắc Dịch Nhanh 50 Truy Vấn Phức Tạp Từ `Access SQL` Sang `T-SQL / PostgreSQL` (`Nz() → COALESCE()`, `IIf() → IIF/CASE WHEN`, Date() → CAST(SYSDATETIME() AS date), & → CONCAT(), * → %)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bảng ánh xạ hàm 1–1 giúp chuyển đổi hàng chục truy vấn báo cáo lên `SQL Views` chính xác không lệch kết quả
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cẩm nang và kịch bản chuyển đổi hàm Access sang T-SQL & PostgreSQL `access_to_tsql_rosetta.sql`
- Sản phẩm đầu ra tự kiểm chứng: Cẩm nang và kịch bản chuyển đổi hàm Access sang T-SQL & PostgreSQL `access_to_tsql_rosetta.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day29 #nz_to_coalesce_mapping #iif_case_when_conversion

---

## Day 30 — Thực Chiến Di Trú (3/9): Nâng Cấp Bộ Sinh Số Chứng Từ Lên Máy Chủ SQL Bằng `SEQUENCE` Hoặc Bảng Bộ Đếm `UPDLOCK, HOLDLOCK` Trong `Stored Procedure` Chịu Tải 100 Máy Bấm Cùng Lúc!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đưa việc cấp số hóa đơn/phiếu kho về trung tâm máy chủ để cả Access, Excel lẫn Web App đều lấy số chung không bao giờ đụng nhau
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Thực Chiến Di Trú (1/9): Viết Công Cụ VBA Quét Tự Động Tệp `_be.accdb` Cũ Phát Hiện Trước Mọi Tên Bảng/Cột Có Khoảng Trắng, Từ Khóa Dự Trữ SQL (`Order, User, Date, Group`), Ngày Tháng Rác Năm `1899/0206`!): Làm sạch các ngày nhập nhầm năm `0206` (vượt ngoài miền `datetime` cũ) trước khi bấm nút di trú giúp; Day 29 (Thực Chiến Di Trú (2/9): Quy Tắc Dịch Nhanh 50 Truy Vấn Phức Tạp Từ `Access SQL` Sang `T-SQL / PostgreSQL` (`Nz() → COALESCE()`, `IIf() → IIF/CASE WHEN`, Date() → CAST(SYSDATETIME() AS date), & → CONCAT(), * → %)!): Bảng ánh xạ hàm 1–1 giúp chuyển đổi hàng chục truy vấn báo cáo lên `SQL Views` chính xác không lệch 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Thực Chiến Di Trú (4/9): Xử Lý Đứt Kết Nối Tạm Thời Khi Nhân Viên Làm Việc Từ Xa Qua `VPN / 4G` (`ODBC Communication Link Failure Error 3146`): Bắt Mã Lỗi SQL Chi Tiết Qua Bộ Sưu Tập `DBEngine.Errors`! (Trong VBA, lỗi từ SQL Server trả về qua ODBC đều mang mã chung `3146` — bạn PHẢI duyệt vòng lặp `For Each err In DBEngin)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thủ tục cấp số chứng từ nguyên tử đa phân hệ trên máy chủ `usp_NextDocumentNumber.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thủ tục cấp số chứng từ nguyên tử đa phân hệ trên máy chủ `usp_NextDocumentNumber.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đưa việc cấp số hóa đơn/phiếu kho về trung tâm máy chủ để cả Access, Excel lẫn Web App đều lấy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Di Trú (3/9): Nâng Cấp Bộ Sinh Số Chứng Từ Lên Máy Chủ SQL Bằng `SEQUENCE` Hoặc Bảng Bộ Đếm `UPDLOCK, HOLDLOCK` Trong `Stored Procedure` Chịu Tải 100 Máy Bấm Cùng Lúc!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đưa việc cấp số hóa đơn/phiếu kho về trung tâm máy chủ để cả Access, Excel lẫn Web App đều lấy số chung không bao giờ đụng nhau
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thủ tục cấp số chứng từ nguyên tử đa phân hệ trên máy chủ `usp_NextDocumentNumber.sql`
- Sản phẩm đầu ra tự kiểm chứng: Thủ tục cấp số chứng từ nguyên tử đa phân hệ trên máy chủ `usp_NextDocumentNumber.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day30 #tsql_updlock_sequence #centralized_doc_numbering

---

## Day 31 — Thực Chiến Di Trú (4/9): Xử Lý Đứt Kết Nối Tạm Thời Khi Nhân Viên Làm Việc Từ Xa Qua `VPN / 4G` (`ODBC Communication Link Failure Error 3146`): Bắt Mã Lỗi SQL Chi Tiết Qua Bộ Sưu Tập `DBEngine.Errors`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trong VBA, lỗi từ SQL Server trả về qua ODBC đều mang mã chung `3146` — bạn PHẢI duyệt vòng lặp `For Each err In DBEngine.Errors` mới lấy được mã lỗi thật (như `2627` trùng khóa hay `50001` vượt hạn mức nợ)!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Thực Chiến Di Trú (1/9): Viết Công Cụ VBA Quét Tự Động Tệp `_be.accdb` Cũ Phát Hiện Trước Mọi Tên Bảng/Cột Có Khoảng Trắng, Từ Khóa Dự Trữ SQL (`Order, User, Date, Group`), Ngày Tháng Rác Năm `1899/0206`!): Làm sạch các ngày nhập nhầm năm `0206` (vượt ngoài miền `datetime` cũ) trước khi bấm nút di trú giúp; Day 29 (Thực Chiến Di Trú (2/9): Quy Tắc Dịch Nhanh 50 Truy Vấn Phức Tạp Từ `Access SQL` Sang `T-SQL / PostgreSQL` (`Nz() → COALESCE()`, `IIf() → IIF/CASE WHEN`, Date() → CAST(SYSDATETIME() AS date), & → CONCAT(), * → %)!): Bảng ánh xạ hàm 1–1 giúp chuyển đổi hàng chục truy vấn báo cáo lên `SQL Views` chính xác không lệch ; Day 30 (Thực Chiến Di Trú (3/9): Nâng Cấp Bộ Sinh Số Chứng Từ Lên Máy Chủ SQL Bằng `SEQUENCE` Hoặc Bảng Bộ Đếm `UPDLOCK, HOLDLOCK` Trong `Stored Procedure` Chịu Tải 100 Máy Bấm Cùng Lúc!): Đưa việc cấp số hóa đơn/phiếu kho về trung tâm máy chủ để cả Access, Excel lẫn Web App đều lấy số ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Thực Chiến Di Trú (5/9): Kỹ Thuật Phân Trang Phía Máy Chủ (`OFFSET ... FETCH NEXT 100 ROWS ONLY` & Keyset Pagination) Cho Màn Hình Lịch Sử Giao Dịch `10 Triệu Dòng`! (Dù dữ liệu tích lũy 10 năm lên 10 triệu dòng, mỗi lần chuyển trang chỉ tốn đúng `5 Mili-Giây`!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hàm giải mã lỗi gốc từ máy chủ SQL qua `DBEngine.Errors` và tự thử kết nối lại êm ái `modOdbcErrorUnpacker.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hàm giải mã lỗi gốc từ máy chủ SQL qua `DBEngine.Errors` và tự thử kết nối lại êm ái `modOdbcErrorUnpacker.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trong VBA, lỗi từ SQL Server trả về qua ODBC đều mang mã chung `3146` — bạn PHẢI duyệt vòng lặp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Di Trú (4/9): Xử Lý Đứt Kết Nối Tạm Thời Khi Nhân Viên Làm Việc Từ Xa Qua `VPN / 4G` (`ODBC Communication Link Failure Error 3146`): Bắt Mã Lỗi SQL Chi Tiết Qua Bộ Sưu Tập `DBEngine.Errors`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trong VBA, lỗi từ SQL Server trả về qua ODBC đều mang mã chung `3146` — bạn PHẢI duyệt vòng lặp `For Each err In DBEngine.Errors` mới lấy được mã lỗi thật (như `2627` trùng khóa hay `50001` vượt hạn mức nợ)!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hàm giải mã lỗi gốc từ máy chủ SQL qua `DBEngine.Errors` và tự thử kết nối lại êm ái `modOdbcErrorUnpacker.bas`
- Sản phẩm đầu ra tự kiểm chứng: Hàm giải mã lỗi gốc từ máy chủ SQL qua `DBEngine.Errors` và tự thử kết nối lại êm ái `modOdbcErrorUnpacker.bas`

**Tags:** #off5_sqlserver_upsizing_hybrid #day31 #dbengine_errors_collection #odbc_3146_real_sql_error

---

## Day 32 — Thực Chiến Di Trú (5/9): Kỹ Thuật Phân Trang Phía Máy Chủ (`OFFSET ... FETCH NEXT 100 ROWS ONLY` & Keyset Pagination) Cho Màn Hình Lịch Sử Giao Dịch `10 Triệu Dòng`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dù dữ liệu tích lũy 10 năm lên 10 triệu dòng, mỗi lần chuyển trang chỉ tốn đúng `5 Mili-Giây`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Thực Chiến Di Trú (1/9): Viết Công Cụ VBA Quét Tự Động Tệp `_be.accdb` Cũ Phát Hiện Trước Mọi Tên Bảng/Cột Có Khoảng Trắng, Từ Khóa Dự Trữ SQL (`Order, User, Date, Group`), Ngày Tháng Rác Năm `1899/0206`!): Làm sạch các ngày nhập nhầm năm `0206` (vượt ngoài miền `datetime` cũ) trước khi bấm nút di trú giúp; Day 29 (Thực Chiến Di Trú (2/9): Quy Tắc Dịch Nhanh 50 Truy Vấn Phức Tạp Từ `Access SQL` Sang `T-SQL / PostgreSQL` (`Nz() → COALESCE()`, `IIf() → IIF/CASE WHEN`, Date() → CAST(SYSDATETIME() AS date), & → CONCAT(), * → %)!): Bảng ánh xạ hàm 1–1 giúp chuyển đổi hàng chục truy vấn báo cáo lên `SQL Views` chính xác không lệch ; Day 30 (Thực Chiến Di Trú (3/9): Nâng Cấp Bộ Sinh Số Chứng Từ Lên Máy Chủ SQL Bằng `SEQUENCE` Hoặc Bảng Bộ Đếm `UPDLOCK, HOLDLOCK` Trong `Stored Procedure` Chịu Tải 100 Máy Bấm Cùng Lúc!): Đưa việc cấp số hóa đơn/phiếu kho về trung tâm máy chủ để cả Access, Excel lẫn Web App đều lấy số ch; Day 31 (Thực Chiến Di Trú (4/9): Xử Lý Đứt Kết Nối Tạm Thời Khi Nhân Viên Làm Việc Từ Xa Qua `VPN / 4G` (`ODBC Communication Link Failure Error 3146`): Bắt Mã Lỗi SQL Chi Tiết Qua Bộ Sưu Tập `DBEngine.Errors`!): Trong VBA, lỗi từ SQL Server trả về qua ODBC đều mang mã chung `3146` — bạn PHẢI duyệt vòng lặp `For
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Thực Chiến Di Trú (6/9): Thiết Kế Cấu Hình Cho Phép Chuyển Đổi Linh Hoạt Giữa Môi Trường `Production SQL Server`, `Staging Test` Và `PostgreSQL` Chỉ Bằng 1 Tệp Cấu Hình! (Giúp lập trình viên thử nghiệm tính năng mới an toàn cô lập trên bản sao `Staging` mà không bao giờ chạm nhầm dữ liệu th)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình duyệt nhật ký 10 triệu bản ghi có phân trang phía máy chủ `frm_KeysetPaginatedLog.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình duyệt nhật ký 10 triệu bản ghi có phân trang phía máy chủ `frm_KeysetPaginatedLog.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dù dữ liệu tích lũy 10 năm lên 10 triệu dòng, mỗi lần chuyển trang chỉ tốn đúng `5 Mili-Giây`!
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Di Trú (5/9): Kỹ Thuật Phân Trang Phía Máy Chủ (`OFFSET ... FETCH NEXT 100 ROWS ONLY` & Keyset Pagination) Cho Màn Hình Lịch Sử Giao Dịch `10 Triệu Dòng`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dù dữ liệu tích lũy 10 năm lên 10 triệu dòng, mỗi lần chuyển trang chỉ tốn đúng `5 Mili-Giây`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình duyệt nhật ký 10 triệu bản ghi có phân trang phía máy chủ `frm_KeysetPaginatedLog.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình duyệt nhật ký 10 triệu bản ghi có phân trang phía máy chủ `frm_KeysetPaginatedLog.accdb`

**Tags:** #off5_sqlserver_upsizing_hybrid #day32 #keyset_cursor_pagination #offset_fetch_tsql_paging

---

## Day 33 — Thực Chiến Di Trú (6/9): Thiết Kế Cấu Hình Cho Phép Chuyển Đổi Linh Hoạt Giữa Môi Trường `Production SQL Server`, `Staging Test` Và `PostgreSQL` Chỉ Bằng 1 Tệp Cấu Hình!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp lập trình viên thử nghiệm tính năng mới an toàn cô lập trên bản sao `Staging` mà không bao giờ chạm nhầm dữ liệu thật
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Thực Chiến Di Trú (2/9): Quy Tắc Dịch Nhanh 50 Truy Vấn Phức Tạp Từ `Access SQL` Sang `T-SQL / PostgreSQL` (`Nz() → COALESCE()`, `IIf() → IIF/CASE WHEN`, Date() → CAST(SYSDATETIME() AS date), & → CONCAT(), * → %)!): Bảng ánh xạ hàm 1–1 giúp chuyển đổi hàng chục truy vấn báo cáo lên `SQL Views` chính xác không lệch ; Day 30 (Thực Chiến Di Trú (3/9): Nâng Cấp Bộ Sinh Số Chứng Từ Lên Máy Chủ SQL Bằng `SEQUENCE` Hoặc Bảng Bộ Đếm `UPDLOCK, HOLDLOCK` Trong `Stored Procedure` Chịu Tải 100 Máy Bấm Cùng Lúc!): Đưa việc cấp số hóa đơn/phiếu kho về trung tâm máy chủ để cả Access, Excel lẫn Web App đều lấy số ch; Day 31 (Thực Chiến Di Trú (4/9): Xử Lý Đứt Kết Nối Tạm Thời Khi Nhân Viên Làm Việc Từ Xa Qua `VPN / 4G` (`ODBC Communication Link Failure Error 3146`): Bắt Mã Lỗi SQL Chi Tiết Qua Bộ Sưu Tập `DBEngine.Errors`!): Trong VBA, lỗi từ SQL Server trả về qua ODBC đều mang mã chung `3146` — bạn PHẢI duyệt vòng lặp `For; Day 32 (Thực Chiến Di Trú (5/9): Kỹ Thuật Phân Trang Phía Máy Chủ (`OFFSET ... FETCH NEXT 100 ROWS ONLY` & Keyset Pagination) Cho Màn Hình Lịch Sử Giao Dịch `10 Triệu Dòng`!): Dù dữ liệu tích lũy 10 năm lên 10 triệu dòng, mỗi lần chuyển trang chỉ tốn đúng `5 Mili-Giây`!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Thực Chiến Di Trú (7/9): Viết Kịch Bản `T-SQL` Sinh Nhanh `1.500.000 Dòng` Chứng Từ & Chi Tiết Hàng Hóa Giả Lập Sát Thực Tế (Dùng `CROSS JOIN` Bảng Số `Tally Table`) Để Đo Tải Thật Trước Khi Bàn Giao! (Chỉ khi đổ 1.5 triệu dòng vào kiểm thử, những truy vấn viết ẩu mới lộ nguyên hình để ta tối ưu triệt để trước ngày Go-li)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình quản lý đa hồ sơ môi trường kết nối (Dev / Test / Prod) `modEnvironmentSwitcher.bas`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình quản lý đa hồ sơ môi trường kết nối (Dev / Test / Prod) `modEnvironmentSwitcher.bas`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp lập trình viên thử nghiệm tính năng mới an toàn cô lập trên bản sao `Staging` mà không bao
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Di Trú (6/9): Thiết Kế Cấu Hình Cho Phép Chuyển Đổi Linh Hoạt Giữa Môi Trường `Production SQL Server`, `Staging Test` Và `PostgreSQL` Chỉ Bằng 1 Tệp Cấu Hình!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp lập trình viên thử nghiệm tính năng mới an toàn cô lập trên bản sao `Staging` mà không bao giờ chạm nhầm dữ liệu thật
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình quản lý đa hồ sơ môi trường kết nối (Dev / Test / Prod) `modEnvironmentSwitcher.bas`
- Sản phẩm đầu ra tự kiểm chứng: Trình quản lý đa hồ sơ môi trường kết nối (Dev / Test / Prod) `modEnvironmentSwitcher.bas`

**Tags:** #off5_sqlserver_upsizing_hybrid #day33 #dev_test_prod_environments #multi_backend_config_vba

---

## Day 34 — Thực Chiến Di Trú (7/9): Viết Kịch Bản `T-SQL` Sinh Nhanh `1.500.000 Dòng` Chứng Từ & Chi Tiết Hàng Hóa Giả Lập Sát Thực Tế (Dùng `CROSS JOIN` Bảng Số `Tally Table`) Để Đo Tải Thật Trước Khi Bàn Giao!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ khi đổ 1.5 triệu dòng vào kiểm thử, những truy vấn viết ẩu mới lộ nguyên hình để ta tối ưu triệt để trước ngày Go-live!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 30 (Thực Chiến Di Trú (3/9): Nâng Cấp Bộ Sinh Số Chứng Từ Lên Máy Chủ SQL Bằng `SEQUENCE` Hoặc Bảng Bộ Đếm `UPDLOCK, HOLDLOCK` Trong `Stored Procedure` Chịu Tải 100 Máy Bấm Cùng Lúc!): Đưa việc cấp số hóa đơn/phiếu kho về trung tâm máy chủ để cả Access, Excel lẫn Web App đều lấy số ch; Day 31 (Thực Chiến Di Trú (4/9): Xử Lý Đứt Kết Nối Tạm Thời Khi Nhân Viên Làm Việc Từ Xa Qua `VPN / 4G` (`ODBC Communication Link Failure Error 3146`): Bắt Mã Lỗi SQL Chi Tiết Qua Bộ Sưu Tập `DBEngine.Errors`!): Trong VBA, lỗi từ SQL Server trả về qua ODBC đều mang mã chung `3146` — bạn PHẢI duyệt vòng lặp `For; Day 32 (Thực Chiến Di Trú (5/9): Kỹ Thuật Phân Trang Phía Máy Chủ (`OFFSET ... FETCH NEXT 100 ROWS ONLY` & Keyset Pagination) Cho Màn Hình Lịch Sử Giao Dịch `10 Triệu Dòng`!): Dù dữ liệu tích lũy 10 năm lên 10 triệu dòng, mỗi lần chuyển trang chỉ tốn đúng `5 Mili-Giây`!; Day 33 (Thực Chiến Di Trú (6/9): Thiết Kế Cấu Hình Cho Phép Chuyển Đổi Linh Hoạt Giữa Môi Trường `Production SQL Server`, `Staging Test` Và `PostgreSQL` Chỉ Bằng 1 Tệp Cấu Hình!): Giúp lập trình viên thử nghiệm tính năng mới an toàn cô lập trên bản sao `Staging` mà không bao giờ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Thực Chiến Di Trú (8/9): Lập Kịch Bản Chuyển Đổi Hệ Thống Cuối Tuần (`Weekend Cutover Runbook`): Đóng Khóa Hệ Thống Cũ Tối Thứ Sáu → Di Trú → Đối Soát Số Dư → Phát Hành `FE` Mới → Phương Án Quay Lui (`Rollback Plan`)! (Trong doanh nghiệp thật, không bao giờ chuyển đổi mà không có phương án quay lui trong 15 phút nếu phát sinh sự cố!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập lệnh sinh 1.5 triệu bản ghi giao dịch thương mại trong 8 giây `seed_1_5m_transactions.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập lệnh sinh 1.5 triệu bản ghi giao dịch thương mại trong 8 giây `seed_1_5m_transactions.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ khi đổ 1.5 triệu dòng vào kiểm thử, những truy vấn viết ẩu mới lộ nguyên hình để ta tối ưu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Di Trú (7/9): Viết Kịch Bản `T-SQL` Sinh Nhanh `1.500.000 Dòng` Chứng Từ & Chi Tiết Hàng Hóa Giả Lập Sát Thực Tế (Dùng `CROSS JOIN` Bảng Số `Tally Table`) Để Đo Tải Thật Trước Khi Bàn Giao!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ khi đổ 1.5 triệu dòng vào kiểm thử, những truy vấn viết ẩu mới lộ nguyên hình để ta tối ưu triệt để trước ngày Go-live!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập lệnh sinh 1.5 triệu bản ghi giao dịch thương mại trong 8 giây `seed_1_5m_transactions.sql`
- Sản phẩm đầu ra tự kiểm chứng: Tập lệnh sinh 1.5 triệu bản ghi giao dịch thương mại trong 8 giây `seed_1_5m_transactions.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day34 #tally_table_data_seeder #realistic_volume_testing

---

## Day 35 — Thực Chiến Di Trú (8/9): Lập Kịch Bản Chuyển Đổi Hệ Thống Cuối Tuần (`Weekend Cutover Runbook`): Đóng Khóa Hệ Thống Cũ Tối Thứ Sáu → Di Trú → Đối Soát Số Dư → Phát Hành `FE` Mới → Phương Án Quay Lui (`Rollback Plan`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trong doanh nghiệp thật, không bao giờ chuyển đổi mà không có phương án quay lui trong 15 phút nếu phát sinh sự cố!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Thực Chiến Di Trú (4/9): Xử Lý Đứt Kết Nối Tạm Thời Khi Nhân Viên Làm Việc Từ Xa Qua `VPN / 4G` (`ODBC Communication Link Failure Error 3146`): Bắt Mã Lỗi SQL Chi Tiết Qua Bộ Sưu Tập `DBEngine.Errors`!): Trong VBA, lỗi từ SQL Server trả về qua ODBC đều mang mã chung `3146` — bạn PHẢI duyệt vòng lặp `For; Day 32 (Thực Chiến Di Trú (5/9): Kỹ Thuật Phân Trang Phía Máy Chủ (`OFFSET ... FETCH NEXT 100 ROWS ONLY` & Keyset Pagination) Cho Màn Hình Lịch Sử Giao Dịch `10 Triệu Dòng`!): Dù dữ liệu tích lũy 10 năm lên 10 triệu dòng, mỗi lần chuyển trang chỉ tốn đúng `5 Mili-Giây`!; Day 33 (Thực Chiến Di Trú (6/9): Thiết Kế Cấu Hình Cho Phép Chuyển Đổi Linh Hoạt Giữa Môi Trường `Production SQL Server`, `Staging Test` Và `PostgreSQL` Chỉ Bằng 1 Tệp Cấu Hình!): Giúp lập trình viên thử nghiệm tính năng mới an toàn cô lập trên bản sao `Staging` mà không bao giờ ; Day 34 (Thực Chiến Di Trú (7/9): Viết Kịch Bản `T-SQL` Sinh Nhanh `1.500.000 Dòng` Chứng Từ & Chi Tiết Hàng Hóa Giả Lập Sát Thực Tế (Dùng `CROSS JOIN` Bảng Số `Tally Table`) Để Đo Tải Thật Trước Khi Bàn Giao!): Chỉ khi đổ 1.5 triệu dòng vào kiểm thử, những truy vấn viết ẩu mới lộ nguyên hình để ta tối ưu triệt
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Thực Chiến Di Trú (9/9): Tổng Duyệt Trước 10 Ngày Capstone Khóa 5 — Kiểm Định Toàn Diện Sẵn Sàng Nâng Cấp `TradeWarehouse Pro` Lên Cụm `Client-Server` Chịu Tải 100 Người Dùng & 1.5 Triệu Dòng! (Chốt danh sách bảng, Views, Stored Procedures, chính sách RLS và kế hoạch sao lưu PITR)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản chuyển đổi từng bước có bấm giờ và biên bản ký xác nhận số dư đầu kỳ với Kế toán trưởng `cutover_rehearsal_plan.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản chuyển đổi từng bước có bấm giờ và biên bản ký xác nhận số dư đầu kỳ với Kế toán trưởng `cutover_rehearsal_plan.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trong doanh nghiệp thật, không bao giờ chuyển đổi mà không có phương án quay lui trong 15 phút
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Di Trú (8/9): Lập Kịch Bản Chuyển Đổi Hệ Thống Cuối Tuần (`Weekend Cutover Runbook`): Đóng Khóa Hệ Thống Cũ Tối Thứ Sáu → Di Trú → Đối Soát Số Dư → Phát Hành `FE` Mới → Phương Án Quay Lui (`Rollback Plan`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trong doanh nghiệp thật, không bao giờ chuyển đổi mà không có phương án quay lui trong 15 phút nếu phát sinh sự cố!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản chuyển đổi từng bước có bấm giờ và biên bản ký xác nhận số dư đầu kỳ với Kế toán trưởng `cutover_rehearsal_plan.md`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản chuyển đổi từng bước có bấm giờ và biên bản ký xác nhận số dư đầu kỳ với Kế toán trưởng `cutover_rehearsal_plan.md`

**Tags:** #off5_sqlserver_upsizing_hybrid #day35 #weekend_cutover_runbook #accounting_signoff_balance

---

## Day 36 — Thực Chiến Di Trú (9/9): Tổng Duyệt Trước 10 Ngày Capstone Khóa 5 — Kiểm Định Toàn Diện Sẵn Sàng Nâng Cấp `TradeWarehouse Pro` Lên Cụm `Client-Server` Chịu Tải 100 Người Dùng & 1.5 Triệu Dòng!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chốt danh sách bảng, Views, Stored Procedures, chính sách RLS và kế hoạch sao lưu PITR
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Thực Chiến Di Trú (5/9): Kỹ Thuật Phân Trang Phía Máy Chủ (`OFFSET ... FETCH NEXT 100 ROWS ONLY` & Keyset Pagination) Cho Màn Hình Lịch Sử Giao Dịch `10 Triệu Dòng`!): Dù dữ liệu tích lũy 10 năm lên 10 triệu dòng, mỗi lần chuyển trang chỉ tốn đúng `5 Mili-Giây`!; Day 33 (Thực Chiến Di Trú (6/9): Thiết Kế Cấu Hình Cho Phép Chuyển Đổi Linh Hoạt Giữa Môi Trường `Production SQL Server`, `Staging Test` Và `PostgreSQL` Chỉ Bằng 1 Tệp Cấu Hình!): Giúp lập trình viên thử nghiệm tính năng mới an toàn cô lập trên bản sao `Staging` mà không bao giờ ; Day 34 (Thực Chiến Di Trú (7/9): Viết Kịch Bản `T-SQL` Sinh Nhanh `1.500.000 Dòng` Chứng Từ & Chi Tiết Hàng Hóa Giả Lập Sát Thực Tế (Dùng `CROSS JOIN` Bảng Số `Tally Table`) Để Đo Tải Thật Trước Khi Bàn Giao!): Chỉ khi đổ 1.5 triệu dòng vào kiểm thử, những truy vấn viết ẩu mới lộ nguyên hình để ta tối ưu triệt; Day 35 (Thực Chiến Di Trú (8/9): Lập Kịch Bản Chuyển Đổi Hệ Thống Cuối Tuần (`Weekend Cutover Runbook`): Đóng Khóa Hệ Thống Cũ Tối Thứ Sáu → Di Trú → Đối Soát Số Dư → Phát Hành `FE` Mới → Phương Án Quay Lui (`Rollback Plan`)!): Trong doanh nghiệp thật, không bao giờ chuyển đổi mà không có phương án quay lui trong 15 phút nếu p
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Capstone Khóa 5 (Ngày 1/10): Dựng Lược Đồ Máy Chủ `TradeWarehouse_SQL` Chuẩn Hóa (`datetime2, decimal(19,4), nvarchar, rowversion`), Bật `RCSI` & Bảng Lịch Sử `Temporal Tables`! (Nền tảng máy chủ vững chãi không bao giờ chặn nhau giữa người đọc báo cáo và người nhập đơn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tài liệu thiết kế nâng cấp kiến trúc `TradeWarehouse SQL Enterprise` `upsizing_capstone_spec.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tài liệu thiết kế nâng cấp kiến trúc `TradeWarehouse SQL Enterprise` `upsizing_capstone_spec.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chốt danh sách bảng, Views, Stored Procedures, chính sách RLS và kế hoạch sao lưu PITR
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Chiến Di Trú (9/9): Tổng Duyệt Trước 10 Ngày Capstone Khóa 5 — Kiểm Định Toàn Diện Sẵn Sàng Nâng Cấp `TradeWarehouse Pro` Lên Cụm `Client-Server` Chịu Tải 100 Người Dùng & 1.5 Triệu Dòng!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chốt danh sách bảng, Views, Stored Procedures, chính sách RLS và kế hoạch sao lưu PITR
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tài liệu thiết kế nâng cấp kiến trúc `TradeWarehouse SQL Enterprise` `upsizing_capstone_spec.md`
- Sản phẩm đầu ra tự kiểm chứng: Tài liệu thiết kế nâng cấp kiến trúc `TradeWarehouse SQL Enterprise` `upsizing_capstone_spec.md`

**Tags:** #off5_sqlserver_upsizing_hybrid #day36 #review #sql_hybrid_capstone_gate #million_row_cutover_ready

---

## Day 37 — Capstone Khóa 5 (Ngày 1/10): Dựng Lược Đồ Máy Chủ `TradeWarehouse_SQL` Chuẩn Hóa (`datetime2, decimal(19,4), nvarchar, rowversion`), Bật `RCSI` & Bảng Lịch Sử `Temporal Tables`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nền tảng máy chủ vững chãi không bao giờ chặn nhau giữa người đọc báo cáo và người nhập đơn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Thực Chiến Di Trú (6/9): Thiết Kế Cấu Hình Cho Phép Chuyển Đổi Linh Hoạt Giữa Môi Trường `Production SQL Server`, `Staging Test` Và `PostgreSQL` Chỉ Bằng 1 Tệp Cấu Hình!): Giúp lập trình viên thử nghiệm tính năng mới an toàn cô lập trên bản sao `Staging` mà không bao giờ ; Day 34 (Thực Chiến Di Trú (7/9): Viết Kịch Bản `T-SQL` Sinh Nhanh `1.500.000 Dòng` Chứng Từ & Chi Tiết Hàng Hóa Giả Lập Sát Thực Tế (Dùng `CROSS JOIN` Bảng Số `Tally Table`) Để Đo Tải Thật Trước Khi Bàn Giao!): Chỉ khi đổ 1.5 triệu dòng vào kiểm thử, những truy vấn viết ẩu mới lộ nguyên hình để ta tối ưu triệt; Day 35 (Thực Chiến Di Trú (8/9): Lập Kịch Bản Chuyển Đổi Hệ Thống Cuối Tuần (`Weekend Cutover Runbook`): Đóng Khóa Hệ Thống Cũ Tối Thứ Sáu → Di Trú → Đối Soát Số Dư → Phát Hành `FE` Mới → Phương Án Quay Lui (`Rollback Plan`)!): Trong doanh nghiệp thật, không bao giờ chuyển đổi mà không có phương án quay lui trong 15 phút nếu p; Day 36 (Thực Chiến Di Trú (9/9): Tổng Duyệt Trước 10 Ngày Capstone Khóa 5 — Kiểm Định Toàn Diện Sẵn Sàng Nâng Cấp `TradeWarehouse Pro` Lên Cụm `Client-Server` Chịu Tải 100 Người Dùng & 1.5 Triệu Dòng!): Chốt danh sách bảng, Views, Stored Procedures, chính sách RLS và kế hoạch sao lưu PITR
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Capstone Khóa 5 (Ngày 2/10): Di Trú Toàn Bộ Dữ Liệu Từ `TradeWarehouse_be.accdb` Lên `SQL Server` & Chạy Bộ Kiểm Toán Tự Động Xác Nhận Khớp `100%` Tồn Kho, Quỹ Và Công Nợ! (Xuất biên bản đối chiếu số dư từng tài khoản và mặt hàng khớp đến từng đồng (chuẩn TT200 2025–2026))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản khởi tạo cơ sở dữ liệu máy chủ `upsize_cap/01_schema_rcsi_temporal.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản khởi tạo cơ sở dữ liệu máy chủ `upsize_cap/01_schema_rcsi_temporal.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nền tảng máy chủ vững chãi không bao giờ chặn nhau giữa người đọc báo cáo và người nhập đơn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 1/10): Dựng Lược Đồ Máy Chủ `TradeWarehouse_SQL` Chuẩn Hóa (`datetime2, decimal(19,4), nvarchar, rowversion`), Bật `RCSI` & Bảng Lịch Sử `Temporal Tables`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nền tảng máy chủ vững chãi không bao giờ chặn nhau giữa người đọc báo cáo và người nhập đơn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản khởi tạo cơ sở dữ liệu máy chủ `upsize_cap/01_schema_rcsi_temporal.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản khởi tạo cơ sở dữ liệu máy chủ `upsize_cap/01_schema_rcsi_temporal.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day37 #capstone #sql_enterprise_schema

---

## Day 38 — Capstone Khóa 5 (Ngày 2/10): Di Trú Toàn Bộ Dữ Liệu Từ `TradeWarehouse_be.accdb` Lên `SQL Server` & Chạy Bộ Kiểm Toán Tự Động Xác Nhận Khớp `100%` Tồn Kho, Quỹ Và Công Nợ!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xuất biên bản đối chiếu số dư từng tài khoản và mặt hàng khớp đến từng đồng (chuẩn TT200 2025–2026)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Thực Chiến Di Trú (7/9): Viết Kịch Bản `T-SQL` Sinh Nhanh `1.500.000 Dòng` Chứng Từ & Chi Tiết Hàng Hóa Giả Lập Sát Thực Tế (Dùng `CROSS JOIN` Bảng Số `Tally Table`) Để Đo Tải Thật Trước Khi Bàn Giao!): Chỉ khi đổ 1.5 triệu dòng vào kiểm thử, những truy vấn viết ẩu mới lộ nguyên hình để ta tối ưu triệt; Day 35 (Thực Chiến Di Trú (8/9): Lập Kịch Bản Chuyển Đổi Hệ Thống Cuối Tuần (`Weekend Cutover Runbook`): Đóng Khóa Hệ Thống Cũ Tối Thứ Sáu → Di Trú → Đối Soát Số Dư → Phát Hành `FE` Mới → Phương Án Quay Lui (`Rollback Plan`)!): Trong doanh nghiệp thật, không bao giờ chuyển đổi mà không có phương án quay lui trong 15 phút nếu p; Day 36 (Thực Chiến Di Trú (9/9): Tổng Duyệt Trước 10 Ngày Capstone Khóa 5 — Kiểm Định Toàn Diện Sẵn Sàng Nâng Cấp `TradeWarehouse Pro` Lên Cụm `Client-Server` Chịu Tải 100 Người Dùng & 1.5 Triệu Dòng!): Chốt danh sách bảng, Views, Stored Procedures, chính sách RLS và kế hoạch sao lưu PITR; Day 37 (Capstone Khóa 5 (Ngày 1/10): Dựng Lược Đồ Máy Chủ `TradeWarehouse_SQL` Chuẩn Hóa (`datetime2, decimal(19,4), nvarchar, rowversion`), Bật `RCSI` & Bảng Lịch Sử `Temporal Tables`!): Nền tảng máy chủ vững chãi không bao giờ chặn nhau giữa người đọc báo cáo và người nhập đơn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Capstone Khóa 5 (Ngày 3/10): Cài Đặt Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`usp_SaveSalesOrderJson, usp_SavePurchaseJson, usp_AllocatePayment, usp_ClosePeriod`) Có `XACT_ABORT`! (Ghi trọn vẹn đơn hàng 50 dòng kèm kiểm tra tồn kho và hạn mức công nợ trong 5 mili-giây trên máy chủ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản di trú và biên bản đối soát tự động `upsize_cap/02_migrate_and_verify.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản di trú và biên bản đối soát tự động `upsize_cap/02_migrate_and_verify.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xuất biên bản đối chiếu số dư từng tài khoản và mặt hàng khớp đến từng đồng (chuẩn TT200 2025–2
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 2/10): Di Trú Toàn Bộ Dữ Liệu Từ `TradeWarehouse_be.accdb` Lên `SQL Server` & Chạy Bộ Kiểm Toán Tự Động Xác Nhận Khớp `100%` Tồn Kho, Quỹ Và Công Nợ!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xuất biên bản đối chiếu số dư từng tài khoản và mặt hàng khớp đến từng đồng (chuẩn TT200 2025–2026)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản di trú và biên bản đối soát tự động `upsize_cap/02_migrate_and_verify.sql`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản di trú và biên bản đối soát tự động `upsize_cap/02_migrate_and_verify.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day38 #capstone #zero_discrepancy_migration

---

## Day 39 — Capstone Khóa 5 (Ngày 3/10): Cài Đặt Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`usp_SaveSalesOrderJson, usp_SavePurchaseJson, usp_AllocatePayment, usp_ClosePeriod`) Có `XACT_ABORT`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghi trọn vẹn đơn hàng 50 dòng kèm kiểm tra tồn kho và hạn mức công nợ trong 5 mili-giây trên máy chủ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Thực Chiến Di Trú (8/9): Lập Kịch Bản Chuyển Đổi Hệ Thống Cuối Tuần (`Weekend Cutover Runbook`): Đóng Khóa Hệ Thống Cũ Tối Thứ Sáu → Di Trú → Đối Soát Số Dư → Phát Hành `FE` Mới → Phương Án Quay Lui (`Rollback Plan`)!): Trong doanh nghiệp thật, không bao giờ chuyển đổi mà không có phương án quay lui trong 15 phút nếu p; Day 36 (Thực Chiến Di Trú (9/9): Tổng Duyệt Trước 10 Ngày Capstone Khóa 5 — Kiểm Định Toàn Diện Sẵn Sàng Nâng Cấp `TradeWarehouse Pro` Lên Cụm `Client-Server` Chịu Tải 100 Người Dùng & 1.5 Triệu Dòng!): Chốt danh sách bảng, Views, Stored Procedures, chính sách RLS và kế hoạch sao lưu PITR; Day 37 (Capstone Khóa 5 (Ngày 1/10): Dựng Lược Đồ Máy Chủ `TradeWarehouse_SQL` Chuẩn Hóa (`datetime2, decimal(19,4), nvarchar, rowversion`), Bật `RCSI` & Bảng Lịch Sử `Temporal Tables`!): Nền tảng máy chủ vững chãi không bao giờ chặn nhau giữa người đọc báo cáo và người nhập đơn; Day 38 (Capstone Khóa 5 (Ngày 2/10): Di Trú Toàn Bộ Dữ Liệu Từ `TradeWarehouse_be.accdb` Lên `SQL Server` & Chạy Bộ Kiểm Toán Tự Động Xác Nhận Khớp `100%` Tồn Kho, Quỹ Và Công Nợ!): Xuất biên bản đối chiếu số dư từng tài khoản và mặt hàng khớp đến từng đồng (chuẩn TT200 2025–2026)
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Capstone Khóa 5 (Ngày 4/10): Xây Dựng Hệ Thống 12 `SQL Views & Table-Valued Functions` Dùng `Window Functions & Recursive CTE` Cho Thẻ Kho, Nhập–Xuất–Tồn, Tuổi Nợ & Phân Tích Lãi Gộp! (Đẩy 100% gánh nặng tính toán tổng hợp về phía động cơ SQL Server)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tầng nghiệp vụ máy chủ `Stored Procedures` hoàn chỉnh `upsize_cap/03_core_sprocs.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tầng nghiệp vụ máy chủ `Stored Procedures` hoàn chỉnh `upsize_cap/03_core_sprocs.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghi trọn vẹn đơn hàng 50 dòng kèm kiểm tra tồn kho và hạn mức công nợ trong 5 mili-giây trên má
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 3/10): Cài Đặt Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`usp_SaveSalesOrderJson, usp_SavePurchaseJson, usp_AllocatePayment, usp_ClosePeriod`) Có `XACT_ABORT`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi trọn vẹn đơn hàng 50 dòng kèm kiểm tra tồn kho và hạn mức công nợ trong 5 mili-giây trên máy chủ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tầng nghiệp vụ máy chủ `Stored Procedures` hoàn chỉnh `upsize_cap/03_core_sprocs.sql`
- Sản phẩm đầu ra tự kiểm chứng: Tầng nghiệp vụ máy chủ `Stored Procedures` hoàn chỉnh `upsize_cap/03_core_sprocs.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day39 #capstone #atomic_openjson_sprocs

---

## Day 40 — Capstone Khóa 5 (Ngày 4/10): Xây Dựng Hệ Thống 12 `SQL Views & Table-Valued Functions` Dùng `Window Functions & Recursive CTE` Cho Thẻ Kho, Nhập–Xuất–Tồn, Tuổi Nợ & Phân Tích Lãi Gộp!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đẩy 100% gánh nặng tính toán tổng hợp về phía động cơ SQL Server
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Thực Chiến Di Trú (9/9): Tổng Duyệt Trước 10 Ngày Capstone Khóa 5 — Kiểm Định Toàn Diện Sẵn Sàng Nâng Cấp `TradeWarehouse Pro` Lên Cụm `Client-Server` Chịu Tải 100 Người Dùng & 1.5 Triệu Dòng!): Chốt danh sách bảng, Views, Stored Procedures, chính sách RLS và kế hoạch sao lưu PITR; Day 37 (Capstone Khóa 5 (Ngày 1/10): Dựng Lược Đồ Máy Chủ `TradeWarehouse_SQL` Chuẩn Hóa (`datetime2, decimal(19,4), nvarchar, rowversion`), Bật `RCSI` & Bảng Lịch Sử `Temporal Tables`!): Nền tảng máy chủ vững chãi không bao giờ chặn nhau giữa người đọc báo cáo và người nhập đơn; Day 38 (Capstone Khóa 5 (Ngày 2/10): Di Trú Toàn Bộ Dữ Liệu Từ `TradeWarehouse_be.accdb` Lên `SQL Server` & Chạy Bộ Kiểm Toán Tự Động Xác Nhận Khớp `100%` Tồn Kho, Quỹ Và Công Nợ!): Xuất biên bản đối chiếu số dư từng tài khoản và mặt hàng khớp đến từng đồng (chuẩn TT200 2025–2026); Day 39 (Capstone Khóa 5 (Ngày 3/10): Cài Đặt Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`usp_SaveSalesOrderJson, usp_SavePurchaseJson, usp_AllocatePayment, usp_ClosePeriod`) Có `XACT_ABORT`!): Ghi trọn vẹn đơn hàng 50 dòng kèm kiểm tra tồn kho và hạn mức công nợ trong 5 mili-giây trên máy chủ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Capstone Khóa 5 (Ngày 5/10): Khóa Chặt Quyền Sửa Bảng Gốc (`EXECUTE-Only`), Bật Chính Sách `Row-Level Security` Đa Chi Nhánh & Hoàn Thiện Giải Mã Lỗi `DBEngine.Errors` Trên VBA! (Kiểm thử chứng minh tài khoản nhân viên dùng công cụ ngoài kết nối vào không thể xóa hay xem trộm chi nhánh khác)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tầng báo cáo tốc độ cao phía máy chủ `upsize_cap/04_analytics_views_tvf.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tầng báo cáo tốc độ cao phía máy chủ `upsize_cap/04_analytics_views_tvf.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đẩy 100% gánh nặng tính toán tổng hợp về phía động cơ SQL Server
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 4/10): Xây Dựng Hệ Thống 12 `SQL Views & Table-Valued Functions` Dùng `Window Functions & Recursive CTE` Cho Thẻ Kho, Nhập–Xuất–Tồn, Tuổi Nợ & Phân Tích Lãi Gộp!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đẩy 100% gánh nặng tính toán tổng hợp về phía động cơ SQL Server
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tầng báo cáo tốc độ cao phía máy chủ `upsize_cap/04_analytics_views_tvf.sql`
- Sản phẩm đầu ra tự kiểm chứng: Tầng báo cáo tốc độ cao phía máy chủ `upsize_cap/04_analytics_views_tvf.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day40 #capstone #server_side_analytics_tvf

---

## Day 41 — Capstone Khóa 5 (Ngày 5/10): Khóa Chặt Quyền Sửa Bảng Gốc (`EXECUTE-Only`), Bật Chính Sách `Row-Level Security` Đa Chi Nhánh & Hoàn Thiện Giải Mã Lỗi `DBEngine.Errors` Trên VBA!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm thử chứng minh tài khoản nhân viên dùng công cụ ngoài kết nối vào không thể xóa hay xem trộm chi nhánh khác
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Capstone Khóa 5 (Ngày 1/10): Dựng Lược Đồ Máy Chủ `TradeWarehouse_SQL` Chuẩn Hóa (`datetime2, decimal(19,4), nvarchar, rowversion`), Bật `RCSI` & Bảng Lịch Sử `Temporal Tables`!): Nền tảng máy chủ vững chãi không bao giờ chặn nhau giữa người đọc báo cáo và người nhập đơn; Day 38 (Capstone Khóa 5 (Ngày 2/10): Di Trú Toàn Bộ Dữ Liệu Từ `TradeWarehouse_be.accdb` Lên `SQL Server` & Chạy Bộ Kiểm Toán Tự Động Xác Nhận Khớp `100%` Tồn Kho, Quỹ Và Công Nợ!): Xuất biên bản đối chiếu số dư từng tài khoản và mặt hàng khớp đến từng đồng (chuẩn TT200 2025–2026); Day 39 (Capstone Khóa 5 (Ngày 3/10): Cài Đặt Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`usp_SaveSalesOrderJson, usp_SavePurchaseJson, usp_AllocatePayment, usp_ClosePeriod`) Có `XACT_ABORT`!): Ghi trọn vẹn đơn hàng 50 dòng kèm kiểm tra tồn kho và hạn mức công nợ trong 5 mili-giây trên máy chủ; Day 40 (Capstone Khóa 5 (Ngày 4/10): Xây Dựng Hệ Thống 12 `SQL Views & Table-Valued Functions` Dùng `Window Functions & Recursive CTE` Cho Thẻ Kho, Nhập–Xuất–Tồn, Tuổi Nợ & Phân Tích Lãi Gộp!): Đẩy 100% gánh nặng tính toán tổng hợp về phía động cơ SQL Server
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Capstone Khóa 5 (Ngày 6/10): Tái Cấu Trúc `TradeWarehouse_Client.accdb` Sang `DSN-Less Driver 18 + Pass-Through + ADODB.Command JSON` & Lọc Biểu Mẫu Phía Máy Chủ! (Mọi màn hình mở tức thì kể cả qua đường truyền mạng có độ trễ giả lập VPN)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói phân quyền bảo mật và kiểm thử xâm nhập nội bộ `upsize_cap/05_security_rls_lockdown.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói phân quyền bảo mật và kiểm thử xâm nhập nội bộ `upsize_cap/05_security_rls_lockdown.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm thử chứng minh tài khoản nhân viên dùng công cụ ngoài kết nối vào không thể xóa hay xem tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 5/10): Khóa Chặt Quyền Sửa Bảng Gốc (`EXECUTE-Only`), Bật Chính Sách `Row-Level Security` Đa Chi Nhánh & Hoàn Thiện Giải Mã Lỗi `DBEngine.Errors` Trên VBA!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm thử chứng minh tài khoản nhân viên dùng công cụ ngoài kết nối vào không thể xóa hay xem trộm chi nhánh khác
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói phân quyền bảo mật và kiểm thử xâm nhập nội bộ `upsize_cap/05_security_rls_lockdown.sql`
- Sản phẩm đầu ra tự kiểm chứng: Gói phân quyền bảo mật và kiểm thử xâm nhập nội bộ `upsize_cap/05_security_rls_lockdown.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day41 #capstone #rls_execute_only_verified

---

## Day 42 — Capstone Khóa 5 (Ngày 6/10): Tái Cấu Trúc `TradeWarehouse_Client.accdb` Sang `DSN-Less Driver 18 + Pass-Through + ADODB.Command JSON` & Lọc Biểu Mẫu Phía Máy Chủ!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mọi màn hình mở tức thì kể cả qua đường truyền mạng có độ trễ giả lập VPN
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Capstone Khóa 5 (Ngày 2/10): Di Trú Toàn Bộ Dữ Liệu Từ `TradeWarehouse_be.accdb` Lên `SQL Server` & Chạy Bộ Kiểm Toán Tự Động Xác Nhận Khớp `100%` Tồn Kho, Quỹ Và Công Nợ!): Xuất biên bản đối chiếu số dư từng tài khoản và mặt hàng khớp đến từng đồng (chuẩn TT200 2025–2026); Day 39 (Capstone Khóa 5 (Ngày 3/10): Cài Đặt Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`usp_SaveSalesOrderJson, usp_SavePurchaseJson, usp_AllocatePayment, usp_ClosePeriod`) Có `XACT_ABORT`!): Ghi trọn vẹn đơn hàng 50 dòng kèm kiểm tra tồn kho và hạn mức công nợ trong 5 mili-giây trên máy chủ; Day 40 (Capstone Khóa 5 (Ngày 4/10): Xây Dựng Hệ Thống 12 `SQL Views & Table-Valued Functions` Dùng `Window Functions & Recursive CTE` Cho Thẻ Kho, Nhập–Xuất–Tồn, Tuổi Nợ & Phân Tích Lãi Gộp!): Đẩy 100% gánh nặng tính toán tổng hợp về phía động cơ SQL Server; Day 41 (Capstone Khóa 5 (Ngày 5/10): Khóa Chặt Quyền Sửa Bảng Gốc (`EXECUTE-Only`), Bật Chính Sách `Row-Level Security` Đa Chi Nhánh & Hoàn Thiện Giải Mã Lỗi `DBEngine.Errors` Trên VBA!): Kiểm thử chứng minh tài khoản nhân viên dùng công cụ ngoài kết nối vào không thể xóa hay xem trộm ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Capstone Khóa 5 (Ngày 7/10): Xây Dựng Công Cụ Đồng Bộ Bảng Giá Lô Lớn Từ Excel (`#Staging + MERGE`) & Bảng Điều Khiển `Excel Power Query / Pivot` Có `Query Folding` 100%! (Phòng Kế hoạch cập nhật 50.000 dòng giá mới trong 2 giây và Ban Giám đốc làm mới Dashboard trong 1.5 giây)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng máy trạm đã nâng cấp kiến trúc Client-Server `TradeWarehouse_SQL_Client.accdb`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng máy trạm đã nâng cấp kiến trúc Client-Server `TradeWarehouse_SQL_Client.accdb`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mọi màn hình mở tức thì kể cả qua đường truyền mạng có độ trễ giả lập VPN
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 6/10): Tái Cấu Trúc `TradeWarehouse_Client.accdb` Sang `DSN-Less Driver 18 + Pass-Through + ADODB.Command JSON` & Lọc Biểu Mẫu Phía Máy Chủ!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mọi màn hình mở tức thì kể cả qua đường truyền mạng có độ trễ giả lập VPN
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng máy trạm đã nâng cấp kiến trúc Client-Server `TradeWarehouse_SQL_Client.accdb`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng máy trạm đã nâng cấp kiến trúc Client-Server `TradeWarehouse_SQL_Client.accdb`

**Tags:** #off5_sqlserver_upsizing_hybrid #day42 #capstone #hybrid_access_sql_client

---

## Day 43 — Capstone Khóa 5 (Ngày 7/10): Xây Dựng Công Cụ Đồng Bộ Bảng Giá Lô Lớn Từ Excel (`#Staging + MERGE`) & Bảng Điều Khiển `Excel Power Query / Pivot` Có `Query Folding` 100%!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phòng Kế hoạch cập nhật 50.000 dòng giá mới trong 2 giây và Ban Giám đốc làm mới Dashboard trong 1.5 giây
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Capstone Khóa 5 (Ngày 3/10): Cài Đặt Bộ `T-SQL Stored Procedures` Hạch Toán Nguyên Tử (`usp_SaveSalesOrderJson, usp_SavePurchaseJson, usp_AllocatePayment, usp_ClosePeriod`) Có `XACT_ABORT`!): Ghi trọn vẹn đơn hàng 50 dòng kèm kiểm tra tồn kho và hạn mức công nợ trong 5 mili-giây trên máy chủ; Day 40 (Capstone Khóa 5 (Ngày 4/10): Xây Dựng Hệ Thống 12 `SQL Views & Table-Valued Functions` Dùng `Window Functions & Recursive CTE` Cho Thẻ Kho, Nhập–Xuất–Tồn, Tuổi Nợ & Phân Tích Lãi Gộp!): Đẩy 100% gánh nặng tính toán tổng hợp về phía động cơ SQL Server; Day 41 (Capstone Khóa 5 (Ngày 5/10): Khóa Chặt Quyền Sửa Bảng Gốc (`EXECUTE-Only`), Bật Chính Sách `Row-Level Security` Đa Chi Nhánh & Hoàn Thiện Giải Mã Lỗi `DBEngine.Errors` Trên VBA!): Kiểm thử chứng minh tài khoản nhân viên dùng công cụ ngoài kết nối vào không thể xóa hay xem trộm ch; Day 42 (Capstone Khóa 5 (Ngày 6/10): Tái Cấu Trúc `TradeWarehouse_Client.accdb` Sang `DSN-Less Driver 18 + Pass-Through + ADODB.Command JSON` & Lọc Biểu Mẫu Phía Máy Chủ!): Mọi màn hình mở tức thì kể cả qua đường truyền mạng có độ trễ giả lập VPN
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Capstone Khóa 5 (Ngày 8/10): Đối Chiếu Triển Khai Bản Song Hành Trên `PostgreSQL 17 (psqlODBC + xmin + PL/pgSQL)` Cho Doanh Nghiệp Cần Quy Mô Trên `10GB` Miễn Phí Bản Quyền! (Chứng minh khả năng làm chủ cả hai hệ quản trị CSDL quan hệ mạnh nhất hiện nay)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ sổ làm việc `PriceList_BulkSync.xlsm` và `Executive_SQL_Dashboard.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ sổ làm việc `PriceList_BulkSync.xlsm` và `Executive_SQL_Dashboard.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phòng Kế hoạch cập nhật 50.000 dòng giá mới trong 2 giây và Ban Giám đốc làm mới Dashboard tron
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 7/10): Xây Dựng Công Cụ Đồng Bộ Bảng Giá Lô Lớn Từ Excel (`#Staging + MERGE`) & Bảng Điều Khiển `Excel Power Query / Pivot` Có `Query Folding` 100%!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phòng Kế hoạch cập nhật 50.000 dòng giá mới trong 2 giây và Ban Giám đốc làm mới Dashboard trong 1.5 giây
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ sổ làm việc `PriceList_BulkSync.xlsm` và `Executive_SQL_Dashboard.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bộ sổ làm việc `PriceList_BulkSync.xlsm` và `Executive_SQL_Dashboard.xlsx`

**Tags:** #off5_sqlserver_upsizing_hybrid #day43 #capstone #excel_sql_folding_sync

---

## Day 44 — Capstone Khóa 5 (Ngày 8/10): Đối Chiếu Triển Khai Bản Song Hành Trên `PostgreSQL 17 (psqlODBC + xmin + PL/pgSQL)` Cho Doanh Nghiệp Cần Quy Mô Trên `10GB` Miễn Phí Bản Quyền!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh khả năng làm chủ cả hai hệ quản trị CSDL quan hệ mạnh nhất hiện nay
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Capstone Khóa 5 (Ngày 4/10): Xây Dựng Hệ Thống 12 `SQL Views & Table-Valued Functions` Dùng `Window Functions & Recursive CTE` Cho Thẻ Kho, Nhập–Xuất–Tồn, Tuổi Nợ & Phân Tích Lãi Gộp!): Đẩy 100% gánh nặng tính toán tổng hợp về phía động cơ SQL Server; Day 41 (Capstone Khóa 5 (Ngày 5/10): Khóa Chặt Quyền Sửa Bảng Gốc (`EXECUTE-Only`), Bật Chính Sách `Row-Level Security` Đa Chi Nhánh & Hoàn Thiện Giải Mã Lỗi `DBEngine.Errors` Trên VBA!): Kiểm thử chứng minh tài khoản nhân viên dùng công cụ ngoài kết nối vào không thể xóa hay xem trộm ch; Day 42 (Capstone Khóa 5 (Ngày 6/10): Tái Cấu Trúc `TradeWarehouse_Client.accdb` Sang `DSN-Less Driver 18 + Pass-Through + ADODB.Command JSON` & Lọc Biểu Mẫu Phía Máy Chủ!): Mọi màn hình mở tức thì kể cả qua đường truyền mạng có độ trễ giả lập VPN; Day 43 (Capstone Khóa 5 (Ngày 7/10): Xây Dựng Công Cụ Đồng Bộ Bảng Giá Lô Lớn Từ Excel (`#Staging + MERGE`) & Bảng Điều Khiển `Excel Power Query / Pivot` Có `Query Folding` 100%!): Phòng Kế hoạch cập nhật 50.000 dòng giá mới trong 2 giây và Ban Giám đốc làm mới Dashboard trong 1.5
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Capstone Khóa 5 (Ngày 9/10): Đổ `1.5 Triệu Dòng` Giao Dịch Kiểm Tải (`Covering Index` Mọi Báo Cáo `< 150ms`!) & Diễn Tập Phục Hồi Điểm Thời Gian `PITR` Thành Công! (Đo đạc thực nghiệm bằng `Actual Execution Plan` và xác nhận quy trình sao lưu tự động hoạt động hoàn hảo)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói kịch bản tương thích `PostgreSQL 17` `upsize_cap/08_postgresql_edition.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói kịch bản tương thích `PostgreSQL 17` `upsize_cap/08_postgresql_edition.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh khả năng làm chủ cả hai hệ quản trị CSDL quan hệ mạnh nhất hiện nay
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 8/10): Đối Chiếu Triển Khai Bản Song Hành Trên `PostgreSQL 17 (psqlODBC + xmin + PL/pgSQL)` Cho Doanh Nghiệp Cần Quy Mô Trên `10GB` Miễn Phí Bản Quyền!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh khả năng làm chủ cả hai hệ quản trị CSDL quan hệ mạnh nhất hiện nay
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói kịch bản tương thích `PostgreSQL 17` `upsize_cap/08_postgresql_edition.sql`
- Sản phẩm đầu ra tự kiểm chứng: Gói kịch bản tương thích `PostgreSQL 17` `upsize_cap/08_postgresql_edition.sql`

**Tags:** #off5_sqlserver_upsizing_hybrid #day44 #capstone #postgresql_hybrid_edition

---

## Day 45 — Capstone Khóa 5 (Ngày 9/10): Đổ `1.5 Triệu Dòng` Giao Dịch Kiểm Tải (`Covering Index` Mọi Báo Cáo `< 150ms`!) & Diễn Tập Phục Hồi Điểm Thời Gian `PITR` Thành Công!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đo đạc thực nghiệm bằng `Actual Execution Plan` và xác nhận quy trình sao lưu tự động hoạt động hoàn hảo
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Capstone Khóa 5 (Ngày 5/10): Khóa Chặt Quyền Sửa Bảng Gốc (`EXECUTE-Only`), Bật Chính Sách `Row-Level Security` Đa Chi Nhánh & Hoàn Thiện Giải Mã Lỗi `DBEngine.Errors` Trên VBA!): Kiểm thử chứng minh tài khoản nhân viên dùng công cụ ngoài kết nối vào không thể xóa hay xem trộm ch; Day 42 (Capstone Khóa 5 (Ngày 6/10): Tái Cấu Trúc `TradeWarehouse_Client.accdb` Sang `DSN-Less Driver 18 + Pass-Through + ADODB.Command JSON` & Lọc Biểu Mẫu Phía Máy Chủ!): Mọi màn hình mở tức thì kể cả qua đường truyền mạng có độ trễ giả lập VPN; Day 43 (Capstone Khóa 5 (Ngày 7/10): Xây Dựng Công Cụ Đồng Bộ Bảng Giá Lô Lớn Từ Excel (`#Staging + MERGE`) & Bảng Điều Khiển `Excel Power Query / Pivot` Có `Query Folding` 100%!): Phòng Kế hoạch cập nhật 50.000 dòng giá mới trong 2 giây và Ban Giám đốc làm mới Dashboard trong 1.5; Day 44 (Capstone Khóa 5 (Ngày 8/10): Đối Chiếu Triển Khai Bản Song Hành Trên `PostgreSQL 17 (psqlODBC + xmin + PL/pgSQL)` Cho Doanh Nghiệp Cần Quy Mô Trên `10GB` Miễn Phí Bản Quyền!): Chứng minh khả năng làm chủ cả hai hệ quản trị CSDL quan hệ mạnh nhất hiện nay
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Capstone Khóa 5 (Ngày 10/10): Đóng Gói Bàn Giao `TradeWarehouse SQL Hybrid Enterprise v2.0` & Nghiệm Thu Tốt Nghiệp Khóa 5 — Tiến Vào Tự Động Hóa Đám Mây, Python/AI, VietQR & Đại Đồ Án Mini-ERP Khóa 6 (Hoàn thiện bước chuyển mình từ chuyên gia Office cục bộ lên Kiến trúc sư Hệ thống Dữ liệu Client-Server Doanh nghiệp)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biên bản đo tải 1.5 triệu dòng và diễn tập phục hồi thảm họa `PITR`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biên bản đo tải 1.5 triệu dòng và diễn tập phục hồi thảm họa `PITR`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đo đạc thực nghiệm bằng `Actual Execution Plan` và xác nhận quy trình sao lưu tự động hoạt động
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 9/10): Đổ `1.5 Triệu Dòng` Giao Dịch Kiểm Tải (`Covering Index` Mọi Báo Cáo `< 150ms`!) & Diễn Tập Phục Hồi Điểm Thời Gian `PITR` Thành Công!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo đạc thực nghiệm bằng `Actual Execution Plan` và xác nhận quy trình sao lưu tự động hoạt động hoàn hảo
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biên bản đo tải 1.5 triệu dòng và diễn tập phục hồi thảm họa `PITR`
- Sản phẩm đầu ra tự kiểm chứng: Biên bản đo tải 1.5 triệu dòng và diễn tập phục hồi thảm họa `PITR`

**Tags:** #off5_sqlserver_upsizing_hybrid #day45 #capstone #million_row_pitr_verified

---

## Day 46 — Capstone Khóa 5 (Ngày 10/10): Đóng Gói Bàn Giao `TradeWarehouse SQL Hybrid Enterprise v2.0` & Nghiệm Thu Tốt Nghiệp Khóa 5 — Tiến Vào Tự Động Hóa Đám Mây, Python/AI, VietQR & Đại Đồ Án Mini-ERP Khóa 6
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Di Trú Access/Excel Lên SQL Server & PostgreSQL, DSN-Less ODBC, Pass-Through, Stored Procedures & Phục Hồi PITR | Chương: Chương 2: Bảo Mật Phân Quyền Mức Dòng (`RLS`), Mở Rộng Sang `PostgreSQL` Không Giới Hạn, Đồng Bộ Lô Lớn Từ `Excel`, Phục Hồi Điểm Thời Gian (`PITR`) & Capstone (29 ngày) | Unit: Phòng Thực Chiến Chuyển Đổi Hệ Thống Đang Vận Hành (Zero-Downtime Cutover Rehearsal — 9 Ngày) & Capstone Khóa 5: Nâng Cấp Hệ Thống Lên Kiến Trúc Client-Server 100 Người Dùng (10 Ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện bước chuyển mình từ chuyên gia Office cục bộ lên Kiến trúc sư Hệ thống Dữ liệu Client-Server Doanh nghiệp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Capstone Khóa 5 (Ngày 6/10): Tái Cấu Trúc `TradeWarehouse_Client.accdb` Sang `DSN-Less Driver 18 + Pass-Through + ADODB.Command JSON` & Lọc Biểu Mẫu Phía Máy Chủ!): Mọi màn hình mở tức thì kể cả qua đường truyền mạng có độ trễ giả lập VPN; Day 43 (Capstone Khóa 5 (Ngày 7/10): Xây Dựng Công Cụ Đồng Bộ Bảng Giá Lô Lớn Từ Excel (`#Staging + MERGE`) & Bảng Điều Khiển `Excel Power Query / Pivot` Có `Query Folding` 100%!): Phòng Kế hoạch cập nhật 50.000 dòng giá mới trong 2 giây và Ban Giám đốc làm mới Dashboard trong 1.5; Day 44 (Capstone Khóa 5 (Ngày 8/10): Đối Chiếu Triển Khai Bản Song Hành Trên `PostgreSQL 17 (psqlODBC + xmin + PL/pgSQL)` Cho Doanh Nghiệp Cần Quy Mô Trên `10GB` Miễn Phí Bản Quyền!): Chứng minh khả năng làm chủ cả hai hệ quản trị CSDL quan hệ mạnh nhất hiện nay; Day 45 (Capstone Khóa 5 (Ngày 9/10): Đổ `1.5 Triệu Dòng` Giao Dịch Kiểm Tải (`Covering Index` Mọi Báo Cáo `< 150ms`!) & Diễn Tập Phục Hồi Điểm Thời Gian `PITR` Thành Công!): Đo đạc thực nghiệm bằng `Actual Execution Plan` và xác nhận quy trình sao lưu tự động hoạt động hoàn
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ấn bản bàn giao hoàn chỉnh `TradeWarehouse SQL Hybrid v2.0` kèm Cutover Runbook
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ấn bản bàn giao hoàn chỉnh `TradeWarehouse SQL Hybrid v2.0` kèm Cutover Runbook; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện bước chuyển mình từ chuyên gia Office cục bộ lên Kiến trúc sư Hệ thống Dữ liệu Clien
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 10/10): Đóng Gói Bàn Giao `TradeWarehouse SQL Hybrid Enterprise v2.0` & Nghiệm Thu Tốt Nghiệp Khóa 5 — Tiến Vào Tự Động Hóa Đám Mây, Python/AI, VietQR & Đại Đồ Án Mini-ERP Khóa 6
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện bước chuyển mình từ chuyên gia Office cục bộ lên Kiến trúc sư Hệ thống Dữ liệu Client-Server Doanh nghiệp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ấn bản bàn giao hoàn chỉnh `TradeWarehouse SQL Hybrid v2.0` kèm Cutover Runbook
- Sản phẩm đầu ra tự kiểm chứng: Ấn bản bàn giao hoàn chỉnh `TradeWarehouse SQL Hybrid v2.0` kèm Cutover Runbook

**Tags:** #off5_sqlserver_upsizing_hybrid #day46 #capstone #off5_sql_hybrid_signoff

---
