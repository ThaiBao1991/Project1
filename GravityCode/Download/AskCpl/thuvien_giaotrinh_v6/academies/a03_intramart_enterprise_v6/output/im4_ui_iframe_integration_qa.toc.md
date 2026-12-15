# Giáo trình: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright

- **Lĩnh vực:** intra-mart UI/CSJS, Multi-Iframe DOM & CSP, Japanese PDF/Excel Forms (IM-PDFDesigner/POI), SAML/OIDC SSO, ERP Sync & Playwright QA
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 3 Chương · 34 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Xây dựng màn hình nghiệp vụ chuẩn IM-UI/CSJS và thành phần Vue hiện đại, làm chủ giao tiếp đa khung iframe và chính sách bảo mật CSP.
- Thiết kế và kết xuất chứng từ PDF chuẩn Nhật (Chohyo, Hanko, JIS2004) cùng báo cáo Excel/CSV dung lượng lớn không tràn bộ nhớ.
- Tích hợp xác thực tập trung SSO (SAML 2.0 / OIDC / LDAP) và đồng bộ dữ liệu hai chiều chịu lỗi với hệ thống ERP bên ngoài.
- Viết bộ kiểm thử tự động đầu-cuối bằng Playwright xuyên qua nhiều tầng iframe và tự động sinh hồ sơ bằng chứng nghiệm thu (Evidence).

## Chương 1: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` (Day 1–10 · Độ khó 2/5)
> **Mục tiêu:** Nắm vững hệ thống thư viện giao diện phía khách của intra-mart, kỹ thuật điều khiển cửa sổ hộp thoại lồng nhiều khung iframe và tuân thủ nghiêm ngặt chính sách bảo mật trình duyệt.
### Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME (10 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện
- **Day 5** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi
- **Day 6** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn
- **Day 9** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt
- **Day 10** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Giao Diện `IM-UI`, Lưới `ListTable`, Bộ Gõ `IME`, Đa Tầng `iframe` & Tương Thích CSP

## Chương 2: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) (Day 11–19 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ nghệ thuật xuất bản chứng từ in ấn khắt khe của doanh nghiệp Nhật: căn khít từng milimet khung kẻ ô, con dấu Hanko, phông chữ Kanji nhúng sẵn và tệp Excel hàng vạn dòng.
### Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ (9 ngày · chiến lược `component`)
- **Day 11** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`
- **Day 12** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô
- **Day 17** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`
- **Day 18** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang
- **Day 19** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Biểu Mẫu `Chohyo PDF`, `POI SXSSF`, Xử Lý Ký Tự `MS932 / JIS2004` & Hàng Đợi Báo Cáo Lớn

## Chương 3: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 (Day 20–34 · Độ khó 2/5)
> **Mục tiêu:** Đặt intra-mart vào trung tâm hệ sinh thái công nghệ thông tin của tập đoàn: kết nối định danh tập trung, đồng bộ ERP hai chiều và tự động hóa kiểm thử hồi quy đa khung.
### Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp (6 ngày · chiến lược `component`)
- **Day 20** [concept · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ
- **Day 22** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát
- **Day 24** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork`
- **Day 25** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Tích Hợp Hệ Thống Ngoài: Treo Luồng Web Khi Đích `ERP` Bảo Trì, Lệch Múi Giờ Chuỗi `ISO-8601` & Quản Lý Hàng Đợi Thư Chết (`DLQ`)
### Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 (9 ngày · chiến lược `component`)
- **Day 26** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật
- **Day 28** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp
- **Day 29** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy
- **Day 30** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`
- **Day 31** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`
- **Day 32** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`
- **Day 33** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ`
- **Day 34** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Ngày 4/4): Chiến Dịch Kiểm Thử Đầu-Cuối Bằng `Playwright` Xuyên Đa `iframe`, Kiểm Tra Tệp `PDF/Excel` Xuất Ra & Xuất Hồ Sơ Nghiệm Thu
