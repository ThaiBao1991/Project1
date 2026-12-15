# 🏛️ Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến

> **Nhóm ngành:** `software_it` · **Tổng số phần:** 5 phần · **Tổng thời lượng:** 219 ngày (~1 giờ/ngày) · **Trùng lặp xuyên phần:** 0 lỗi đỏ

## ⭐ Bản Gộp 1 Thư Mục & 1 `index.html` Duy Nhất (Khuyên dùng)

- **File nạp vào AskCpl:** `intramart_complete_219d.v6.json` (hoặc `intramart_complete_219d.md`)
- **Quy mô:** **219 ngày liên tục** · **18 Chương** · **5 Phần** · Audit: **✅ 100/100 (0E/0W)**
- **Lợi ích:** Chứa toàn bộ khóa học trong **duy nhất 1 thư mục** và mở **1 trang `index.html`** có sẵn **bộ lọc theo 8 Phần + thu gọn Chương + tìm kiếm/Flashcard/Glossary xuyên suốt**.

**Triết lý tổ chức:** Nâng cấp toàn diện lộ trình `roadmap_intramart_72.md` (169 ngày cũ lặp khung 1..15) thành Học viện Thực chiến V6 gồm 5 Khóa học độc lập liên thông (0% trùng lặp, 100% nguyên tử, Điểm sức khỏe 100/100) bao phủ trọn vẹn cả hệ thống bảo trì `WebPlatform / AppFramework Ver.7.2` lẫn nền tảng hiện hành `iAP Accel Platform 2025–2026`: từ kiến trúc 3 tầng, dựng môi trường Docker, cấu hình Logging/JIS2004, Portal/ViewCreator, Access Security và `Application Common Master` đa thời điểm – kiêm nhiệm, tiến lên `Script Development Model (SSJS)`, `JavaEE / SAStruts + S2JDBC`, `TERASOLUNA Spring MVC + MyBatis3`, `Jobnet`, trái tim phê duyệt `IM-Workflow` + Plugin + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner`, giao diện đa tầng `iframe` chuẩn `CSP`, biểu mẫu chứng từ Nhật `Chohyo PDF / POI SXSSF`, `SSO (SAML/OIDC)`, kiểm thử `Playwright`, tối ưu `JVM/Deadlock`, đóng gói `.imm`, chiến lược di trú `Ver.7.2 → iAP` và Đại Đồ Án 10 ngày Hệ Thống Phê Duyệt Nhân Sự – Mua Sắm Đa Pháp Nhân.

**Công nghệ / Chuẩn mực mới nhất 2025–2026 đã tích hợp:**
- Đối chiếu song song intra-mart WebPlatform/AppFramework Ver.7.2 (bảo trì & nâng cấp) với iAP Accel Platform 2025–2026
- Kiến trúc chuẩn TERASOLUNA Server Framework (Spring MVC + MyBatis3 + REST OpenAPI) song hành cùng Script Development Model (SSJS)
- Tự động hóa quy trình phê duyệt điện tử Ringisho với IM-Workflow Plugin, IM-FormaDesigner, IM-BIS & IM-LogicDesigner
- Xử lý chuẩn ký tự Kanji mở rộng JIS2004 / MS932, biểu mẫu Chohyo PDF có khung dấu Hanko (IM-PDFDesigner) & Apache POI SXSSF
- Giao tiếp an toàn xuyên đa tầng iframe tuân thủ Content-Security-Policy (CSP), tích hợp OIDC/SAML 2.0 SSO & kiểm thử tự động Playwright sinh UAT Evidence
- Đóng gói mô-đun .imm chuẩn eBuilder/Maven, khử Deadlock giờ cao điểm chốt sổ và đường ống di trú In-Flight Matters từ Ver.7.2 sang iAP

**Lưu ý phần cứng / an toàn / pháp lý:**
- ⚠️ Thực hành mượt trên máy tính cá nhân phổ thông (RAM 8–16GB) qua môi trường Docker Compose mô phỏng cục bộ (Tomcat/Resin + PostgreSQL UTF-8 + Keycloak).
- ⚠️ Không sử dụng địa chỉ máy chủ nội bộ hay tài khoản quản trị riêng của khách hàng; mọi cấu hình đều dùng biến môi trường và dữ liệu mẫu độc lập.
- ⚠️ Các nghiệp vụ hợp đồng nhân sự, hóa đơn và lưu trữ chứng từ đối chiếu rõ quy định kiểm soát nội bộ và chuẩn mực kế toán hiệu lực 2025–2026.

## Danh sách các Phần / Khóa học thành phần

| # | Mã Phần | Tên Phần / Khóa học | Tiên quyết | Số ngày | Dải Day (Bản gộp) | Sức khỏe Audit | File lẻ |
|---|---|---|---|---:|---|---|---|
| 1 | `im1_arch_setup_security_master` | **Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master** | Không (từ số 0) | 50 | Day 1–50 | ✅ 100/100 (0E/0W) | `im1_arch_setup_security_master.v6.json` · `im1_arch_setup_security_master.toc.md` · `im1_arch_setup_security_master.md` |
| 2 | `im2_script_java_frameworks` | **Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet** | im1_arch_setup_security_master | 50 | Day 51–100 | ✅ 100/100 (0E/0W) | `im2_script_java_frameworks.v6.json` · `im2_script_java_frameworks.toc.md` · `im2_script_java_frameworks.md` |
| 3 | `im3_workflow_forma_bis_logic` | **Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner** | im1_arch_setup_security_master, im2_script_java_frameworks | 45 | Day 101–145 | ✅ 100/100 (0E/0W) | `im3_workflow_forma_bis_logic.v6.json` · `im3_workflow_forma_bis_logic.toc.md` · `im3_workflow_forma_bis_logic.md` |
| 4 | `im4_ui_iframe_integration_qa` | **Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright** | im1_arch_setup_security_master, im2_script_java_frameworks, im3_workflow_forma_bis_logic | 34 | Day 146–179 | ✅ 100/100 (0E/0W) | `im4_ui_iframe_integration_qa.v6.json` · `im4_ui_iframe_integration_qa.toc.md` · `im4_ui_iframe_integration_qa.md` |
| 5 | `im5_ops_migration_erp_capstone` | **Khóa 5: Tối Ưu JVM/DB/Deadlock, Đóng Gói eBuilder/imm, Di Trú Ver.7.2 Lên iAP Accel Platform & Đại Đồ Án Đa Pháp Nhân 10 Ngày** | im1_arch_setup_security_master, im2_script_java_frameworks, im3_workflow_forma_bis_logic, im4_ui_iframe_integration_qa | 40 | Day 180–219 | ✅ 100/100 (0E/0W) | `im5_ops_migration_erp_capstone.v6.json` · `im5_ops_migration_erp_capstone.toc.md` · `im5_ops_migration_erp_capstone.md` |

## Hướng dẫn học & Tải bài bằng AskCpl V6 (0-API Web Gemini / Grok)

1. **Cách gọn nhất (1 thư mục duy nhất):** Mở `AskCpl.py` → tab **`▶️ Tải Roadmap (Auto AI)`** → chọn file bản gộp `*.v6.json` → chọn **1 thư mục xuất duy nhất** (vd `DlData`) → chạy từ Day 1 (hoặc gõ `Từ Day: 121` nếu muốn nhảy thẳng sang Phần 2 AI/LLM). Tất cả sẽ gom vào chung 1 `index.html` có sẵn bộ lọc 8 Phần & thu gọn Chương!
2. **Cách tách lẻ từng khóa:** Nếu muốn xuất riêng từng phần, chọn file lẻ `k1_...v6.json`..`k8_...v6.json` và gán mỗi khóa 1 thư mục riêng.
