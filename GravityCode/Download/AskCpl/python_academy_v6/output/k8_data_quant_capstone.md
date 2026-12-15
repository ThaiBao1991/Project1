# Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện

> **Mã khóa:** `k8_data_quant_capstone` · **Tổng số ngày:** 57 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** k1_core_library
> **Mục tiêu:** Làm chủ các lĩnh vực kỹ thuật dữ liệu & khoa học chuyên sâu (Pandas 2, Polars, DuckDB + Apache Iceberg Lakehouse, PySpark, Dagster, dbt, Tài chính định lượng & Backtest quản trị rủi ro, GIS GeoPandas/Rasterio, SciPy/SymPy, Biopython, Máy tính lượng tử Qiskit/PennyLane) và kết tinh toàn bộ 8 khóa học vào Siêu Đồ Án 25 ngày `OmniPy Platform`.

> **Lưu ý phần cứng / môi trường:** 100% bài học Polars, DuckDB, Iceberg, PySpark local, GIS, SciPy, Biopython và Qiskit Aer chạy hoàn toàn trên máy cá nhân thông thường (RAM 8–16GB). | Mọi bài tài chính định lượng chỉ dùng dữ liệu lịch sử & mô phỏng Paper-Trading cho mục đích học thuật — không phải tư vấn đầu tư tài chính.

# Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`)

## Day 1 — `Pandas 2.x` Apache Arrow Backend: Giảm 70% RAM, Kiểu `Categorical` & Tránh Lỗi `SettingWithCopy`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Phân Tích & Xử Lý Dữ Liệu Tốc Độ Cao (`Pandas 2.x`, `Polars` & `DuckDB`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo và tối ưu dung lượng DataFrame 5 triệu dòng, xử lý chuỗi thời gian, giá trị thiếu và vector hóa thay thế `.apply()`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Trực Quan Hóa Dữ Liệu Tương Tác Với `Plotly` & Ngữ Pháp Đồ Thị `Altair` (Xuất HTML Offline) (Tạo biểu đồ đa tầng có phóng to, lọc theo danh mục, bản đồ nhiệt và xuất tệp báo cáo tương tác gửi đồng nghiệp.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Benchmark `pandas_arrow_opt.py` rút gọn bộ nhớ bảng giao dịch 3 triệu dòng và tăng tốc phép nhóm 15x
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Benchmark `pandas_arrow_opt.py` rút gọn bộ nhớ bảng giao dịch 3 triệu dòng và tăng tốc phép nhóm 15x; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đo và tối ưu dung lượng DataFrame 5 triệu dòng, xử lý chuỗi thời gian, giá trị thiếu và ve
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Pandas 2.x` Apache Arrow Backend: Giảm 70% RAM, Kiểu `Categorical` & Tránh Lỗi `SettingWithCopy`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo và tối ưu dung lượng DataFrame 5 triệu dòng, xử lý chuỗi thời gian, giá trị thiếu và vector hóa thay thế `.apply()`.
- Bài 2: Triển khai & kiểm chứng Benchmark `pandas_arrow_opt.py` rút gọn bộ nhớ bảng giao dịch 3 triệu dòng và tăng tốc phép nhóm 15x
- Sản phẩm đầu ra kiểm chứng: Benchmark `pandas_arrow_opt.py` rút gọn bộ nhớ bảng giao dịch 3 triệu dòng và tăng tốc phép nhóm 15x

**Tags:** #k8_data_quant_capstone #day1 #pandas2 #pyarrow #memory_optimization

---

## Day 2 — Trực Quan Hóa Dữ Liệu Tương Tác Với `Plotly` & Ngữ Pháp Đồ Thị `Altair` (Xuất HTML Offline)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Phân Tích & Xử Lý Dữ Liệu Tốc Độ Cao (`Pandas 2.x`, `Polars` & `DuckDB`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo biểu đồ đa tầng có phóng to, lọc theo danh mục, bản đồ nhiệt và xuất tệp báo cáo tương tác gửi đồng nghiệp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (`Pandas 2.x` Apache Arrow Backend: Giảm 70% RAM, Kiểu `Categorical` & Tránh Lỗi `SettingWithCopy`): Đo và tối ưu dung lượng DataFrame 5 triệu dòng, xử lý chuỗi thời gian, giá trị thiếu và vector hóa t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: `Polars` (Nhân Rust) — Phần 1/2: Biểu Thức Cột (`Expr`), `LazyFrame` & Bộ Tối Ưu Truy Vấn (`Predicate Pushdown`) (Viết chuỗi biến đổi dữ liệu khai báo rõ ràng tận dụng toàn bộ nhân CPU và xem kế hoạch thực thi `explain()`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo `sales_analytics_report.py` xuất bảng điều khiển HTML tương tác gồm 5 biểu đồ liên kết
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo `sales_analytics_report.py` xuất bảng điều khiển HTML tương tác gồm 5 biểu đồ liên kết; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo biểu đồ đa tầng có phóng to, lọc theo danh mục, bản đồ nhiệt và xuất tệp báo cáo tương
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Trực Quan Hóa Dữ Liệu Tương Tác Với `Plotly` & Ngữ Pháp Đồ Thị `Altair` (Xuất HTML Offline)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo biểu đồ đa tầng có phóng to, lọc theo danh mục, bản đồ nhiệt và xuất tệp báo cáo tương tác gửi đồng nghiệp.
- Bài 2: Triển khai & kiểm chứng Báo cáo `sales_analytics_report.py` xuất bảng điều khiển HTML tương tác gồm 5 biểu đồ liên kết
- Sản phẩm đầu ra kiểm chứng: Báo cáo `sales_analytics_report.py` xuất bảng điều khiển HTML tương tác gồm 5 biểu đồ liên kết

**Tags:** #k8_data_quant_capstone #day2 #plotly #altair #data_visualization

---

## Day 3 — `Polars` (Nhân Rust) — Phần 1/2: Biểu Thức Cột (`Expr`), `LazyFrame` & Bộ Tối Ưu Truy Vấn (`Predicate Pushdown`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Phân Tích & Xử Lý Dữ Liệu Tốc Độ Cao (`Pandas 2.x`, `Polars` & `DuckDB`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết chuỗi biến đổi dữ liệu khai báo rõ ràng tận dụng toàn bộ nhân CPU và xem kế hoạch thực thi `explain()`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (`Pandas 2.x` Apache Arrow Backend: Giảm 70% RAM, Kiểu `Categorical` & Tránh Lỗi `SettingWithCopy`): Đo và tối ưu dung lượng DataFrame 5 triệu dòng, xử lý chuỗi thời gian, giá trị thiếu và vector hóa t; Day 2 (Trực Quan Hóa Dữ Liệu Tương Tác Với `Plotly` & Ngữ Pháp Đồ Thị `Altair` (Xuất HTML Offline)): Tạo biểu đồ đa tầng có phóng to, lọc theo danh mục, bản đồ nhiệt và xuất tệp báo cáo tương tác gửi đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: `Polars` — Phần 2/2: Xử Lý Dữ Liệu Lớn Hơn RAM (`Streaming Engine`), `Window Functions` & Tích Hợp `Arrow` Zero-Copy (Tổng hợp dữ liệu hàng chục GB trên máy 8GB RAM mà không tràn bộ nhớ; chia sẻ bộ nhớ zero-copy giữa Polars và DuckDB.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `polars_etl_bench.py` xử lý tệp 10 triệu dòng nhanh gấp 10–30x so với Pandas truyền thống
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `polars_etl_bench.py` xử lý tệp 10 triệu dòng nhanh gấp 10–30x so với Pandas truyền thống; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết chuỗi biến đổi dữ liệu khai báo rõ ràng tận dụng toàn bộ nhân CPU và xem kế hoạch thự
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Polars` (Nhân Rust) — Phần 1/2: Biểu Thức Cột (`Expr`), `LazyFrame` & Bộ Tối Ưu Truy Vấn (`Predicate Pushdown`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết chuỗi biến đổi dữ liệu khai báo rõ ràng tận dụng toàn bộ nhân CPU và xem kế hoạch thực thi `explain()`.
- Bài 2: Triển khai & kiểm chứng Pipeline `polars_etl_bench.py` xử lý tệp 10 triệu dòng nhanh gấp 10–30x so với Pandas truyền thống
- Sản phẩm đầu ra kiểm chứng: Pipeline `polars_etl_bench.py` xử lý tệp 10 triệu dòng nhanh gấp 10–30x so với Pandas truyền thống

**Tags:** #k8_data_quant_capstone #day3 #polars #lazyframe #query_optimizer

---

## Day 4 — `Polars` — Phần 2/2: Xử Lý Dữ Liệu Lớn Hơn RAM (`Streaming Engine`), `Window Functions` & Tích Hợp `Arrow` Zero-Copy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Phân Tích & Xử Lý Dữ Liệu Tốc Độ Cao (`Pandas 2.x`, `Polars` & `DuckDB`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp dữ liệu hàng chục GB trên máy 8GB RAM mà không tràn bộ nhớ; chia sẻ bộ nhớ zero-copy giữa Polars và DuckDB.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (`Pandas 2.x` Apache Arrow Backend: Giảm 70% RAM, Kiểu `Categorical` & Tránh Lỗi `SettingWithCopy`): Đo và tối ưu dung lượng DataFrame 5 triệu dòng, xử lý chuỗi thời gian, giá trị thiếu và vector hóa t; Day 2 (Trực Quan Hóa Dữ Liệu Tương Tác Với `Plotly` & Ngữ Pháp Đồ Thị `Altair` (Xuất HTML Offline)): Tạo biểu đồ đa tầng có phóng to, lọc theo danh mục, bản đồ nhiệt và xuất tệp báo cáo tương tác gửi đ; Day 3 (`Polars` (Nhân Rust) — Phần 1/2: Biểu Thức Cột (`Expr`), `LazyFrame` & Bộ Tối Ưu Truy Vấn (`Predicate Pushdown`)): Viết chuỗi biến đổi dữ liệu khai báo rõ ràng tận dụng toàn bộ nhân CPU và xem kế hoạch thực thi `exp
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: `DuckDB` — Động Cơ OLAP Nhúng Siêu Tốc: Truy Vấn SQL Trực Tiếp Trên Thư Mục `Parquet`/`JSON` Nhiều GB (Khai thác sức mạnh phân tích cột không cần cài máy chủ cơ sở dữ liệu; kết hợp SQL nâng cao (ASOF JOIN, PIVOT, QUALIFY) v)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `polars_streaming_agg.py` tính chỉ số trượt 30 ngày trên tập dữ liệu lớn giả lập với đỉnh RAM dưới 500MB
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `polars_streaming_agg.py` tính chỉ số trượt 30 ngày trên tập dữ liệu lớn giả lập với đỉnh RAM dưới 500MB; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp dữ liệu hàng chục GB trên máy 8GB RAM mà không tràn bộ nhớ; chia sẻ bộ nhớ zero-c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Polars` — Phần 2/2: Xử Lý Dữ Liệu Lớn Hơn RAM (`Streaming Engine`), `Window Functions` & Tích Hợp `Arrow` Zero-Copy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp dữ liệu hàng chục GB trên máy 8GB RAM mà không tràn bộ nhớ
- Bài 2: chia sẻ bộ nhớ zero-copy giữa Polars và DuckDB.
- Sản phẩm đầu ra kiểm chứng: Script `polars_streaming_agg.py` tính chỉ số trượt 30 ngày trên tập dữ liệu lớn giả lập với đỉnh RAM dưới 500MB

**Tags:** #k8_data_quant_capstone #day4 #polars_streaming #arrow_zero_copy #window_functions

---

## Day 5 — `DuckDB` — Động Cơ OLAP Nhúng Siêu Tốc: Truy Vấn SQL Trực Tiếp Trên Thư Mục `Parquet`/`JSON` Nhiều GB
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Phân Tích & Xử Lý Dữ Liệu Tốc Độ Cao (`Pandas 2.x`, `Polars` & `DuckDB`) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khai thác sức mạnh phân tích cột không cần cài máy chủ cơ sở dữ liệu; kết hợp SQL nâng cao (ASOF JOIN, PIVOT, QUALIFY) với Python.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (`Pandas 2.x` Apache Arrow Backend: Giảm 70% RAM, Kiểu `Categorical` & Tránh Lỗi `SettingWithCopy`): Đo và tối ưu dung lượng DataFrame 5 triệu dòng, xử lý chuỗi thời gian, giá trị thiếu và vector hóa t; Day 2 (Trực Quan Hóa Dữ Liệu Tương Tác Với `Plotly` & Ngữ Pháp Đồ Thị `Altair` (Xuất HTML Offline)): Tạo biểu đồ đa tầng có phóng to, lọc theo danh mục, bản đồ nhiệt và xuất tệp báo cáo tương tác gửi đ; Day 3 (`Polars` (Nhân Rust) — Phần 1/2: Biểu Thức Cột (`Expr`), `LazyFrame` & Bộ Tối Ưu Truy Vấn (`Predicate Pushdown`)): Viết chuỗi biến đổi dữ liệu khai báo rõ ràng tận dụng toàn bộ nhân CPU và xem kế hoạch thực thi `exp; Day 4 (`Polars` — Phần 2/2: Xử Lý Dữ Liệu Lớn Hơn RAM (`Streaming Engine`), `Window Functions` & Tích Hợp `Arrow` Zero-Copy): Tổng hợp dữ liệu hàng chục GB trên máy 8GB RAM mà không tràn bộ nhớ; chia sẻ bộ nhớ zero-copy giữa P
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `duckdb_local_warehouse.py` truy vấn phân tích trên kho tệp Parquet phân vùng theo tháng trong vài trăm mili-giây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `duckdb_local_warehouse.py` truy vấn phân tích trên kho tệp Parquet phân vùng theo tháng trong vài trăm mili-giây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khai thác sức mạnh phân tích cột không cần cài máy chủ cơ sở dữ liệu; kết hợp SQL nâng cao
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `DuckDB` — Động Cơ OLAP Nhúng Siêu Tốc: Truy Vấn SQL Trực Tiếp Trên Thư Mục `Parquet`/`JSON` Nhiều GB
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khai thác sức mạnh phân tích cột không cần cài máy chủ cơ sở dữ liệu
- Bài 2: kết hợp SQL nâng cao (ASOF JOIN, PIVOT, QUALIFY) với Python.
- Sản phẩm đầu ra kiểm chứng: Công cụ `duckdb_local_warehouse.py` truy vấn phân tích trên kho tệp Parquet phân vùng theo tháng trong vài trăm mili-giây

**Tags:** #k8_data_quant_capstone #day5 #duckdb #parquet #olap_sql

---

## Day 6 — Kiến Trúc `Lakehouse` 2025–2026 Với `Apache Iceberg` — Phần 1/2: Metadata Tree, Giao Dịch ACID & Ghi Dữ Liệu (`PyIceberg`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cấu trúc Catalog → Metadata → Manifest List → Data Files giúp hồ dữ liệu có tính nhất quán ACID ngay trên kho đối tượng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: `Apache Iceberg` — Phần 2/2: `Schema Evolution`, `Hidden Partitioning`, `Time-Travel` & Nén Tệp Nhỏ Compaction (Thêm/đổi tên cột không cần viết lại dữ liệu cũ, truy vấn lại trạng thái dữ liệu của hôm qua và chống bệnh 'quá nhiều tệp)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dự án `iceberg_acid_demo.py` tạo bảng Iceberg cục bộ bằng PyIceberg + SQLite Catalog và ghi nhiều lô dữ liệu đồng thời
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dự án `iceberg_acid_demo.py` tạo bảng Iceberg cục bộ bằng PyIceberg + SQLite Catalog và ghi nhiều lô dữ liệu đồng thời; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cấu trúc Catalog → Metadata → Manifest List → Data Files giúp hồ dữ liệu có tính nhất
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `Lakehouse` 2025–2026 Với `Apache Iceberg` — Phần 1/2: Metadata Tree, Giao Dịch ACID & Ghi Dữ Liệu (`PyIceberg`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cấu trúc Catalog → Metadata → Manifest List → Data Files giúp hồ dữ liệu có tính nhất quán ACID ngay trên kho đối tượng.
- Bài 2: Triển khai & kiểm chứng Dự án `iceberg_acid_demo.py` tạo bảng Iceberg cục bộ bằng PyIceberg + SQLite Catalog và ghi nhiều lô dữ liệu đồng thời
- Sản phẩm đầu ra kiểm chứng: Dự án `iceberg_acid_demo.py` tạo bảng Iceberg cục bộ bằng PyIceberg + SQLite Catalog và ghi nhiều lô dữ liệu đồng thời

**Tags:** #k8_data_quant_capstone #day6 #apache_iceberg #pyiceberg #lakehouse

---

## Day 7 — `Apache Iceberg` — Phần 2/2: `Schema Evolution`, `Hidden Partitioning`, `Time-Travel` & Nén Tệp Nhỏ Compaction
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thêm/đổi tên cột không cần viết lại dữ liệu cũ, truy vấn lại trạng thái dữ liệu của hôm qua và chống bệnh 'quá nhiều tệp nhỏ'.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Kiến Trúc `Lakehouse` 2025–2026 Với `Apache Iceberg` — Phần 1/2: Metadata Tree, Giao Dịch ACID & Ghi Dữ Liệu (`PyIceberg`)): Hiểu cấu trúc Catalog → Metadata → Manifest List → Data Files giúp hồ dữ liệu có tính nhất quán ACID
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: `PySpark` Xử Lý Phân Tán — Phần 1/2: Kiến Trúc Driver/Executor, `Catalyst Optimizer` & Biến Đổi DataFrame (Hiểu đánh giá lười (Lazy Evaluation), kế hoạch vật lý (Physical Plan) và sự khác biệt giữa phép biến đổi hẹp vs rộng (Sh)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `iceberg_timetravel_lab.py` nâng cấp lược đồ, truy vấn ngược theo snapshot ID qua DuckDB và chạy nén tệp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `iceberg_timetravel_lab.py` nâng cấp lược đồ, truy vấn ngược theo snapshot ID qua DuckDB và chạy nén tệp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thêm/đổi tên cột không cần viết lại dữ liệu cũ, truy vấn lại trạng thái dữ liệu của hôm qu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Apache Iceberg` — Phần 2/2: `Schema Evolution`, `Hidden Partitioning`, `Time-Travel` & Nén Tệp Nhỏ Compaction
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thêm/đổi tên cột không cần viết lại dữ liệu cũ, truy vấn lại trạng thái dữ liệu của hôm qua và chống bệnh 'quá nhiều tệp nhỏ'.
- Bài 2: Triển khai & kiểm chứng Script `iceberg_timetravel_lab.py` nâng cấp lược đồ, truy vấn ngược theo snapshot ID qua DuckDB và chạy nén tệp
- Sản phẩm đầu ra kiểm chứng: Script `iceberg_timetravel_lab.py` nâng cấp lược đồ, truy vấn ngược theo snapshot ID qua DuckDB và chạy nén tệp

**Tags:** #k8_data_quant_capstone #day7 #time_travel #schema_evolution #iceberg_compaction

---

## Day 8 — `PySpark` Xử Lý Phân Tán — Phần 1/2: Kiến Trúc Driver/Executor, `Catalyst Optimizer` & Biến Đổi DataFrame
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu đánh giá lười (Lazy Evaluation), kế hoạch vật lý (Physical Plan) và sự khác biệt giữa phép biến đổi hẹp vs rộng (Shuffle).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Kiến Trúc `Lakehouse` 2025–2026 Với `Apache Iceberg` — Phần 1/2: Metadata Tree, Giao Dịch ACID & Ghi Dữ Liệu (`PyIceberg`)): Hiểu cấu trúc Catalog → Metadata → Manifest List → Data Files giúp hồ dữ liệu có tính nhất quán ACID; Day 7 (`Apache Iceberg` — Phần 2/2: `Schema Evolution`, `Hidden Partitioning`, `Time-Travel` & Nén Tệp Nhỏ Compaction): Thêm/đổi tên cột không cần viết lại dữ liệu cũ, truy vấn lại trạng thái dữ liệu của hôm qua và chống
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: `PySpark` — Phần 2/2: Tối Ưu `Shuffle`, `Broadcast Join`, `AQE` & Kỹ Thuật Salting Chống Data Skew (Giải quyết bài toán 1 khóa chiếm 90% dữ liệu làm treo 1 Executor trong khi các nút khác ngồi chơi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Job `pyspark_etl_local.py` chạy cụm local xử lý dữ liệu đa bảng và phân tích kế hoạch thực thi `.explain(True)`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Job `pyspark_etl_local.py` chạy cụm local xử lý dữ liệu đa bảng và phân tích kế hoạch thực thi `.explain(True)`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu đánh giá lười (Lazy Evaluation), kế hoạch vật lý (Physical Plan) và sự khác biệt giữa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `PySpark` Xử Lý Phân Tán — Phần 1/2: Kiến Trúc Driver/Executor, `Catalyst Optimizer` & Biến Đổi DataFrame
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu đánh giá lười (Lazy Evaluation), kế hoạch vật lý (Physical Plan) và sự khác biệt giữa phép biến đổi hẹp vs rộng (Shuffle).
- Bài 2: Triển khai & kiểm chứng Job `pyspark_etl_local.py` chạy cụm local xử lý dữ liệu đa bảng và phân tích kế hoạch thực thi `.explain(True)`
- Sản phẩm đầu ra kiểm chứng: Job `pyspark_etl_local.py` chạy cụm local xử lý dữ liệu đa bảng và phân tích kế hoạch thực thi `.explain(True)`

**Tags:** #k8_data_quant_capstone #day8 #pyspark #catalyst_optimizer #distributed_etl

---

## Day 9 — `PySpark` — Phần 2/2: Tối Ưu `Shuffle`, `Broadcast Join`, `AQE` & Kỹ Thuật Salting Chống Data Skew
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giải quyết bài toán 1 khóa chiếm 90% dữ liệu làm treo 1 Executor trong khi các nút khác ngồi chơi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Kiến Trúc `Lakehouse` 2025–2026 Với `Apache Iceberg` — Phần 1/2: Metadata Tree, Giao Dịch ACID & Ghi Dữ Liệu (`PyIceberg`)): Hiểu cấu trúc Catalog → Metadata → Manifest List → Data Files giúp hồ dữ liệu có tính nhất quán ACID; Day 7 (`Apache Iceberg` — Phần 2/2: `Schema Evolution`, `Hidden Partitioning`, `Time-Travel` & Nén Tệp Nhỏ Compaction): Thêm/đổi tên cột không cần viết lại dữ liệu cũ, truy vấn lại trạng thái dữ liệu của hôm qua và chống; Day 8 (`PySpark` Xử Lý Phân Tán — Phần 1/2: Kiến Trúc Driver/Executor, `Catalyst Optimizer` & Biến Đổi DataFrame): Hiểu đánh giá lười (Lazy Evaluation), kế hoạch vật lý (Physical Plan) và sự khác biệt giữa phép biến
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Điều Phối Luồng Dữ Liệu Hiện Đại Với `Dagster` (So Sánh `Airflow`): `Software-Defined Assets`, Backfill & Tự Thử Lại (Tổ chức ống dẫn dữ liệu xoay quanh tài sản dữ liệu (Assets) có đồ thị phụ thuộc trực quan, kiểm thử unit test dễ dàng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Job `pyspark_skew_tuning.py` kiểm chứng giảm thời gian join gấp 4× khi áp dụng broadcast join + khóa salting
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Job `pyspark_skew_tuning.py` kiểm chứng giảm thời gian join gấp 4× khi áp dụng broadcast join + khóa salting; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giải quyết bài toán 1 khóa chiếm 90% dữ liệu làm treo 1 Executor trong khi các nút khác ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `PySpark` — Phần 2/2: Tối Ưu `Shuffle`, `Broadcast Join`, `AQE` & Kỹ Thuật Salting Chống Data Skew
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết bài toán 1 khóa chiếm 90% dữ liệu làm treo 1 Executor trong khi các nút khác ngồi chơi.
- Bài 2: Triển khai & kiểm chứng Job `pyspark_skew_tuning.py` kiểm chứng giảm thời gian join gấp 4× khi áp dụng broadcast join + khóa salting
- Sản phẩm đầu ra kiểm chứng: Job `pyspark_skew_tuning.py` kiểm chứng giảm thời gian join gấp 4× khi áp dụng broadcast join + khóa salting

**Tags:** #k8_data_quant_capstone #day9 #data_skew #broadcast_join #spark_tuning

---

## Day 10 — Điều Phối Luồng Dữ Liệu Hiện Đại Với `Dagster` (So Sánh `Airflow`): `Software-Defined Assets`, Backfill & Tự Thử Lại
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổ chức ống dẫn dữ liệu xoay quanh tài sản dữ liệu (Assets) có đồ thị phụ thuộc trực quan, kiểm thử unit test dễ dàng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Kiến Trúc `Lakehouse` 2025–2026 Với `Apache Iceberg` — Phần 1/2: Metadata Tree, Giao Dịch ACID & Ghi Dữ Liệu (`PyIceberg`)): Hiểu cấu trúc Catalog → Metadata → Manifest List → Data Files giúp hồ dữ liệu có tính nhất quán ACID; Day 7 (`Apache Iceberg` — Phần 2/2: `Schema Evolution`, `Hidden Partitioning`, `Time-Travel` & Nén Tệp Nhỏ Compaction): Thêm/đổi tên cột không cần viết lại dữ liệu cũ, truy vấn lại trạng thái dữ liệu của hôm qua và chống; Day 8 (`PySpark` Xử Lý Phân Tán — Phần 1/2: Kiến Trúc Driver/Executor, `Catalyst Optimizer` & Biến Đổi DataFrame): Hiểu đánh giá lười (Lazy Evaluation), kế hoạch vật lý (Physical Plan) và sự khác biệt giữa phép biến; Day 9 (`PySpark` — Phần 2/2: Tối Ưu `Shuffle`, `Broadcast Join`, `AQE` & Kỹ Thuật Salting Chống Data Skew): Giải quyết bài toán 1 khóa chiếm 90% dữ liệu làm treo 1 Executor trong khi các nút khác ngồi chơi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Mô Hình Hóa Kho Dữ Liệu (`Star Schema` / `Medallion`) Với `dbt-duckdb` & Kiểm Định Chất Lượng `Pandera` (Viết mô hình SQL tái sử dụng có kiểm thử tự động (`not_null`, `unique`, `relationships`) và chặn dữ liệu bẩn ngay ở cổng)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dự án `dagster_medallion_pipeline/` điều phối luồng Bronze → Silver → Gold chạy định kỳ kèm cảm biến tệp mới
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dự án `dagster_medallion_pipeline/` điều phối luồng Bronze → Silver → Gold chạy định kỳ kèm cảm biến tệp mới; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổ chức ống dẫn dữ liệu xoay quanh tài sản dữ liệu (Assets) có đồ thị phụ thuộc trực quan,
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Điều Phối Luồng Dữ Liệu Hiện Đại Với `Dagster` (So Sánh `Airflow`): `Software-Defined Assets`, Backfill & Tự Thử Lại
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổ chức ống dẫn dữ liệu xoay quanh tài sản dữ liệu (Assets) có đồ thị phụ thuộc trực quan, kiểm thử unit test dễ dàng.
- Bài 2: Triển khai & kiểm chứng Dự án `dagster_medallion_pipeline/` điều phối luồng Bronze → Silver → Gold chạy định kỳ kèm cảm biến tệp mới
- Sản phẩm đầu ra kiểm chứng: Dự án `dagster_medallion_pipeline/` điều phối luồng Bronze → Silver → Gold chạy định kỳ kèm cảm biến tệp mới

**Tags:** #k8_data_quant_capstone #day10 #dagster #airflow #data_orchestration

---

## Day 11 — Mô Hình Hóa Kho Dữ Liệu (`Star Schema` / `Medallion`) Với `dbt-duckdb` & Kiểm Định Chất Lượng `Pandera`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết mô hình SQL tái sử dụng có kiểm thử tự động (`not_null`, `unique`, `relationships`) và chặn dữ liệu bẩn ngay ở cổng nhập.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (`Apache Iceberg` — Phần 2/2: `Schema Evolution`, `Hidden Partitioning`, `Time-Travel` & Nén Tệp Nhỏ Compaction): Thêm/đổi tên cột không cần viết lại dữ liệu cũ, truy vấn lại trạng thái dữ liệu của hôm qua và chống; Day 8 (`PySpark` Xử Lý Phân Tán — Phần 1/2: Kiến Trúc Driver/Executor, `Catalyst Optimizer` & Biến Đổi DataFrame): Hiểu đánh giá lười (Lazy Evaluation), kế hoạch vật lý (Physical Plan) và sự khác biệt giữa phép biến; Day 9 (`PySpark` — Phần 2/2: Tối Ưu `Shuffle`, `Broadcast Join`, `AQE` & Kỹ Thuật Salting Chống Data Skew): Giải quyết bài toán 1 khóa chiếm 90% dữ liệu làm treo 1 Executor trong khi các nút khác ngồi chơi.; Day 10 (Điều Phối Luồng Dữ Liệu Hiện Đại Với `Dagster` (So Sánh `Airflow`): `Software-Defined Assets`, Backfill & Tự Thử Lại): Tổ chức ống dẫn dữ liệu xoay quanh tài sản dữ liệu (Assets) có đồ thị phụ thuộc trực quan, kiểm thử 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Dữ Liệu Thời Gian Thực (`Streaming ETL` & `CDC` — Change Data Capture) Đẩy Thẳng Vào `DuckDB`/`Iceberg` (Hiểu cách bắt từng thay đổi Insert/Update/Delete từ cơ sở dữ liệu giao dịch sang kho phân tích theo cửa sổ thời gian (Tu)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kho dữ liệu `dbt_sales_lakehouse/` chạy hoàn chỉnh `dbt build` + kiểm định schema `Pandera` trên dữ liệu thương mại điện tử
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kho dữ liệu `dbt_sales_lakehouse/` chạy hoàn chỉnh `dbt build` + kiểm định schema `Pandera` trên dữ liệu thương mại điện tử; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết mô hình SQL tái sử dụng có kiểm thử tự động (`not_null`, `unique`, `relationships`) v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mô Hình Hóa Kho Dữ Liệu (`Star Schema` / `Medallion`) Với `dbt-duckdb` & Kiểm Định Chất Lượng `Pandera`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết mô hình SQL tái sử dụng có kiểm thử tự động (`not_null`, `unique`, `relationships`) và chặn dữ liệu bẩn ngay ở cổng nhập.
- Bài 2: Triển khai & kiểm chứng Kho dữ liệu `dbt_sales_lakehouse/` chạy hoàn chỉnh `dbt build` + kiểm định schema `Pandera` trên dữ liệu thương mại điện tử
- Sản phẩm đầu ra kiểm chứng: Kho dữ liệu `dbt_sales_lakehouse/` chạy hoàn chỉnh `dbt build` + kiểm định schema `Pandera` trên dữ liệu thương mại điện tử

**Tags:** #k8_data_quant_capstone #day11 #dbt #pandera #medallion_architecture

---

## Day 12 — Dữ Liệu Thời Gian Thực (`Streaming ETL` & `CDC` — Change Data Capture) Đẩy Thẳng Vào `DuckDB`/`Iceberg`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách bắt từng thay đổi Insert/Update/Delete từ cơ sở dữ liệu giao dịch sang kho phân tích theo cửa sổ thời gian (Tumbling/Sliding Window).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (`PySpark` Xử Lý Phân Tán — Phần 1/2: Kiến Trúc Driver/Executor, `Catalyst Optimizer` & Biến Đổi DataFrame): Hiểu đánh giá lười (Lazy Evaluation), kế hoạch vật lý (Physical Plan) và sự khác biệt giữa phép biến; Day 9 (`PySpark` — Phần 2/2: Tối Ưu `Shuffle`, `Broadcast Join`, `AQE` & Kỹ Thuật Salting Chống Data Skew): Giải quyết bài toán 1 khóa chiếm 90% dữ liệu làm treo 1 Executor trong khi các nút khác ngồi chơi.; Day 10 (Điều Phối Luồng Dữ Liệu Hiện Đại Với `Dagster` (So Sánh `Airflow`): `Software-Defined Assets`, Backfill & Tự Thử Lại): Tổ chức ống dẫn dữ liệu xoay quanh tài sản dữ liệu (Assets) có đồ thị phụ thuộc trực quan, kiểm thử ; Day 11 (Mô Hình Hóa Kho Dữ Liệu (`Star Schema` / `Medallion`) Với `dbt-duckdb` & Kiểm Định Chất Lượng `Pandera`): Viết mô hình SQL tái sử dụng có kiểm thử tự động (`not_null`, `unique`, `relationships`) và chặn dữ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Ôn Tập Tích Lũy Chương 1: Chọn Đúng Kiến Trúc Dữ Liệu (`Polars`/`DuckDB` vs `Iceberg` vs `PySpark`) (Tránh bẫy dùng Spark cồng kềnh cho dữ liệu vừa; tổng hợp 15 tình huống thiết kế kho dữ liệu thực tế kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `cdc_stream_aggregator.py` tổng hợp doanh thu từng phút từ luồng sự kiện CDC có xử lý bản ghi đến muộn (`watermark`)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `cdc_stream_aggregator.py` tổng hợp doanh thu từng phút từ luồng sự kiện CDC có xử lý bản ghi đến muộn (`watermark`); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách bắt từng thay đổi Insert/Update/Delete từ cơ sở dữ liệu giao dịch sang kho phân
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dữ Liệu Thời Gian Thực (`Streaming ETL` & `CDC` — Change Data Capture) Đẩy Thẳng Vào `DuckDB`/`Iceberg`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách bắt từng thay đổi Insert/Update/Delete từ cơ sở dữ liệu giao dịch sang kho phân tích theo cửa sổ thời gian (Tumbling/Sliding Window).
- Bài 2: Triển khai & kiểm chứng Mô phỏng `cdc_stream_aggregator.py` tổng hợp doanh thu từng phút từ luồng sự kiện CDC có xử lý bản ghi đến muộn (`watermark`)
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `cdc_stream_aggregator.py` tổng hợp doanh thu từng phút từ luồng sự kiện CDC có xử lý bản ghi đến muộn (`watermark`)

**Tags:** #k8_data_quant_capstone #day12 #cdc #streaming_etl #watermarking

---

## Day 13 — Ôn Tập Tích Lũy Chương 1: Chọn Đúng Kiến Trúc Dữ Liệu (`Polars`/`DuckDB` vs `Iceberg` vs `PySpark`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) | Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh bẫy dùng Spark cồng kềnh cho dữ liệu vừa; tổng hợp 15 tình huống thiết kế kho dữ liệu thực tế kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 9 (`PySpark` — Phần 2/2: Tối Ưu `Shuffle`, `Broadcast Join`, `AQE` & Kỹ Thuật Salting Chống Data Skew): Giải quyết bài toán 1 khóa chiếm 90% dữ liệu làm treo 1 Executor trong khi các nút khác ngồi chơi.; Day 10 (Điều Phối Luồng Dữ Liệu Hiện Đại Với `Dagster` (So Sánh `Airflow`): `Software-Defined Assets`, Backfill & Tự Thử Lại): Tổ chức ống dẫn dữ liệu xoay quanh tài sản dữ liệu (Assets) có đồ thị phụ thuộc trực quan, kiểm thử ; Day 11 (Mô Hình Hóa Kho Dữ Liệu (`Star Schema` / `Medallion`) Với `dbt-duckdb` & Kiểm Định Chất Lượng `Pandera`): Viết mô hình SQL tái sử dụng có kiểm thử tự động (`not_null`, `unique`, `relationships`) và chặn dữ ; Day 12 (Dữ Liệu Thời Gian Thực (`Streaming ETL` & `CDC` — Change Data Capture) Đẩy Thẳng Vào `DuckDB`/`Iceberg`): Hiểu cách bắt từng thay đổi Insert/Update/Delete từ cơ sở dữ liệu giao dịch sang kho phân tích theo 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Sơ đồ quyết định công nghệ dữ liệu theo dung lượng (100MB → 50GB → 50TB) + benchmark thực nghiệm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Sơ đồ quyết định công nghệ dữ liệu theo dung lượng (100MB → 50GB → 50TB) + benchmark thực nghiệm; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh bẫy dùng Spark cồng kềnh cho dữ liệu vừa; tổng hợp 15 tình huống thiết kế kho dữ liệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Chọn Đúng Kiến Trúc Dữ Liệu (`Polars`/`DuckDB` vs `Iceberg` vs `PySpark`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh bẫy dùng Spark cồng kềnh cho dữ liệu vừa
- Bài 2: tổng hợp 15 tình huống thiết kế kho dữ liệu thực tế kèm đáp án.
- Sản phẩm đầu ra kiểm chứng: Sơ đồ quyết định công nghệ dữ liệu theo dung lượng (100MB → 50GB → 50TB) + benchmark thực nghiệm

**Tags:** #k8_data_quant_capstone #day13 #review #data_engineering #lakehouse

---

# Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh)

## Day 14 — Dữ Liệu Thị Trường (`yfinance/CCXT`), Chuẩn Hóa OHLCV & Phát Hiện 3 Cạm Bẫy: `Look-Ahead`, `Survivorship` & Overfitting
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) | Unit: Dữ Liệu Thị Trường, Phân Tích Chuỗi Thời Gian & Kiểm Thử Ngược (`Backtest`) Chống Thiên Lệch | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lưu ý giáo dục: tuyệt đối không xem mô phỏng là tư vấn đầu tư; xây kho dữ liệu nến sạch có điều chỉnh chia tách/cổ tức và kiểm định rò rỉ tương lai.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Thống Kê Chuỗi Thời Gian Tài Chính: Lợi Suất Log, Biến Động (`Volatility`), Kiểm Định Dừng (`ADF`) & Đồng Liên Kết (`Cointegration`) (Đo phân phối đuôi dày (fat tails), tự tương quan và tìm cặp tài sản có quan hệ cân bằng dài hạn cho chiến lược trung bìn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `market_data_store.py` lưu trữ OHLCV vào DuckDB/Parquet và chạy bộ kiểm tra tự động phát hiện dữ liệu thiếu/lệch múi giờ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `market_data_store.py` lưu trữ OHLCV vào DuckDB/Parquet và chạy bộ kiểm tra tự động phát hiện dữ liệu thiếu/lệch múi giờ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Lưu ý giáo dục: tuyệt đối không xem mô phỏng là tư vấn đầu tư; xây kho dữ liệu nến sạch có
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dữ Liệu Thị Trường (`yfinance/CCXT`), Chuẩn Hóa OHLCV & Phát Hiện 3 Cạm Bẫy: `Look-Ahead`, `Survivorship` & Overfitting
- **Cảnh báo / Lưu ý đặc thù:** chỉ phục vụ học tập & nghiên cứu định lượng, không phải tư vấn tài chính
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu ý giáo dục: tuyệt đối không xem mô phỏng là tư vấn đầu tư
- Bài 2: xây kho dữ liệu nến sạch có điều chỉnh chia tách/cổ tức và kiểm định rò rỉ tương lai.
- Sản phẩm đầu ra kiểm chứng: Module `market_data_store.py` lưu trữ OHLCV vào DuckDB/Parquet và chạy bộ kiểm tra tự động phát hiện dữ liệu thiếu/lệch múi giờ

**Tags:** #k8_data_quant_capstone #day14 #quant_finance #ohlcv #lookahead_bias

---

## Day 15 — Thống Kê Chuỗi Thời Gian Tài Chính: Lợi Suất Log, Biến Động (`Volatility`), Kiểm Định Dừng (`ADF`) & Đồng Liên Kết (`Cointegration`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) | Unit: Dữ Liệu Thị Trường, Phân Tích Chuỗi Thời Gian & Kiểm Thử Ngược (`Backtest`) Chống Thiên Lệch | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo phân phối đuôi dày (fat tails), tự tương quan và tìm cặp tài sản có quan hệ cân bằng dài hạn cho chiến lược trung bình hóa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Dữ Liệu Thị Trường (`yfinance/CCXT`), Chuẩn Hóa OHLCV & Phát Hiện 3 Cạm Bẫy: `Look-Ahead`, `Survivorship` & Overfitting): Lưu ý giáo dục: tuyệt đối không xem mô phỏng là tư vấn đầu tư; xây kho dữ liệu nến sạch có điều chỉn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Thiết Kế Chiến Lược Vector Hóa Bằng `Polars/NumPy`: Bám Xu Hướng, Đảo Chiều (`Mean-Reversion`) & `Pairs Trading` (Viết bộ tạo tín hiệu siêu tốc, tách rõ thời điểm đóng nến và thời điểm khớp lệnh nến tiếp theo để loại bỏ rò rỉ dữ liệu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ phân tích `stat_arb_scanner.py` kiểm định đồng liên kết Engle-Granger trên dữ liệu lịch sử mẫu và vẽ đồ thị Z-score
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ phân tích `stat_arb_scanner.py` kiểm định đồng liên kết Engle-Granger trên dữ liệu lịch sử mẫu và vẽ đồ thị Z-score; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đo phân phối đuôi dày (fat tails), tự tương quan và tìm cặp tài sản có quan hệ cân bằng dà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thống Kê Chuỗi Thời Gian Tài Chính: Lợi Suất Log, Biến Động (`Volatility`), Kiểm Định Dừng (`ADF`) & Đồng Liên Kết (`Cointegration`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo phân phối đuôi dày (fat tails), tự tương quan và tìm cặp tài sản có quan hệ cân bằng dài hạn cho chiến lược trung bình hóa.
- Bài 2: Triển khai & kiểm chứng Bộ phân tích `stat_arb_scanner.py` kiểm định đồng liên kết Engle-Granger trên dữ liệu lịch sử mẫu và vẽ đồ thị Z-score
- Sản phẩm đầu ra kiểm chứng: Bộ phân tích `stat_arb_scanner.py` kiểm định đồng liên kết Engle-Granger trên dữ liệu lịch sử mẫu và vẽ đồ thị Z-score

**Tags:** #k8_data_quant_capstone #day15 #time_series #cointegration #adf_test

---

## Day 16 — Thiết Kế Chiến Lược Vector Hóa Bằng `Polars/NumPy`: Bám Xu Hướng, Đảo Chiều (`Mean-Reversion`) & `Pairs Trading`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) | Unit: Dữ Liệu Thị Trường, Phân Tích Chuỗi Thời Gian & Kiểm Thử Ngược (`Backtest`) Chống Thiên Lệch | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết bộ tạo tín hiệu siêu tốc, tách rõ thời điểm đóng nến và thời điểm khớp lệnh nến tiếp theo để loại bỏ rò rỉ dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Dữ Liệu Thị Trường (`yfinance/CCXT`), Chuẩn Hóa OHLCV & Phát Hiện 3 Cạm Bẫy: `Look-Ahead`, `Survivorship` & Overfitting): Lưu ý giáo dục: tuyệt đối không xem mô phỏng là tư vấn đầu tư; xây kho dữ liệu nến sạch có điều chỉn; Day 15 (Thống Kê Chuỗi Thời Gian Tài Chính: Lợi Suất Log, Biến Động (`Volatility`), Kiểm Định Dừng (`ADF`) & Đồng Liên Kết (`Cointegration`)): Đo phân phối đuôi dày (fat tails), tự tương quan và tìm cặp tài sản có quan hệ cân bằng dài hạn cho 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Backtest Theo Sự Kiện Chính Xác (`Backtrader` / Engine Tự Viết): Phí Giao Dịch, Trượt Giá (`Slippage`) & `Walk-Forward Validation` (Mô phỏng sổ lệnh, tính chi phí giao dịch thực tế và tách tập huấn luyện/kiểm định trượt theo thời gian (Walk-Forward) ch)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `vector_signal_lab.py` so sánh 3 họ chiến lược kinh điển trên bộ dữ liệu đa tài sản lịch sử
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `vector_signal_lab.py` so sánh 3 họ chiến lược kinh điển trên bộ dữ liệu đa tài sản lịch sử; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết bộ tạo tín hiệu siêu tốc, tách rõ thời điểm đóng nến và thời điểm khớp lệnh nến tiếp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thiết Kế Chiến Lược Vector Hóa Bằng `Polars/NumPy`: Bám Xu Hướng, Đảo Chiều (`Mean-Reversion`) & `Pairs Trading`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết bộ tạo tín hiệu siêu tốc, tách rõ thời điểm đóng nến và thời điểm khớp lệnh nến tiếp theo để loại bỏ rò rỉ dữ liệu.
- Bài 2: Triển khai & kiểm chứng Thư viện `vector_signal_lab.py` so sánh 3 họ chiến lược kinh điển trên bộ dữ liệu đa tài sản lịch sử
- Sản phẩm đầu ra kiểm chứng: Thư viện `vector_signal_lab.py` so sánh 3 họ chiến lược kinh điển trên bộ dữ liệu đa tài sản lịch sử

**Tags:** #k8_data_quant_capstone #day16 #algo_trading #mean_reversion #pairs_trading

---

## Day 17 — Backtest Theo Sự Kiện Chính Xác (`Backtrader` / Engine Tự Viết): Phí Giao Dịch, Trượt Giá (`Slippage`) & `Walk-Forward Validation`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) | Unit: Dữ Liệu Thị Trường, Phân Tích Chuỗi Thời Gian & Kiểm Thử Ngược (`Backtest`) Chống Thiên Lệch | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mô phỏng sổ lệnh, tính chi phí giao dịch thực tế và tách tập huấn luyện/kiểm định trượt theo thời gian (Walk-Forward) chống khớp quá mức.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Dữ Liệu Thị Trường (`yfinance/CCXT`), Chuẩn Hóa OHLCV & Phát Hiện 3 Cạm Bẫy: `Look-Ahead`, `Survivorship` & Overfitting): Lưu ý giáo dục: tuyệt đối không xem mô phỏng là tư vấn đầu tư; xây kho dữ liệu nến sạch có điều chỉn; Day 15 (Thống Kê Chuỗi Thời Gian Tài Chính: Lợi Suất Log, Biến Động (`Volatility`), Kiểm Định Dừng (`ADF`) & Đồng Liên Kết (`Cointegration`)): Đo phân phối đuôi dày (fat tails), tự tương quan và tìm cặp tài sản có quan hệ cân bằng dài hạn cho ; Day 16 (Thiết Kế Chiến Lược Vector Hóa Bằng `Polars/NumPy`: Bám Xu Hướng, Đảo Chiều (`Mean-Reversion`) & `Pairs Trading`): Viết bộ tạo tín hiệu siêu tốc, tách rõ thời điểm đóng nến và thời điểm khớp lệnh nến tiếp theo để lo
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Engine `event_backtester.py` chạy kiểm thử trượt 5 giai đoạn có tính phí 0.1% + trượt giá và xuất nhật ký từng lệnh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Engine `event_backtester.py` chạy kiểm thử trượt 5 giai đoạn có tính phí 0.1% + trượt giá và xuất nhật ký từng lệnh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mô phỏng sổ lệnh, tính chi phí giao dịch thực tế và tách tập huấn luyện/kiểm định trượt th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Backtest Theo Sự Kiện Chính Xác (`Backtrader` / Engine Tự Viết): Phí Giao Dịch, Trượt Giá (`Slippage`) & `Walk-Forward Validation`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mô phỏng sổ lệnh, tính chi phí giao dịch thực tế và tách tập huấn luyện/kiểm định trượt theo thời gian (Walk-Forward) chống khớp quá mức.
- Bài 2: Triển khai & kiểm chứng Engine `event_backtester.py` chạy kiểm thử trượt 5 giai đoạn có tính phí 0.1% + trượt giá và xuất nhật ký từng lệnh
- Sản phẩm đầu ra kiểm chứng: Engine `event_backtester.py` chạy kiểm thử trượt 5 giai đoạn có tính phí 0.1% + trượt giá và xuất nhật ký từng lệnh

**Tags:** #k8_data_quant_capstone #day17 #backtesting #walk_forward #slippage

---

## Day 18 — Đo Lường Hiệu Quả & Tối Ưu Danh Mục: `Sharpe/Sortino`, `Max Drawdown`, `Markowitz Efficient Frontier` & `Risk Parity`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) | Unit: Quản Trị Rủi Ro Danh Mục, Định Giá Phái Sinh (`QuantLib`) & Giả Lập `Paper-Trading` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính ma trận hiệp phương sai, tối ưu hóa trọng số phân bổ vốn giảm biến động danh mục bằng `scipy.optimize`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Quản Trị Rủi Ro Nâng Cao: `VaR` / `CVaR`, Công Thức `Kelly` Phân Đoạn & Mô Phỏng `Monte Carlo` Chịu Áp Lực (Ước lượng mức sụt giảm cực đoan (99% CVaR), lý do chỉ dùng Fractional Kelly (0.25x–0.5x) và xáo trộn chuỗi lệnh kiểm tra)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `portfolio_optimizer.py` vẽ đường biên hiệu quả Markowitz và so sánh phân bổ đều vs Risk Parity
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `portfolio_optimizer.py` vẽ đường biên hiệu quả Markowitz và so sánh phân bổ đều vs Risk Parity; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính ma trận hiệp phương sai, tối ưu hóa trọng số phân bổ vốn giảm biến động danh mục bằng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đo Lường Hiệu Quả & Tối Ưu Danh Mục: `Sharpe/Sortino`, `Max Drawdown`, `Markowitz Efficient Frontier` & `Risk Parity`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính ma trận hiệp phương sai, tối ưu hóa trọng số phân bổ vốn giảm biến động danh mục bằng `scipy.optimize`.
- Bài 2: Triển khai & kiểm chứng Công cụ `portfolio_optimizer.py` vẽ đường biên hiệu quả Markowitz và so sánh phân bổ đều vs Risk Parity
- Sản phẩm đầu ra kiểm chứng: Công cụ `portfolio_optimizer.py` vẽ đường biên hiệu quả Markowitz và so sánh phân bổ đều vs Risk Parity

**Tags:** #k8_data_quant_capstone #day18 #sharpe_ratio #markowitz #risk_parity

---

## Day 19 — Quản Trị Rủi Ro Nâng Cao: `VaR` / `CVaR`, Công Thức `Kelly` Phân Đoạn & Mô Phỏng `Monte Carlo` Chịu Áp Lực
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) | Unit: Quản Trị Rủi Ro Danh Mục, Định Giá Phái Sinh (`QuantLib`) & Giả Lập `Paper-Trading` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ước lượng mức sụt giảm cực đoan (99% CVaR), lý do chỉ dùng Fractional Kelly (0.25x–0.5x) và xáo trộn chuỗi lệnh kiểm tra xác suất cháy tài khoản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Đo Lường Hiệu Quả & Tối Ưu Danh Mục: `Sharpe/Sortino`, `Max Drawdown`, `Markowitz Efficient Frontier` & `Risk Parity`): Tính ma trận hiệp phương sai, tối ưu hóa trọng số phân bổ vốn giảm biến động danh mục bằng `scipy.op
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Định Giá Quyền Chọn & Phái Sinh: Mô Hình `Black-Scholes`, Các Hệ Số Hy Lạp (`Delta/Gamma/Vega`) & `QuantLib-Python` (Tự cài công thức Black-Scholes, tính độ biến động hàm ý (Implied Volatility) bằng Newton-Raphson và đối chiếu với `Quant)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ mô phỏng `monte_carlo_risk_lab.py` chạy 10.000 kịch bản rút thăm lịch sử xuất phân phối sụt giảm tối đa
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ mô phỏng `monte_carlo_risk_lab.py` chạy 10.000 kịch bản rút thăm lịch sử xuất phân phối sụt giảm tối đa; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ước lượng mức sụt giảm cực đoan (99% CVaR), lý do chỉ dùng Fractional Kelly (0.25x–0.5x) v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quản Trị Rủi Ro Nâng Cao: `VaR` / `CVaR`, Công Thức `Kelly` Phân Đoạn & Mô Phỏng `Monte Carlo` Chịu Áp Lực
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ước lượng mức sụt giảm cực đoan (99% CVaR), lý do chỉ dùng Fractional Kelly (0.25x–0.5x) và xáo trộn chuỗi lệnh kiểm tra xác suất cháy tài khoản.
- Bài 2: Triển khai & kiểm chứng Bộ mô phỏng `monte_carlo_risk_lab.py` chạy 10.000 kịch bản rút thăm lịch sử xuất phân phối sụt giảm tối đa
- Sản phẩm đầu ra kiểm chứng: Bộ mô phỏng `monte_carlo_risk_lab.py` chạy 10.000 kịch bản rút thăm lịch sử xuất phân phối sụt giảm tối đa

**Tags:** #k8_data_quant_capstone #day19 #var_cvar #kelly_criterion #monte_carlo

---

## Day 20 — Định Giá Quyền Chọn & Phái Sinh: Mô Hình `Black-Scholes`, Các Hệ Số Hy Lạp (`Delta/Gamma/Vega`) & `QuantLib-Python`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) | Unit: Quản Trị Rủi Ro Danh Mục, Định Giá Phái Sinh (`QuantLib`) & Giả Lập `Paper-Trading` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự cài công thức Black-Scholes, tính độ biến động hàm ý (Implied Volatility) bằng Newton-Raphson và đối chiếu với `QuantLib`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Đo Lường Hiệu Quả & Tối Ưu Danh Mục: `Sharpe/Sortino`, `Max Drawdown`, `Markowitz Efficient Frontier` & `Risk Parity`): Tính ma trận hiệp phương sai, tối ưu hóa trọng số phân bổ vốn giảm biến động danh mục bằng `scipy.op; Day 19 (Quản Trị Rủi Ro Nâng Cao: `VaR` / `CVaR`, Công Thức `Kelly` Phân Đoạn & Mô Phỏng `Monte Carlo` Chịu Áp Lực): Ước lượng mức sụt giảm cực đoan (99% CVaR), lý do chỉ dùng Fractional Kelly (0.25x–0.5x) và xáo trộn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Hệ Thống `Paper-Trading` Giả Lập 100%: Máy Trạng Thái Lệnh, Cầu Dao Cắt Lỗ (`Circuit Breaker`) & Kiểm Toán Nhật Ký (Xây bộ máy thực thi lệnh mô phỏng có giới hạn lỗ tối đa trong ngày, giới hạn vị thế và ghi nhật ký bất biến để hậu kiểm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `options_greeks_pricer.py` tính giá quyền chọn, vẽ bề mặt độ biến động và mô phỏng phòng ngừa rủi ro Delta-Hedging
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `options_greeks_pricer.py` tính giá quyền chọn, vẽ bề mặt độ biến động và mô phỏng phòng ngừa rủi ro Delta-Hedging; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự cài công thức Black-Scholes, tính độ biến động hàm ý (Implied Volatility) bằng Newton-R
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Định Giá Quyền Chọn & Phái Sinh: Mô Hình `Black-Scholes`, Các Hệ Số Hy Lạp (`Delta/Gamma/Vega`) & `QuantLib-Python`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự cài công thức Black-Scholes, tính độ biến động hàm ý (Implied Volatility) bằng Newton-Raphson và đối chiếu với `QuantLib`.
- Bài 2: Triển khai & kiểm chứng Module `options_greeks_pricer.py` tính giá quyền chọn, vẽ bề mặt độ biến động và mô phỏng phòng ngừa rủi ro Delta-Hedging
- Sản phẩm đầu ra kiểm chứng: Module `options_greeks_pricer.py` tính giá quyền chọn, vẽ bề mặt độ biến động và mô phỏng phòng ngừa rủi ro Delta-Hedging

**Tags:** #k8_data_quant_capstone #day20 #black_scholes #options_greeks #quantlib

---

## Day 21 — Hệ Thống `Paper-Trading` Giả Lập 100%: Máy Trạng Thái Lệnh, Cầu Dao Cắt Lỗ (`Circuit Breaker`) & Kiểm Toán Nhật Ký
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) | Unit: Quản Trị Rủi Ro Danh Mục, Định Giá Phái Sinh (`QuantLib`) & Giả Lập `Paper-Trading` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây bộ máy thực thi lệnh mô phỏng có giới hạn lỗ tối đa trong ngày, giới hạn vị thế và ghi nhật ký bất biến để hậu kiểm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Đo Lường Hiệu Quả & Tối Ưu Danh Mục: `Sharpe/Sortino`, `Max Drawdown`, `Markowitz Efficient Frontier` & `Risk Parity`): Tính ma trận hiệp phương sai, tối ưu hóa trọng số phân bổ vốn giảm biến động danh mục bằng `scipy.op; Day 19 (Quản Trị Rủi Ro Nâng Cao: `VaR` / `CVaR`, Công Thức `Kelly` Phân Đoạn & Mô Phỏng `Monte Carlo` Chịu Áp Lực): Ước lượng mức sụt giảm cực đoan (99% CVaR), lý do chỉ dùng Fractional Kelly (0.25x–0.5x) và xáo trộn; Day 20 (Định Giá Quyền Chọn & Phái Sinh: Mô Hình `Black-Scholes`, Các Hệ Số Hy Lạp (`Delta/Gamma/Vega`) & `QuantLib-Python`): Tự cài công thức Black-Scholes, tính độ biến động hàm ý (Implied Volatility) bằng Newton-Raphson và 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Ôn Tập Tích Lũy Chương 2: Khoa Học Tài Chính Định Lượng & 12 Sai Lầm Gây Mất Vốn Trong Mô Hình Hóa (Tổng hợp checklist kiểm duyệt chiến lược định lượng và giải 12 bài toán thống kê rủi ro kèm lời giải chi tiết.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `paper_execution_engine.py` chạy trên dữ liệu phát lại (replay), tự kích hoạt Circuit Breaker khi sụt giảm vượt ngưỡng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `paper_execution_engine.py` chạy trên dữ liệu phát lại (replay), tự kích hoạt Circuit Breaker khi sụt giảm vượt ngưỡng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây bộ máy thực thi lệnh mô phỏng có giới hạn lỗ tối đa trong ngày, giới hạn vị thế và ghi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hệ Thống `Paper-Trading` Giả Lập 100%: Máy Trạng Thái Lệnh, Cầu Dao Cắt Lỗ (`Circuit Breaker`) & Kiểm Toán Nhật Ký
- **Cảnh báo / Lưu ý đặc thù:** 100% mô phỏng paper-trading học tập, không giao dịch tiền thật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây bộ máy thực thi lệnh mô phỏng có giới hạn lỗ tối đa trong ngày, giới hạn vị thế và ghi nhật ký bất biến để hậu kiểm.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `paper_execution_engine.py` chạy trên dữ liệu phát lại (replay), tự kích hoạt Circuit Breaker khi sụt giảm vượt ngưỡng
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `paper_execution_engine.py` chạy trên dữ liệu phát lại (replay), tự kích hoạt Circuit Breaker khi sụt giảm vượt ngưỡng

**Tags:** #k8_data_quant_capstone #day21 #paper_trading #circuit_breaker #risk_controls

---

## Day 22 — Ôn Tập Tích Lũy Chương 2: Khoa Học Tài Chính Định Lượng & 12 Sai Lầm Gây Mất Vốn Trong Mô Hình Hóa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) | Unit: Quản Trị Rủi Ro Danh Mục, Định Giá Phái Sinh (`QuantLib`) & Giả Lập `Paper-Trading` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp checklist kiểm duyệt chiến lược định lượng và giải 12 bài toán thống kê rủi ro kèm lời giải chi tiết.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Đo Lường Hiệu Quả & Tối Ưu Danh Mục: `Sharpe/Sortino`, `Max Drawdown`, `Markowitz Efficient Frontier` & `Risk Parity`): Tính ma trận hiệp phương sai, tối ưu hóa trọng số phân bổ vốn giảm biến động danh mục bằng `scipy.op; Day 19 (Quản Trị Rủi Ro Nâng Cao: `VaR` / `CVaR`, Công Thức `Kelly` Phân Đoạn & Mô Phỏng `Monte Carlo` Chịu Áp Lực): Ước lượng mức sụt giảm cực đoan (99% CVaR), lý do chỉ dùng Fractional Kelly (0.25x–0.5x) và xáo trộn; Day 20 (Định Giá Quyền Chọn & Phái Sinh: Mô Hình `Black-Scholes`, Các Hệ Số Hy Lạp (`Delta/Gamma/Vega`) & `QuantLib-Python`): Tự cài công thức Black-Scholes, tính độ biến động hàm ý (Implied Volatility) bằng Newton-Raphson và ; Day 21 (Hệ Thống `Paper-Trading` Giả Lập 100%: Máy Trạng Thái Lệnh, Cầu Dao Cắt Lỗ (`Circuit Breaker`) & Kiểm Toán Nhật Ký): Xây bộ máy thực thi lệnh mô phỏng có giới hạn lỗ tối đa trong ngày, giới hạn vị thế và ghi nhật ký b
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo thẩm định mô hình (Model Validation Report) chuẩn tổ chức áp dụng trên chiến lược đã backtest
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo thẩm định mô hình (Model Validation Report) chuẩn tổ chức áp dụng trên chiến lược đã backtest; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp checklist kiểm duyệt chiến lược định lượng và giải 12 bài toán thống kê rủi ro kè
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Khoa Học Tài Chính Định Lượng & 12 Sai Lầm Gây Mất Vốn Trong Mô Hình Hóa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp checklist kiểm duyệt chiến lược định lượng và giải 12 bài toán thống kê rủi ro kèm lời giải chi tiết.
- Bài 2: Triển khai & kiểm chứng Báo cáo thẩm định mô hình (Model Validation Report) chuẩn tổ chức áp dụng trên chiến lược đã backtest
- Sản phẩm đầu ra kiểm chứng: Báo cáo thẩm định mô hình (Model Validation Report) chuẩn tổ chức áp dụng trên chiến lược đã backtest

**Tags:** #k8_data_quant_capstone #day22 #review #quant_risk #backtesting

---

# Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`)

## Day 23 — Bản Đồ Vector Với `GeoPandas` & `Shapely`: Hệ Quy Chiếu `CRS` (WGS84 vs UTM), Buffer & `Spatial Join`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Hệ Thống Thông Tin Địa Lý (`GIS`) & Tính Toán Khoa Học/Đồ Thị | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh lỗi đo khoảng cách bằng độ thay vì mét (chuyển đúng phép chiếu UTM); phân tích vùng phủ trạm y tế/cửa hàng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Ảnh Vệ Tinh `Rasterio` (Tính Chỉ Số Thực Vật `NDVI` / Độ Cao `DEM`) & Bản Đồ Web Tương Tác `Folium` (Đọc ảnh GeoTIFF đa băng tần, tính toán chỉ số độ phủ xanh trên mảng NumPy và xuất bản đồ tương tác phân lớp nhiệt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân tích `urban_coverage_gis.py` tính vùng phủ bán kính 1km quanh các điểm dịch vụ mẫu và thống kê mật độ theo quận
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Phân tích `urban_coverage_gis.py` tính vùng phủ bán kính 1km quanh các điểm dịch vụ mẫu và thống kê mật độ theo quận; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh lỗi đo khoảng cách bằng độ thay vì mét (chuyển đúng phép chiếu UTM); phân tích vùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bản Đồ Vector Với `GeoPandas` & `Shapely`: Hệ Quy Chiếu `CRS` (WGS84 vs UTM), Buffer & `Spatial Join`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh lỗi đo khoảng cách bằng độ thay vì mét (chuyển đúng phép chiếu UTM)
- Bài 2: phân tích vùng phủ trạm y tế/cửa hàng.
- Sản phẩm đầu ra kiểm chứng: Phân tích `urban_coverage_gis.py` tính vùng phủ bán kính 1km quanh các điểm dịch vụ mẫu và thống kê mật độ theo quận

**Tags:** #k8_data_quant_capstone #day23 #geopandas #shapely #crs_utm #gis

---

## Day 24 — Ảnh Vệ Tinh `Rasterio` (Tính Chỉ Số Thực Vật `NDVI` / Độ Cao `DEM`) & Bản Đồ Web Tương Tác `Folium`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Hệ Thống Thông Tin Địa Lý (`GIS`) & Tính Toán Khoa Học/Đồ Thị | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc ảnh GeoTIFF đa băng tần, tính toán chỉ số độ phủ xanh trên mảng NumPy và xuất bản đồ tương tác phân lớp nhiệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Bản Đồ Vector Với `GeoPandas` & `Shapely`: Hệ Quy Chiếu `CRS` (WGS84 vs UTM), Buffer & `Spatial Join`): Tránh lỗi đo khoảng cách bằng độ thay vì mét (chuyển đúng phép chiếu UTM); phân tích vùng phủ trạm y
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Tính Toán Khoa Học Với `SciPy`: Tối Ưu Hóa Phi Tuyến, Giải Hệ Phương Trình Vi Phân (`ODE`) & Biến Đổi Tín Hiệu (Mô phỏng hệ thống động lực học (dịch tễ SIR, con lắc phi tuyến, mạch lọc tín hiệu số) bằng `solve_ivp` và `scipy.optimiz)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `ndvi_interactive_map.py` tính chỉ số thực vật trên ảnh vệ tinh mẫu và xuất bản đồ tương tác HTML offline
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `ndvi_interactive_map.py` tính chỉ số thực vật trên ảnh vệ tinh mẫu và xuất bản đồ tương tác HTML offline; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đọc ảnh GeoTIFF đa băng tần, tính toán chỉ số độ phủ xanh trên mảng NumPy và xuất bản đồ t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ảnh Vệ Tinh `Rasterio` (Tính Chỉ Số Thực Vật `NDVI` / Độ Cao `DEM`) & Bản Đồ Web Tương Tác `Folium`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc ảnh GeoTIFF đa băng tần, tính toán chỉ số độ phủ xanh trên mảng NumPy và xuất bản đồ tương tác phân lớp nhiệt.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `ndvi_interactive_map.py` tính chỉ số thực vật trên ảnh vệ tinh mẫu và xuất bản đồ tương tác HTML offline
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `ndvi_interactive_map.py` tính chỉ số thực vật trên ảnh vệ tinh mẫu và xuất bản đồ tương tác HTML offline

**Tags:** #k8_data_quant_capstone #day24 #rasterio #ndvi #folium #geospatial

---

## Day 25 — Tính Toán Khoa Học Với `SciPy`: Tối Ưu Hóa Phi Tuyến, Giải Hệ Phương Trình Vi Phân (`ODE`) & Biến Đổi Tín Hiệu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Hệ Thống Thông Tin Địa Lý (`GIS`) & Tính Toán Khoa Học/Đồ Thị | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mô phỏng hệ thống động lực học (dịch tễ SIR, con lắc phi tuyến, mạch lọc tín hiệu số) bằng `solve_ivp` và `scipy.optimize`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Bản Đồ Vector Với `GeoPandas` & `Shapely`: Hệ Quy Chiếu `CRS` (WGS84 vs UTM), Buffer & `Spatial Join`): Tránh lỗi đo khoảng cách bằng độ thay vì mét (chuyển đúng phép chiếu UTM); phân tích vùng phủ trạm y; Day 24 (Ảnh Vệ Tinh `Rasterio` (Tính Chỉ Số Thực Vật `NDVI` / Độ Cao `DEM`) & Bản Đồ Web Tương Tác `Folium`): Đọc ảnh GeoTIFF đa băng tần, tính toán chỉ số độ phủ xanh trên mảng NumPy và xuất bản đồ tương tác p
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Đại Số Ký Hiệu Với `SymPy`: Đạo Hàm, Tích Phân Giải Tích, Đại Số Tuyến Tính & Tự Sinh Mã `NumPy`/`C` (`lambdify`) (Biến Python thành phòng thí nghiệm toán giải tích tương đương Mathematica và biên dịch công thức rút gọn thành hàm tốc đ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `dynamical_systems_scipy.py` giải mô hình dịch tễ SIR và tối ưu tham số khớp dữ liệu quan sát thực tế
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `dynamical_systems_scipy.py` giải mô hình dịch tễ SIR và tối ưu tham số khớp dữ liệu quan sát thực tế; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mô phỏng hệ thống động lực học (dịch tễ SIR, con lắc phi tuyến, mạch lọc tín hiệu số) bằng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tính Toán Khoa Học Với `SciPy`: Tối Ưu Hóa Phi Tuyến, Giải Hệ Phương Trình Vi Phân (`ODE`) & Biến Đổi Tín Hiệu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mô phỏng hệ thống động lực học (dịch tễ SIR, con lắc phi tuyến, mạch lọc tín hiệu số) bằng `solve_ivp` và `scipy.optimize`.
- Bài 2: Triển khai & kiểm chứng Mô phỏng `dynamical_systems_scipy.py` giải mô hình dịch tễ SIR và tối ưu tham số khớp dữ liệu quan sát thực tế
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `dynamical_systems_scipy.py` giải mô hình dịch tễ SIR và tối ưu tham số khớp dữ liệu quan sát thực tế

**Tags:** #k8_data_quant_capstone #day25 #scipy #ode_solver #nonlinear_optimization

---

## Day 26 — Đại Số Ký Hiệu Với `SymPy`: Đạo Hàm, Tích Phân Giải Tích, Đại Số Tuyến Tính & Tự Sinh Mã `NumPy`/`C` (`lambdify`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Hệ Thống Thông Tin Địa Lý (`GIS`) & Tính Toán Khoa Học/Đồ Thị | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến Python thành phòng thí nghiệm toán giải tích tương đương Mathematica và biên dịch công thức rút gọn thành hàm tốc độ cao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Bản Đồ Vector Với `GeoPandas` & `Shapely`: Hệ Quy Chiếu `CRS` (WGS84 vs UTM), Buffer & `Spatial Join`): Tránh lỗi đo khoảng cách bằng độ thay vì mét (chuyển đúng phép chiếu UTM); phân tích vùng phủ trạm y; Day 24 (Ảnh Vệ Tinh `Rasterio` (Tính Chỉ Số Thực Vật `NDVI` / Độ Cao `DEM`) & Bản Đồ Web Tương Tác `Folium`): Đọc ảnh GeoTIFF đa băng tần, tính toán chỉ số độ phủ xanh trên mảng NumPy và xuất bản đồ tương tác p; Day 25 (Tính Toán Khoa Học Với `SciPy`: Tối Ưu Hóa Phi Tuyến, Giải Hệ Phương Trình Vi Phân (`ODE`) & Biến Đổi Tín Hiệu): Mô phỏng hệ thống động lực học (dịch tễ SIR, con lắc phi tuyến, mạch lọc tín hiệu số) bằng `solve_iv
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Khoa Học Mạng Lưới Với `NetworkX`: `PageRank`, Phát Hiện Cộng Đồng (`Louvain`) & Tối Ưu Định Tuyến Vận Tải (Phân tích cấu trúc mạng giao thông/xã hội, tìm điểm nghẽn trung tâm (betweenness centrality) và giải bài toán giao hàng )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `symbolic_physics_lab.py` tự động dẫn xuất phương trình Lagrange cơ học và sinh hàm mô phỏng số siêu nhanh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `symbolic_physics_lab.py` tự động dẫn xuất phương trình Lagrange cơ học và sinh hàm mô phỏng số siêu nhanh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biến Python thành phòng thí nghiệm toán giải tích tương đương Mathematica và biên dịch côn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đại Số Ký Hiệu Với `SymPy`: Đạo Hàm, Tích Phân Giải Tích, Đại Số Tuyến Tính & Tự Sinh Mã `NumPy`/`C` (`lambdify`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến Python thành phòng thí nghiệm toán giải tích tương đương Mathematica và biên dịch công thức rút gọn thành hàm tốc độ cao.
- Bài 2: Triển khai & kiểm chứng Công cụ `symbolic_physics_lab.py` tự động dẫn xuất phương trình Lagrange cơ học và sinh hàm mô phỏng số siêu nhanh
- Sản phẩm đầu ra kiểm chứng: Công cụ `symbolic_physics_lab.py` tự động dẫn xuất phương trình Lagrange cơ học và sinh hàm mô phỏng số siêu nhanh

**Tags:** #k8_data_quant_capstone #day26 #sympy #symbolic_math #lambdify

---

## Day 27 — Khoa Học Mạng Lưới Với `NetworkX`: `PageRank`, Phát Hiện Cộng Đồng (`Louvain`) & Tối Ưu Định Tuyến Vận Tải
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Hệ Thống Thông Tin Địa Lý (`GIS`) & Tính Toán Khoa Học/Đồ Thị | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tích cấu trúc mạng giao thông/xã hội, tìm điểm nghẽn trung tâm (betweenness centrality) và giải bài toán giao hàng rút gọn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Bản Đồ Vector Với `GeoPandas` & `Shapely`: Hệ Quy Chiếu `CRS` (WGS84 vs UTM), Buffer & `Spatial Join`): Tránh lỗi đo khoảng cách bằng độ thay vì mét (chuyển đúng phép chiếu UTM); phân tích vùng phủ trạm y; Day 24 (Ảnh Vệ Tinh `Rasterio` (Tính Chỉ Số Thực Vật `NDVI` / Độ Cao `DEM`) & Bản Đồ Web Tương Tác `Folium`): Đọc ảnh GeoTIFF đa băng tần, tính toán chỉ số độ phủ xanh trên mảng NumPy và xuất bản đồ tương tác p; Day 25 (Tính Toán Khoa Học Với `SciPy`: Tối Ưu Hóa Phi Tuyến, Giải Hệ Phương Trình Vi Phân (`ODE`) & Biến Đổi Tín Hiệu): Mô phỏng hệ thống động lực học (dịch tễ SIR, con lắc phi tuyến, mạch lọc tín hiệu số) bằng `solve_iv; Day 26 (Đại Số Ký Hiệu Với `SymPy`: Đạo Hàm, Tích Phân Giải Tích, Đại Số Tuyến Tính & Tự Sinh Mã `NumPy`/`C` (`lambdify`)): Biến Python thành phòng thí nghiệm toán giải tích tương đương Mathematica và biên dịch công thức rút
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `logistics_graph_analyzer.py` tìm tuyến giao hàng tối ưu và xác định nút trọng yếu trên mạng lưới 500 đỉnh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `logistics_graph_analyzer.py` tìm tuyến giao hàng tối ưu và xác định nút trọng yếu trên mạng lưới 500 đỉnh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân tích cấu trúc mạng giao thông/xã hội, tìm điểm nghẽn trung tâm (betweenness centralit
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Khoa Học Mạng Lưới Với `NetworkX`: `PageRank`, Phát Hiện Cộng Đồng (`Louvain`) & Tối Ưu Định Tuyến Vận Tải
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích cấu trúc mạng giao thông/xã hội, tìm điểm nghẽn trung tâm (betweenness centrality) và giải bài toán giao hàng rút gọn.
- Bài 2: Triển khai & kiểm chứng Hệ thống `logistics_graph_analyzer.py` tìm tuyến giao hàng tối ưu và xác định nút trọng yếu trên mạng lưới 500 đỉnh
- Sản phẩm đầu ra kiểm chứng: Hệ thống `logistics_graph_analyzer.py` tìm tuyến giao hàng tối ưu và xác định nút trọng yếu trên mạng lưới 500 đỉnh

**Tags:** #k8_data_quant_capstone #day27 #networkx #graph_analytics #routing

---

## Day 28 — Tin Sinh Học Với `Biopython`: Xử Lý Chuỗi `DNA/RNA/Protein` (FASTA), Phiên Mã Dịch Mã & So Khớp Trình Tự (`Alignment`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Tin Sinh Học (`Biopython`) & Lập Trình Máy Tính Lượng Tử (`Qiskit` / `PennyLane`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính tỷ lệ GC, tìm khung đọc mở (ORF), đối chiếu tương đồng hai trình tự gen bằng thuật toán quy hoạch động cục bộ/toàn cục.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Lập Trình Lượng Tử (`Qiskit`) — Phần 1/3: `Qubit`, Chồng Chập `Hadamard`, Vướng Víu `CNOT`/Bell & Mô Phỏng Aer (Hiểu bản chất đại số tuyến tính của biên độ xác suất, dựng mạch tạo cặp vướng víu lượng tử và đo phân phối xác suất trên)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ công cụ `genome_sequence_toolkit.py` phân tích tệp FASTA mẫu, tìm motif gen và xuất bảng so khớp trình tự
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ công cụ `genome_sequence_toolkit.py` phân tích tệp FASTA mẫu, tìm motif gen và xuất bảng so khớp trình tự; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính tỷ lệ GC, tìm khung đọc mở (ORF), đối chiếu tương đồng hai trình tự gen bằng thuật to
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tin Sinh Học Với `Biopython`: Xử Lý Chuỗi `DNA/RNA/Protein` (FASTA), Phiên Mã Dịch Mã & So Khớp Trình Tự (`Alignment`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính tỷ lệ GC, tìm khung đọc mở (ORF), đối chiếu tương đồng hai trình tự gen bằng thuật toán quy hoạch động cục bộ/toàn cục.
- Bài 2: Triển khai & kiểm chứng Bộ công cụ `genome_sequence_toolkit.py` phân tích tệp FASTA mẫu, tìm motif gen và xuất bảng so khớp trình tự
- Sản phẩm đầu ra kiểm chứng: Bộ công cụ `genome_sequence_toolkit.py` phân tích tệp FASTA mẫu, tìm motif gen và xuất bảng so khớp trình tự

**Tags:** #k8_data_quant_capstone #day28 #biopython #bioinformatics #sequence_alignment

---

## Day 29 — Lập Trình Lượng Tử (`Qiskit`) — Phần 1/3: `Qubit`, Chồng Chập `Hadamard`, Vướng Víu `CNOT`/Bell & Mô Phỏng Aer
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Tin Sinh Học (`Biopython`) & Lập Trình Máy Tính Lượng Tử (`Qiskit` / `PennyLane`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu bản chất đại số tuyến tính của biên độ xác suất, dựng mạch tạo cặp vướng víu lượng tử và đo phân phối xác suất trên bộ giả lập.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Tin Sinh Học Với `Biopython`: Xử Lý Chuỗi `DNA/RNA/Protein` (FASTA), Phiên Mã Dịch Mã & So Khớp Trình Tự (`Alignment`)): Tính tỷ lệ GC, tìm khung đọc mở (ORF), đối chiếu tương đồng hai trình tự gen bằng thuật toán quy hoạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Lập Trình Lượng Tử (`Qiskit`) — Phần 2/3: Thuật Toán Tìm Kiếm `Grover` $O(\sqrt{N})$ & Khuếch Đại Biên Độ (Xây bộ Oracle đánh dấu nghiệm mục tiêu và bộ khuếch tán (Diffuser) tăng xác suất đo trúng nghiệm lên > 95% chỉ sau $\app)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mạch `quantum_teleportation_sim.py` mô phỏng thành công giao thức dịch chuyển trạng thái lượng tử bằng Qiskit Aer cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mạch `quantum_teleportation_sim.py` mô phỏng thành công giao thức dịch chuyển trạng thái lượng tử bằng Qiskit Aer cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu bản chất đại số tuyến tính của biên độ xác suất, dựng mạch tạo cặp vướng víu lượng tử
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lập Trình Lượng Tử (`Qiskit`) — Phần 1/3: `Qubit`, Chồng Chập `Hadamard`, Vướng Víu `CNOT`/Bell & Mô Phỏng Aer
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu bản chất đại số tuyến tính của biên độ xác suất, dựng mạch tạo cặp vướng víu lượng tử và đo phân phối xác suất trên bộ giả lập.
- Bài 2: Triển khai & kiểm chứng Mạch `quantum_teleportation_sim.py` mô phỏng thành công giao thức dịch chuyển trạng thái lượng tử bằng Qiskit Aer cục bộ
- Sản phẩm đầu ra kiểm chứng: Mạch `quantum_teleportation_sim.py` mô phỏng thành công giao thức dịch chuyển trạng thái lượng tử bằng Qiskit Aer cục bộ

**Tags:** #k8_data_quant_capstone #day29 #qiskit #quantum_computing #bell_state

---

## Day 30 — Lập Trình Lượng Tử (`Qiskit`) — Phần 2/3: Thuật Toán Tìm Kiếm `Grover` $O(\sqrt{N})$ & Khuếch Đại Biên Độ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Tin Sinh Học (`Biopython`) & Lập Trình Máy Tính Lượng Tử (`Qiskit` / `PennyLane`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây bộ Oracle đánh dấu nghiệm mục tiêu và bộ khuếch tán (Diffuser) tăng xác suất đo trúng nghiệm lên > 95% chỉ sau $\approx \frac{\pi}{4}\sqrt{N}$ bước.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Tin Sinh Học Với `Biopython`: Xử Lý Chuỗi `DNA/RNA/Protein` (FASTA), Phiên Mã Dịch Mã & So Khớp Trình Tự (`Alignment`)): Tính tỷ lệ GC, tìm khung đọc mở (ORF), đối chiếu tương đồng hai trình tự gen bằng thuật toán quy hoạ; Day 29 (Lập Trình Lượng Tử (`Qiskit`) — Phần 1/3: `Qubit`, Chồng Chập `Hadamard`, Vướng Víu `CNOT`/Bell & Mô Phỏng Aer): Hiểu bản chất đại số tuyến tính của biên độ xác suất, dựng mạch tạo cặp vướng víu lượng tử và đo phâ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Lập Trình Lượng Tử (`Qiskit` / `PennyLane`) — Phần 3/3: Biến Đổi Fourier Lượng Tử (`QFT`) & Mạch Biến Phân `VQE`/QML (Hiểu khối lõi của thuật toán Shor (QFT) và huấn luyện mạch lượng tử có tham số góc quay bằng quy tắc dịch tham số (Param)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `grover_4qubit_search.py` mô phỏng tìm kiếm trên 16 trạng thái và vẽ biểu đồ xác suất tăng qua từng vòng lặp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `grover_4qubit_search.py` mô phỏng tìm kiếm trên 16 trạng thái và vẽ biểu đồ xác suất tăng qua từng vòng lặp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây bộ Oracle đánh dấu nghiệm mục tiêu và bộ khuếch tán (Diffuser) tăng xác suất đo trúng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lập Trình Lượng Tử (`Qiskit`) — Phần 2/3: Thuật Toán Tìm Kiếm `Grover` $O(\sqrt{N})$ & Khuếch Đại Biên Độ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây bộ Oracle đánh dấu nghiệm mục tiêu và bộ khuếch tán (Diffuser) tăng xác suất đo trúng nghiệm lên > 95% chỉ sau $\approx \frac{\pi}{4}\sqrt{N}$ bước.
- Bài 2: Triển khai & kiểm chứng Demo `grover_4qubit_search.py` mô phỏng tìm kiếm trên 16 trạng thái và vẽ biểu đồ xác suất tăng qua từng vòng lặp
- Sản phẩm đầu ra kiểm chứng: Demo `grover_4qubit_search.py` mô phỏng tìm kiếm trên 16 trạng thái và vẽ biểu đồ xác suất tăng qua từng vòng lặp

**Tags:** #k8_data_quant_capstone #day30 #grover_algorithm #amplitude_amplification #qiskit

---

## Day 31 — Lập Trình Lượng Tử (`Qiskit` / `PennyLane`) — Phần 3/3: Biến Đổi Fourier Lượng Tử (`QFT`) & Mạch Biến Phân `VQE`/QML
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Tin Sinh Học (`Biopython`) & Lập Trình Máy Tính Lượng Tử (`Qiskit` / `PennyLane`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu khối lõi của thuật toán Shor (QFT) và huấn luyện mạch lượng tử có tham số góc quay bằng quy tắc dịch tham số (Parameter-Shift Rule).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Tin Sinh Học Với `Biopython`: Xử Lý Chuỗi `DNA/RNA/Protein` (FASTA), Phiên Mã Dịch Mã & So Khớp Trình Tự (`Alignment`)): Tính tỷ lệ GC, tìm khung đọc mở (ORF), đối chiếu tương đồng hai trình tự gen bằng thuật toán quy hoạ; Day 29 (Lập Trình Lượng Tử (`Qiskit`) — Phần 1/3: `Qubit`, Chồng Chập `Hadamard`, Vướng Víu `CNOT`/Bell & Mô Phỏng Aer): Hiểu bản chất đại số tuyến tính của biên độ xác suất, dựng mạch tạo cặp vướng víu lượng tử và đo phâ; Day 30 (Lập Trình Lượng Tử (`Qiskit`) — Phần 2/3: Thuật Toán Tìm Kiếm `Grover` $O(\sqrt{N})$ & Khuếch Đại Biên Độ): Xây bộ Oracle đánh dấu nghiệm mục tiêu và bộ khuếch tán (Diffuser) tăng xác suất đo trúng nghiệm lên
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Ôn Tập Tích Lũy Chương 3: Hệ Sinh Thái Python Khoa Học (GIS — SciPy/SymPy — Bio — Quantum) (Kết nối điểm chung nền tảng NumPy/Đại số tuyến tính xuyên suốt cả 4 ngành và giải 12 bài tập tổng hợp kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `pennylane_vqe_lab.py` tối ưu năng lượng trạng thái cơ bản phân tử đơn giản trên bộ giả lập CPU cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `pennylane_vqe_lab.py` tối ưu năng lượng trạng thái cơ bản phân tử đơn giản trên bộ giả lập CPU cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu khối lõi của thuật toán Shor (QFT) và huấn luyện mạch lượng tử có tham số góc quay bằ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Lập Trình Lượng Tử (`Qiskit` / `PennyLane`) — Phần 3/3: Biến Đổi Fourier Lượng Tử (`QFT`) & Mạch Biến Phân `VQE`/QML
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu khối lõi của thuật toán Shor (QFT) và huấn luyện mạch lượng tử có tham số góc quay bằng quy tắc dịch tham số (Parameter-Shift Rule).
- Bài 2: Triển khai & kiểm chứng Demo `pennylane_vqe_lab.py` tối ưu năng lượng trạng thái cơ bản phân tử đơn giản trên bộ giả lập CPU cục bộ
- Sản phẩm đầu ra kiểm chứng: Demo `pennylane_vqe_lab.py` tối ưu năng lượng trạng thái cơ bản phân tử đơn giản trên bộ giả lập CPU cục bộ

**Tags:** #k8_data_quant_capstone #day31 #qft #vqe #pennylane #quantum_ml

---

## Day 32 — Ôn Tập Tích Lũy Chương 3: Hệ Sinh Thái Python Khoa Học (GIS — SciPy/SymPy — Bio — Quantum)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) | Unit: Tin Sinh Học (`Biopython`) & Lập Trình Máy Tính Lượng Tử (`Qiskit` / `PennyLane`) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối điểm chung nền tảng NumPy/Đại số tuyến tính xuyên suốt cả 4 ngành và giải 12 bài tập tổng hợp kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Tin Sinh Học Với `Biopython`: Xử Lý Chuỗi `DNA/RNA/Protein` (FASTA), Phiên Mã Dịch Mã & So Khớp Trình Tự (`Alignment`)): Tính tỷ lệ GC, tìm khung đọc mở (ORF), đối chiếu tương đồng hai trình tự gen bằng thuật toán quy hoạ; Day 29 (Lập Trình Lượng Tử (`Qiskit`) — Phần 1/3: `Qubit`, Chồng Chập `Hadamard`, Vướng Víu `CNOT`/Bell & Mô Phỏng Aer): Hiểu bản chất đại số tuyến tính của biên độ xác suất, dựng mạch tạo cặp vướng víu lượng tử và đo phâ; Day 30 (Lập Trình Lượng Tử (`Qiskit`) — Phần 2/3: Thuật Toán Tìm Kiếm `Grover` $O(\sqrt{N})$ & Khuếch Đại Biên Độ): Xây bộ Oracle đánh dấu nghiệm mục tiêu và bộ khuếch tán (Diffuser) tăng xác suất đo trúng nghiệm lên; Day 31 (Lập Trình Lượng Tử (`Qiskit` / `PennyLane`) — Phần 3/3: Biến Đổi Fourier Lượng Tử (`QFT`) & Mạch Biến Phân `VQE`/QML): Hiểu khối lõi của thuật toán Shor (QFT) và huấn luyện mạch lượng tử có tham số góc quay bằng quy tắc
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng đồ nghề khoa học Python + kiểm thử toàn bộ 4 mô-đun GIS, SciPy, Biopython và Qiskit
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng đồ nghề khoa học Python + kiểm thử toàn bộ 4 mô-đun GIS, SciPy, Biopython và Qiskit; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết nối điểm chung nền tảng NumPy/Đại số tuyến tính xuyên suốt cả 4 ngành và giải 12 bài t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Hệ Sinh Thái Python Khoa Học (GIS — SciPy/SymPy — Bio — Quantum)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối điểm chung nền tảng NumPy/Đại số tuyến tính xuyên suốt cả 4 ngành và giải 12 bài tập tổng hợp kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Bảng đồ nghề khoa học Python + kiểm thử toàn bộ 4 mô-đun GIS, SciPy, Biopython và Qiskit
- Sản phẩm đầu ra kiểm chứng: Bảng đồ nghề khoa học Python + kiểm thử toàn bộ 4 mô-đun GIS, SciPy, Biopython và Qiskit

**Tags:** #k8_data_quant_capstone #day32 #review #scientific_python #quantum_gis

---

# Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học

## Day 33 — Siêu Đồ Án Ngày 1/25: Bản Thiết Kế Kiến Trúc Toàn Hệ Thống `OmniPy`, Sơ Đồ Dịch Vụ & Khởi Tạo `uv` Monorepo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 1 (Ngày 1–6): Kiến Trúc Monorepo, Thư Viện Lõi Tốc Độ Cao (`PyO3` Rust) & Kho `Lakehouse` (`DuckDB + Iceberg`) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vẽ kiến trúc tổng thể nối 8 mảng công nghệ, thiết lập không gian làm việc `uv workspace`, chuẩn lint `ruff`, type check `mypy` và CI nội bộ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Siêu Đồ Án Ngày 2/25: Thư Viện Lõi `omnipy_fastidx` Bằng Rust (`PyO3` + `maturin`) Tìm Kiếm Toàn Văn & BM25 (Khóa 1) (Biên dịch mô-đun mở rộng Rust gọi trực tiếp từ Python giúp đánh chỉ mục và tìm kiếm 100.000 đoạn tài liệu trong dưới 15m)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kho mã nguồn `omnipy_platform/` với cấu trúc 6 gói độc lập, `ARCHITECTURE.md` và pipeline kiểm thử nền xanh 100%
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kho mã nguồn `omnipy_platform/` với cấu trúc 6 gói độc lập, `ARCHITECTURE.md` và pipeline kiểm thử nền xanh 100%; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vẽ kiến trúc tổng thể nối 8 mảng công nghệ, thiết lập không gian làm việc `uv workspace`,
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 1/25: Bản Thiết Kế Kiến Trúc Toàn Hệ Thống `OmniPy`, Sơ Đồ Dịch Vụ & Khởi Tạo `uv` Monorepo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vẽ kiến trúc tổng thể nối 8 mảng công nghệ, thiết lập không gian làm việc `uv workspace`, chuẩn lint `ruff`, type check `mypy` và CI nội bộ.
- Bài 2: Triển khai & kiểm chứng Kho mã nguồn `omnipy_platform/` với cấu trúc 6 gói độc lập, `ARCHITECTURE.md` và pipeline kiểm thử nền xanh 100%
- Sản phẩm đầu ra kiểm chứng: Kho mã nguồn `omnipy_platform/` với cấu trúc 6 gói độc lập, `ARCHITECTURE.md` và pipeline kiểm thử nền xanh 100%

**Tags:** #k8_data_quant_capstone #day33 #mega_capstone #monorepo #architecture

---

## Day 34 — Siêu Đồ Án Ngày 2/25: Thư Viện Lõi `omnipy_fastidx` Bằng Rust (`PyO3` + `maturin`) Tìm Kiếm Toàn Văn & BM25 (Khóa 1)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 1 (Ngày 1–6): Kiến Trúc Monorepo, Thư Viện Lõi Tốc Độ Cao (`PyO3` Rust) & Kho `Lakehouse` (`DuckDB + Iceberg`) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biên dịch mô-đun mở rộng Rust gọi trực tiếp từ Python giúp đánh chỉ mục và tìm kiếm 100.000 đoạn tài liệu trong dưới 15ms.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Siêu Đồ Án Ngày 1/25: Bản Thiết Kế Kiến Trúc Toàn Hệ Thống `OmniPy`, Sơ Đồ Dịch Vụ & Khởi Tạo `uv` Monorepo): Vẽ kiến trúc tổng thể nối 8 mảng công nghệ, thiết lập không gian làm việc `uv workspace`, chuẩn lint
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Siêu Đồ Án Ngày 3/25: Tầng Dữ Liệu `Lakehouse` (`Polars` + `DuckDB` + `Apache Iceberg`) Lưu Nhật Ký Học & Media (Khóa 8) (Xây ống dẫn nạp lịch sử học tập, dữ liệu phụ đề và sự kiện hệ thống vào bảng Iceberg hỗ trợ truy vấn Time-Travel.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói mở rộng `packages/omnipy_fastidx/` kèm benchmark vượt tốc độ Python thuần 20x và unit test đa nền tảng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói mở rộng `packages/omnipy_fastidx/` kèm benchmark vượt tốc độ Python thuần 20x và unit test đa nền tảng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biên dịch mô-đun mở rộng Rust gọi trực tiếp từ Python giúp đánh chỉ mục và tìm kiếm 100.00
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 2/25: Thư Viện Lõi `omnipy_fastidx` Bằng Rust (`PyO3` + `maturin`) Tìm Kiếm Toàn Văn & BM25 (Khóa 1)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biên dịch mô-đun mở rộng Rust gọi trực tiếp từ Python giúp đánh chỉ mục và tìm kiếm 100.000 đoạn tài liệu trong dưới 15ms.
- Bài 2: Triển khai & kiểm chứng Gói mở rộng `packages/omnipy_fastidx/` kèm benchmark vượt tốc độ Python thuần 20x và unit test đa nền tảng
- Sản phẩm đầu ra kiểm chứng: Gói mở rộng `packages/omnipy_fastidx/` kèm benchmark vượt tốc độ Python thuần 20x và unit test đa nền tảng

**Tags:** #k8_data_quant_capstone #day34 #mega_capstone #pyo3_rust #bm25

---

## Day 35 — Siêu Đồ Án Ngày 3/25: Tầng Dữ Liệu `Lakehouse` (`Polars` + `DuckDB` + `Apache Iceberg`) Lưu Nhật Ký Học & Media (Khóa 8)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 1 (Ngày 1–6): Kiến Trúc Monorepo, Thư Viện Lõi Tốc Độ Cao (`PyO3` Rust) & Kho `Lakehouse` (`DuckDB + Iceberg`) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây ống dẫn nạp lịch sử học tập, dữ liệu phụ đề và sự kiện hệ thống vào bảng Iceberg hỗ trợ truy vấn Time-Travel.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Siêu Đồ Án Ngày 1/25: Bản Thiết Kế Kiến Trúc Toàn Hệ Thống `OmniPy`, Sơ Đồ Dịch Vụ & Khởi Tạo `uv` Monorepo): Vẽ kiến trúc tổng thể nối 8 mảng công nghệ, thiết lập không gian làm việc `uv workspace`, chuẩn lint; Day 34 (Siêu Đồ Án Ngày 2/25: Thư Viện Lõi `omnipy_fastidx` Bằng Rust (`PyO3` + `maturin`) Tìm Kiếm Toàn Văn & BM25 (Khóa 1)): Biên dịch mô-đun mở rộng Rust gọi trực tiếp từ Python giúp đánh chỉ mục và tìm kiếm 100.000 đoạn tài
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Siêu Đồ Án Ngày 4/25: Xác Thực Toàn Vẹn Gói Tri Thức Bằng Chữ Ký `Ed25519` & Cây `Merkle Proof` (Khóa 6) (Ký số mọi gói bài học/media xuất ra để người dùng offline xác minh 100% nội dung nguyên bản chưa từng bị sửa đổi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói `packages/omnipy_lakehouse/` chạy nạp gia tăng bằng Polars và truy vấn phân tích tổng hợp dưới 100ms qua DuckDB
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói `packages/omnipy_lakehouse/` chạy nạp gia tăng bằng Polars và truy vấn phân tích tổng hợp dưới 100ms qua DuckDB; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây ống dẫn nạp lịch sử học tập, dữ liệu phụ đề và sự kiện hệ thống vào bảng Iceberg hỗ tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 3/25: Tầng Dữ Liệu `Lakehouse` (`Polars` + `DuckDB` + `Apache Iceberg`) Lưu Nhật Ký Học & Media (Khóa 8)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây ống dẫn nạp lịch sử học tập, dữ liệu phụ đề và sự kiện hệ thống vào bảng Iceberg hỗ trợ truy vấn Time-Travel.
- Bài 2: Triển khai & kiểm chứng Gói `packages/omnipy_lakehouse/` chạy nạp gia tăng bằng Polars và truy vấn phân tích tổng hợp dưới 100ms qua DuckDB
- Sản phẩm đầu ra kiểm chứng: Gói `packages/omnipy_lakehouse/` chạy nạp gia tăng bằng Polars và truy vấn phân tích tổng hợp dưới 100ms qua DuckDB

**Tags:** #k8_data_quant_capstone #day35 #mega_capstone #apache_iceberg #duckdb

---

## Day 36 — Siêu Đồ Án Ngày 4/25: Xác Thực Toàn Vẹn Gói Tri Thức Bằng Chữ Ký `Ed25519` & Cây `Merkle Proof` (Khóa 6)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 1 (Ngày 1–6): Kiến Trúc Monorepo, Thư Viện Lõi Tốc Độ Cao (`PyO3` Rust) & Kho `Lakehouse` (`DuckDB + Iceberg`) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ký số mọi gói bài học/media xuất ra để người dùng offline xác minh 100% nội dung nguyên bản chưa từng bị sửa đổi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Siêu Đồ Án Ngày 1/25: Bản Thiết Kế Kiến Trúc Toàn Hệ Thống `OmniPy`, Sơ Đồ Dịch Vụ & Khởi Tạo `uv` Monorepo): Vẽ kiến trúc tổng thể nối 8 mảng công nghệ, thiết lập không gian làm việc `uv workspace`, chuẩn lint; Day 34 (Siêu Đồ Án Ngày 2/25: Thư Viện Lõi `omnipy_fastidx` Bằng Rust (`PyO3` + `maturin`) Tìm Kiếm Toàn Văn & BM25 (Khóa 1)): Biên dịch mô-đun mở rộng Rust gọi trực tiếp từ Python giúp đánh chỉ mục và tìm kiếm 100.000 đoạn tài; Day 35 (Siêu Đồ Án Ngày 3/25: Tầng Dữ Liệu `Lakehouse` (`Polars` + `DuckDB` + `Apache Iceberg`) Lưu Nhật Ký Học & Media (Khóa 8)): Xây ống dẫn nạp lịch sử học tập, dữ liệu phụ đề và sự kiện hệ thống vào bảng Iceberg hỗ trợ truy vấn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Siêu Đồ Án Ngày 5/25: Tự Động Hóa Chuẩn Hóa Dữ Liệu Với `Dagster` Assets & Kiểm Định `Pandera` (Khóa 8) (Tổ chức luồng cập nhật dữ liệu định kỳ có đồ thị phụ thuộc, chống dữ liệu bẩn và tự động làm mới chỉ mục tìm kiếm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `packages/omnipy_trust/` ký, đóng gói gốc Merkle và xác minh toàn vẹn tệp độc lập ngoại tuyến
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `packages/omnipy_trust/` ký, đóng gói gốc Merkle và xác minh toàn vẹn tệp độc lập ngoại tuyến; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ký số mọi gói bài học/media xuất ra để người dùng offline xác minh 100% nội dung nguyên bả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 4/25: Xác Thực Toàn Vẹn Gói Tri Thức Bằng Chữ Ký `Ed25519` & Cây `Merkle Proof` (Khóa 6)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ký số mọi gói bài học/media xuất ra để người dùng offline xác minh 100% nội dung nguyên bản chưa từng bị sửa đổi.
- Bài 2: Triển khai & kiểm chứng Module `packages/omnipy_trust/` ký, đóng gói gốc Merkle và xác minh toàn vẹn tệp độc lập ngoại tuyến
- Sản phẩm đầu ra kiểm chứng: Module `packages/omnipy_trust/` ký, đóng gói gốc Merkle và xác minh toàn vẹn tệp độc lập ngoại tuyến

**Tags:** #k8_data_quant_capstone #day36 #mega_capstone #ed25519 #merkle_proof

---

## Day 37 — Siêu Đồ Án Ngày 5/25: Tự Động Hóa Chuẩn Hóa Dữ Liệu Với `Dagster` Assets & Kiểm Định `Pandera` (Khóa 8)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 1 (Ngày 1–6): Kiến Trúc Monorepo, Thư Viện Lõi Tốc Độ Cao (`PyO3` Rust) & Kho `Lakehouse` (`DuckDB + Iceberg`) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổ chức luồng cập nhật dữ liệu định kỳ có đồ thị phụ thuộc, chống dữ liệu bẩn và tự động làm mới chỉ mục tìm kiếm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Siêu Đồ Án Ngày 1/25: Bản Thiết Kế Kiến Trúc Toàn Hệ Thống `OmniPy`, Sơ Đồ Dịch Vụ & Khởi Tạo `uv` Monorepo): Vẽ kiến trúc tổng thể nối 8 mảng công nghệ, thiết lập không gian làm việc `uv workspace`, chuẩn lint; Day 34 (Siêu Đồ Án Ngày 2/25: Thư Viện Lõi `omnipy_fastidx` Bằng Rust (`PyO3` + `maturin`) Tìm Kiếm Toàn Văn & BM25 (Khóa 1)): Biên dịch mô-đun mở rộng Rust gọi trực tiếp từ Python giúp đánh chỉ mục và tìm kiếm 100.000 đoạn tài; Day 35 (Siêu Đồ Án Ngày 3/25: Tầng Dữ Liệu `Lakehouse` (`Polars` + `DuckDB` + `Apache Iceberg`) Lưu Nhật Ký Học & Media (Khóa 8)): Xây ống dẫn nạp lịch sử học tập, dữ liệu phụ đề và sự kiện hệ thống vào bảng Iceberg hỗ trợ truy vấn; Day 36 (Siêu Đồ Án Ngày 4/25: Xác Thực Toàn Vẹn Gói Tri Thức Bằng Chữ Ký `Ed25519` & Cây `Merkle Proof` (Khóa 6)): Ký số mọi gói bài học/media xuất ra để người dùng offline xác minh 100% nội dung nguyên bản chưa từn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Siêu Đồ Án Ngày 6/25: Kiểm Thử Tích Hợp Tầng Lõi (Tuần 1) & Tối Ưu Bộ Nhớ (Ghép nối `omnipy_fastidx` + `omnipy_lakehouse` + `omnipy_trust`, đo hiệu năng thực tế và sửa toàn bộ nút cổ chai.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Định nghĩa luồng `omnipy_lakehouse/assets.py` vượt qua kiểm thử tự động toàn chuỗi Bronze → Silver → Gold
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Định nghĩa luồng `omnipy_lakehouse/assets.py` vượt qua kiểm thử tự động toàn chuỗi Bronze → Silver → Gold; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổ chức luồng cập nhật dữ liệu định kỳ có đồ thị phụ thuộc, chống dữ liệu bẩn và tự động l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 5/25: Tự Động Hóa Chuẩn Hóa Dữ Liệu Với `Dagster` Assets & Kiểm Định `Pandera` (Khóa 8)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổ chức luồng cập nhật dữ liệu định kỳ có đồ thị phụ thuộc, chống dữ liệu bẩn và tự động làm mới chỉ mục tìm kiếm.
- Bài 2: Triển khai & kiểm chứng Định nghĩa luồng `omnipy_lakehouse/assets.py` vượt qua kiểm thử tự động toàn chuỗi Bronze → Silver → Gold
- Sản phẩm đầu ra kiểm chứng: Định nghĩa luồng `omnipy_lakehouse/assets.py` vượt qua kiểm thử tự động toàn chuỗi Bronze → Silver → Gold

**Tags:** #k8_data_quant_capstone #day37 #mega_capstone #dagster #pandera

---

## Day 38 — Siêu Đồ Án Ngày 6/25: Kiểm Thử Tích Hợp Tầng Lõi (Tuần 1) & Tối Ưu Bộ Nhớ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 1 (Ngày 1–6): Kiến Trúc Monorepo, Thư Viện Lõi Tốc Độ Cao (`PyO3` Rust) & Kho `Lakehouse` (`DuckDB + Iceberg`) | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghép nối `omnipy_fastidx` + `omnipy_lakehouse` + `omnipy_trust`, đo hiệu năng thực tế và sửa toàn bộ nút cổ chai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (Siêu Đồ Án Ngày 2/25: Thư Viện Lõi `omnipy_fastidx` Bằng Rust (`PyO3` + `maturin`) Tìm Kiếm Toàn Văn & BM25 (Khóa 1)): Biên dịch mô-đun mở rộng Rust gọi trực tiếp từ Python giúp đánh chỉ mục và tìm kiếm 100.000 đoạn tài; Day 35 (Siêu Đồ Án Ngày 3/25: Tầng Dữ Liệu `Lakehouse` (`Polars` + `DuckDB` + `Apache Iceberg`) Lưu Nhật Ký Học & Media (Khóa 8)): Xây ống dẫn nạp lịch sử học tập, dữ liệu phụ đề và sự kiện hệ thống vào bảng Iceberg hỗ trợ truy vấn; Day 36 (Siêu Đồ Án Ngày 4/25: Xác Thực Toàn Vẹn Gói Tri Thức Bằng Chữ Ký `Ed25519` & Cây `Merkle Proof` (Khóa 6)): Ký số mọi gói bài học/media xuất ra để người dùng offline xác minh 100% nội dung nguyên bản chưa từn; Day 37 (Siêu Đồ Án Ngày 5/25: Tự Động Hóa Chuẩn Hóa Dữ Liệu Với `Dagster` Assets & Kiểm Định `Pandera` (Khóa 8)): Tổ chức luồng cập nhật dữ liệu định kỳ có đồ thị phụ thuộc, chống dữ liệu bẩn và tự động làm mới chỉ
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test tích hợp `tests/test_week1_core_stack.py` xác minh nạp, ký số, kiểm chứng Merkle và tìm kiếm tốc độ cao
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test tích hợp `tests/test_week1_core_stack.py` xác minh nạp, ký số, kiểm chứng Merkle và tìm kiếm tốc độ cao; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ghép nối `omnipy_fastidx` + `omnipy_lakehouse` + `omnipy_trust`, đo hiệu năng thực tế và s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 6/25: Kiểm Thử Tích Hợp Tầng Lõi (Tuần 1) & Tối Ưu Bộ Nhớ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép nối `omnipy_fastidx` + `omnipy_lakehouse` + `omnipy_trust`, đo hiệu năng thực tế và sửa toàn bộ nút cổ chai.
- Bài 2: Triển khai & kiểm chứng Bộ test tích hợp `tests/test_week1_core_stack.py` xác minh nạp, ký số, kiểm chứng Merkle và tìm kiếm tốc độ cao
- Sản phẩm đầu ra kiểm chứng: Bộ test tích hợp `tests/test_week1_core_stack.py` xác minh nạp, ký số, kiểm chứng Merkle và tìm kiếm tốc độ cao

**Tags:** #k8_data_quant_capstone #day38 #mega_capstone #integration_test #benchmark

---

## Day 39 — Siêu Đồ Án Ngày 7/25: Tích Hợp Mô Hình Ngôn Ngữ Lượng Tử Hóa (`GGUF`/`llama.cpp` Hoặc `vLLM`) Phục Vụ Streaming (Khóa 2)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 2 (Ngày 7–13): Trợ Lý AI Cục Bộ (`Mini-LLM` GGUF + Hybrid RAG + `MCP`), Phụ Đề `Whisper` & Máy Chủ Streaming | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bọc động cơ suy luận AI cục bộ sau giao diện thống nhất hỗ trợ phát từng token qua SSE và tự giải phóng VRAM sạch.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Siêu Đồ Án Ngày 8/25: Động Cơ `Hybrid RAG` Kết Hợp `omnipy_fastidx` (BM25 Rust) + Vector Embedding + Reranker (Khóa 2) (Tìm kiếm tài liệu chính xác cả từ khóa kỹ thuật lẫn ngữ nghĩa tiếng Việt, trích dẫn rõ nguồn và chống bịa đặt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `packages/omnipy_ai/llm_engine.py` trả lời streaming có kiểm soát ngân sách token và fallback gọn khi chạy CPU
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `packages/omnipy_ai/llm_engine.py` trả lời streaming có kiểm soát ngân sách token và fallback gọn khi chạy CPU; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Bọc động cơ suy luận AI cục bộ sau giao diện thống nhất hỗ trợ phát từng token qua SSE và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 7/25: Tích Hợp Mô Hình Ngôn Ngữ Lượng Tử Hóa (`GGUF`/`llama.cpp` Hoặc `vLLM`) Phục Vụ Streaming (Khóa 2)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bọc động cơ suy luận AI cục bộ sau giao diện thống nhất hỗ trợ phát từng token qua SSE và tự giải phóng VRAM sạch.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `packages/omnipy_ai/llm_engine.py` trả lời streaming có kiểm soát ngân sách token và fallback gọn khi chạy CPU
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `packages/omnipy_ai/llm_engine.py` trả lời streaming có kiểm soát ngân sách token và fallback gọn khi chạy CPU

**Tags:** #k8_data_quant_capstone #day39 #mega_capstone #gguf_serving #llm_streaming

---

## Day 40 — Siêu Đồ Án Ngày 8/25: Động Cơ `Hybrid RAG` Kết Hợp `omnipy_fastidx` (BM25 Rust) + Vector Embedding + Reranker (Khóa 2)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 2 (Ngày 7–13): Trợ Lý AI Cục Bộ (`Mini-LLM` GGUF + Hybrid RAG + `MCP`), Phụ Đề `Whisper` & Máy Chủ Streaming | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tìm kiếm tài liệu chính xác cả từ khóa kỹ thuật lẫn ngữ nghĩa tiếng Việt, trích dẫn rõ nguồn và chống bịa đặt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (Siêu Đồ Án Ngày 7/25: Tích Hợp Mô Hình Ngôn Ngữ Lượng Tử Hóa (`GGUF`/`llama.cpp` Hoặc `vLLM`) Phục Vụ Streaming (Khóa 2)): Bọc động cơ suy luận AI cục bộ sau giao diện thống nhất hỗ trợ phát từng token qua SSE và tự giải ph
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Siêu Đồ Án Ngày 9/25: Máy Chủ Công Cụ `MCP` (Model Context Protocol) Cho Trợ Lý AI Tra Cứu Kho & Điều Khiển App (Khóa 2) (Cung cấp các công cụ có kiểm soát quyền (`search_notes`, `query_analytics`, `create_playlist`) theo chuẩn MCP 2025–2026.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `packages/omnipy_ai/hybrid_rag.py` đạt độ chính xác truy hồi > 90% trên bộ 50 câu hỏi kiểm chuẩn cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `packages/omnipy_ai/hybrid_rag.py` đạt độ chính xác truy hồi > 90% trên bộ 50 câu hỏi kiểm chuẩn cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tìm kiếm tài liệu chính xác cả từ khóa kỹ thuật lẫn ngữ nghĩa tiếng Việt, trích dẫn rõ ngu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 8/25: Động Cơ `Hybrid RAG` Kết Hợp `omnipy_fastidx` (BM25 Rust) + Vector Embedding + Reranker (Khóa 2)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tìm kiếm tài liệu chính xác cả từ khóa kỹ thuật lẫn ngữ nghĩa tiếng Việt, trích dẫn rõ nguồn và chống bịa đặt.
- Bài 2: Triển khai & kiểm chứng Module `packages/omnipy_ai/hybrid_rag.py` đạt độ chính xác truy hồi > 90% trên bộ 50 câu hỏi kiểm chuẩn cục bộ
- Sản phẩm đầu ra kiểm chứng: Module `packages/omnipy_ai/hybrid_rag.py` đạt độ chính xác truy hồi > 90% trên bộ 50 câu hỏi kiểm chuẩn cục bộ

**Tags:** #k8_data_quant_capstone #day40 #mega_capstone #hybrid_rag #citation

---

## Day 41 — Siêu Đồ Án Ngày 9/25: Máy Chủ Công Cụ `MCP` (Model Context Protocol) Cho Trợ Lý AI Tra Cứu Kho & Điều Khiển App (Khóa 2)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 2 (Ngày 7–13): Trợ Lý AI Cục Bộ (`Mini-LLM` GGUF + Hybrid RAG + `MCP`), Phụ Đề `Whisper` & Máy Chủ Streaming | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cung cấp các công cụ có kiểm soát quyền (`search_notes`, `query_analytics`, `create_playlist`) theo chuẩn MCP 2025–2026.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (Siêu Đồ Án Ngày 7/25: Tích Hợp Mô Hình Ngôn Ngữ Lượng Tử Hóa (`GGUF`/`llama.cpp` Hoặc `vLLM`) Phục Vụ Streaming (Khóa 2)): Bọc động cơ suy luận AI cục bộ sau giao diện thống nhất hỗ trợ phát từng token qua SSE và tự giải ph; Day 40 (Siêu Đồ Án Ngày 8/25: Động Cơ `Hybrid RAG` Kết Hợp `omnipy_fastidx` (BM25 Rust) + Vector Embedding + Reranker (Khóa 2)): Tìm kiếm tài liệu chính xác cả từ khóa kỹ thuật lẫn ngữ nghĩa tiếng Việt, trích dẫn rõ nguồn và chốn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Siêu Đồ Án Ngày 10/25: Trích Xuất Âm Thanh `FFmpeg` + Tạo Phụ Đề Tự Động `faster-whisper` & Đánh Chỉ Mục Tìm Kiếm Phim (Khóa 4) (Tự động tạo phụ đề `.srt` cho video bài giảng/phim và đẩy lời thoại vào `omnipy_fastidx` để tìm câu nói nhảy thẳng đến g)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy chủ `packages/omnipy_ai/mcp_server.py` + vòng Agent thực thi công cụ an toàn có hộp thoại xác nhận hành động nhạy cảm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Máy chủ `packages/omnipy_ai/mcp_server.py` + vòng Agent thực thi công cụ an toàn có hộp thoại xác nhận hành động nhạy cảm; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cung cấp các công cụ có kiểm soát quyền (`search_notes`, `query_analytics`, `create_playli
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 9/25: Máy Chủ Công Cụ `MCP` (Model Context Protocol) Cho Trợ Lý AI Tra Cứu Kho & Điều Khiển App (Khóa 2)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cung cấp các công cụ có kiểm soát quyền (`search_notes`, `query_analytics`, `create_playlist`) theo chuẩn MCP 2025–2026.
- Bài 2: Triển khai & kiểm chứng Máy chủ `packages/omnipy_ai/mcp_server.py` + vòng Agent thực thi công cụ an toàn có hộp thoại xác nhận hành động nhạy cảm
- Sản phẩm đầu ra kiểm chứng: Máy chủ `packages/omnipy_ai/mcp_server.py` + vòng Agent thực thi công cụ an toàn có hộp thoại xác nhận hành động nhạy cảm

**Tags:** #k8_data_quant_capstone #day41 #mega_capstone #mcp_protocol #ai_agent

---

## Day 42 — Siêu Đồ Án Ngày 10/25: Trích Xuất Âm Thanh `FFmpeg` + Tạo Phụ Đề Tự Động `faster-whisper` & Đánh Chỉ Mục Tìm Kiếm Phim (Khóa 4)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 2 (Ngày 7–13): Trợ Lý AI Cục Bộ (`Mini-LLM` GGUF + Hybrid RAG + `MCP`), Phụ Đề `Whisper` & Máy Chủ Streaming | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động tạo phụ đề `.srt` cho video bài giảng/phim và đẩy lời thoại vào `omnipy_fastidx` để tìm câu nói nhảy thẳng đến giây tương ứng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (Siêu Đồ Án Ngày 7/25: Tích Hợp Mô Hình Ngôn Ngữ Lượng Tử Hóa (`GGUF`/`llama.cpp` Hoặc `vLLM`) Phục Vụ Streaming (Khóa 2)): Bọc động cơ suy luận AI cục bộ sau giao diện thống nhất hỗ trợ phát từng token qua SSE và tự giải ph; Day 40 (Siêu Đồ Án Ngày 8/25: Động Cơ `Hybrid RAG` Kết Hợp `omnipy_fastidx` (BM25 Rust) + Vector Embedding + Reranker (Khóa 2)): Tìm kiếm tài liệu chính xác cả từ khóa kỹ thuật lẫn ngữ nghĩa tiếng Việt, trích dẫn rõ nguồn và chốn; Day 41 (Siêu Đồ Án Ngày 9/25: Máy Chủ Công Cụ `MCP` (Model Context Protocol) Cho Trợ Lý AI Tra Cứu Kho & Điều Khiển App (Khóa 2)): Cung cấp các công cụ có kiểm soát quyền (`search_notes`, `query_analytics`, `create_playlist`) theo 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Siêu Đồ Án Ngày 11/25: Máy Chủ Phát Phim/Nhạc Thích Ứng `HLS ABR` + Hỗ Trợ `HTTP 206 Range` Tua Tức Thì (Khóa 4) (Chuyển mã đa độ phân giải 720p/1080p, sinh bảng phát `.m3u8` và phát mượt trên cả máy tính lẫn điện thoại trong mạng LAN)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Worker `packages/omnipy_media/subtitle_indexer.py` sinh phụ đề và cho phép tìm từ khóa nhảy đúng mốc thời gian video
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Worker `packages/omnipy_media/subtitle_indexer.py` sinh phụ đề và cho phép tìm từ khóa nhảy đúng mốc thời gian video; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự động tạo phụ đề `.srt` cho video bài giảng/phim và đẩy lời thoại vào `omnipy_fastidx` đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 10/25: Trích Xuất Âm Thanh `FFmpeg` + Tạo Phụ Đề Tự Động `faster-whisper` & Đánh Chỉ Mục Tìm Kiếm Phim (Khóa 4)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động tạo phụ đề `.srt` cho video bài giảng/phim và đẩy lời thoại vào `omnipy_fastidx` để tìm câu nói nhảy thẳng đến giây tương ứng.
- Bài 2: Triển khai & kiểm chứng Worker `packages/omnipy_media/subtitle_indexer.py` sinh phụ đề và cho phép tìm từ khóa nhảy đúng mốc thời gian video
- Sản phẩm đầu ra kiểm chứng: Worker `packages/omnipy_media/subtitle_indexer.py` sinh phụ đề và cho phép tìm từ khóa nhảy đúng mốc thời gian video

**Tags:** #k8_data_quant_capstone #day42 #mega_capstone #faster_whisper #ffmpeg #media_search

---

## Day 43 — Siêu Đồ Án Ngày 11/25: Máy Chủ Phát Phim/Nhạc Thích Ứng `HLS ABR` + Hỗ Trợ `HTTP 206 Range` Tua Tức Thì (Khóa 4)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 2 (Ngày 7–13): Trợ Lý AI Cục Bộ (`Mini-LLM` GGUF + Hybrid RAG + `MCP`), Phụ Đề `Whisper` & Máy Chủ Streaming | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển mã đa độ phân giải 720p/1080p, sinh bảng phát `.m3u8` và phát mượt trên cả máy tính lẫn điện thoại trong mạng LAN.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (Siêu Đồ Án Ngày 7/25: Tích Hợp Mô Hình Ngôn Ngữ Lượng Tử Hóa (`GGUF`/`llama.cpp` Hoặc `vLLM`) Phục Vụ Streaming (Khóa 2)): Bọc động cơ suy luận AI cục bộ sau giao diện thống nhất hỗ trợ phát từng token qua SSE và tự giải ph; Day 40 (Siêu Đồ Án Ngày 8/25: Động Cơ `Hybrid RAG` Kết Hợp `omnipy_fastidx` (BM25 Rust) + Vector Embedding + Reranker (Khóa 2)): Tìm kiếm tài liệu chính xác cả từ khóa kỹ thuật lẫn ngữ nghĩa tiếng Việt, trích dẫn rõ nguồn và chốn; Day 41 (Siêu Đồ Án Ngày 9/25: Máy Chủ Công Cụ `MCP` (Model Context Protocol) Cho Trợ Lý AI Tra Cứu Kho & Điều Khiển App (Khóa 2)): Cung cấp các công cụ có kiểm soát quyền (`search_notes`, `query_analytics`, `create_playlist`) theo ; Day 42 (Siêu Đồ Án Ngày 10/25: Trích Xuất Âm Thanh `FFmpeg` + Tạo Phụ Đề Tự Động `faster-whisper` & Đánh Chỉ Mục Tìm Kiếm Phim (Khóa 4)): Tự động tạo phụ đề `.srt` cho video bài giảng/phim và đẩy lời thoại vào `omnipy_fastidx` để tìm câu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Siêu Đồ Án Ngày 12/25: Đồng Bộ Xem Chung (`Watch-Party`) Qua WebSocket & Gọi Thoại Nhóm `WebRTC` (`aiortc`) (Khóa 3+4) (Đồng bộ nút Play/Pause/Tua giữa nhiều người xem sai lệch dưới 200ms kèm kênh trò chuyện thời gian thực.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `packages/omnipy_media/hls_streamer.py` phát đồng thời nhiều luồng audio/video có nhớ chính xác vị trí đang xem
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `packages/omnipy_media/hls_streamer.py` phát đồng thời nhiều luồng audio/video có nhớ chính xác vị trí đang xem; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuyển mã đa độ phân giải 720p/1080p, sinh bảng phát `.m3u8` và phát mượt trên cả máy tính
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 11/25: Máy Chủ Phát Phim/Nhạc Thích Ứng `HLS ABR` + Hỗ Trợ `HTTP 206 Range` Tua Tức Thì (Khóa 4)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển mã đa độ phân giải 720p/1080p, sinh bảng phát `.m3u8` và phát mượt trên cả máy tính lẫn điện thoại trong mạng LAN.
- Bài 2: Triển khai & kiểm chứng Module `packages/omnipy_media/hls_streamer.py` phát đồng thời nhiều luồng audio/video có nhớ chính xác vị trí đang xem
- Sản phẩm đầu ra kiểm chứng: Module `packages/omnipy_media/hls_streamer.py` phát đồng thời nhiều luồng audio/video có nhớ chính xác vị trí đang xem

**Tags:** #k8_data_quant_capstone #day43 #mega_capstone #hls_streaming #http_range

---

## Day 44 — Siêu Đồ Án Ngày 12/25: Đồng Bộ Xem Chung (`Watch-Party`) Qua WebSocket & Gọi Thoại Nhóm `WebRTC` (`aiortc`) (Khóa 3+4)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 2 (Ngày 7–13): Trợ Lý AI Cục Bộ (`Mini-LLM` GGUF + Hybrid RAG + `MCP`), Phụ Đề `Whisper` & Máy Chủ Streaming | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đồng bộ nút Play/Pause/Tua giữa nhiều người xem sai lệch dưới 200ms kèm kênh trò chuyện thời gian thực.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Siêu Đồ Án Ngày 8/25: Động Cơ `Hybrid RAG` Kết Hợp `omnipy_fastidx` (BM25 Rust) + Vector Embedding + Reranker (Khóa 2)): Tìm kiếm tài liệu chính xác cả từ khóa kỹ thuật lẫn ngữ nghĩa tiếng Việt, trích dẫn rõ nguồn và chốn; Day 41 (Siêu Đồ Án Ngày 9/25: Máy Chủ Công Cụ `MCP` (Model Context Protocol) Cho Trợ Lý AI Tra Cứu Kho & Điều Khiển App (Khóa 2)): Cung cấp các công cụ có kiểm soát quyền (`search_notes`, `query_analytics`, `create_playlist`) theo ; Day 42 (Siêu Đồ Án Ngày 10/25: Trích Xuất Âm Thanh `FFmpeg` + Tạo Phụ Đề Tự Động `faster-whisper` & Đánh Chỉ Mục Tìm Kiếm Phim (Khóa 4)): Tự động tạo phụ đề `.srt` cho video bài giảng/phim và đẩy lời thoại vào `omnipy_fastidx` để tìm câu ; Day 43 (Siêu Đồ Án Ngày 11/25: Máy Chủ Phát Phim/Nhạc Thích Ứng `HLS ABR` + Hỗ Trợ `HTTP 206 Range` Tua Tức Thì (Khóa 4)): Chuyển mã đa độ phân giải 720p/1080p, sinh bảng phát `.m3u8` và phát mượt trên cả máy tính lẫn điện 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Siêu Đồ Án Ngày 13/25: Kiểm Thử Tích Hợp AI + Media (Tuần 2) & Đánh Giá Trả Lời RAG + Chất Lượng Phát (Đo độ trễ token đầu tiên (TTFT), độ chính xác truy hồi phụ đề video và độ ổn định phát luồng HLS liên tục.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `packages/omnipy_media/watch_party.py` kiểm chứng đồng bộ 3 trình khách cục bộ chạy mượt không lệch khung
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `packages/omnipy_media/watch_party.py` kiểm chứng đồng bộ 3 trình khách cục bộ chạy mượt không lệch khung; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đồng bộ nút Play/Pause/Tua giữa nhiều người xem sai lệch dưới 200ms kèm kênh trò chuyện th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 12/25: Đồng Bộ Xem Chung (`Watch-Party`) Qua WebSocket & Gọi Thoại Nhóm `WebRTC` (`aiortc`) (Khóa 3+4)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đồng bộ nút Play/Pause/Tua giữa nhiều người xem sai lệch dưới 200ms kèm kênh trò chuyện thời gian thực.
- Bài 2: Triển khai & kiểm chứng Module `packages/omnipy_media/watch_party.py` kiểm chứng đồng bộ 3 trình khách cục bộ chạy mượt không lệch khung
- Sản phẩm đầu ra kiểm chứng: Module `packages/omnipy_media/watch_party.py` kiểm chứng đồng bộ 3 trình khách cục bộ chạy mượt không lệch khung

**Tags:** #k8_data_quant_capstone #day44 #mega_capstone #watch_party #webrtc

---

## Day 45 — Siêu Đồ Án Ngày 13/25: Kiểm Thử Tích Hợp AI + Media (Tuần 2) & Đánh Giá Trả Lời RAG + Chất Lượng Phát
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 2 (Ngày 7–13): Trợ Lý AI Cục Bộ (`Mini-LLM` GGUF + Hybrid RAG + `MCP`), Phụ Đề `Whisper` & Máy Chủ Streaming | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo độ trễ token đầu tiên (TTFT), độ chính xác truy hồi phụ đề video và độ ổn định phát luồng HLS liên tục.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Siêu Đồ Án Ngày 9/25: Máy Chủ Công Cụ `MCP` (Model Context Protocol) Cho Trợ Lý AI Tra Cứu Kho & Điều Khiển App (Khóa 2)): Cung cấp các công cụ có kiểm soát quyền (`search_notes`, `query_analytics`, `create_playlist`) theo ; Day 42 (Siêu Đồ Án Ngày 10/25: Trích Xuất Âm Thanh `FFmpeg` + Tạo Phụ Đề Tự Động `faster-whisper` & Đánh Chỉ Mục Tìm Kiếm Phim (Khóa 4)): Tự động tạo phụ đề `.srt` cho video bài giảng/phim và đẩy lời thoại vào `omnipy_fastidx` để tìm câu ; Day 43 (Siêu Đồ Án Ngày 11/25: Máy Chủ Phát Phim/Nhạc Thích Ứng `HLS ABR` + Hỗ Trợ `HTTP 206 Range` Tua Tức Thì (Khóa 4)): Chuyển mã đa độ phân giải 720p/1080p, sinh bảng phát `.m3u8` và phát mượt trên cả máy tính lẫn điện ; Day 44 (Siêu Đồ Án Ngày 12/25: Đồng Bộ Xem Chung (`Watch-Party`) Qua WebSocket & Gọi Thoại Nhóm `WebRTC` (`aiortc`) (Khóa 3+4)): Đồng bộ nút Play/Pause/Tua giữa nhiều người xem sai lệch dưới 200ms kèm kênh trò chuyện thời gian th
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test `tests/test_week2_ai_media.py` kèm báo cáo độ trễ TTFT và độ ổn định streaming
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test `tests/test_week2_ai_media.py` kèm báo cáo độ trễ TTFT và độ ổn định streaming; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đo độ trễ token đầu tiên (TTFT), độ chính xác truy hồi phụ đề video và độ ổn định phát luồ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 13/25: Kiểm Thử Tích Hợp AI + Media (Tuần 2) & Đánh Giá Trả Lời RAG + Chất Lượng Phát
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo độ trễ token đầu tiên (TTFT), độ chính xác truy hồi phụ đề video và độ ổn định phát luồng HLS liên tục.
- Bài 2: Triển khai & kiểm chứng Bộ test `tests/test_week2_ai_media.py` kèm báo cáo độ trễ TTFT và độ ổn định streaming
- Sản phẩm đầu ra kiểm chứng: Bộ test `tests/test_week2_ai_media.py` kèm báo cáo độ trễ TTFT và độ ổn định streaming

**Tags:** #k8_data_quant_capstone #day45 #mega_capstone #llm_eval #media_test

---

## Day 46 — Siêu Đồ Án Ngày 14/25: Cổng API `FastAPI` Hoàn Chỉnh: Xác Thực `JWT`/`Argon2id` + Tùy Chọn Đăng Nhập Ví `SIWE` (Khóa 3+6)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 3 (Ngày 14–19): Backend Phân Tán (`FastAPI`+`Redis`+`Docker`), App Desktop `PySide6`, Mini-Game Ôn Tập & Tự Động Hóa | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hợp nhất toàn bộ dịch vụ AI, Media, Lakehouse và Tìm kiếm sau cổng API sạch có giới hạn tốc độ (Rate Limit Redis) và tài liệu OpenAPI.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Siêu Đồ Án Ngày 15/25: Hàng Đợi Tác Vụ Nền (`Celery`/Redis Hoặc `Dramatiq`) Chuyển Mã Video & Đánh Chỉ Mục Tự Động (Khóa 3) (Đẩy mọi công việc nặng (FFmpeg, Whisper, Embedding) ra worker nền có thanh tiến trình thời gian thực qua SSE và tự thử l)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `apps/omnipy_api/` đạt đầy đủ xác thực, phân quyền RBAC và kiểm thử bất đồng bộ bằng `httpx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `apps/omnipy_api/` đạt đầy đủ xác thực, phân quyền RBAC và kiểm thử bất đồng bộ bằng `httpx`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hợp nhất toàn bộ dịch vụ AI, Media, Lakehouse và Tìm kiếm sau cổng API sạch có giới hạn tố
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 14/25: Cổng API `FastAPI` Hoàn Chỉnh: Xác Thực `JWT`/`Argon2id` + Tùy Chọn Đăng Nhập Ví `SIWE` (Khóa 3+6)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hợp nhất toàn bộ dịch vụ AI, Media, Lakehouse và Tìm kiếm sau cổng API sạch có giới hạn tốc độ (Rate Limit Redis) và tài liệu OpenAPI.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `apps/omnipy_api/` đạt đầy đủ xác thực, phân quyền RBAC và kiểm thử bất đồng bộ bằng `httpx`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `apps/omnipy_api/` đạt đầy đủ xác thực, phân quyền RBAC và kiểm thử bất đồng bộ bằng `httpx`

**Tags:** #k8_data_quant_capstone #day46 #mega_capstone #fastapi #jwt_siwe

---

## Day 47 — Siêu Đồ Án Ngày 15/25: Hàng Đợi Tác Vụ Nền (`Celery`/Redis Hoặc `Dramatiq`) Chuyển Mã Video & Đánh Chỉ Mục Tự Động (Khóa 3)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 3 (Ngày 14–19): Backend Phân Tán (`FastAPI`+`Redis`+`Docker`), App Desktop `PySide6`, Mini-Game Ôn Tập & Tự Động Hóa | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đẩy mọi công việc nặng (FFmpeg, Whisper, Embedding) ra worker nền có thanh tiến trình thời gian thực qua SSE và tự thử lại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Siêu Đồ Án Ngày 14/25: Cổng API `FastAPI` Hoàn Chỉnh: Xác Thực `JWT`/`Argon2id` + Tùy Chọn Đăng Nhập Ví `SIWE` (Khóa 3+6)): Hợp nhất toàn bộ dịch vụ AI, Media, Lakehouse và Tìm kiếm sau cổng API sạch có giới hạn tốc độ (Rate
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Siêu Đồ Án Ngày 16/25: Ứng Dụng Desktop `PySide6` (Qt6): Phát Nhạc/Phim `libmpv` + Bảng Hỏi Đáp AI + Biểu Đồ Học (Khóa 4) (Dựng ứng dụng giao diện tối hiện đại 60fps gồm thư viện Model/View 50.000 mục, trình phát video/nhạc có EQ và cửa sổ trò)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Worker `apps/omnipy_worker/` xử lý hàng loạt tệp media mới nạp mà không làm chậm dù 1ms thời gian phản hồi API
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Worker `apps/omnipy_worker/` xử lý hàng loạt tệp media mới nạp mà không làm chậm dù 1ms thời gian phản hồi API; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đẩy mọi công việc nặng (FFmpeg, Whisper, Embedding) ra worker nền có thanh tiến trình thời
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 15/25: Hàng Đợi Tác Vụ Nền (`Celery`/Redis Hoặc `Dramatiq`) Chuyển Mã Video & Đánh Chỉ Mục Tự Động (Khóa 3)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đẩy mọi công việc nặng (FFmpeg, Whisper, Embedding) ra worker nền có thanh tiến trình thời gian thực qua SSE và tự thử lại.
- Bài 2: Triển khai & kiểm chứng Worker `apps/omnipy_worker/` xử lý hàng loạt tệp media mới nạp mà không làm chậm dù 1ms thời gian phản hồi API
- Sản phẩm đầu ra kiểm chứng: Worker `apps/omnipy_worker/` xử lý hàng loạt tệp media mới nạp mà không làm chậm dù 1ms thời gian phản hồi API

**Tags:** #k8_data_quant_capstone #day47 #mega_capstone #celery_redis #background_jobs

---

## Day 48 — Siêu Đồ Án Ngày 16/25: Ứng Dụng Desktop `PySide6` (Qt6): Phát Nhạc/Phim `libmpv` + Bảng Hỏi Đáp AI + Biểu Đồ Học (Khóa 4)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 3 (Ngày 14–19): Backend Phân Tán (`FastAPI`+`Redis`+`Docker`), App Desktop `PySide6`, Mini-Game Ôn Tập & Tự Động Hóa | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dựng ứng dụng giao diện tối hiện đại 60fps gồm thư viện Model/View 50.000 mục, trình phát video/nhạc có EQ và cửa sổ trò chuyện AI cục bộ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Siêu Đồ Án Ngày 14/25: Cổng API `FastAPI` Hoàn Chỉnh: Xác Thực `JWT`/`Argon2id` + Tùy Chọn Đăng Nhập Ví `SIWE` (Khóa 3+6)): Hợp nhất toàn bộ dịch vụ AI, Media, Lakehouse và Tìm kiếm sau cổng API sạch có giới hạn tốc độ (Rate; Day 47 (Siêu Đồ Án Ngày 15/25: Hàng Đợi Tác Vụ Nền (`Celery`/Redis Hoặc `Dramatiq`) Chuyển Mã Video & Đánh Chỉ Mục Tự Động (Khóa 3)): Đẩy mọi công việc nặng (FFmpeg, Whisper, Embedding) ra worker nền có thanh tiến trình thời gian thực
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Siêu Đồ Án Ngày 17/25: Mini-Game Ôn Tập Kiến Thức 2D (`Pygame-CE`) Sinh Câu Hỏi Tự Động Từ Kho Tri Thức (Khóa 5) (Biến việc ôn tập thành trò chơi hành động bắn đúng đáp án có hiệu ứng hạt, bảng điểm và lưu tiến độ về Lakehouse.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `apps/omnipy_desktop/` kết nối trực tiếp cổng API cục bộ với trải nghiệm mượt mà không treo luồng UI
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `apps/omnipy_desktop/` kết nối trực tiếp cổng API cục bộ với trải nghiệm mượt mà không treo luồng UI; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dựng ứng dụng giao diện tối hiện đại 60fps gồm thư viện Model/View 50.000 mục, trình phát
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 16/25: Ứng Dụng Desktop `PySide6` (Qt6): Phát Nhạc/Phim `libmpv` + Bảng Hỏi Đáp AI + Biểu Đồ Học (Khóa 4)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dựng ứng dụng giao diện tối hiện đại 60fps gồm thư viện Model/View 50.000 mục, trình phát video/nhạc có EQ và cửa sổ trò chuyện AI cục bộ.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `apps/omnipy_desktop/` kết nối trực tiếp cổng API cục bộ với trải nghiệm mượt mà không treo luồng UI
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `apps/omnipy_desktop/` kết nối trực tiếp cổng API cục bộ với trải nghiệm mượt mà không treo luồng UI

**Tags:** #k8_data_quant_capstone #day48 #mega_capstone #pyside6 #media_desktop_app

---

## Day 49 — Siêu Đồ Án Ngày 17/25: Mini-Game Ôn Tập Kiến Thức 2D (`Pygame-CE`) Sinh Câu Hỏi Tự Động Từ Kho Tri Thức (Khóa 5)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 3 (Ngày 14–19): Backend Phân Tán (`FastAPI`+`Redis`+`Docker`), App Desktop `PySide6`, Mini-Game Ôn Tập & Tự Động Hóa | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến việc ôn tập thành trò chơi hành động bắn đúng đáp án có hiệu ứng hạt, bảng điểm và lưu tiến độ về Lakehouse.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Siêu Đồ Án Ngày 14/25: Cổng API `FastAPI` Hoàn Chỉnh: Xác Thực `JWT`/`Argon2id` + Tùy Chọn Đăng Nhập Ví `SIWE` (Khóa 3+6)): Hợp nhất toàn bộ dịch vụ AI, Media, Lakehouse và Tìm kiếm sau cổng API sạch có giới hạn tốc độ (Rate; Day 47 (Siêu Đồ Án Ngày 15/25: Hàng Đợi Tác Vụ Nền (`Celery`/Redis Hoặc `Dramatiq`) Chuyển Mã Video & Đánh Chỉ Mục Tự Động (Khóa 3)): Đẩy mọi công việc nặng (FFmpeg, Whisper, Embedding) ra worker nền có thanh tiến trình thời gian thực; Day 48 (Siêu Đồ Án Ngày 16/25: Ứng Dụng Desktop `PySide6` (Qt6): Phát Nhạc/Phim `libmpv` + Bảng Hỏi Đáp AI + Biểu Đồ Học (Khóa 4)): Dựng ứng dụng giao diện tối hiện đại 60fps gồm thư viện Model/View 50.000 mục, trình phát video/nhạc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Siêu Đồ Án Ngày 18/25: Tích Hợp Kịch Bản Tự Động Hóa (`AutoFlowLang` / `Playwright`) & Báo Cáo Excel/PDF Định Kỳ (Khóa 7) (Cho phép người dùng viết quy tắc tự động gom tài liệu mới, tạo báo cáo tiến độ Excel/PDF và gửi tóm tắt qua Bot.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun trò chơi `apps/omnipy_arcade_quiz/` lấy dữ liệu thẻ học từ API và gửi kết quả chơi ngược lại hệ thống
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô-đun trò chơi `apps/omnipy_arcade_quiz/` lấy dữ liệu thẻ học từ API và gửi kết quả chơi ngược lại hệ thống; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biến việc ôn tập thành trò chơi hành động bắn đúng đáp án có hiệu ứng hạt, bảng điểm và lư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 17/25: Mini-Game Ôn Tập Kiến Thức 2D (`Pygame-CE`) Sinh Câu Hỏi Tự Động Từ Kho Tri Thức (Khóa 5)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến việc ôn tập thành trò chơi hành động bắn đúng đáp án có hiệu ứng hạt, bảng điểm và lưu tiến độ về Lakehouse.
- Bài 2: Triển khai & kiểm chứng Mô-đun trò chơi `apps/omnipy_arcade_quiz/` lấy dữ liệu thẻ học từ API và gửi kết quả chơi ngược lại hệ thống
- Sản phẩm đầu ra kiểm chứng: Mô-đun trò chơi `apps/omnipy_arcade_quiz/` lấy dữ liệu thẻ học từ API và gửi kết quả chơi ngược lại hệ thống

**Tags:** #k8_data_quant_capstone #day49 #mega_capstone #pygame_ce #gamification

---

## Day 50 — Siêu Đồ Án Ngày 18/25: Tích Hợp Kịch Bản Tự Động Hóa (`AutoFlowLang` / `Playwright`) & Báo Cáo Excel/PDF Định Kỳ (Khóa 7)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 3 (Ngày 14–19): Backend Phân Tán (`FastAPI`+`Redis`+`Docker`), App Desktop `PySide6`, Mini-Game Ôn Tập & Tự Động Hóa | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép người dùng viết quy tắc tự động gom tài liệu mới, tạo báo cáo tiến độ Excel/PDF và gửi tóm tắt qua Bot.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Siêu Đồ Án Ngày 14/25: Cổng API `FastAPI` Hoàn Chỉnh: Xác Thực `JWT`/`Argon2id` + Tùy Chọn Đăng Nhập Ví `SIWE` (Khóa 3+6)): Hợp nhất toàn bộ dịch vụ AI, Media, Lakehouse và Tìm kiếm sau cổng API sạch có giới hạn tốc độ (Rate; Day 47 (Siêu Đồ Án Ngày 15/25: Hàng Đợi Tác Vụ Nền (`Celery`/Redis Hoặc `Dramatiq`) Chuyển Mã Video & Đánh Chỉ Mục Tự Động (Khóa 3)): Đẩy mọi công việc nặng (FFmpeg, Whisper, Embedding) ra worker nền có thanh tiến trình thời gian thực; Day 48 (Siêu Đồ Án Ngày 16/25: Ứng Dụng Desktop `PySide6` (Qt6): Phát Nhạc/Phim `libmpv` + Bảng Hỏi Đáp AI + Biểu Đồ Học (Khóa 4)): Dựng ứng dụng giao diện tối hiện đại 60fps gồm thư viện Model/View 50.000 mục, trình phát video/nhạc; Day 49 (Siêu Đồ Án Ngày 17/25: Mini-Game Ôn Tập Kiến Thức 2D (`Pygame-CE`) Sinh Câu Hỏi Tự Động Từ Kho Tri Thức (Khóa 5)): Biến việc ôn tập thành trò chơi hành động bắn đúng đáp án có hiệu ứng hạt, bảng điểm và lưu tiến độ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Siêu Đồ Án Ngày 19/25: Bảng Phân Tích Chuyên Sâu Bằng `marimo` + Biểu Đồ `Plotly`/Bản Đồ `Folium` Từ Kho `DuckDB` (Khóa 7+8) (Trực quan hóa thời gian học, bản đồ kiến thức theo chủ đề, độ trễ hệ thống và chỉ số hiệu quả học tập hoàn toàn tương tá)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun `apps/omnipy_automation/` chạy theo lịch tự xuất báo cáo tuần PDF/Excel sạch đẹp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô-đun `apps/omnipy_automation/` chạy theo lịch tự xuất báo cáo tuần PDF/Excel sạch đẹp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cho phép người dùng viết quy tắc tự động gom tài liệu mới, tạo báo cáo tiến độ Excel/PDF v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 18/25: Tích Hợp Kịch Bản Tự Động Hóa (`AutoFlowLang` / `Playwright`) & Báo Cáo Excel/PDF Định Kỳ (Khóa 7)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người dùng viết quy tắc tự động gom tài liệu mới, tạo báo cáo tiến độ Excel/PDF và gửi tóm tắt qua Bot.
- Bài 2: Triển khai & kiểm chứng Mô-đun `apps/omnipy_automation/` chạy theo lịch tự xuất báo cáo tuần PDF/Excel sạch đẹp
- Sản phẩm đầu ra kiểm chứng: Mô-đun `apps/omnipy_automation/` chạy theo lịch tự xuất báo cáo tuần PDF/Excel sạch đẹp

**Tags:** #k8_data_quant_capstone #day50 #mega_capstone #automation #pdf_excel

---

## Day 51 — Siêu Đồ Án Ngày 19/25: Bảng Phân Tích Chuyên Sâu Bằng `marimo` + Biểu Đồ `Plotly`/Bản Đồ `Folium` Từ Kho `DuckDB` (Khóa 7+8)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 3 (Ngày 14–19): Backend Phân Tán (`FastAPI`+`Redis`+`Docker`), App Desktop `PySide6`, Mini-Game Ôn Tập & Tự Động Hóa | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Trực quan hóa thời gian học, bản đồ kiến thức theo chủ đề, độ trễ hệ thống và chỉ số hiệu quả học tập hoàn toàn tương tác.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Siêu Đồ Án Ngày 15/25: Hàng Đợi Tác Vụ Nền (`Celery`/Redis Hoặc `Dramatiq`) Chuyển Mã Video & Đánh Chỉ Mục Tự Động (Khóa 3)): Đẩy mọi công việc nặng (FFmpeg, Whisper, Embedding) ra worker nền có thanh tiến trình thời gian thực; Day 48 (Siêu Đồ Án Ngày 16/25: Ứng Dụng Desktop `PySide6` (Qt6): Phát Nhạc/Phim `libmpv` + Bảng Hỏi Đáp AI + Biểu Đồ Học (Khóa 4)): Dựng ứng dụng giao diện tối hiện đại 60fps gồm thư viện Model/View 50.000 mục, trình phát video/nhạc; Day 49 (Siêu Đồ Án Ngày 17/25: Mini-Game Ôn Tập Kiến Thức 2D (`Pygame-CE`) Sinh Câu Hỏi Tự Động Từ Kho Tri Thức (Khóa 5)): Biến việc ôn tập thành trò chơi hành động bắn đúng đáp án có hiệu ứng hạt, bảng điểm và lưu tiến độ ; Day 50 (Siêu Đồ Án Ngày 18/25: Tích Hợp Kịch Bản Tự Động Hóa (`AutoFlowLang` / `Playwright`) & Báo Cáo Excel/PDF Định Kỳ (Khóa 7)): Cho phép người dùng viết quy tắc tự động gom tài liệu mới, tạo báo cáo tiến độ Excel/PDF và gửi tóm 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng điều khiển `apps/omnipy_analytics_marimo.py` truy vấn thẳng bảng Iceberg/DuckDB và xuất báo cáo HTML
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng điều khiển `apps/omnipy_analytics_marimo.py` truy vấn thẳng bảng Iceberg/DuckDB và xuất báo cáo HTML; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Trực quan hóa thời gian học, bản đồ kiến thức theo chủ đề, độ trễ hệ thống và chỉ số hiệu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 19/25: Bảng Phân Tích Chuyên Sâu Bằng `marimo` + Biểu Đồ `Plotly`/Bản Đồ `Folium` Từ Kho `DuckDB` (Khóa 7+8)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trực quan hóa thời gian học, bản đồ kiến thức theo chủ đề, độ trễ hệ thống và chỉ số hiệu quả học tập hoàn toàn tương tác.
- Bài 2: Triển khai & kiểm chứng Bảng điều khiển `apps/omnipy_analytics_marimo.py` truy vấn thẳng bảng Iceberg/DuckDB và xuất báo cáo HTML
- Sản phẩm đầu ra kiểm chứng: Bảng điều khiển `apps/omnipy_analytics_marimo.py` truy vấn thẳng bảng Iceberg/DuckDB và xuất báo cáo HTML

**Tags:** #k8_data_quant_capstone #day51 #mega_capstone #marimo #plotly_duckdb

---

## Day 52 — Siêu Đồ Án Ngày 20/25: Quan Sát Toàn Hệ Thống (`OpenTelemetry`, Log Cấu Trúc JSON & Bảng Đo Chỉ Số `Prometheus`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 4 (Ngày 20–25): Kiểm Toán Bảo Mật Phòng Thủ, Tối Ưu Hiệu Năng, Đóng Gói `Docker`/Executable & Phát Hành Portfolio | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Truy vết từng yêu cầu đi từ Desktop → FastAPI → Rust Search → DuckDB → LLM để nhìn rõ từng mili-giây xử lý.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Siêu Đồ Án Ngày 21/25: Kiểm Toán Bảo Mật Phòng Thủ Toàn Diện (`OWASP`, `bandit`, `pip-audit`, Chống SSRF/Path Traversal) (Quét toàn bộ 6 gói trong monorepo, khóa chặt quyền tệp, xác minh kiểm tra chữ ký Ed25519 và bịt mọi điểm vào đầu vào lạ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cấu hình `deploy/observability/` thu thập đầy đủ trace, metrics CPU/RAM/VRAM và log cấu trúc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cấu hình `deploy/observability/` thu thập đầy đủ trace, metrics CPU/RAM/VRAM và log cấu trúc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Truy vết từng yêu cầu đi từ Desktop → FastAPI → Rust Search → DuckDB → LLM để nhìn rõ từng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 20/25: Quan Sát Toàn Hệ Thống (`OpenTelemetry`, Log Cấu Trúc JSON & Bảng Đo Chỉ Số `Prometheus`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truy vết từng yêu cầu đi từ Desktop → FastAPI → Rust Search → DuckDB → LLM để nhìn rõ từng mili-giây xử lý.
- Bài 2: Triển khai & kiểm chứng Cấu hình `deploy/observability/` thu thập đầy đủ trace, metrics CPU/RAM/VRAM và log cấu trúc
- Sản phẩm đầu ra kiểm chứng: Cấu hình `deploy/observability/` thu thập đầy đủ trace, metrics CPU/RAM/VRAM và log cấu trúc

**Tags:** #k8_data_quant_capstone #day52 #mega_capstone #opentelemetry #observability

---

## Day 53 — Siêu Đồ Án Ngày 21/25: Kiểm Toán Bảo Mật Phòng Thủ Toàn Diện (`OWASP`, `bandit`, `pip-audit`, Chống SSRF/Path Traversal)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 4 (Ngày 20–25): Kiểm Toán Bảo Mật Phòng Thủ, Tối Ưu Hiệu Năng, Đóng Gói `Docker`/Executable & Phát Hành Portfolio | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quét toàn bộ 6 gói trong monorepo, khóa chặt quyền tệp, xác minh kiểm tra chữ ký Ed25519 và bịt mọi điểm vào đầu vào lạ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Siêu Đồ Án Ngày 20/25: Quan Sát Toàn Hệ Thống (`OpenTelemetry`, Log Cấu Trúc JSON & Bảng Đo Chỉ Số `Prometheus`)): Truy vết từng yêu cầu đi từ Desktop → FastAPI → Rust Search → DuckDB → LLM để nhìn rõ từng mili-giây
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Siêu Đồ Án Ngày 22/25: Kiểm Thử Chịu Tải (`Locust`) & Diễn Tập Lỗi (`Chaos`: Ngắt Redis/Worker Đột Ngột) (Đo thông lượng thực tế dưới tải đồng thời, kiểm chứng hệ thống xuống cấp nhẹ nhàng (graceful degradation) không mất dữ l)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo `SECURITY_HARDENING_REPORT.md` đạt 0 lỗ hổng nghiêm trọng từ `bandit`/`pip-audit` và bộ test phòng thủ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo `SECURITY_HARDENING_REPORT.md` đạt 0 lỗ hổng nghiêm trọng từ `bandit`/`pip-audit` và bộ test phòng thủ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quét toàn bộ 6 gói trong monorepo, khóa chặt quyền tệp, xác minh kiểm tra chữ ký Ed25519 v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 21/25: Kiểm Toán Bảo Mật Phòng Thủ Toàn Diện (`OWASP`, `bandit`, `pip-audit`, Chống SSRF/Path Traversal)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quét toàn bộ 6 gói trong monorepo, khóa chặt quyền tệp, xác minh kiểm tra chữ ký Ed25519 và bịt mọi điểm vào đầu vào lạ.
- Bài 2: Triển khai & kiểm chứng Báo cáo `SECURITY_HARDENING_REPORT.md` đạt 0 lỗ hổng nghiêm trọng từ `bandit`/`pip-audit` và bộ test phòng thủ
- Sản phẩm đầu ra kiểm chứng: Báo cáo `SECURITY_HARDENING_REPORT.md` đạt 0 lỗ hổng nghiêm trọng từ `bandit`/`pip-audit` và bộ test phòng thủ

**Tags:** #k8_data_quant_capstone #day53 #mega_capstone #owasp_audit #security_hardening

---

## Day 54 — Siêu Đồ Án Ngày 22/25: Kiểm Thử Chịu Tải (`Locust`) & Diễn Tập Lỗi (`Chaos`: Ngắt Redis/Worker Đột Ngột)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 4 (Ngày 20–25): Kiểm Toán Bảo Mật Phòng Thủ, Tối Ưu Hiệu Năng, Đóng Gói `Docker`/Executable & Phát Hành Portfolio | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo thông lượng thực tế dưới tải đồng thời, kiểm chứng hệ thống xuống cấp nhẹ nhàng (graceful degradation) không mất dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Siêu Đồ Án Ngày 20/25: Quan Sát Toàn Hệ Thống (`OpenTelemetry`, Log Cấu Trúc JSON & Bảng Đo Chỉ Số `Prometheus`)): Truy vết từng yêu cầu đi từ Desktop → FastAPI → Rust Search → DuckDB → LLM để nhìn rõ từng mili-giây; Day 53 (Siêu Đồ Án Ngày 21/25: Kiểm Toán Bảo Mật Phòng Thủ Toàn Diện (`OWASP`, `bandit`, `pip-audit`, Chống SSRF/Path Traversal)): Quét toàn bộ 6 gói trong monorepo, khóa chặt quyền tệp, xác minh kiểm tra chữ ký Ed25519 và bịt mọi 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Siêu Đồ Án Ngày 23/25: Đóng Gói Đa Tầng `Docker Compose` Cho Backend & `PyInstaller`/`Nuitka` Cho App Desktop (Tạo image container gọn nhẹ chạy quyền non-root cho hạ tầng dịch vụ và bộ cài chạy 1 click cho ứng dụng desktop.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kịch bản `tests/locustfile.py` + báo cáo độ trễ p50/p95/p99 và kết quả diễn tập phục hồi sau tắt đột ngột
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kịch bản `tests/locustfile.py` + báo cáo độ trễ p50/p95/p99 và kết quả diễn tập phục hồi sau tắt đột ngột; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đo thông lượng thực tế dưới tải đồng thời, kiểm chứng hệ thống xuống cấp nhẹ nhàng (gracef
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 22/25: Kiểm Thử Chịu Tải (`Locust`) & Diễn Tập Lỗi (`Chaos`: Ngắt Redis/Worker Đột Ngột)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo thông lượng thực tế dưới tải đồng thời, kiểm chứng hệ thống xuống cấp nhẹ nhàng (graceful degradation) không mất dữ liệu.
- Bài 2: Triển khai & kiểm chứng Kịch bản `tests/locustfile.py` + báo cáo độ trễ p50/p95/p99 và kết quả diễn tập phục hồi sau tắt đột ngột
- Sản phẩm đầu ra kiểm chứng: Kịch bản `tests/locustfile.py` + báo cáo độ trễ p50/p95/p99 và kết quả diễn tập phục hồi sau tắt đột ngột

**Tags:** #k8_data_quant_capstone #day54 #mega_capstone #locust #chaos_testing

---

## Day 55 — Siêu Đồ Án Ngày 23/25: Đóng Gói Đa Tầng `Docker Compose` Cho Backend & `PyInstaller`/`Nuitka` Cho App Desktop
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 4 (Ngày 20–25): Kiểm Toán Bảo Mật Phòng Thủ, Tối Ưu Hiệu Năng, Đóng Gói `Docker`/Executable & Phát Hành Portfolio | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo image container gọn nhẹ chạy quyền non-root cho hạ tầng dịch vụ và bộ cài chạy 1 click cho ứng dụng desktop.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Siêu Đồ Án Ngày 20/25: Quan Sát Toàn Hệ Thống (`OpenTelemetry`, Log Cấu Trúc JSON & Bảng Đo Chỉ Số `Prometheus`)): Truy vết từng yêu cầu đi từ Desktop → FastAPI → Rust Search → DuckDB → LLM để nhìn rõ từng mili-giây; Day 53 (Siêu Đồ Án Ngày 21/25: Kiểm Toán Bảo Mật Phòng Thủ Toàn Diện (`OWASP`, `bandit`, `pip-audit`, Chống SSRF/Path Traversal)): Quét toàn bộ 6 gói trong monorepo, khóa chặt quyền tệp, xác minh kiểm tra chữ ký Ed25519 và bịt mọi ; Day 54 (Siêu Đồ Án Ngày 22/25: Kiểm Thử Chịu Tải (`Locust`) & Diễn Tập Lỗi (`Chaos`: Ngắt Redis/Worker Đột Ngột)): Đo thông lượng thực tế dưới tải đồng thời, kiểm chứng hệ thống xuống cấp nhẹ nhàng (graceful degrada
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Siêu Đồ Án Ngày 24/25: Kiểm Thử Toàn Luồng E2E Tự Động (`Playwright` + `pytest`) Trên Môi Trường Sạch (Chạy toàn bộ luồng từ khởi tạo tài khoản, nạp tài liệu/video, tìm kiếm Rust/RAG, phát HLS, xác minh Merkle đến xuất báo )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ triển khai `deploy/docker-compose.yml` + script `build_desktop_release.py` tạo gói phát hành sạch sẽ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ triển khai `deploy/docker-compose.yml` + script `build_desktop_release.py` tạo gói phát hành sạch sẽ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo image container gọn nhẹ chạy quyền non-root cho hạ tầng dịch vụ và bộ cài chạy 1 click
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 23/25: Đóng Gói Đa Tầng `Docker Compose` Cho Backend & `PyInstaller`/`Nuitka` Cho App Desktop
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo image container gọn nhẹ chạy quyền non-root cho hạ tầng dịch vụ và bộ cài chạy 1 click cho ứng dụng desktop.
- Bài 2: Triển khai & kiểm chứng Bộ triển khai `deploy/docker-compose.yml` + script `build_desktop_release.py` tạo gói phát hành sạch sẽ
- Sản phẩm đầu ra kiểm chứng: Bộ triển khai `deploy/docker-compose.yml` + script `build_desktop_release.py` tạo gói phát hành sạch sẽ

**Tags:** #k8_data_quant_capstone #day55 #mega_capstone #docker_compose #pyinstaller

---

## Day 56 — Siêu Đồ Án Ngày 24/25: Kiểm Thử Toàn Luồng E2E Tự Động (`Playwright` + `pytest`) Trên Môi Trường Sạch
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 4 (Ngày 20–25): Kiểm Toán Bảo Mật Phòng Thủ, Tối Ưu Hiệu Năng, Đóng Gói `Docker`/Executable & Phát Hành Portfolio | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy toàn bộ luồng từ khởi tạo tài khoản, nạp tài liệu/video, tìm kiếm Rust/RAG, phát HLS, xác minh Merkle đến xuất báo cáo.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Siêu Đồ Án Ngày 20/25: Quan Sát Toàn Hệ Thống (`OpenTelemetry`, Log Cấu Trúc JSON & Bảng Đo Chỉ Số `Prometheus`)): Truy vết từng yêu cầu đi từ Desktop → FastAPI → Rust Search → DuckDB → LLM để nhìn rõ từng mili-giây; Day 53 (Siêu Đồ Án Ngày 21/25: Kiểm Toán Bảo Mật Phòng Thủ Toàn Diện (`OWASP`, `bandit`, `pip-audit`, Chống SSRF/Path Traversal)): Quét toàn bộ 6 gói trong monorepo, khóa chặt quyền tệp, xác minh kiểm tra chữ ký Ed25519 và bịt mọi ; Day 54 (Siêu Đồ Án Ngày 22/25: Kiểm Thử Chịu Tải (`Locust`) & Diễn Tập Lỗi (`Chaos`: Ngắt Redis/Worker Đột Ngột)): Đo thông lượng thực tế dưới tải đồng thời, kiểm chứng hệ thống xuống cấp nhẹ nhàng (graceful degrada; Day 55 (Siêu Đồ Án Ngày 23/25: Đóng Gói Đa Tầng `Docker Compose` Cho Backend & `PyInstaller`/`Nuitka` Cho App Desktop): Tạo image container gọn nhẹ chạy quyền non-root cho hạ tầng dịch vụ và bộ cài chạy 1 click cho ứng d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Siêu Đồ Án Ngày 25/25: Tổng Kết Kiến Trúc, Viết Hồ Sơ Portfolio Kỹ Sư Toàn Năng & Định Hướng Chuyên Sâu Tiếp Theo (Hoàn thiện tài liệu README chuyên nghiệp, sơ đồ kiến trúc, video/ảnh demo và bản đồ nghề nghiệp chuyên sâu sau khi tốt n)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm thử chấp nhận `tests/test_full_e2e_acceptance.py` chạy xanh 100% không cần can thiệp thủ công
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm thử chấp nhận `tests/test_full_e2e_acceptance.py` chạy xanh 100% không cần can thiệp thủ công; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy toàn bộ luồng từ khởi tạo tài khoản, nạp tài liệu/video, tìm kiếm Rust/RAG, phát HLS,
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 24/25: Kiểm Thử Toàn Luồng E2E Tự Động (`Playwright` + `pytest`) Trên Môi Trường Sạch
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy toàn bộ luồng từ khởi tạo tài khoản, nạp tài liệu/video, tìm kiếm Rust/RAG, phát HLS, xác minh Merkle đến xuất báo cáo.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm thử chấp nhận `tests/test_full_e2e_acceptance.py` chạy xanh 100% không cần can thiệp thủ công
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm thử chấp nhận `tests/test_full_e2e_acceptance.py` chạy xanh 100% không cần can thiệp thủ công

**Tags:** #k8_data_quant_capstone #day56 #mega_capstone #e2e_acceptance #playwright

---

## Day 57 — Siêu Đồ Án Ngày 25/25: Tổng Kết Kiến Trúc, Viết Hồ Sơ Portfolio Kỹ Sư Toàn Năng & Định Hướng Chuyên Sâu Tiếp Theo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện | Chương: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học | Unit: Tuần 4 (Ngày 20–25): Kiểm Toán Bảo Mật Phòng Thủ, Tối Ưu Hiệu Năng, Đóng Gói `Docker`/Executable & Phát Hành Portfolio | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hoàn thiện tài liệu README chuyên nghiệp, sơ đồ kiến trúc, video/ảnh demo và bản đồ nghề nghiệp chuyên sâu sau khi tốt nghiệp 8 khóa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Siêu Đồ Án Ngày 21/25: Kiểm Toán Bảo Mật Phòng Thủ Toàn Diện (`OWASP`, `bandit`, `pip-audit`, Chống SSRF/Path Traversal)): Quét toàn bộ 6 gói trong monorepo, khóa chặt quyền tệp, xác minh kiểm tra chữ ký Ed25519 và bịt mọi ; Day 54 (Siêu Đồ Án Ngày 22/25: Kiểm Thử Chịu Tải (`Locust`) & Diễn Tập Lỗi (`Chaos`: Ngắt Redis/Worker Đột Ngột)): Đo thông lượng thực tế dưới tải đồng thời, kiểm chứng hệ thống xuống cấp nhẹ nhàng (graceful degrada; Day 55 (Siêu Đồ Án Ngày 23/25: Đóng Gói Đa Tầng `Docker Compose` Cho Backend & `PyInstaller`/`Nuitka` Cho App Desktop): Tạo image container gọn nhẹ chạy quyền non-root cho hạ tầng dịch vụ và bộ cài chạy 1 click cho ứng d; Day 56 (Siêu Đồ Án Ngày 24/25: Kiểm Thử Toàn Luồng E2E Tự Động (`Playwright` + `pytest`) Trên Môi Trường Sạch): Chạy toàn bộ luồng từ khởi tạo tài khoản, nạp tài liệu/video, tìm kiếm Rust/RAG, phát HLS, xác minh 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hồ sơ hoàn thiện `PORTFOLIO_SHOWCASE.md` + bản phát hành `OmniPy v1.0.0` sẵn sàng chứng minh năng lực thực chiến
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hồ sơ hoàn thiện `PORTFOLIO_SHOWCASE.md` + bản phát hành `OmniPy v1.0.0` sẵn sàng chứng minh năng lực thực chiến; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hoàn thiện tài liệu README chuyên nghiệp, sơ đồ kiến trúc, video/ảnh demo và bản đồ nghề n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Siêu Đồ Án Ngày 25/25: Tổng Kết Kiến Trúc, Viết Hồ Sơ Portfolio Kỹ Sư Toàn Năng & Định Hướng Chuyên Sâu Tiếp Theo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện tài liệu README chuyên nghiệp, sơ đồ kiến trúc, video/ảnh demo và bản đồ nghề nghiệp chuyên sâu sau khi tốt nghiệp 8 khóa.
- Bài 2: Triển khai & kiểm chứng Hồ sơ hoàn thiện `PORTFOLIO_SHOWCASE.md` + bản phát hành `OmniPy v1.0.0` sẵn sàng chứng minh năng lực thực chiến
- Sản phẩm đầu ra kiểm chứng: Hồ sơ hoàn thiện `PORTFOLIO_SHOWCASE.md` + bản phát hành `OmniPy v1.0.0` sẵn sàng chứng minh năng lực thực chiến

**Tags:** #k8_data_quant_capstone #day57 #mega_capstone #portfolio #graduation

---
