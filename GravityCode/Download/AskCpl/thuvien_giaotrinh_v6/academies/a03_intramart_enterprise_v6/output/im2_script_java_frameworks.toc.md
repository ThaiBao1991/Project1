# Giáo trình: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet

- **Lĩnh vực:** intra-mart Server-Side JavaScript (JSSP), JavaEE/SAStruts/S2JDBC, iAP TERASOLUNA Spring MVC + MyBatis3, Multi-DB Transactions & Jobnet
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 4 Chương · 50 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Phát triển và gỡ lỗi thành thạo trang nghiệp vụ bằng Script Development Model (SSJS) an toàn CSRF và không rò rỉ kết nối CSDL.
- Bảo trì và xây dựng mới các mô-đun Java trên Ver.7.2 với im-JavaEE, Seasar2 DI, SAStruts và S2JDBC Two-Way SQL.
- Thiết kế ứng dụng doanh nghiệp chuẩn mực trên iAP Accel Platform bằng TERASOLUNA Spring MVC, MyBatis3, RESTful API và JUnit 5.
- Triển khai giao dịch đa nguồn dữ liệu an toàn và chuỗi tác vụ nền Jobnet lũy đẳng tự phục hồi cho nghiệp vụ đối soát lớn.

## Chương 1: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API (Day 1–13 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ mô hình lập trình JavaScript phía máy chủ đặc trưng của intra-mart xuyên suốt từ Ver.7.2 sang iAP để phát triển và bảo trì nhanh các màn hình nghiệp vụ.
### Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug (6 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager`
- **Day 6** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Gỡ Lỗi Trực Tiếp `SSJS` Trên `eBuilder`: Đặt Điểm Dừng `Breakpoint`, Soi Biến `Scope` & Bẫy Chuyển Đổi Kiểu Số/Chuỗi Trong Rhino
### Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF (7 ngày · chiến lược `component`)
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi
- **Day 11** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu
- **Day 13** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Hệ Thống Hóa Vòng Đời `JSSP`, Thẻ `<imart>`, `TenantDatabase`, `PublicStorage` & Chống Lỗi CSRF

## Chương 2: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` (Day 14–26 · Độ khó 2/5)
> **Mục tiêu:** Nắm chắc ngăn xếp Java chủ lực trong hàng nghìn hệ thống intra-mart Ver.7.2 của doanh nghiệp Nhật để đọc hiểu, bảo trì và mở rộng tính năng phức tạp không gây lỗi hồi quy.
### Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component (6 ngày · chiến lược `component`)
- **Day 14** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP
- **Day 15** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào
- **Day 17** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`
- **Day 18** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`)
- **Day 19** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `SAStruts` & `Seasar2`: Lỗi `ClassCastException` Khi `Hotdeploy`, Lệch Tên Thuộc Tính camelCase & Mất Ngữ Cảnh Tenant Trong Luồng Phụ
### Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit (7 ngày · chiến lược `component`)
- **Day 20** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test
- **Day 25** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp
- **Day 26** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `im-JavaEE`, `Seasar2 DI`, `SAStruts`, `S2JDBC` & Quy Chuẩn Two-Way SQL

## Chương 3: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API (Day 27–38 · Độ khó 2/5)
> **Mục tiêu:** Chuyển dịch mượt mà lên kiến trúc chuẩn hiện đại nhất của NTT Data trên iAP: kết hợp sức mạnh hệ sinh thái Spring với các dịch vụ lõi của intra-mart.
### Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ (6 ngày · chiến lược `component`)
- **Day 27** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra
- **Day 28** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường
- **Day 29** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`
- **Day 31** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider)
- **Day 32** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Đơn Vị & Tích Hợp Trên `iAP`: Kết Hợp `JUnit 5`, `Mockito` Cho `Domain Service` & Kiểm Chứng MyBatis Mapper Trên DB Thực Hành
### Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis (6 ngày · chiến lược `component`)
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP
- **Day 34** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`
- **Day 35** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant
- **Day 36** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`)
- **Day 38** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Kiến Trúc `TERASOLUNA`, `Spring MVC`, `MyBatis3`, `REST API` & Kiểm Soát Đồng Thời Trên iAP

## Chương 4: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 (Day 39–50 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ hai bài toán xương sống của hệ thống lõi doanh nghiệp: đồng bộ dữ liệu an toàn giữa nhiều CSDL và vận hành chuỗi tác vụ chạy đêm tự phục hồi khi lỗi.
### Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet (7 ngày · chiến lược `component`)
- **Day 39** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)
- **Day 40** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu
- **Day 43** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL
- **Day 44** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn
- **Day 45** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đa Nguồn Dữ Liệu, Giao Dịch An Toàn & Điều Phối `Jobnet` Lũy Đẳng
### Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE (5 ngày · chiến lược `component`)
- **Day 46** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`
- **Day 47** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp
- **Day 48** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`
- **Day 49** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số
- **Day 50** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 5/5): Kiểm Thử Tự Động `JUnit 5` Toàn Luồng, Kiểm Toán Rò Rỉ Kết Nối & Đóng Gói Bàn Giao Phân Hệ Khóa 2
