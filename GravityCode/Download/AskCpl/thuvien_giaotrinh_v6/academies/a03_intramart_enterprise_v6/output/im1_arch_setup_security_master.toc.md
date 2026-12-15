# Giáo trình: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master

- **Lĩnh vực:** NTT Data intra-mart WebPlatform Ver.7.2 & iAP Accel Platform Architecture, Administration, Security & Common Master
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 4 Chương · 50 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Phân biệt chính xác kiến trúc, thuật ngữ tiếng Nhật và cấu trúc thư mục giữa intra-mart Ver.7.2 và iAP Accel Platform.
- Tự dựng và chẩn đoán sự cố môi trường máy chủ ứng dụng Resin/Tomcat, eBuilder IDE, chuẩn mã hóa JIS2004 và hệ thống Logging.
- Quản trị thành thạo Tenant, Portal/Portlet, TableMaintenance và xây dựng màn hình báo cáo không cần viết code với ViewCreator.
- Thiết kế chặt chẽ phân quyền Access Security kết hợp cơ cấu tổ chức đa pháp nhân, kiêm nhiệm và thế hệ thời gian trong Common Master.

## Chương 1: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành (Day 1–12 · Độ khó 2/5)
> **Mục tiêu:** Nắm chắc bức tranh kiến trúc đa tầng của NTT Data intra-mart từ thế hệ Ver.7.2 tới iAP hiện đại và tự tay dựng môi trường chạy được ngay trên máy cá nhân qua Docker.
### Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt (6 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Bóc Tách Kiến Trúc Ba Tầng Của `intra-mart Ver.7.2`: `WebPlatform`, `ServicePlatform` & Khung Ứng Dụng `AppFramework`
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đối Chiếu Thế Hệ `WebPlatform Ver.7.2` Với `iAP Accel Platform`: Thay Đổi Hạt Nhân, Mô-đun `Juggling` & Menu Quản Trị
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đọc Hiểu `Release Notes` & Xây Dựng Từ Điển Thuật Ngữ Kỹ Thuật Nhật–Việt Cốt Lõi Cho Kỹ Sư Dự Án `intra-mart`
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ma Trận Tương Thích `JDK`, Máy Chủ Ứng Dụng `Caucho Resin` / `Apache Tomcat` & Hệ Quản Trị `PostgreSQL` / Oracle
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Cây Thư Mục Cài Đặt `imart`: Tách Biệt Cấu Hình `conf`, Mã Nguồn `pages/src` & Kho Tệp Chung `Public/Session Storage`
- **Day 6** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Lập Phòng Thí Nghiệm Cục Bộ Bằng `Docker Compose`: Khởi Chạy `PostgreSQL` Chuẩn `UTF-8` + Máy Chủ Ứng Dụng `Resin`/Tomcat
### Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC (6 ngày · chiến lược `component`)
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Cài Đặt `Server Manager` & `Service Platform`: Khởi Tạo Kết Nối `DataSource` JNDI Và Chạy Script Sinh Bảng Hệ Thống
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Gói Cài Đặt Bằng `im-Juggling` (iAP) & Thiết Lập `AppFramework` (Ver.7.2): Chọn Module & Áp Bản Vá `Patch`
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cài Đặt Trình Phát Triển `eBuilder` (Dựa Trên `Eclipse`): Kết Nối `Debug Server`, Đồng Bộ Tài Nguyên Nóng & Cấu Hình Mã Hóa `UTF-8`
- **Day 10** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Lập Môi Trường Phát Triển `SAStruts + S2JDBC` Trên `Ver.7.2`: Cấu Hình `Dolteng`, Cây Thư Mục `convention.dicon` & Hotdeploy
- **Day 11** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Khởi Động Lần Đầu: Xung Đột Cổng `Port`, Sai Quyền Thư Mục `Storage`, Lỗi `OutOfMemory PermGen/Metaspace` & Sai Múi Giờ `JST`
- **Day 12** [review · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Hóa Chương 1: Kiểm Định Kiến Trúc `Ver.7.2` ↔ `iAP`, Luồng Khởi Động `Resin`/`Tomcat` & Môi Trường eBuilder

## Chương 2: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) (Day 13–26 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ toàn bộ bảng điều khiển quản trị hệ thống, cấu hình log truy vết sự cố, thiết lập cổng thông tin nội bộ và tạo màn hình tra cứu nhanh không cần viết mã.
### Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide (7 ngày · chiến lược `component`)
- **Day 13** [concept · 60p · 🖼️ `diagram_mermaid`]: Tinh Chỉnh Cấu Hình `Service Platform` & `Web Platform`: Thời Gian Chờ Phiên `Session Timeout`, Giới Hạn Tải Tệp & Bộ Nhớ Đệm
- **Day 14** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Nhật Ký Hệ Thống (`Log Config Guide`): Phân Mức `ERROR/WARN/INFO`, Xoay Vòng Tệp Theo Ngày & Truy Vết Theo `Request ID`
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Nhật Ký Thay Đổi Dữ Liệu Gốc (`Master Update Log`) & Cấu Hình Lưu Vết Thao Tác Quản Trị Viên
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Chuẩn Ký Tự Tiếng Nhật Mở Rộng `JIS2004` (`Surrogate Pairs`): Chống Lỗi Vỡ Chữ Tên Người/Địa Danh Từ Trình Duyệt Xuống DB
- **Day 17** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Giải Mã Hệ Thống Mã Lỗi Chuẩn (`Error Guide`) & Cấu Hình `Event Navigator` / Thông Báo Tức Thì Cho Người Dùng (`Client Notification`)
- **Day 18** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Máy Chủ Gửi Thư `SMTP` Đa Ngôn Ngữ, Lịch Nghỉ Lễ Doanh Nghiệp (`Calendar`) & Danh Bạ Dịch Vụ Nội Bộ
- **Day 19** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Tổng Hợp Cấu Hình & Truy Vết Lỗi: Mô Phỏng 5 Sự Cố Môi Trường Và Khoanh Vùng Nguyên Nhân Qua `im_log`
### Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator (7 ngày · chiến lược `component`)
- **Day 20** [concept · 60p · 🖼️ `diagram_mermaid`]: Phân Tách Quyền Quản Trị Hệ Thống (`System Admin`) & Quản Trị Đơn Vị Thuê Bao (`Tenant / Group Admin`) Trong Vận Hành Thực Tế
- **Day 21** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Cổng Thông Tin Nội Bộ (`Portal`): Bố Cục Cột, Phân Quyền Hiển Thị `Portlet` Cá Nhân Hóa & Kết Nối `WSRP`
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Custom Portlet` Nhúng Trên Trang Chủ: Tải Dữ Liệu Bất Đồng Bộ Không Chặn Tốc Độ Mở Cổng `Portal`
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Bảng Nghiệp Vụ Trực Tiếp Với `TableMaintenance`: Tra Cứu, Chỉnh Sửa Có Kiểm Soát, Nhập/Xuất CSV & Khóa Bảng Nhạy Cảm
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Màn Hình Tra Cứu & Biểu Đồ Không Cần Viết Code Bằng `ViewCreator`: Liên Kết Nhiều Bảng (`JOIN`), Tham Số Lọc Động & Xuất Excel
- **Day 25** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phòng Tránh Bẫy Quá Tải Trên `Portal` & `ViewCreator`: Truy Vấn Thiếu Chỉ Mục Khi Mở Trang Chủ & Lộ Dữ Liệu Chéo Phòng Ban
- **Day 26** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cấu Hình `Logging`, Mã Hóa `JIS2004`, Bố Cục `Portal` & Báo Cáo `ViewCreator`

## Chương 3: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) (Day 27–41 · Độ khó 2/5)
> **Mục tiêu:** Nắm vững trái tim của mọi dự án intra-mart: cơ chế phân quyền Menu/URL/Role chặt chẽ và mô hình tổ chức nhân sự có lịch sử thế hệ thời gian kèm kiêm nhiệm đa công ty.
### Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* (7 ngày · chiến lược `component`)
- **Day 27** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Bảo Mật Truy Cập (`Access Security Specification`): Mối Quan Hệ Giữa `Subject` (`Role`/`Group`), Resource (Menu/URL) & Permission
- **Day 28** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Cây `Menu` Điều Hướng Đa Ngôn Ngữ (Nhật – Việt – Anh) & Gắn Điều Kiện Hiển Thị Động Theo Vai Trò Người Dùng
- **Day 29** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Khóa Chặt Tài Nguyên Đường Dẫn `URL` / `Service ID`: Chặn Đứng Hành Vi Gõ Thẳng Địa Chỉ Hoặc Gọi API Khi Không Có Quyền Trên Menu
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chiến Lược Tổ Chức `Role` (Vai Trò Hệ Thống) Kết Hợp `Public Group` (Nhóm Liên Phòng Ban / Ban Dự Án) Dễ Bảo Trì Dài Hạn
- **Day 31** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Cấu Trúc Bảng Bảo Mật (`Access Security Table Definition`) & Viết Truy Vấn Kiểm Toán Quyền Thực Tế Của Từng Tài Khoản
- **Day 32** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Phân Quyền Thực Tế: Quên Xóa Bộ Nhớ Đệm Quyền Sau Khi Cập Nhật DB, Xung Đột Quyền Cấm `Deny` & Tài Khoản Nghỉ Việc Còn Phiên
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bài Thực Hành Tổng Hợp Bảo Mật: Thiết Lập Ma Trận 4 Cấp Quyền (Nhân Viên, Trưởng Bộ Phận, Nhân Sự, Kiểm Toán) & Kiểm Chứng Chặn URL
### Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export (8 ngày · chiến lược `component`)
- **Day 34** [concept · 60p · 🖼️ `diagram_mermaid`]: Nguyên Lý Lịch Sử Thế Hệ Thời Gian (`Term / Span`) Trong `IM-共通マスタ`: Tại Sao Dữ Liệu Tổ Chức Nhật Bản Luôn Gắn Khoảng Hiệu Lực Ngày?
- **Day 35** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Cây Pháp Nhân (`Company`), Phòng Ban Phân Cấp (`Department`) & Hệ Thống Chức Danh (`Post`) Cho Tập Đoàn Đa Công Ty
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Hồ Sơ Nhân Sự (`imm_user`) & Nghiệp Vụ Kiêm Nhiệm Đa Phòng Ban / Đa Pháp Nhân (`主務` Chính Vụ vs `兼務` Kiêm Vụ)
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đồng Bộ Hàng Loạt Nhân Sự & Tổ Chức Qua Công Cụ `Import / Export` Chuẩn Của `Application Common Master` Không Vỡ Khóa Ngoại
- **Day 38** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truy Xuất Tổ Chức – Nhân Sự Bằng `Common Master API` (`DepartmentManager`, `UserManager`) & Nhúng Hộp Thoại Tìm Kiếm Chuẩn
- **Day 39** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Định Nghĩa Bảng `imm_user`, `imm_department`, `imm_department_ath`, `imm_post` & Cách Viết JOIN Có Ràng Buộc term_cd
- **Day 40** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Vận Hành `IM-共通マスタ`: Đứt Gãy Thế Hệ Ngày Hiệu Lực, Nhân Viên Mồ Côi Phòng Ban & Quên Đồng Bộ `Public Group` Tự Động
- **Day 41** [review · 60p · 🖼️ `diagram_mermaid`]: Tổng Hợp & Kiểm Định Chương 3: Kết Hợp `Access Security` Với `Application Common Master` Đa Thế Hệ Và Đa Pháp Nhân

## Chương 4: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 (Day 42–50 · Độ khó 2/5)
> **Mục tiêu:** Đóng gói quy trình kiểm soát vận hành chuẩn doanh nghiệp Nhật và thực hiện đồ án thiết lập trọn vẹn nền tảng Tập đoàn 3 pháp nhân từ con số 0.
### Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành (5 ngày · chiến lược `component`)
- **Day 42** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quy Trình Tự Động Hóa Vòng Đời Tài Khoản Nhân Sự (Tuyển Mới – Luân Chuyển Đợt Đầu Quý – Nghỉ Việc Khóa Tức Thì) Năm 2025–2026
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chiến Lược Sao Lưu Toàn Diện Một `Tenant`: Đồng Bộ Giữa Bản Sao CSDL Quan Hệ Với Kho Tệp Vật Lý `Public/Session Storage`
- **Day 44** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Giao Diện Truy Cập Trên Thiết Bị Di Động (`IM-Mobile` / `Smartphone View`) & Kiểm Soát Phiên Đăng Nhập Từ Xa
- **Day 45** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Cẩm Nang Xử Lý Sự Cố Cấp 1 (`L1/L2 Admin Runbook`): Khóa Tài Khoản Do Nhập Sai Mật Khẩu, Lệch Quyền Menu & Treo Dịch Vụ
- **Day 46** [review · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Hóa Toàn Khóa 1: Kiểm Tra Tổng Thể Hạ Tầng, `Logging`, `Portal`, `Access Security` & `Common Master` Trước Đồ Án
### Unit: Đồ án Cuối Khóa 1 (4 ngày): Thiết lập & Bàn giao Nền tảng Cổng Nội bộ Tập đoàn 3 Pháp nhân (Holding + 2 Công ty con) (4 ngày · chiến lược `component`)
- **Day 47** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 1/4): Dựng Cụm Máy Chủ Thực Hành `Docker`, Khởi Tạo `Tenant` Tập Đoàn, Chuẩn `JIS2004` & Nhật Ký Phân Tầng
- **Day 48** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 2/4): Nạp Dữ Liệu `Common Master` Cho 3 Công Ty, 15 Phòng Ban, 80 Nhân Sự Kèm Kiêm Nhiệm & Tái Cơ Cấu Kỳ Tới
- **Day 49** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 3/4): Thiết Kế Cây `Menu` Tam Ngữ (Nhật–Việt–Anh), 6 `Role`, 4 `Public Group` & Khóa Cứng Tài Nguyên `URL`
- **Day 50** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 4/4): Hoàn Thiện Cổng `Portal` Theo Vai Trò, Báo Cáo Nhân Sự `ViewCreator` & Hồ Sơ Bàn Giao Vận Hành
