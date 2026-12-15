# Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày

> **Mã khóa:** `im5_ops_migration_erp_capstone` · **Tổng số ngày:** 40 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** im1_arch_setup_security_master, im2_script_java_frameworks, im3_workflow_forma_bis_logic, im4_ui_iframe_integration_qa
> **Mục tiêu:** Đỉnh cao kỹ thuật dành cho Tech Lead và Kiến trúc sư hệ thống NTT Data intra-mart: tối ưu hiệu năng `JVM`, `JDBC Connection Pool` và gỡ `Deadlock` trên bảng `imw_t_*` giờ cao điểm; đóng gói mô-đun `.imm` trên `eBuilder` kèm đường ống `CI/CD` và cụm `HA`; làm chủ chiến lược và công cụ di trú thực tế từ `WebPlatform Ver.7.2` lên `iAP Accel Platform 2025/2026` (kể cả đơn đang duyệt dở); trước khi hội tụ toàn bộ 5 khóa vào Đại Đồ Án 10 ngày xây dựng Hệ Thống Phê Duyệt Nhân Sự – Mua Sắm Đa Pháp Nhân.

> **Lưu ý môi trường / an toàn:** Thực hành trọn vẹn trên máy tính cá nhân RAM 8–16GB với Docker Compose (mô phỏng cụm HA 2 nút + PostgreSQL + k6 + Playwright).

# Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải

## Day 1 — Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mục) và tìm thủ phạm giữ tham chiếu gây rò rỉ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối (Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở quá nhiều kết nối gây)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ tham số khởi động `JVM` chuẩn sản xuất & kịch bản chụp chẩn đoán `im_jvm_gc_tuning_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ tham số khởi động `JVM` chuẩn sản xuất & kịch bản chụp chẩn đoán `im_jvm_gc_tuning_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm da
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mục) và tìm thủ phạm giữ tham chiếu gây rò rỉ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ tham số khởi động `JVM` chuẩn sản xuất & kịch bản chụp chẩn đoán `im_jvm_gc_tuning_pack`
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ tham số khởi động `JVM` chuẩn sản xuất & kịch bản chụp chẩn đoán `im_jvm_gc_tuning_pack`

**Tags:** #im5_ops_migration_erp_capstone #day1 #jvm_g1gc_tuning #heap_dump_analysis #resin_tomcat_memory

---

## Day 2 — Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở quá nhiều kết nối gây nghẽn khóa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM): Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mụ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath` (Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy vượt mốc hàng triệu )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình bể kết nối chuẩn & bộ cảnh báo cạn kiệt kết nối `jdbc_pool_guard_conf.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình bể kết nối chuẩn & bộ cảnh báo cạn kiệt kết nối `jdbc_pool_guard_conf.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở quá nhiều kết nối gây nghẽn khóa.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình bể kết nối chuẩn & bộ cảnh báo cạn kiệt kết nối `jdbc_pool_guard_conf.xml`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình bể kết nối chuẩn & bộ cảnh báo cạn kiệt kết nối `jdbc_pool_guard_conf.xml`

**Tags:** #im5_ops_migration_erp_capstone #day2 #jdbc_connection_pool #abandoned_conn_trace #pool_sizing_formula

---

## Day 3 — Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy vượt mốc hàng triệu bản ghi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM): Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mụ; Day 2 (Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối): Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở q
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung (Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng ghi nhận biến động để )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chỉ mục tối ưu hóa truy vấn phê duyệt & tổ chức `im_hot_tables_indexes.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chỉ mục tối ưu hóa truy vấn phê duyệt & tổ chức `im_hot_tables_indexes.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy vượt mốc hàng triệu bản ghi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chỉ mục tối ưu hóa truy vấn phê duyệt & tổ chức `im_hot_tables_indexes.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ chỉ mục tối ưu hóa truy vấn phê duyệt & tổ chức `im_hot_tables_indexes.sql`

**Tags:** #im5_ops_migration_erp_capstone #day3 #imw_index_tuning #explain_analyze_im #slow_query_remediation

---

## Day 4 — Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng ghi nhận biến động để xóa bỏ xung đột.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM): Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mụ; Day 2 (Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối): Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở q; Day 3 (Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`): Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3` (Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sang nút còn lại không)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực hành tái hiện và khử hoàn toàn `Deadlock` dưới tải 50 luồng `deadlock_free_budget_service`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực hành tái hiện và khử hoàn toàn `Deadlock` dưới tải 50 luồng `deadlock_free_budget_service`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng ghi nhận biến động để xóa bỏ xung đột.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực hành tái hiện và khử hoàn toàn `Deadlock` dưới tải 50 luồng `deadlock_free_budget_service`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực hành tái hiện và khử hoàn toàn `Deadlock` dưới tải 50 luồng `deadlock_free_budget_service`

**Tags:** #im5_ops_migration_erp_capstone #day4 #database_deadlock_fix #lock_acquisition_order #high_concurrency_im

---

## Day 5 — Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sang nút còn lại không mất tệp đính kèm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM): Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mụ; Day 2 (Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối): Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở q; Day 3 (Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`): Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy ; Day 4 (Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung): Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng gh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout` (Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kết nối mạng chậm.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ & cấu hình cụm 2 nút máy chủ ứng dụng chịu lỗi `im_ha_cluster_compose.yml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ & cấu hình cụm 2 nút máy chủ ứng dụng chịu lỗi `im_ha_cluster_compose.yml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sang nút còn lại không mất tệp đính kèm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ & cấu hình cụm 2 nút máy chủ ứng dụng chịu lỗi `im_ha_cluster_compose.yml`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ & cấu hình cụm 2 nút máy chủ ứng dụng chịu lỗi `im_ha_cluster_compose.yml`

**Tags:** #im5_ops_migration_erp_capstone #day5 #multi_node_cluster_im #shared_public_storage #sticky_session_lb

---

## Day 6 — Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kết nối mạng chậm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối): Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở q; Day 3 (Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`): Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy ; Day 4 (Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung): Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng gh; Day 5 (Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`): Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút (Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn cảnh báo sớm trước kh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình máy chủ đảo ngược tối ưu cho cổng `intra-mart` `nginx_intramart_prod.conf`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình máy chủ đảo ngược tối ưu cho cổng `intra-mart` `nginx_intramart_prod.conf`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kết nối mạng chậm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình máy chủ đảo ngược tối ưu cho cổng `intra-mart` `nginx_intramart_prod.conf`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình máy chủ đảo ngược tối ưu cho cổng `intra-mart` `nginx_intramart_prod.conf`

**Tags:** #im5_ops_migration_erp_capstone #day6 #nginx_reverse_proxy #static_asset_caching #keepalive_timeout_im

---

## Day 7 — Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn cảnh báo sớm trước khi sập dịch vụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`): Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy ; Day 4 (Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung): Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng gh; Day 5 (Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`): Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sa; Day 6 (Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`): Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ (Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng mà vẫn cho phép kiểm toán )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ bảng điều khiển giám sát sức khỏe cụm máy chủ `im_grafana_observability_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ bảng điều khiển giám sát sức khỏe cụm máy chủ `im_grafana_observability_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn cảnh báo sớm trước khi sập dịch vụ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ bảng điều khiển giám sát sức khỏe cụm máy chủ `im_grafana_observability_pack`
- Sản phẩm đầu ra tự kiểm chứng: Bộ bảng điều khiển giám sát sức khỏe cụm máy chủ `im_grafana_observability_pack`

**Tags:** #im5_ops_migration_erp_capstone #day7 #jmx_prometheus_im #centralized_cluster_logs #proactive_sla_alerts

---

## Day 8 — Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng mà vẫn cho phép kiểm toán tra cứu khi cần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung): Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng gh; Day 5 (Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`): Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sa; Day 6 (Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`): Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kế; Day 7 (Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút): Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Gỡ Bẫy Đứng Hình Máy Chủ (`Server Hang`): Đọc `Thread Dump` (`jstack`) Phát Hiện Luồng Bị Treo Do Gọi Mạng Không `Timeout` Hoặc Vòng Lặp Vô Tận (Thực hành chụp 3 bản ảnh luồng cách nhau 5 giây để chỉ đích danh dòng mã Java hoặc tệp kịch bản SSJS đang làm nghẽn toàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tác vụ lưu trữ hồ sơ cũ tuân thủ thời hạn bảo quản chứng từ 2025–2026 `matter_archiver_job`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tác vụ lưu trữ hồ sơ cũ tuân thủ thời hạn bảo quản chứng từ 2025–2026 `matter_archiver_job`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng mà vẫn cho phép kiểm toán tra cứu khi cần.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tác vụ lưu trữ hồ sơ cũ tuân thủ thời hạn bảo quản chứng từ 2025–2026 `matter_archiver_job`
- Sản phẩm đầu ra tự kiểm chứng: Tác vụ lưu trữ hồ sơ cũ tuân thủ thời hạn bảo quản chứng từ 2025–2026 `matter_archiver_job`

**Tags:** #im5_ops_migration_erp_capstone #day8 #matter_data_archiving #storage_housekeeping #db_partition_retention

---

## Day 9 — Gỡ Bẫy Đứng Hình Máy Chủ (`Server Hang`): Đọc `Thread Dump` (`jstack`) Phát Hiện Luồng Bị Treo Do Gọi Mạng Không `Timeout` Hoặc Vòng Lặp Vô Tận
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thực hành chụp 3 bản ảnh luồng cách nhau 5 giây để chỉ đích danh dòng mã Java hoặc tệp kịch bản SSJS đang làm nghẽn toàn bộ bể luồng HTTP.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 5 (Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`): Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sa; Day 6 (Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`): Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kế; Day 7 (Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút): Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn c; Day 8 (Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ): Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng mà vẫn
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ phân tích nhanh ảnh chụp luồng máy chủ `im_threaddump_triage.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ phân tích nhanh ảnh chụp luồng máy chủ `im_threaddump_triage.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thực hành chụp 3 bản ảnh luồng cách nhau 5 giây để chỉ đích danh dòng mã Java hoặc tệp kịch bản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Đứng Hình Máy Chủ (`Server Hang`): Đọc `Thread Dump` (`jstack`) Phát Hiện Luồng Bị Treo Do Gọi Mạng Không `Timeout` Hoặc Vòng Lặp Vô Tận
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực hành chụp 3 bản ảnh luồng cách nhau 5 giây để chỉ đích danh dòng mã Java hoặc tệp kịch bản SSJS đang làm nghẽn toàn bộ bể luồng HTTP.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ phân tích nhanh ảnh chụp luồng máy chủ `im_threaddump_triage.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ phân tích nhanh ảnh chụp luồng máy chủ `im_threaddump_triage.py`

**Tags:** #im5_ops_migration_erp_capstone #day9 #jstack_thread_dump #hung_thread_detection #socket_timeout_guard

---

## Day 10 — Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi đối với các tệp xuất XML/JSON từ công cụ kéo thả.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng (Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống hệt các mô-đun chính )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung kho mã nguồn chuẩn doanh nghiệp kèm quy tắc kiểm tra tự động `im_enterprise_git_skeleton`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung kho mã nguồn chuẩn doanh nghiệp kèm quy tắc kiểm tra tự động `im_enterprise_git_skeleton`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt tha
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi đối với các tệp xuất XML/JSON từ công cụ kéo thả.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung kho mã nguồn chuẩn doanh nghiệp kèm quy tắc kiểm tra tự động `im_enterprise_git_skeleton`
- Sản phẩm đầu ra tự kiểm chứng: Khung kho mã nguồn chuẩn doanh nghiệp kèm quy tắc kiểm tra tự động `im_enterprise_git_skeleton`

**Tags:** #im5_ops_migration_erp_capstone #day10 #git_structure_intramart #ebuilder_gitignore #lowcode_xml_diff

---

## Day 11 — Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống hệt các mô-đun chính hãng của NTT Data.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL): Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn (Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an toàn lên mọi môi tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình đóng gói tự động mô-đun `.imm` bằng dòng lệnh `maven_imm_packager`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình đóng gói tự động mô-đun `.imm` bằng dòng lệnh `maven_imm_packager`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống hệt các mô-đun chính hãng của NTT Data.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình đóng gói tự động mô-đun `.imm` bằng dòng lệnh `maven_imm_packager`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình đóng gói tự động mô-đun `.imm` bằng dòng lệnh `maven_imm_packager`

**Tags:** #im5_ops_migration_erp_capstone #day11 #imm_custom_module #module_xml_descriptor #juggling_assembly

---

## Day 12 — Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an toàn lên mọi môi trường.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL): Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi; Day 11 (Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng): Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn (Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng cũ và mới cùng chạy )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung nạp cấu hình ngoài và che giấu thông tin nhạy cảm `im_external_secrets_conf`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung nạp cấu hình ngoài và che giấu thông tin nhạy cảm `im_external_secrets_conf`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an toàn lên mọi môi trường.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung nạp cấu hình ngoài và che giấu thông tin nhạy cảm `im_external_secrets_conf`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung nạp cấu hình ngoài và che giấu thông tin nhạy cảm `im_external_secrets_conf`

**Tags:** #im5_ops_migration_erp_capstone #day12 #externalized_im_config #secret_management_im #immutable_war_artifact

---

## Day 13 — Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng cũ và mới cùng chạy an toàn trong lúc chuyển giao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL): Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi; Day 11 (Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng): Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống h; Day 12 (Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn): Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6` (Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạm tới môi trường Sta)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chuỗi kịch bản nâng cấp CSDL tự động có kiểm chứng `im_flyway_schema_pipeline`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chuỗi kịch bản nâng cấp CSDL tự động có kiểm chứng `im_flyway_schema_pipeline`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng cũ và mới cùng chạy an toàn trong lúc chuyển giao.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chuỗi kịch bản nâng cấp CSDL tự động có kiểm chứng `im_flyway_schema_pipeline`
- Sản phẩm đầu ra tự kiểm chứng: Chuỗi kịch bản nâng cấp CSDL tự động có kiểm chứng `im_flyway_schema_pipeline`

**Tags:** #im5_ops_migration_erp_capstone #day13 #flyway_db_migration #expand_contract_ddl #zero_downtime_schema

---

## Day 14 — Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạm tới môi trường Staging.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 10 (Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL): Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi; Day 11 (Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng): Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống h; Day 12 (Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn): Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an; Day 13 (Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn): Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá (Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi động làm nóng máy chủ (`Warm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống kiểm định & đóng gói tự động kèm kịch bản chịu tải `im_cicd_k6_pipeline.yml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống kiểm định & đóng gói tự động kèm kịch bản chịu tải `im_cicd_k6_pipeline.yml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạm tới môi trường Staging.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống kiểm định & đóng gói tự động kèm kịch bản chịu tải `im_cicd_k6_pipeline.yml`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống kiểm định & đóng gói tự động kèm kịch bản chịu tải `im_cicd_k6_pipeline.yml`

**Tags:** #im5_ops_migration_erp_capstone #day14 #intramart_cicd #k6_workflow_benchmark #automated_release_gate

---

## Day 15 — Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi động làm nóng máy chủ (`Warm-up`) sau triển khai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng): Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống h; Day 12 (Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn): Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an; Day 13 (Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn): Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng ; Day 14 (Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`): Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tối Ưu `JVM/JDBC/Deadlock`, Cụm `HA`, Đóng Gói `.imm` & Đường Ống `CI/CD` Chịu Tải (Tổng hợp trọn vẹn năng lực vận hành hiệu năng cao và tự động hóa phát hành cho nền tảng intra-mart cấp tập đoàn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ kiểm toán xung đột thư viện trong gói `.war` `war_jar_conflict_scanner.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ kiểm toán xung đột thư viện trong gói `.war` `war_jar_conflict_scanner.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi độn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi động làm nóng máy chủ (`Warm-up`) sau triển khai.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ kiểm toán xung đột thư viện trong gói `.war` `war_jar_conflict_scanner.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ kiểm toán xung đột thư viện trong gói `.war` `war_jar_conflict_scanner.py`

**Tags:** #im5_ops_migration_erp_capstone #day15 #jar_hell_scanner #jsp_cache_cleanup #warmup_healthcheck

---

## Day 16 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tối Ưu `JVM/JDBC/Deadlock`, Cụm `HA`, Đóng Gói `.imm` & Đường Ống `CI/CD` Chịu Tải
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp trọn vẹn năng lực vận hành hiệu năng cao và tự động hóa phát hành cho nền tảng intra-mart cấp tập đoàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn): Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an; Day 13 (Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn): Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng ; Day 14 (Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`): Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạ; Day 15 (Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá): Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi động làm
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ tiêu chuẩn vận hành và phát hành sản xuất `ch01_production_ops_handbook.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ tiêu chuẩn vận hành và phát hành sản xuất `ch01_production_ops_handbook.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp trọn vẹn năng lực vận hành hiệu năng cao và tự động hóa phát hành cho nền tảng intra-m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tối Ưu `JVM/JDBC/Deadlock`, Cụm `HA`, Đóng Gói `.imm` & Đường Ống `CI/CD` Chịu Tải
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp trọn vẹn năng lực vận hành hiệu năng cao và tự động hóa phát hành cho nền tảng intra-mart cấp tập đoàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ tiêu chuẩn vận hành và phát hành sản xuất `ch01_production_ops_handbook.md`
- Sản phẩm đầu ra tự kiểm chứng: Bộ tiêu chuẩn vận hành và phát hành sản xuất `ch01_production_ops_handbook.md`

**Tags:** #im5_ops_migration_erp_capstone #day16 #review #jvm_deadlock_tuning #imm_packaging #cicd_ha_cluster

---

# Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026`

## Day 17 — Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương thích ngay và phần phải chuyển đổi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế (Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phân hệ 7.2 chưa kịp ch)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ quét kiểm kê mã nguồn & API cũ `v72_migration_assessor.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ quét kiểm kê mã nguồn & API cũ `v72_migration_assessor.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương thích ngay và phần phải chuyển đổi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ quét kiểm kê mã nguồn & API cũ `v72_migration_assessor.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ quét kiểm kê mã nguồn & API cũ `v72_migration_assessor.py`

**Tags:** #im5_ops_migration_erp_capstone #day17 #v72_code_inventory #deprecated_api_scan #migration_effort_sizing

---

## Day 18 — Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phân hệ 7.2 chưa kịp chuyển đổi trong giai đoạn quá độ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 17 (Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh): Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền (Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp số lượng quyền trên )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản thiết kế kiến trúc đồng vận hành hai thế hệ `v72_iap_coexistence_arch.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản thiết kế kiến trúc đồng vận hành hai thế hệ `v72_iap_coexistence_arch.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt cá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phân hệ 7.2 chưa kịp chuyển đổi trong giai đoạn quá độ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản thiết kế kiến trúc đồng vận hành hai thế hệ `v72_iap_coexistence_arch.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản thiết kế kiến trúc đồng vận hành hai thế hệ `v72_iap_coexistence_arch.md`

**Tags:** #im5_ops_migration_erp_capstone #day18 #phased_migration_im #sso_bridge_v72_iap #cutover_risk_matrix

---

## Day 19 — Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp số lượng quyền trên từng tài khoản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 17 (Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh): Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương; Day 18 (Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế): Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phâ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng (Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi tới bước 3/5 tiếp tụ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản chuyển đổi và đối soát dữ liệu gốc 7.2 → iAP `master_security_migrator.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản chuyển đổi và đối soát dữ liệu gốc 7.2 → iAP `master_security_migrator.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp số lượng quyền trên từng tài khoản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản chuyển đổi và đối soát dữ liệu gốc 7.2 → iAP `master_security_migrator.py`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản chuyển đổi và đối soát dữ liệu gốc 7.2 → iAP `master_security_migrator.py`

**Tags:** #im5_ops_migration_erp_capstone #day19 #master_v72_to_iap #security_acl_migration #row_count_checksum

---

## Day 20 — Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi tới bước 3/5 tiếp tục duyệt mượt trên iAP mới.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 17 (Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh): Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương; Day 18 (Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế): Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phâ; Day 19 (Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền): Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP (Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp phiên bản ứng dụng với đổi )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống chuyển đổi hồ sơ duyệt dở dang và lịch sử `workflow_matter_migrator.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống chuyển đổi hồ sơ duyệt dở dang và lịch sử `workflow_matter_migrator.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đan
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi tới bước 3/5 tiếp tục duyệt mượt trên iAP mới.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống chuyển đổi hồ sơ duyệt dở dang và lịch sử `workflow_matter_migrator.sql`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống chuyển đổi hồ sơ duyệt dở dang và lịch sử `workflow_matter_migrator.sql`

**Tags:** #im5_ops_migration_erp_capstone #day20 #inflight_matter_mig #completed_matter_etl #storage_attachment_move

---

## Day 21 — Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp phiên bản ứng dụng với đổi hệ quản trị CSDL.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 17 (Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh): Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương; Day 18 (Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế): Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phâ; Day 19 (Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền): Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp ; Day 20 (Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng): Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Chuyển Đổi Các `Workflow Plugin` Tùy Chỉnh & Tác Vụ Ngầm `Batch / Jobnet` Từ API `Ver.7.2` Sang Chuẩn Giao Diện Mới Của `iAP Accel Platform` (Ánh xạ trọn vẹn các lớp xử lý sự kiện nút duyệt và lịch chạy đêm sang gói giao diện mới có kiểm thử đối chiếu kết quả th)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ công cụ kiểm tra độ dài cột đa byte & đồng bộ `Sequence` `db_engine_mig_validator.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ công cụ kiểm tra độ dài cột đa byte & đồng bộ `Sequence` `db_engine_mig_validator.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp phiên bản ứng dụng với đổi hệ quản trị CSDL.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ công cụ kiểm tra độ dài cột đa byte & đồng bộ `Sequence` `db_engine_mig_validator.py`
- Sản phẩm đầu ra tự kiểm chứng: Bộ công cụ kiểm tra độ dài cột đa byte & đồng bộ `Sequence` `db_engine_mig_validator.py`

**Tags:** #im5_ops_migration_erp_capstone #day21 #sequence_sync_migration #oracle_to_postgres_im #multibyte_column_check

---

## Day 22 — Chuyển Đổi Các `Workflow Plugin` Tùy Chỉnh & Tác Vụ Ngầm `Batch / Jobnet` Từ API `Ver.7.2` Sang Chuẩn Giao Diện Mới Của `iAP Accel Platform`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ánh xạ trọn vẹn các lớp xử lý sự kiện nút duyệt và lịch chạy đêm sang gói giao diện mới có kiểm thử đối chiếu kết quả thực thi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 18 (Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế): Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phâ; Day 19 (Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền): Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp ; Day 20 (Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng): Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi ; Day 21 (Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP): Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp phiên b
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ mẫu chuyển đổi `ActionProcess` & `JobScheduler` sang `iAP` `plugin_job_iap_port_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ mẫu chuyển đổi `ActionProcess` & `JobScheduler` sang `iAP` `plugin_job_iap_port_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ánh xạ trọn vẹn các lớp xử lý sự kiện nút duyệt và lịch chạy đêm sang gói giao diện mới có kiểm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyển Đổi Các `Workflow Plugin` Tùy Chỉnh & Tác Vụ Ngầm `Batch / Jobnet` Từ API `Ver.7.2` Sang Chuẩn Giao Diện Mới Của `iAP Accel Platform`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ánh xạ trọn vẹn các lớp xử lý sự kiện nút duyệt và lịch chạy đêm sang gói giao diện mới có kiểm thử đối chiếu kết quả thực thi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ mẫu chuyển đổi `ActionProcess` & `JobScheduler` sang `iAP` `plugin_job_iap_port_pack`
- Sản phẩm đầu ra tự kiểm chứng: Bộ mẫu chuyển đổi `ActionProcess` & `JobScheduler` sang `iAP` `plugin_job_iap_port_pack`

**Tags:** #im5_ops_migration_erp_capstone #day22 #wf_plugin_v72_to_iap #batch_job_porting #api_signature_mapping

---

## Day 23 — Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JSSP nhanh chóng không đổi hành vi nghiệp vụ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới (Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn khả năng mở xem lại )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ hỗ trợ nâng cấp cú pháp & API kịch bản `jssp_v72_to_iap_upgrader.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ hỗ trợ nâng cấp cú pháp & API kịch bản `jssp_v72_to_iap_upgrader.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm tra
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JSSP nhanh chóng không đổi hành vi nghiệp vụ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ hỗ trợ nâng cấp cú pháp & API kịch bản `jssp_v72_to_iap_upgrader.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ hỗ trợ nâng cấp cú pháp & API kịch bản `jssp_v72_to_iap_upgrader.py`

**Tags:** #im5_ops_migration_erp_capstone #day23 #jssp_api_migration #compatibility_adapter #automated_script_refactor

---

## Day 24 — Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn khả năng mở xem lại mọi chứng từ 5 năm trước.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa): Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JS
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra (Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP trên cùng tập dữ liệ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình & kịch bản ánh xạ dữ liệu biểu mẫu `formatcreator_to_forma_etl`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình & kịch bản ánh xạ dữ liệu biểu mẫu `formatcreator_to_forma_etl`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn khả năng mở xem lại mọi chứng từ 5 năm trước.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình & kịch bản ánh xạ dữ liệu biểu mẫu `formatcreator_to_forma_etl`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình & kịch bản ánh xạ dữ liệu biểu mẫu `formatcreator_to_forma_etl`

**Tags:** #im5_ops_migration_erp_capstone #day24 #formatcreator_migration #historical_form_view #forma_table_mapping

---

## Day 25 — Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP trên cùng tập dữ liệu kiểm thử.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa): Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JS; Day 24 (Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới): Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP` (Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP Staging và ký biên bả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung kiểm thử đối chiếu song song hai phiên bản `shadow_diff_verifier.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung kiểm thử đối chiếu song song hai phiên bản `shadow_diff_verifier.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP trên cùng tập dữ liệu kiểm thử.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung kiểm thử đối chiếu song song hai phiên bản `shadow_diff_verifier.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung kiểm thử đối chiếu song song hai phiên bản `shadow_diff_verifier.java`

**Tags:** #im5_ops_migration_erp_capstone #day25 #sastruts_modernization #sql_asset_reuse #shadow_response_diff

---

## Day 26 — Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP Staging và ký biên bản nghiệm thu từng mảng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa): Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JS; Day 24 (Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới): Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn ; Day 25 (Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra): Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage` (Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh năng lực ứng phó sự)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản nghiệm thu song song & hướng dẫn chuyển đổi nhanh `parallel_uat_signoff_kit.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản nghiệm thu song song & hướng dẫn chuyển đổi nhanh `parallel_uat_signoff_kit.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP Staging và ký biên bản nghiệm thu từng mảng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản nghiệm thu song song & hướng dẫn chuyển đổi nhanh `parallel_uat_signoff_kit.md`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản nghiệm thu song song & hướng dẫn chuyển đổi nhanh `parallel_uat_signoff_kit.md`

**Tags:** #im5_ops_migration_erp_capstone #day26 #parallel_run_uat #user_transition_guide #department_signoff

---

## Day 27 — Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh năng lực ứng phó sự cố.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa): Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JS; Day 24 (Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới): Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn ; Day 25 (Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra): Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP ; Day 26 (Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`): Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP S
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`) (Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai toàn công ty làm việc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biên bản & kịch bản tự động khôi phục thảm họa `iap_dr_restore_drill.sh`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biên bản & kịch bản tự động khôi phục thảm họa `iap_dr_restore_drill.sh`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh năng lực ứng phó sự cố.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biên bản & kịch bản tự động khôi phục thảm họa `iap_dr_restore_drill.sh`
- Sản phẩm đầu ra tự kiểm chứng: Biên bản & kịch bản tự động khôi phục thảm họa `iap_dr_restore_drill.sh`

**Tags:** #im5_ops_migration_erp_capstone #day27 #disaster_recovery_im #rpo_rto_verification #full_cluster_restore

---

## Day 28 — Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai toàn công ty làm việc bình thường 100%.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới): Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn ; Day 25 (Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra): Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP ; Day 26 (Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`): Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP S; Day 27 (Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`): Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên (Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng màn hình xem hồ sơ tương ứ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản điều hành đêm Cutover & bộ truy vấn đối soát tức thì `iap_cutover_rehearsal_kit`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản điều hành đêm Cutover & bộ truy vấn đối soát tức thì `iap_cutover_rehearsal_kit`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai toàn công ty làm việc bình thường 100%.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản điều hành đêm Cutover & bộ truy vấn đối soát tức thì `iap_cutover_rehearsal_kit`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản điều hành đêm Cutover & bộ truy vấn đối soát tức thì `iap_cutover_rehearsal_kit`

**Tags:** #im5_ops_migration_erp_capstone #day28 #cutover_minute_plan #go_nogo_criteria #safe_rollback_drill

---

## Day 29 — Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng màn hình xem hồ sơ tương ứng trên iAP.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra): Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP ; Day 26 (Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`): Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP S; Day 27 (Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`): Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh; Day 28 (Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)): Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Toàn Bộ Quy Trình Đánh Giá, Chuyển Đổi Dữ Liệu – Mã Nguồn & Diễn Tập `Cutover` `Ver.7.2` → `iAP` (Hoàn thiện cẩm nang nâng cấp hệ thống intra-mart thực chiến trước khi bước vào Đại Đồ Án Tốt Nghiệp 10 ngày.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ lọc chuyển hướng đường dẫn di sản không gãy liên kết `legacy_url_redirect_filter.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ lọc chuyển hướng đường dẫn di sản không gãy liên kết `legacy_url_redirect_filter.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng màn hình xem hồ sơ tương ứng trên iAP.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ lọc chuyển hướng đường dẫn di sản không gãy liên kết `legacy_url_redirect_filter.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ lọc chuyển hướng đường dẫn di sản không gãy liên kết `legacy_url_redirect_filter.java`

**Tags:** #im5_ops_migration_erp_capstone #day29 #legacy_mail_link_fix #day1_hypercare_ops #post_migration_audit

---

## Day 30 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Toàn Bộ Quy Trình Đánh Giá, Chuyển Đổi Dữ Liệu – Mã Nguồn & Diễn Tập `Cutover` `Ver.7.2` → `iAP`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện cẩm nang nâng cấp hệ thống intra-mart thực chiến trước khi bước vào Đại Đồ Án Tốt Nghiệp 10 ngày.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`): Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP S; Day 27 (Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`): Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh; Day 28 (Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)): Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai t; Day 29 (Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên): Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng màn hì
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cẩm nang kỹ thuật di trú toàn diện `Ver.7.2` lên `iAP` `ch02_v72_iap_migration_playbook.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cẩm nang kỹ thuật di trú toàn diện `Ver.7.2` lên `iAP` `ch02_v72_iap_migration_playbook.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện cẩm nang nâng cấp hệ thống intra-mart thực chiến trước khi bước vào Đại Đồ Án Tốt Ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Toàn Bộ Quy Trình Đánh Giá, Chuyển Đổi Dữ Liệu – Mã Nguồn & Diễn Tập `Cutover` `Ver.7.2` → `iAP`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện cẩm nang nâng cấp hệ thống intra-mart thực chiến trước khi bước vào Đại Đồ Án Tốt Nghiệp 10 ngày.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cẩm nang kỹ thuật di trú toàn diện `Ver.7.2` lên `iAP` `ch02_v72_iap_migration_playbook.md`
- Sản phẩm đầu ra tự kiểm chứng: Cẩm nang kỹ thuật di trú toàn diện `Ver.7.2` lên `iAP` `ch02_v72_iap_migration_playbook.md`

**Tags:** #im5_ops_migration_erp_capstone #day30 #review #v72_to_iap_migration #inflight_matters #cutover_runbook

---

# Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`)

## Day 31 — Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung danh bạ SSO và phân tách quyền dữ liệu chặt chẽ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026) (Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng phòng tiếp nhận khi l)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Nền tảng định danh, tổ chức đa công ty & ma trận phân quyền `mega_d01_holding_foundation`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Nền tảng định danh, tổ chức đa công ty & ma trận phân quyền `mega_d01_holding_foundation`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung danh bạ SSO và phân tách quyền dữ liệu chặt chẽ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Nền tảng định danh, tổ chức đa công ty & ma trận phân quyền `mega_d01_holding_foundation`
- Sản phẩm đầu ra tự kiểm chứng: Nền tảng định danh, tổ chức đa công ty & ma trận phân quyền `mega_d01_holding_foundation`

**Tags:** #im5_ops_migration_erp_capstone #day31 #holding_multi_entity #oidc_rbac_setup #cross_border_master

---

## Day 32 — Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng phòng tiếp nhận khi luân chuyển nhân viên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm): Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ (Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự án và rào chắn chống)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ quy trình phê duyệt nhân sự liên phòng ban `mega_d02_hr_transfer_suite`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ quy trình phê duyệt nhân sự liên phòng ban `mega_d02_hr_transfer_suite`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng phòng tiếp nhận khi luân chuyển nhân viên.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ quy trình phê duyệt nhân sự liên phòng ban `mega_d02_hr_transfer_suite`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ quy trình phê duyệt nhân sự liên phòng ban `mega_d02_hr_transfer_suite`

**Tags:** #im5_ops_migration_erp_capstone #day32 #hr_requisition_forma #dual_dept_approval #employment_contract_2026

---

## Day 33 — Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự án và rào chắn chống gửi trùng chứng từ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm): Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung d; Day 32 (Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)): Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng p
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt) (Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `ArriveProcess` và hỗ trợ )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lõi dịch vụ mua sắm và quản lý ngân sách dự án `mega_d03_procurement_domain`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lõi dịch vụ mua sắm và quản lý ngân sách dự án `mega_d03_procurement_domain`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự án và rào chắn chống gửi trùng chứng từ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lõi dịch vụ mua sắm và quản lý ngân sách dự án `mega_d03_procurement_domain`
- Sản phẩm đầu ra tự kiểm chứng: Lõi dịch vụ mua sắm và quản lý ngân sách dự án `mega_d03_procurement_domain`

**Tags:** #im5_ops_migration_erp_capstone #day33 #procurement_terasoluna #project_budget_guard #vendor_price_catalog

---

## Day 34 — Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `ArriveProcess` và hỗ trợ lãnh đạo ký hàng loạt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm): Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung d; Day 32 (Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)): Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng p; Day 33 (Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ): Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Đại Đồ Án Ngày 5/10: Hoàn Thiện Giao Diện Lưới `IM-UI` Đa Khung `iframe` Chuẩn `CSP`, Khung Dấu `Hanko` & Xuất Đơn Đặt Hàng Chohyo PDF + Sổ Kê POI SXSSF (Cung cấp trải nghiệm làm việc chuẩn Nhật Bản kèm chức năng xuất đơn đặt hàng PDF đóng dấu điện tử và sổ đối chiếu Excel )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Động cơ lưu đồ mua sắm đa tiền tệ và duyệt lô `mega_d04_multicurrency_workflow`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Động cơ lưu đồ mua sắm đa tiền tệ và duyệt lô `mega_d04_multicurrency_workflow`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `ArriveProcess` và hỗ trợ lãnh đạo ký hàng loạt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Động cơ lưu đồ mua sắm đa tiền tệ và duyệt lô `mega_d04_multicurrency_workflow`
- Sản phẩm đầu ra tự kiểm chứng: Động cơ lưu đồ mua sắm đa tiền tệ và duyệt lô `mega_d04_multicurrency_workflow`

**Tags:** #im5_ops_migration_erp_capstone #day34 #jpy_vnd_branch_route #parallel_audit_board #exec_bulk_signoff

---

## Day 35 — Đại Đồ Án Ngày 5/10: Hoàn Thiện Giao Diện Lưới `IM-UI` Đa Khung `iframe` Chuẩn `CSP`, Khung Dấu `Hanko` & Xuất Đơn Đặt Hàng Chohyo PDF + Sổ Kê POI SXSSF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cung cấp trải nghiệm làm việc chuẩn Nhật Bản kèm chức năng xuất đơn đặt hàng PDF đóng dấu điện tử và sổ đối chiếu Excel tốc độ cao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm): Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung d; Day 32 (Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)): Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng p; Day 33 (Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ): Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự ; Day 34 (Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt)): Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `Arriv
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tầng giao diện mua sắm và bộ xuất chứng từ `Chohyo` `mega_d05_ui_chohyo_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tầng giao diện mua sắm và bộ xuất chứng từ `Chohyo` `mega_d05_ui_chohyo_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cung cấp trải nghiệm làm việc chuẩn Nhật Bản kèm chức năng xuất đơn đặt hàng PDF đóng dấu điện
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 5/10: Hoàn Thiện Giao Diện Lưới `IM-UI` Đa Khung `iframe` Chuẩn `CSP`, Khung Dấu `Hanko` & Xuất Đơn Đặt Hàng Chohyo PDF + Sổ Kê POI SXSSF
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cung cấp trải nghiệm làm việc chuẩn Nhật Bản kèm chức năng xuất đơn đặt hàng PDF đóng dấu điện tử và sổ đối chiếu Excel tốc độ cao.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tầng giao diện mua sắm và bộ xuất chứng từ `Chohyo` `mega_d05_ui_chohyo_pack`
- Sản phẩm đầu ra tự kiểm chứng: Tầng giao diện mua sắm và bộ xuất chứng từ `Chohyo` `mega_d05_ui_chohyo_pack`

**Tags:** #im5_ops_migration_erp_capstone #day35 #hanko_po_pdf_export #csp_clean_imui_grid #highspeed_po_excel

---

## Day 36 — Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã lũy đẳng không bao giờ tạo đơn trùng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng (Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu tháng và tổng hợp b)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng tích hợp hai chiều mua sắm ↔ kho kế toán `mega_d06_erp_logic_bridge`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng tích hợp hai chiều mua sắm ↔ kho kế toán `mega_d06_erp_logic_bridge`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối so
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã lũy đẳng không bao giờ tạo đơn trùng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng tích hợp hai chiều mua sắm ↔ kho kế toán `mega_d06_erp_logic_bridge`
- Sản phẩm đầu ra tự kiểm chứng: Luồng tích hợp hai chiều mua sắm ↔ kho kế toán `mega_d06_erp_logic_bridge`

**Tags:** #im5_ops_migration_erp_capstone #day36 #po_erp_logicflow #goods_receipt_webhook #dlq_admin_recovery

---

## Day 37 — Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu tháng và tổng hợp báo cáo ngân sách.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`): Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ (Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư kiểm toán khớp 100% )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chuỗi tác vụ tự động hóa vận hành ban đêm `mega_d07_nightly_ops_jobnet`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chuỗi tác vụ tự động hóa vận hành ban đêm `mega_d07_nightly_ops_jobnet`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu tháng và tổng hợp báo cáo ngân sách.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chuỗi tác vụ tự động hóa vận hành ban đêm `mega_d07_nightly_ops_jobnet`
- Sản phẩm đầu ra tự kiểm chứng: Chuỗi tác vụ tự động hóa vận hành ban đêm `mega_d07_nightly_ops_jobnet`

**Tags:** #im5_ops_migration_erp_capstone #day37 #monthly_closing_jobnet #auto_hr_effective_sync #overdue_sla_digest

---

## Day 38 — Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư kiểm toán khớp 100% không gãy một liên kết thư nào.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`): Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã; Day 37 (Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng): Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock` (Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ kết nối JDBC và đầy đủ t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ công cụ di trú lịch sử & biên bản đối soát khớp số `mega_d08_v72_cutover_verified`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ công cụ di trú lịch sử & biên bản đối soát khớp số `mega_d08_v72_cutover_verified`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư kiểm toán khớp 100% không gãy một liên kết thư nào.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ công cụ di trú lịch sử & biên bản đối soát khớp số `mega_d08_v72_cutover_verified`
- Sản phẩm đầu ra tự kiểm chứng: Bộ công cụ di trú lịch sử & biên bản đối soát khớp số `mega_d08_v72_cutover_verified`

**Tags:** #im5_ops_migration_erp_capstone #day38 #historical_matter_import #zero_drift_reconcile #v72_permalink_router

---

## Day 39 — Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ kết nối JDBC và đầy đủ tệp bằng chứng UAT.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`): Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã; Day 37 (Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng): Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu; Day 38 (Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ): Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Đại Đồ Án Ngày 10/10: Đóng Gói Thành Mô-đun Chuẩn `.imm`, Lắp Ghép Cụm `HA Docker`, Hoàn Thiện Sổ Tay Kiến Trúc – Vận Hành & Phát Hành `v1.0` (Đóng gói sạch toàn bộ mã nguồn thành mô-đun chuẩn hãng, kiểm chứng triển khai tự động trên cụm 2 nút máy chủ và bàn giao)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo chứng nhận chịu tải & hồ sơ bằng chứng kiểm thử `mega_d09_qa_load_certificate`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo chứng nhận chịu tải & hồ sơ bằng chứng kiểm thử `mega_d09_qa_load_certificate`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ kết nối JDBC và đầy đủ tệp bằng chứng UAT.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo chứng nhận chịu tải & hồ sơ bằng chứng kiểm thử `mega_d09_qa_load_certificate`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo chứng nhận chịu tải & hồ sơ bằng chứng kiểm thử `mega_d09_qa_load_certificate`

**Tags:** #im5_ops_migration_erp_capstone #day39 #concurrent_approval_k6 #zero_deadlock_proof #automated_uat_evidence

---

## Day 40 — Đại Đồ Án Ngày 10/10: Đóng Gói Thành Mô-đun Chuẩn `.imm`, Lắp Ghép Cụm `HA Docker`, Hoàn Thiện Sổ Tay Kiến Trúc – Vận Hành & Phát Hành `v1.0`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày | Chương: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đóng gói sạch toàn bộ mã nguồn thành mô-đun chuẩn hãng, kiểm chứng triển khai tự động trên cụm 2 nút máy chủ và bàn giao hồ sơ Kiến trúc sư Trưởng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`): Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã; Day 37 (Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng): Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu; Day 38 (Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ): Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư ; Day 39 (Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock`): Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ kết 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản phát hành hoàn chỉnh `Multi-Entity HR & Procurement Suite v1.0` trên `intra-mart iAP`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản phát hành hoàn chỉnh `Multi-Entity HR & Procurement Suite v1.0` trên `intra-mart iAP`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đóng gói sạch toàn bộ mã nguồn thành mô-đun chuẩn hãng, kiểm chứng triển khai tự động trên cụm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 10/10: Đóng Gói Thành Mô-đun Chuẩn `.imm`, Lắp Ghép Cụm `HA Docker`, Hoàn Thiện Sổ Tay Kiến Trúc – Vận Hành & Phát Hành `v1.0`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói sạch toàn bộ mã nguồn thành mô-đun chuẩn hãng, kiểm chứng triển khai tự động trên cụm 2 nút máy chủ và bàn giao hồ sơ Kiến trúc sư Trưởng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản phát hành hoàn chỉnh `Multi-Entity HR & Procurement Suite v1.0` trên `intra-mart iAP`
- Sản phẩm đầu ra tự kiểm chứng: Bản phát hành hoàn chỉnh `Multi-Entity HR & Procurement Suite v1.0` trên `intra-mart iAP`

**Tags:** #im5_ops_migration_erp_capstone #day40 #imm_release_artifact #ha_cluster_verified #chief_architect_manual

---
