# Giáo trình: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến

- **Lĩnh vực:** NTT Data intra-mart WebPlatform Ver.7.2 & iAP Accel Platform Enterprise Engineering
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 18 Chương · 219 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Phân biệt chính xác kiến trúc, thuật ngữ tiếng Nhật và cấu trúc thư mục giữa intra-mart Ver.7.2 và iAP Accel Platform.
- Tự dựng và chẩn đoán sự cố môi trường máy chủ ứng dụng Resin/Tomcat, eBuilder IDE, chuẩn mã hóa JIS2004 và hệ thống Logging.
- Quản trị thành thạo Tenant, Portal/Portlet, TableMaintenance và xây dựng màn hình báo cáo không cần viết code với ViewCreator.
- Thiết kế chặt chẽ phân quyền Access Security kết hợp cơ cấu tổ chức đa pháp nhân, kiêm nhiệm và thế hệ thời gian trong Common Master.
- Phát triển và gỡ lỗi thành thạo trang nghiệp vụ bằng Script Development Model (SSJS) an toàn CSRF và không rò rỉ kết nối CSDL.
- Bảo trì và xây dựng mới các mô-đun Java trên Ver.7.2 với im-JavaEE, Seasar2 DI, SAStruts và S2JDBC Two-Way SQL.
- Thiết kế ứng dụng doanh nghiệp chuẩn mực trên iAP Accel Platform bằng TERASOLUNA Spring MVC, MyBatis3, RESTful API và JUnit 5.
- Triển khai giao dịch đa nguồn dữ liệu an toàn và chuỗi tác vụ nền Jobnet lũy đẳng tự phục hồi cho nghiệp vụ đối soát lớn.
- Thiết kế và vận hành mọi lưu đồ phê duyệt phức tạp trên IM-Workflow bao gồm rẽ nhánh động, duyệt song song, ủy quyền và cứu hộ đơn treo.
- Lập trình thành thạo bộ Plugin mở rộng IM-Workflow bằng Java/SSJS đồng bộ giao dịch nguyên tử với bảng nghiệp vụ và duyệt hàng loạt.
- Xây dựng biểu mẫu điện tử nhiều dòng chi tiết bằng IM-FormaDesigner kết hợp Custom Script và liên kết quy trình qua IM-BIS.
- Tự động hóa luồng xử lý nghiệp vụ và kết nối REST/SOAP với hệ thống kế toán/ERP bên ngoài bằng IM-LogicDesigner.
- Xây dựng màn hình nghiệp vụ chuẩn IM-UI/CSJS và thành phần Vue hiện đại, làm chủ giao tiếp đa khung iframe và chính sách bảo mật CSP.
- Thiết kế và kết xuất chứng từ PDF chuẩn Nhật (Chohyo, Hanko, JIS2004) cùng báo cáo Excel/CSV dung lượng lớn không tràn bộ nhớ.
- Tích hợp xác thực tập trung SSO (SAML 2.0 / OIDC / LDAP) và đồng bộ dữ liệu hai chiều chịu lỗi với hệ thống ERP bên ngoài.
- Viết bộ kiểm thử tự động đầu-cuối bằng Playwright xuyên qua nhiều tầng iframe và tự động sinh hồ sơ bằng chứng nghiệm thu (Evidence).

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

## Chương 5: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API (Day 51–63 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ mô hình lập trình JavaScript phía máy chủ đặc trưng của intra-mart xuyên suốt từ Ver.7.2 sang iAP để phát triển và bảo trì nhanh các màn hình nghiệp vụ.
### Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug (6 ngày · chiến lược `component`)
- **Day 51** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`
- **Day 52** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động
- **Day 53** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình
- **Day 54** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax
- **Day 55** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager`
- **Day 56** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Gỡ Lỗi Trực Tiếp `SSJS` Trên `eBuilder`: Đặt Điểm Dừng `Breakpoint`, Soi Biến `Scope` & Bẫy Chuyển Đổi Kiểu Số/Chuỗi Trong Rhino
### Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF (7 ngày · chiến lược `component`)
- **Day 57** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`
- **Day 58** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết
- **Day 59** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn
- **Day 60** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi
- **Day 61** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`
- **Day 62** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu
- **Day 63** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Hệ Thống Hóa Vòng Đời `JSSP`, Thẻ `<imart>`, `TenantDatabase`, `PublicStorage` & Chống Lỗi CSRF

## Chương 6: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` (Day 64–76 · Độ khó 2/5)
> **Mục tiêu:** Nắm chắc ngăn xếp Java chủ lực trong hàng nghìn hệ thống intra-mart Ver.7.2 của doanh nghiệp Nhật để đọc hiểu, bảo trì và mở rộng tính năng phức tạp không gây lỗi hồi quy.
### Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component (6 ngày · chiến lược `component`)
- **Day 64** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP
- **Day 65** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`
- **Day 66** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào
- **Day 67** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`
- **Day 68** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`)
- **Day 69** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `SAStruts` & `Seasar2`: Lỗi `ClassCastException` Khi `Hotdeploy`, Lệch Tên Thuộc Tính camelCase & Mất Ngữ Cảnh Tenant Trong Luồng Phụ
### Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit (7 ngày · chiến lược `component`)
- **Day 70** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao
- **Day 71** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn
- **Day 72** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi
- **Day 73** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn
- **Day 74** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test
- **Day 75** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp
- **Day 76** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `im-JavaEE`, `Seasar2 DI`, `SAStruts`, `S2JDBC` & Quy Chuẩn Two-Way SQL

## Chương 7: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API (Day 77–88 · Độ khó 2/5)
> **Mục tiêu:** Chuyển dịch mượt mà lên kiến trúc chuẩn hiện đại nhất của NTT Data trên iAP: kết hợp sức mạnh hệ sinh thái Spring với các dịch vụ lõi của intra-mart.
### Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ (6 ngày · chiến lược `component`)
- **Day 77** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra
- **Day 78** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường
- **Day 79** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`
- **Day 80** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`
- **Day 81** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider)
- **Day 82** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Đơn Vị & Tích Hợp Trên `iAP`: Kết Hợp `JUnit 5`, `Mockito` Cho `Domain Service` & Kiểm Chứng MyBatis Mapper Trên DB Thực Hành
### Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis (6 ngày · chiến lược `component`)
- **Day 83** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP
- **Day 84** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`
- **Day 85** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant
- **Day 86** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn
- **Day 87** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`)
- **Day 88** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Kiến Trúc `TERASOLUNA`, `Spring MVC`, `MyBatis3`, `REST API` & Kiểm Soát Đồng Thời Trên iAP

## Chương 8: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 (Day 89–100 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ hai bài toán xương sống của hệ thống lõi doanh nghiệp: đồng bộ dữ liệu an toàn giữa nhiều CSDL và vận hành chuỗi tác vụ chạy đêm tự phục hồi khi lỗi.
### Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet (7 ngày · chiến lược `component`)
- **Day 89** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)
- **Day 90** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn
- **Day 91** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị
- **Day 92** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu
- **Day 93** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL
- **Day 94** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn
- **Day 95** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đa Nguồn Dữ Liệu, Giao Dịch An Toàn & Điều Phối `Jobnet` Lũy Đẳng
### Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE (5 ngày · chiến lược `component`)
- **Day 96** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`
- **Day 97** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp
- **Day 98** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`
- **Day 99** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số
- **Day 100** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 5/5): Kiểm Thử Tự Động `JUnit 5` Toàn Luồng, Kiểm Toán Rò Rỉ Kết Nối & Đóng Gói Bàn Giao Phân Hệ Khóa 2

## Chương 9: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền (Day 101–113 · Độ khó 2/5)
> **Mục tiêu:** Nắm trọn cơ chế vận hành bên trong động cơ phê duyệt đơn từ nổi tiếng nhất của intra-mart từ thiết kế lưu đồ đến xử lý mọi tình huống nghiệp vụ đặc thù Nhật Bản.
### Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện (7 ngày · chiến lược `component`)
- **Day 101** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)
- **Day 102** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)
- **Day 103** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định
- **Day 104** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`
- **Day 105** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm
- **Day 106** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`)
- **Day 107** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Quyền Xem Tham Khảo Hồ Sơ (`参照者` `Matter Reference`) & Giao Diện Ký Duyệt Nhanh Trên Điện Thoại (`Workflow for Smartphone`)
### Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM (6 ngày · chiến lược `component`)
- **Day 108** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao
- **Day 109** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp
- **Day 110** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`
- **Day 111** [concept · 60p · 🖼️ `diagram_mermaid`]: Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?
- **Day 112** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy
- **Day 113** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Lưu Đồ Đa Cấp, Rẽ Nhánh Hạn Mức, Ủy Quyền, Cứu Hộ Đơn Treo & Truy Vấn Bảng `imw_t_*`

## Chương 10: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch (Day 114–124 · Độ khó 2/5)
> **Mục tiêu:** Nắm vững kỹ nghệ viết mã Java / SSJS gắn trực tiếp vào từng sự kiện bấm nút của IM-Workflow để cập nhật dữ liệu nghiệp vụ trong cùng một giao dịch nguyên tử.
### Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin (6 ngày · chiến lược `component`)
- **Day 114** [concept · 60p · 🖼️ `diagram_mermaid`]: Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow
- **Day 115** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối
- **Day 116** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức
- **Day 117** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban
- **Day 118** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút
- **Day 119** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Lập Trình `IM-Workflow Plugin`: Tự Mở Giao Dịch Mới Gây Lệch Pha Trạng Thái Đơn, Gọi API Mạng Chậm Trong `ActionProcess` & Quên Xử Lý `Pullback`
### Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt (5 ngày · chiến lược `component`)
- **Day 120** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài
- **Day 121** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần
- **Day 122** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến
- **Day 123** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối
- **Day 124** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `ActionProcess`, `MatterEndProcess`, `TargetPlugin`, Duyệt Hàng Loạt & Giao Dịch Đồng Bộ

## Chương 11: Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) (Day 125–132 · Độ khó 2/5)
> **Mục tiêu:** Tăng tốc độ phát triển màn hình đơn từ lên gấp 5 lần bằng bộ công cụ thiết kế biểu mẫu trực quan kéo thả kết hợp kịch bản tùy biến linh hoạt.
### Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB (8 ngày · chiến lược `component`)
- **Day 125** [concept · 60p · 🖼️ `diagram_mermaid`]: Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu
- **Day 126** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động
- **Day 127** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`
- **Day 128** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì
- **Day 129** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java
- **Day 130** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`
- **Day 131** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện
- **Day 132** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `IM-FormaDesigner`, Bảng Chi Tiết `GridTable`, `Custom Script` & Liên Kết `IM-BIS`

## Chương 12: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 (Day 133–145 · Độ khó 2/5)
> **Mục tiêu:** Hoàn thiện mảnh ghép tự động hóa không ranh giới trên iAP: kéo thả luồng xử lý dữ liệu hậu trường, kết nối API ngoài và tổng hợp vào đồ án công tác phí đầu-cuối.
### Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow (8 ngày · chiến lược `component`)
- **Day 133** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh
- **Day 134** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API
- **Day 135** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng
- **Day 136** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng
- **Day 137** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo
- **Day 138** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật
- **Day 139** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng
- **Day 140** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 3: Phối Hợp Nhịp Nhàng `IM-Workflow` + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner`
### Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối (5 ngày · chiến lược `component`)
- **Day 141** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026
- **Day 142** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay
- **Day 143** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán
- **Day 144** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API`
- **Day 145** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 5/5): Kiểm Thử Toàn Tuyến 6 Kịch Bản (Duyệt Xuôi, Vượt Định Mức, Trả Lại Sửa, Duyệt Thay, Hủy Chuyến) & Đóng Gói

## Chương 13: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` (Day 146–155 · Độ khó 2/5)
> **Mục tiêu:** Nắm vững hệ thống thư viện giao diện phía khách của intra-mart, kỹ thuật điều khiển cửa sổ hộp thoại lồng nhiều khung iframe và tuân thủ nghiêm ngặt chính sách bảo mật trình duyệt.
### Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME (10 ngày · chiến lược `component`)
- **Day 146** [concept · 60p · 🖼️ `diagram_mermaid`]: Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)
- **Day 147** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn
- **Day 148** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng
- **Day 149** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện
- **Day 150** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi
- **Day 151** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`
- **Day 152** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền
- **Day 153** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn
- **Day 154** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt
- **Day 155** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Giao Diện `IM-UI`, Lưới `ListTable`, Bộ Gõ `IME`, Đa Tầng `iframe` & Tương Thích CSP

## Chương 14: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) (Day 156–164 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ nghệ thuật xuất bản chứng từ in ấn khắt khe của doanh nghiệp Nhật: căn khít từng milimet khung kẻ ô, con dấu Hanko, phông chữ Kanji nhúng sẵn và tệp Excel hàng vạn dòng.
### Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ (9 ngày · chiến lược `component`)
- **Day 156** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`
- **Day 157** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa
- **Day 158** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục
- **Day 159** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫
- **Day 160** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức
- **Day 161** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô
- **Day 162** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`
- **Day 163** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang
- **Day 164** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Biểu Mẫu `Chohyo PDF`, `POI SXSSF`, Xử Lý Ký Tự `MS932 / JIS2004` & Hàng Đợi Báo Cáo Lớn

## Chương 15: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 (Day 165–179 · Độ khó 2/5)
> **Mục tiêu:** Đặt intra-mart vào trung tâm hệ sinh thái công nghệ thông tin của tập đoàn: kết nối định danh tập trung, đồng bộ ERP hai chiều và tự động hóa kiểm thử hồi quy đa khung.
### Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp (6 ngày · chiến lược `component`)
- **Day 165** [concept · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ
- **Day 166** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ
- **Day 167** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa
- **Day 168** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát
- **Day 169** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork`
- **Day 170** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Tích Hợp Hệ Thống Ngoài: Treo Luồng Web Khi Đích `ERP` Bảo Trì, Lệch Múi Giờ Chuỗi `ISO-8601` & Quản Lý Hàng Đợi Thư Chết (`DLQ`)
### Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 (9 ngày · chiến lược `component`)
- **Day 171** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định
- **Day 172** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật
- **Day 173** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp
- **Day 174** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy
- **Day 175** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`
- **Day 176** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`
- **Day 177** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`
- **Day 178** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ`
- **Day 179** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 4/4): Chiến Dịch Kiểm Thử Đầu-Cuối Bằng `Playwright` Xuyên Đa `iframe`, Kiểm Tra Tệp `PDF/Excel` Xuất Ra & Xuất Hồ Sơ Nghiệm Thu

## Chương 16: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải (Day 180–195 · Độ khó 2/5)
> **Mục tiêu:** Trang bị năng lực kỹ sư trưởng vận hành hệ thống hàng vạn nhân sự: chẩn đoán nghẽn cổ chai giờ cao điểm chốt sổ cuối tháng và đóng gói phát hành chuẩn CI/CD.
### Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL (9 ngày · chiến lược `component`)
- **Day 180** [concept · 60p · 🖼️ `diagram_mermaid`]: Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM
- **Day 181** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối
- **Day 182** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`
- **Day 183** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung
- **Day 184** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`
- **Day 185** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`
- **Day 186** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút
- **Day 187** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ
- **Day 188** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Đứng Hình Máy Chủ (`Server Hang`): Đọc `Thread Dump` (`jstack`) Phát Hiện Luồng Bị Treo Do Gọi Mạng Không `Timeout` Hoặc Vòng Lặp Vô Tận
### Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD (7 ngày · chiến lược `component`)
- **Day 189** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL
- **Day 190** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng
- **Day 191** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn
- **Day 192** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn
- **Day 193** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`
- **Day 194** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá
- **Day 195** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tối Ưu `JVM/JDBC/Deadlock`, Cụm `HA`, Đóng Gói `.imm` & Đường Ống `CI/CD` Chịu Tải

## Chương 17: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` (Day 196–209 · Độ khó 2/5)
> **Mục tiêu:** Giải quyết bài toán trị giá hàng triệu USD tại thị trường Nhật Bản hiện nay: nâng cấp an toàn các hệ thống intra-mart Ver.7.2 lâu năm lên iAP hiện đại không mất một hồ sơ lịch sử nào.
### Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow (6 ngày · chiến lược `component`)
- **Day 196** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh
- **Day 197** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế
- **Day 198** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền
- **Day 199** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng
- **Day 200** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP
- **Day 201** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyển Đổi Các `Workflow Plugin` Tùy Chỉnh & Tác Vụ Ngầm `Batch / Jobnet` Từ API `Ver.7.2` Sang Chuẩn Giao Diện Mới Của `iAP Accel Platform`
### Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover (8 ngày · chiến lược `component`)
- **Day 202** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa
- **Day 203** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới
- **Day 204** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra
- **Day 205** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`
- **Day 206** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`
- **Day 207** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)
- **Day 208** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên
- **Day 209** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Toàn Bộ Quy Trình Đánh Giá, Chuyển Đổi Dữ Liệu – Mã Nguồn & Diễn Tập `Cutover` `Ver.7.2` → `iAP`

## Chương 18: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) (Day 210–219 · Độ khó 2/5)
> **Mục tiêu:** Hội tụ toàn bộ tinh hoa của cả 5 khóa học để kiến tạo từ đầu đến cuối một hệ thống cổng quản trị doanh nghiệp chuẩn Nhật Bản vận hành đa công ty con.
### Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis (5 ngày · chiến lược `component`)
- **Day 210** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm
- **Day 211** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)
- **Day 212** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ
- **Day 213** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt)
- **Day 214** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 5/10: Hoàn Thiện Giao Diện Lưới `IM-UI` Đa Khung `iframe` Chuẩn `CSP`, Khung Dấu `Hanko` & Xuất Đơn Đặt Hàng Chohyo PDF + Sổ Kê POI SXSSF
### Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 (5 ngày · chiến lược `component`)
- **Day 215** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`
- **Day 216** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng
- **Day 217** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ
- **Day 218** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock`
- **Day 219** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 10/10: Đóng Gói Thành Mô-đun Chuẩn `.imm`, Lắp Ghép Cụm `HA Docker`, Hoàn Thiện Sổ Tay Kiến Trúc – Vận Hành & Phát Hành `v1.0`
