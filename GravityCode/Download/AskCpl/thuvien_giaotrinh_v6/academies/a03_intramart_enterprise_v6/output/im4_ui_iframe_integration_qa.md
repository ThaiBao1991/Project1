# Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright

> **Mã khóa:** `im4_ui_iframe_integration_qa` · **Tổng số ngày:** 34 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** im1_arch_setup_security_master, im2_script_java_frameworks, im3_workflow_forma_bis_logic
> **Mục tiêu:** Chinh phục các yêu cầu kỹ thuật khắt khe nhất về trải nghiệm người dùng, biểu mẫu in ấn và tích hợp hệ thống trong dự án doanh nghiệp Nhật Bản: thiết kế màn hình chuẩn `IM-UI` / `CSJS` hỗ trợ bộ gõ `IME`, điều khiển DOM đa tầng `iframe` tuân thủ `CSP`, kết xuất chứng từ `Chohyo PDF` có ô dấu `Hanko` (`IM-PDFDesigner`, font `JIS2004`) và sổ kê `Apache POI SXSSF`, tích hợp đăng nhập một lần `SSO` (`SAML 2.0` / `OIDC`), đồng bộ hai chiều với `ERP` và tự động hóa kiểm thử kèm xuất bằng chứng nghiệm thu bằng `Playwright`.

> **Lưu ý môi trường / an toàn:** Thực hành trọn vẹn trên máy cá nhân với Docker (iAP + Keycloak SSO + Mock ERP) và Node.js + Playwright.

# Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP`

## Day 1 — Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái chuẩn của nền tảng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn (Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì đổ mã HTML trang đăn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung giao diện mẫu tuân thủ quy chuẩn thiết kế hãng `imui_standard_screen_kit`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung giao diện mẫu tuân thủ quy chuẩn thiết kế hãng `imui_standard_screen_kit`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái chuẩn của nền tảng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung giao diện mẫu tuân thủ quy chuẩn thiết kế hãng `imui_standard_screen_kit`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung giao diện mẫu tuân thủ quy chuẩn thiết kế hãng `imui_standard_screen_kit`

**Tags:** #im4_ui_iframe_integration_qa #day1 #imui_design_system #screen_design_v72 #japanese_erp_ux

---

## Day 2 — Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì đổ mã HTML trang đăng nhập vào hộp thoại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)): Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng (Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như bảng tính.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện gọi Ajax an toàn phiên đăng nhập `im_csjs_ajax_client.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện gọi Ajax an toàn phiên đăng nhập `im_csjs_ajax_client.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt tha
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì đổ mã HTML trang đăng nhập vào hộp thoại.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện gọi Ajax an toàn phiên đăng nhập `im_csjs_ajax_client.js`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện gọi Ajax an toàn phiên đăng nhập `im_csjs_ajax_client.js`

**Tags:** #im4_ui_iframe_integration_qa #day2 #csjs_ajax_wrapper #session_expired_json #imui_loading_mask

---

## Day 3 — Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như bảng tính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)): Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái c; Day 2 (Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn): Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện (Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toàn độ rộng sang nửa đ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình lưới kế hoạch cung ứng sửa nhanh tại chỗ `imui_frozen_grid_screen`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình lưới kế hoạch cung ứng sửa nhanh tại chỗ `imui_frozen_grid_screen`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như bảng tính.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình lưới kế hoạch cung ứng sửa nhanh tại chỗ `imui_frozen_grid_screen`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình lưới kế hoạch cung ứng sửa nhanh tại chỗ `imui_frozen_grid_screen`

**Tags:** #im4_ui_iframe_integration_qa #day3 #imui_list_table #frozen_columns_grid #inline_row_editing

---

## Day 4 — Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toàn độ rộng sang nửa độ rộng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)): Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái c; Day 2 (Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn): Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì ; Day 3 (Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng): Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi (Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích khi nâng cấp phiên bả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ tiện ích chuẩn hóa bộ gõ Nhật–Việt phía trình duyệt `ime_zenkaku_normalizer.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ tiện ích chuẩn hóa bộ gõ Nhật–Việt phía trình duyệt `ime_zenkaku_normalizer.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toàn độ rộng sang nửa độ rộng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ tiện ích chuẩn hóa bộ gõ Nhật–Việt phía trình duyệt `ime_zenkaku_normalizer.js`
- Sản phẩm đầu ra tự kiểm chứng: Bộ tiện ích chuẩn hóa bộ gõ Nhật–Việt phía trình duyệt `ime_zenkaku_normalizer.js`

**Tags:** #im4_ui_iframe_integration_qa #day4 #japanese_ime_events #zenkaku_hankaku #furigana_katakana

---

## Day 5 — Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích khi nâng cấp phiên bản nền tảng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)): Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái c; Day 2 (Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn): Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì ; Day 3 (Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng): Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như b; Day 4 (Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện): Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2` (Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàng không cần rời tay )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói chủ đề giao diện thương hiệu doanh nghiệp `corporate_imui_theme.css`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói chủ đề giao diện thương hiệu doanh nghiệp `corporate_imui_theme.css`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích khi nâng cấp phiên bản nền tảng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói chủ đề giao diện thương hiệu doanh nghiệp `corporate_imui_theme.css`
- Sản phẩm đầu ra tự kiểm chứng: Gói chủ đề giao diện thương hiệu doanh nghiệp `corporate_imui_theme.css`

**Tags:** #im4_ui_iframe_integration_qa #day5 #im_stylesheet_spec #custom_brand_theme #print_media_css

---

## Day 6 — Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàng không cần rời tay khỏi phím.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn): Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì ; Day 3 (Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng): Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như b; Day 4 (Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện): Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toà; Day 5 (Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi): Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền (Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo mật và đa ngôn ngữ c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình nhập chứng từ điều khiển hoàn toàn bằng bàn phím `keyboard_first_voucher_ui`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình nhập chứng từ điều khiển hoàn toàn bằng bàn phím `keyboard_first_voucher_ui`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàng không cần rời tay khỏi phím.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình nhập chứng từ điều khiển hoàn toàn bằng bàn phím `keyboard_first_voucher_ui`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình nhập chứng từ điều khiển hoàn toàn bằng bàn phím `keyboard_first_voucher_ui`

**Tags:** #im4_ui_iframe_integration_qa #day6 #imui_tree_picker #master_lookup_modal #keyboard_tab_order

---

## Day 7 — Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo mật và đa ngôn ngữ của intra-mart.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng): Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như b; Day 4 (Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện): Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toà; Day 5 (Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi): Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích k; Day 6 (Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`): Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn (Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham chiếu chéo hoặc rò )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun bảng phân bổ nguồn lực kéo thả viết bằng `Vue 3` trên `iAP` `iap_vue_resource_board`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun bảng phân bổ nguồn lực kéo thả viết bằng `Vue 3` trên `iAP` `iap_vue_resource_board`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo mật và đa ngôn ngữ của intra-mart.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun bảng phân bổ nguồn lực kéo thả viết bằng `Vue 3` trên `iAP` `iap_vue_resource_board`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun bảng phân bổ nguồn lực kéo thả viết bằng `Vue 3` trên `iAP` `iap_vue_resource_board`

**Tags:** #im4_ui_iframe_integration_qa #day7 #vue3_on_iap #spa_island_intramart #typescript_csjs_build

---

## Day 8 — Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham chiếu chéo hoặc rò rỉ bộ nhớ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện): Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toà; Day 5 (Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi): Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích k; Day 6 (Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`): Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàn; Day 7 (Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền): Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt (Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện hoạt động trơn tru dưới )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ điều phối thông điệp xuyên đa khung `iframe` an toàn `im_iframe_bus_bridge.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ điều phối thông điệp xuyên đa khung `iframe` an toàn `im_iframe_bus_bridge.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham chiếu chéo hoặc rò rỉ bộ nhớ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ điều phối thông điệp xuyên đa khung `iframe` an toàn `im_iframe_bus_bridge.js`
- Sản phẩm đầu ra tự kiểm chứng: Bộ điều phối thông điệp xuyên đa khung `iframe` an toàn `im_iframe_bus_bridge.js`

**Tags:** #im4_ui_iframe_integration_qa #day8 #nested_iframe_dom #safe_postmessage_im #workflow_modal_frame

---

## Day 9 — Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện hoạt động trơn tru dưới tiêu chuẩn bảo mật ngân hàng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 5 (Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi): Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích k; Day 6 (Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`): Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàn; Day 7 (Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền): Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo ; Day 8 (Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn): Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Giao Diện `IM-UI`, Lưới `ListTable`, Bộ Gõ `IME`, Đa Tầng `iframe` & Tương Thích CSP (Tổng hợp bộ quy chuẩn xây dựng tầng giao diện người dùng mượt mà, chuẩn phong cách doanh nghiệp Nhật Bản.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ rà soát & bộ mẫu giao diện sạch lỗi `CSP` `im_csp_clean_ui_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ rà soát & bộ mẫu giao diện sạch lỗi `CSP` `im_csp_clean_ui_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện hoạt động trơn tru dưới tiêu chuẩn bảo mật ngân hàng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ rà soát & bộ mẫu giao diện sạch lỗi `CSP` `im_csp_clean_ui_pack`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ rà soát & bộ mẫu giao diện sạch lỗi `CSP` `im_csp_clean_ui_pack`

**Tags:** #im4_ui_iframe_integration_qa #day9 #intramart_csp_nonce #inline_script_removal #iframe_memory_cleanup

---

## Day 10 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Giao Diện `IM-UI`, Lưới `ListTable`, Bộ Gõ `IME`, Đa Tầng `iframe` & Tương Thích CSP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 1: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp bộ quy chuẩn xây dựng tầng giao diện người dùng mượt mà, chuẩn phong cách doanh nghiệp Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 6 (Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`): Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàn; Day 7 (Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền): Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo ; Day 8 (Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn): Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham; Day 9 (Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt): Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện hoạt
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói thư viện giao diện chuẩn hóa sẵn sàng cho dự án `ch01_im_frontend_core`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói thư viện giao diện chuẩn hóa sẵn sàng cho dự án `ch01_im_frontend_core`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp bộ quy chuẩn xây dựng tầng giao diện người dùng mượt mà, chuẩn phong cách doanh nghiệp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Giao Diện `IM-UI`, Lưới `ListTable`, Bộ Gõ `IME`, Đa Tầng `iframe` & Tương Thích CSP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp bộ quy chuẩn xây dựng tầng giao diện người dùng mượt mà, chuẩn phong cách doanh nghiệp Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói thư viện giao diện chuẩn hóa sẵn sàng cho dự án `ch01_im_frontend_core`
- Sản phẩm đầu ra tự kiểm chứng: Gói thư viện giao diện chuẩn hóa sẵn sàng cho dự án `ch01_im_frontend_core`

**Tags:** #im4_ui_iframe_integration_qa #day10 #review #imui_csjs #nested_iframes #csp_compliance

---

# Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`)

## Day 11 — Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng cuối trang và con dấu điện tử.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa (Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji hiếm và dấu tiếng Việ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ phôi chứng từ mua sắm chuẩn Nhật Bản `chohyo_purchase_order_pdf`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ phôi chứng từ mua sắm chuẩn Nhật Bản `chohyo_purchase_order_pdf`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng cuối trang và con dấu điện tử.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ phôi chứng từ mua sắm chuẩn Nhật Bản `chohyo_purchase_order_pdf`
- Sản phẩm đầu ra tự kiểm chứng: Bộ phôi chứng từ mua sắm chuẩn Nhật Bản `chohyo_purchase_order_pdf`

**Tags:** #im4_ui_iframe_integration_qa #day11 #im_pdfdesigner #japanese_chohyo_form #page_break_subtotals

---

## Day 12 — Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji hiếm và dấu tiếng Việt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`): Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục (Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn trên hệ thống.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ kết xuất chứng từ PDF đa ngôn ngữ có kiểm tra toàn vẹn `MultilangPdfExportService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ kết xuất chứng từ PDF đa ngôn ngữ có kiểm tra toàn vẹn `MultilangPdfExportService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Ka
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji hiếm và dấu tiếng Việt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ kết xuất chứng từ PDF đa ngôn ngữ có kiểm tra toàn vẹn `MultilangPdfExportService.java`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ kết xuất chứng từ PDF đa ngôn ngữ có kiểm tra toàn vẹn `MultilangPdfExportService.java`

**Tags:** #im4_ui_iframe_integration_qa #day12 #cjk_font_embedding #pdf_tamper_seal #jis2004_pdf_render

---

## Day 13 — Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn trên hệ thống.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`): Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng c; Day 12 (Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa): Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫ (Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dưới 30MB RAM.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun in gộp phiếu xuất kho kèm mã `QR` định danh `QrBatchPdfMerger.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun in gộp phiếu xuất kho kèm mã `QR` định danh `QrBatchPdfMerger.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn trên hệ thống.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun in gộp phiếu xuất kho kèm mã `QR` định danh `QrBatchPdfMerger.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun in gộp phiếu xuất kho kèm mã `QR` định danh `QrBatchPdfMerger.java`

**Tags:** #im4_ui_iframe_integration_qa #day13 #chohyo_qrcode_stamp #batch_pdf_concat #warehouse_slip_pdf

---

## Day 14 — Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dưới 30MB RAM.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`): Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng c; Day 12 (Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa): Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji h; Day 13 (Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục): Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức (Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không làm hỏng định dạng gố)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ xuất sổ cái kế toán tốc độ cao bằng `SXSSFWorkbook` `StreamingExcelExporter.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ xuất sổ cái kế toán tốc độ cao bằng `SXSSFWorkbook` `StreamingExcelExporter.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tố
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dưới 30MB RAM.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ xuất sổ cái kế toán tốc độ cao bằng `SXSSFWorkbook` `StreamingExcelExporter.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ xuất sổ cái kế toán tốc độ cao bằng `SXSSFWorkbook` `StreamingExcelExporter.java`

**Tags:** #im4_ui_iframe_integration_qa #day14 #apache_poi_sxssf #low_memory_xlsx #currency_cell_styles

---

## Day 15 — Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không làm hỏng định dạng gốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 11 (Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`): Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng c; Day 12 (Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa): Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji h; Day 13 (Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục): Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn tr; Day 14 (Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫): Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dướ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô (Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa và nạp lại trong một)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun trộn dữ liệu vào mẫu báo cáo quản trị `TemplateWorkbookFiller.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun trộn dữ liệu vào mẫu báo cáo quản trị `TemplateWorkbookFiller.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không làm hỏng định dạng gốc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun trộn dữ liệu vào mẫu báo cáo quản trị `TemplateWorkbookFiller.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun trộn dữ liệu vào mẫu báo cáo quản trị `TemplateWorkbookFiller.java`

**Tags:** #im4_ui_iframe_integration_qa #day15 #poi_template_fill #formula_recalculation #print_area_preserve

---

## Day 16 — Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa và nạp lại trong một lần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa): Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji h; Day 13 (Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục): Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn tr; Day 14 (Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫): Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dướ; Day 15 (Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức): Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module` (Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệp CSV giữa hệ thống )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm tra và chú thích lỗi tệp nhập liệu `ExcelImportRowValidator.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm tra và chú thích lỗi tệp nhập liệu `ExcelImportRowValidator.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa và nạp lại trong một lần.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm tra và chú thích lỗi tệp nhập liệu `ExcelImportRowValidator.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm tra và chú thích lỗi tệp nhập liệu `ExcelImportRowValidator.java`

**Tags:** #im4_ui_iframe_integration_qa #day16 #excel_import_validation #cell_error_annotation #bulk_upload_feedback

---

## Day 17 — Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệp CSV giữa hệ thống Nhật.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục): Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn tr; Day 14 (Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫): Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dướ; Day 15 (Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức): Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không l; Day 16 (Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô): Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang (Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo tải tệp ngay khi hoàn tất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chuyển đổi mã hóa CSV chống lỗi sóng ký tự `ms932_utf8bom_csv_codec.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chuyển đổi mã hóa CSV chống lỗi sóng ký tự `ms932_utf8bom_csv_codec.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệp CSV giữa hệ thống Nhật.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chuyển đổi mã hóa CSV chống lỗi sóng ký tự `ms932_utf8bom_csv_codec.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ chuyển đổi mã hóa CSV chống lỗi sóng ký tự `ms932_utf8bom_csv_codec.java`

**Tags:** #im4_ui_iframe_integration_qa #day17 #ms932_wave_dash_fix #utf8_bom_excel #im_graph_module

---

## Day 18 — Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo tải tệp ngay khi hoàn tất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫): Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dướ; Day 15 (Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức): Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không l; Day 16 (Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô): Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa ; Day 17 (Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`): Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Biểu Mẫu `Chohyo PDF`, `POI SXSSF`, Xử Lý Ký Tự `MS932 / JIS2004` & Hàng Đợi Báo Cáo Lớn (Tổng hợp trọn bộ giải pháp xuất bản báo cáo và chứng từ đạt độ chính xác tuyệt đối của dự án Nhật Bản.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ xếp hàng kết xuất chứng từ lô lớn `AsyncReportCenterService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ xếp hàng kết xuất chứng từ lô lớn `AsyncReportCenterService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo tải tệp ngay khi hoàn tất.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ xếp hàng kết xuất chứng từ lô lớn `AsyncReportCenterService.java`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ xếp hàng kết xuất chứng từ lô lớn `AsyncReportCenterService.java`

**Tags:** #im4_ui_iframe_integration_qa #day18 #async_report_queue #http_timeout_avoidance #batch_pdf_archive

---

## Day 19 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Biểu Mẫu `Chohyo PDF`, `POI SXSSF`, Xử Lý Ký Tự `MS932 / JIS2004` & Hàng Đợi Báo Cáo Lớn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 2: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp trọn bộ giải pháp xuất bản báo cáo và chứng từ đạt độ chính xác tuyệt đối của dự án Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức): Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không l; Day 16 (Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô): Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa ; Day 17 (Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`): Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệ; Day 18 (Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang): Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo tải t
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện xuất chứng từ PDF/Excel/CSV chuẩn doanh nghiệp `ch02_chohyo_export_suite`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện xuất chứng từ PDF/Excel/CSV chuẩn doanh nghiệp `ch02_chohyo_export_suite`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp trọn bộ giải pháp xuất bản báo cáo và chứng từ đạt độ chính xác tuyệt đối của dự án Nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Biểu Mẫu `Chohyo PDF`, `POI SXSSF`, Xử Lý Ký Tự `MS932 / JIS2004` & Hàng Đợi Báo Cáo Lớn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp trọn bộ giải pháp xuất bản báo cáo và chứng từ đạt độ chính xác tuyệt đối của dự án Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện xuất chứng từ PDF/Excel/CSV chuẩn doanh nghiệp `ch02_chohyo_export_suite`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện xuất chứng từ PDF/Excel/CSV chuẩn doanh nghiệp `ch02_chohyo_export_suite`

**Tags:** #im4_ui_iframe_integration_qa #day19 #review #im_pdfdesigner #apache_poi_sxssf #ms932_encoding

---

# Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4

## Day 20 — Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của intra-mart không cần nhập lại mật khẩu.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ (Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết thúc an toàn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình liên kết định danh `OIDC/SAML` chạy thử với `Keycloak` Docker `iap_sso_keycloak_lab`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình liên kết định danh `OIDC/SAML` chạy thử với `Keycloak` Docker `iap_sso_keycloak_lab`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của intra-mart không cần nhập lại mật khẩu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình liên kết định danh `OIDC/SAML` chạy thử với `Keycloak` Docker `iap_sso_keycloak_lab`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình liên kết định danh `OIDC/SAML` chạy thử với `Keycloak` Docker `iap_sso_keycloak_lab`

**Tags:** #im4_ui_iframe_integration_qa #day20 #iap_saml2_sso #oidc_entra_keycloak #auto_login_plugin

---

## Day 21 — Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết thúc an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ): Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa (Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart cũng bị vô hiệu hóa đ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ lọc đồng bộ đăng xuất và chuyển tiếp thẻ xác thực `SloTokenRelayFilter.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ lọc đồng bộ đăng xuất và chuyển tiếp thẻ xác thực `SloTokenRelayFilter.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết thúc an toàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ lọc đồng bộ đăng xuất và chuyển tiếp thẻ xác thực `SloTokenRelayFilter.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ lọc đồng bộ đăng xuất và chuyển tiếp thẻ xác thực `SloTokenRelayFilter.java`

**Tags:** #im4_ui_iframe_integration_qa #day21 #single_logout_slo #oauth2_token_relay #federated_session_im

---

## Day 22 — Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart cũng bị vô hiệu hóa đồng bộ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ): Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của; Day 21 (Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ): Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát (Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh toán về hiển thị trên)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tác vụ đồng bộ danh bạ `LDAP` sang `Common Master` `LdapCommonMasterSyncJob.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tác vụ đồng bộ danh bạ `LDAP` sang `Common Master` `LdapCommonMasterSyncJob.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart cũng bị vô hiệu hóa đồng bộ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tác vụ đồng bộ danh bạ `LDAP` sang `Common Master` `LdapCommonMasterSyncJob.java`
- Sản phẩm đầu ra tự kiểm chứng: Tác vụ đồng bộ danh bạ `LDAP` sang `Common Master` `LdapCommonMasterSyncJob.java`

**Tags:** #im4_ui_iframe_integration_qa #day22 #ldap_ad_sync #account_disable_sync #identity_lifecycle_im

---

## Day 23 — Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh toán về hiển thị trên hồ sơ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ): Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của; Day 21 (Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ): Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết t; Day 22 (Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa): Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork` (Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác thực mở thẳng màn hình du)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tích hợp hai chiều ERP có cơ chế thử lại an toàn `ErpBidirectionalConnector.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tích hợp hai chiều ERP có cơ chế thử lại an toàn `ErpBidirectionalConnector.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh toán về hiển thị trên hồ sơ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tích hợp hai chiều ERP có cơ chế thử lại an toàn `ErpBidirectionalConnector.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tích hợp hai chiều ERP có cơ chế thử lại an toàn `ErpBidirectionalConnector.java`

**Tags:** #im4_ui_iframe_integration_qa #day23 #erp_sap_integration #idempotency_key_rest #status_callback_webhook

---

## Day 24 — Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác thực mở thẳng màn hình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ): Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của; Day 21 (Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ): Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết t; Day 22 (Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa): Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart c; Day 23 (Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát): Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Gỡ Bẫy Tích Hợp Hệ Thống Ngoài: Treo Luồng Web Khi Đích `ERP` Bảo Trì, Lệch Múi Giờ Chuỗi `ISO-8601` & Quản Lý Hàng Đợi Thư Chết (`DLQ`) (Áp dụng ngắt mạch tạm thời khi hệ thống đối tác ngưng phản hồi và cung cấp màn hình cho quản trị viên bấm gửi lại các bả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ gửi thông báo `Teams/Chatwork` & cổng nhận `Webhook` có chữ ký `ChatopsWebhookService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ gửi thông báo `Teams/Chatwork` & cổng nhận `Webhook` có chữ ký `ChatopsWebhookService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác thực mở thẳng màn hình duyệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ gửi thông báo `Teams/Chatwork` & cổng nhận `Webhook` có chữ ký `ChatopsWebhookService.java`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ gửi thông báo `Teams/Chatwork` & cổng nhận `Webhook` có chữ ký `ChatopsWebhookService.java`

**Tags:** #im4_ui_iframe_integration_qa #day24 #hmac_webhook_verify #teams_chatwork_notify #enterprise_chatops

---

## Day 25 — Gỡ Bẫy Tích Hợp Hệ Thống Ngoài: Treo Luồng Web Khi Đích `ERP` Bảo Trì, Lệch Múi Giờ Chuỗi `ISO-8601` & Quản Lý Hàng Đợi Thư Chết (`DLQ`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng ngắt mạch tạm thời khi hệ thống đối tác ngưng phản hồi và cung cấp màn hình cho quản trị viên bấm gửi lại các bản tin lỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ): Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết t; Day 22 (Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa): Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart c; Day 23 (Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát): Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh t; Day 24 (Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork`): Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác thực 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng điều khiển giám sát & phát lại bản tin tích hợp lỗi `IntegrationDlqConsole`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng điều khiển giám sát & phát lại bản tin tích hợp lỗi `IntegrationDlqConsole`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng ngắt mạch tạm thời khi hệ thống đối tác ngưng phản hồi và cung cấp màn hình cho quản tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Tích Hợp Hệ Thống Ngoài: Treo Luồng Web Khi Đích `ERP` Bảo Trì, Lệch Múi Giờ Chuỗi `ISO-8601` & Quản Lý Hàng Đợi Thư Chết (`DLQ`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng ngắt mạch tạm thời khi hệ thống đối tác ngưng phản hồi và cung cấp màn hình cho quản trị viên bấm gửi lại các bản tin lỗi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng điều khiển giám sát & phát lại bản tin tích hợp lỗi `IntegrationDlqConsole`
- Sản phẩm đầu ra tự kiểm chứng: Bảng điều khiển giám sát & phát lại bản tin tích hợp lỗi `IntegrationDlqConsole`

**Tags:** #im4_ui_iframe_integration_qa #day25 #circuit_breaker_im #dead_letter_replay #timezone_iso8601_fix

---

## Day 26 — Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe` động mà không dùng lệnh ngủ cứng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật (Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt và tự điền vào tệp bi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung Page Object điều khiển đa khung `iframe` `im_playwright_frame_pom.ts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung Page Object điều khiển đa khung `iframe` `im_playwright_frame_pom.ts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `if
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe` động mà không dùng lệnh ngủ cứng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung Page Object điều khiển đa khung `iframe` `im_playwright_frame_pom.ts`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung Page Object điều khiển đa khung `iframe` `im_playwright_frame_pom.ts`

**Tags:** #im4_ui_iframe_integration_qa #day26 #playwright_framelocator #intramart_e2e_pom #stable_grid_wait

---

## Day 27 — Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt và tự điền vào tệp biên bản nghiệm thu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định): Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp (Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì phải mở mắt kiểm tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ chạy kiểm thử đa vai trò & sinh báo cáo bằng chứng `im_evidence_generator.ts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ chạy kiểm thử đa vai trò & sinh báo cáo bằng chứng `im_evidence_generator.ts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước du
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt và tự điền vào tệp biên bản nghiệm thu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ chạy kiểm thử đa vai trò & sinh báo cáo bằng chứng `im_evidence_generator.ts`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ chạy kiểm thử đa vai trò & sinh báo cáo bằng chứng `im_evidence_generator.ts`

**Tags:** #im4_ui_iframe_integration_qa #day27 #multi_role_storagestate #japanese_test_evidence #automated_uat_pack

---

## Day 28 — Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì phải mở mắt kiểm tra thủ công từng trang.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định): Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe`; Day 27 (Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật): Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt v
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy (Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy song song nhiều luồ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kiểm chứng tự động nội dung PDF/Excel tải xuống `playwright_chohyo_verifier.ts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kiểm chứng tự động nội dung PDF/Excel tải xuống `playwright_chohyo_verifier.ts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì phải mở mắt kiểm tra thủ công từng trang.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kiểm chứng tự động nội dung PDF/Excel tải xuống `playwright_chohyo_verifier.ts`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kiểm chứng tự động nội dung PDF/Excel tải xuống `playwright_chohyo_verifier.ts`

**Tags:** #im4_ui_iframe_integration_qa #day28 #pdf_layout_assertion #visual_diff_snapshot #download_stream_test

---

## Day 29 — Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy song song nhiều luồng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định): Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe`; Day 27 (Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật): Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt v; Day 28 (Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp): Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright` (Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo chất lượng tự động.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ quy tắc khử lỗi chập chờn và cô lập dữ liệu kiểm thử `playwright_zero_flake_harness.ts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ quy tắc khử lỗi chập chờn và cô lập dữ liệu kiểm thử `playwright_zero_flake_harness.ts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy song song nhiều luồng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ quy tắc khử lỗi chập chờn và cô lập dữ liệu kiểm thử `playwright_zero_flake_harness.ts`
- Sản phẩm đầu ra tự kiểm chứng: Bộ quy tắc khử lỗi chập chờn và cô lập dữ liệu kiểm thử `playwright_zero_flake_harness.ts`

**Tags:** #im4_ui_iframe_integration_qa #day29 #flaky_test_elimination #parallel_seed_isolation #network_idle_sync

---

## Day 30 — Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo chất lượng tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định): Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe`; Day 27 (Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật): Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt v; Day 28 (Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp): Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì; Day 29 (Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy): Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO` (Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và lưới cố định cột.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Danh mục kiểm định tích hợp & chất lượng giao diện `ch03_integration_qa_gate.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Danh mục kiểm định tích hợp & chất lượng giao diện `ch03_integration_qa_gate.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo chất lượng tự động.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Danh mục kiểm định tích hợp & chất lượng giao diện `ch03_integration_qa_gate.md`
- Sản phẩm đầu ra tự kiểm chứng: Danh mục kiểm định tích hợp & chất lượng giao diện `ch03_integration_qa_gate.md`

**Tags:** #im4_ui_iframe_integration_qa #day30 #review #sso_saml_oidc #erp_connector #playwright_e2e

---

## Day 31 — Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và lưới cố định cột.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật): Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt v; Day 28 (Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp): Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì; Day 29 (Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy): Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy; Day 30 (Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`): Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF` (Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết không nghẽn bộ nhớ.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ giao diện cổng đơn hàng tích hợp `SSO` `cap4_sso_order_portal`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ giao diện cổng đơn hàng tích hợp `SSO` `cap4_sso_order_portal`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và lưới cố định cột.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ giao diện cổng đơn hàng tích hợp `SSO` `cap4_sso_order_portal`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ giao diện cổng đơn hàng tích hợp `SSO` `cap4_sso_order_portal`

**Tags:** #im4_ui_iframe_integration_qa #day31 #oidc_portal_login #csp_compliant_imui #delivery_schedule_grid

---

## Day 32 — Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết không nghẽn bộ nhớ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp): Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì; Day 29 (Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy): Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy; Day 30 (Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`): Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo; Day 31 (Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`): Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ` (Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịch vụ đích tạm dừng bảo tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun xuất bản chứng từ đặt hàng PDF & sổ kê Excel `cap4_order_chohyo_exporter`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun xuất bản chứng từ đặt hàng PDF & sổ kê Excel `cap4_order_chohyo_exporter`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi ti
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết không nghẽn bộ nhớ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun xuất bản chứng từ đặt hàng PDF & sổ kê Excel `cap4_order_chohyo_exporter`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun xuất bản chứng từ đặt hàng PDF & sổ kê Excel `cap4_order_chohyo_exporter`

**Tags:** #im4_ui_iframe_integration_qa #day32 #purchase_order_pdf #hanko_stamp_render #sxssf_reconcile_book

---

## Day 33 — Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịch vụ đích tạm dừng bảo trì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy): Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy; Day 30 (Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`): Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo; Day 31 (Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`): Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và ; Day 32 (Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`): Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết kh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Capstone Khóa 4 (Ngày 4/4): Chiến Dịch Kiểm Thử Đầu-Cuối Bằng `Playwright` Xuyên Đa `iframe`, Kiểm Tra Tệp `PDF/Excel` Xuất Ra & Xuất Hồ Sơ Nghiệm Thu (Chạy tự động trọn vẹn luồng đăng nhập SSO → tạo đơn → duyệt đa cấp → đồng bộ ERP → tải PDF kiểm tra nội dung văn bản và )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cầu nối đồng bộ ERP chịu lỗi kèm màn hình quản trị `DLQ` `cap4_resilient_erp_bridge`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cầu nối đồng bộ ERP chịu lỗi kèm màn hình quản trị `DLQ` `cap4_resilient_erp_bridge`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịch vụ đích tạm dừng bảo trì.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cầu nối đồng bộ ERP chịu lỗi kèm màn hình quản trị `DLQ` `cap4_resilient_erp_bridge`
- Sản phẩm đầu ra tự kiểm chứng: Cầu nối đồng bộ ERP chịu lỗi kèm màn hình quản trị `DLQ` `cap4_resilient_erp_bridge`

**Tags:** #im4_ui_iframe_integration_qa #day33 #erp_sync_connector #dlq_retry_screen #idempotent_order_push

---

## Day 34 — Capstone Khóa 4 (Ngày 4/4): Chiến Dịch Kiểm Thử Đầu-Cuối Bằng `Playwright` Xuyên Đa `iframe`, Kiểm Tra Tệp `PDF/Excel` Xuất Ra & Xuất Hồ Sơ Nghiệm Thu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 4: Giao Diện UI/CSJS, Đa Tầng iframe & CSP, Xuất Biểu Mẫu Excel/PDF Chuẩn Nhật, SSO/ERP & Kiểm Thử Playwright | Chương: Chương 3: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chạy tự động trọn vẹn luồng đăng nhập SSO → tạo đơn → duyệt đa cấp → đồng bộ ERP → tải PDF kiểm tra nội dung văn bản và xuất biên bản nghiệm thu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 30 (Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`): Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo; Day 31 (Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`): Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và ; Day 32 (Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`): Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết kh; Day 33 (Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ`): Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịch vụ 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động và hồ sơ bằng chứng nghiệm thu `cap4_portal_qa_certified_v1`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động và hồ sơ bằng chứng nghiệm thu `cap4_portal_qa_certified_v1`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chạy tự động trọn vẹn luồng đăng nhập SSO → tạo đơn → duyệt đa cấp → đồng bộ ERP → tải PDF kiểm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 4/4): Chiến Dịch Kiểm Thử Đầu-Cuối Bằng `Playwright` Xuyên Đa `iframe`, Kiểm Tra Tệp `PDF/Excel` Xuất Ra & Xuất Hồ Sơ Nghiệm Thu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy tự động trọn vẹn luồng đăng nhập SSO → tạo đơn → duyệt đa cấp → đồng bộ ERP → tải PDF kiểm tra nội dung văn bản và xuất biên bản nghiệm thu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động và hồ sơ bằng chứng nghiệm thu `cap4_portal_qa_certified_v1`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động và hồ sơ bằng chứng nghiệm thu `cap4_portal_qa_certified_v1`

**Tags:** #im4_ui_iframe_integration_qa #day34 #e2e_pdf_verification #iframe_approval_bot #uat_evidence_bundle

---
