# Giáo trình: Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày

- **Lĩnh vực:** intra-mart Performance Tuning, eBuilder/.imm Packaging, Ver.7.2 to iAP Accel Platform Migration & 10-Day Multi-Entity ERP Capstone
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 3 Chương · 40 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Chẩn đoán và tối ưu hóa triệt để hiệu năng JVM, bể kết nối JDBC, chỉ mục bảng Workflow và sự cố khóa chết (Deadlock) dưới tải cao.
- Chuẩn hóa quy trình quản lý mã nguồn Git, đóng gói mô-đun .imm bằng eBuilder/Maven, nâng cấp schema Flyway và vận hành cụm HA.
- Thiết kế và thực thi thành công dự án nâng cấp di trú từ intra-mart Ver.7.2 lên iAP Accel Platform bảo toàn 100% đơn đang chạy và lịch sử.
- Hoàn thành Đại Đồ Án 10 ngày kiến tạo Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân đạt chuẩn nghiệm thu doanh nghiệp Nhật Bản.

## Chương 1: Chương 1: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải (Day 1–16 · Độ khó 2/5)
> **Mục tiêu:** Trang bị năng lực kỹ sư trưởng vận hành hệ thống hàng vạn nhân sự: chẩn đoán nghẽn cổ chai giờ cao điểm chốt sổ cuối tháng và đóng gói phát hành chuẩn CI/CD.
### Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL (9 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`
- **Day 6** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ
- **Day 9** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Đứng Hình Máy Chủ (`Server Hang`): Đọc `Thread Dump` (`jstack`) Phát Hiện Luồng Bị Treo Do Gọi Mạng Không `Timeout` Hoặc Vòng Lặp Vô Tận
### Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD (7 ngày · chiến lược `component`)
- **Day 10** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL
- **Day 11** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`
- **Day 15** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá
- **Day 16** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tối Ưu `JVM/JDBC/Deadlock`, Cụm `HA`, Đóng Gói `.imm` & Đường Ống `CI/CD` Chịu Tải

## Chương 2: Chương 2: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` (Day 17–30 · Độ khó 2/5)
> **Mục tiêu:** Giải quyết bài toán trị giá hàng triệu USD tại thị trường Nhật Bản hiện nay: nâng cấp an toàn các hệ thống intra-mart Ver.7.2 lâu năm lên iAP hiện đại không mất một hồ sơ lịch sử nào.
### Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow (6 ngày · chiến lược `component`)
- **Day 17** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh
- **Day 18** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế
- **Day 19** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP
- **Day 22** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyển Đổi Các `Workflow Plugin` Tùy Chỉnh & Tác Vụ Ngầm `Batch / Jobnet` Từ API `Ver.7.2` Sang Chuẩn Giao Diện Mới Của `iAP Accel Platform`
### Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover (8 ngày · chiến lược `component`)
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`
- **Day 28** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)
- **Day 29** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên
- **Day 30** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Toàn Bộ Quy Trình Đánh Giá, Chuyển Đổi Dữ Liệu – Mã Nguồn & Diễn Tập `Cutover` `Ver.7.2` → `iAP`

## Chương 3: Chương 3: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) (Day 31–40 · Độ khó 2/5)
> **Mục tiêu:** Hội tụ toàn bộ tinh hoa của cả 5 khóa học để kiến tạo từ đầu đến cuối một hệ thống cổng quản trị doanh nghiệp chuẩn Nhật Bản vận hành đa công ty con.
### Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis (5 ngày · chiến lược `component`)
- **Day 31** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm
- **Day 32** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)
- **Day 33** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ
- **Day 34** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt)
- **Day 35** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 5/10: Hoàn Thiện Giao Diện Lưới `IM-UI` Đa Khung `iframe` Chuẩn `CSP`, Khung Dấu `Hanko` & Xuất Đơn Đặt Hàng Chohyo PDF + Sổ Kê POI SXSSF
### Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 (5 ngày · chiến lược `component`)
- **Day 36** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`
- **Day 37** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng
- **Day 38** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ
- **Day 39** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock`
- **Day 40** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 10/10: Đóng Gói Thành Mô-đun Chuẩn `.imm`, Lắp Ghép Cụm `HA Docker`, Hoàn Thiện Sổ Tay Kiến Trúc – Vận Hành & Phát Hành `v1.0`
