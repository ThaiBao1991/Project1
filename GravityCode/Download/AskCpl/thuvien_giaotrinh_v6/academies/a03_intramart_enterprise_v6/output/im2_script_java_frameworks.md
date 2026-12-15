# Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet

> **Mã khóa:** `im2_script_java_frameworks` · **Tổng số ngày:** 50 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** im1_arch_setup_security_master
> **Mục tiêu:** Làm chủ trọn vẹn cả hai mô hình phát triển ứng dụng cốt lõi của NTT Data intra-mart qua các thế hệ: `Script Development Model` (Server-side JS, thẻ `<imart>`, `TenantDatabase`, `PublicStorage`), khung `im-JavaEE` & `Seasar2` (`SAStruts`, `S2JDBC`, `Two-Way SQL`) trên Ver.7.2, kiến trúc hiện đại `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3` + `REST API`) trên `iAP Accel Platform`, cùng kỹ nghệ quản lý giao dịch đa nguồn dữ liệu và lập lịch chuỗi tác vụ chạy đêm `JobScheduler` / `Jobnet`.

> **Lưu ý môi trường / an toàn:** Thực hành trực tiếp trên eBuilder / Eclipse với JDK, PostgreSQL Docker cục bộ và bộ thư viện chuẩn của intra-mart.

# Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API

## Day 1 — Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên trình duyệt (`CSJS`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động (Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự HTML đặc biệt.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng tra cứu thông tin phiên đăng nhập đầu tiên `hello_jssp_inspector`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng tra cứu thông tin phiên đăng nhập đầu tiên `hello_jssp_inspector`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên trình duyệt (`CSJS`).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng tra cứu thông tin phiên đăng nhập đầu tiên `hello_jssp_inspector`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng tra cứu thông tin phiên đăng nhập đầu tiên `hello_jssp_inspector`

**Tags:** #im2_script_java_frameworks #day1 #script_dev_model #rhino_ssjs #jssp_init_lifecycle

---

## Day 2 — Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự HTML đặc biệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`): Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình (Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghiệm phần mềm Nhật Bản)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình danh sách thông báo nội bộ có lọc phân trang `jssp_notice_board`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình danh sách thông báo nội bộ có lọc phân trang `jssp_notice_board`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự HTML đặc biệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình danh sách thông báo nội bộ có lọc phân trang `jssp_notice_board`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình danh sách thông báo nội bộ có lọc phân trang `jssp_notice_board`

**Tags:** #im2_script_java_frameworks #day2 #imart_html_tags #xss_escaped_binding #presentation_page

---

## Day 3 — Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghiệm phần mềm Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`): Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên tr; Day 2 (Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động): Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax (Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạch sẽ dễ bảo trì.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng đăng ký văn phòng phẩm có bước xác nhận `jssp_confirm_wizard`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng đăng ký văn phòng phẩm có bước xác nhận `jssp_confirm_wizard`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghiệm phần mềm Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng đăng ký văn phòng phẩm có bước xác nhận `jssp_confirm_wizard`
- Sản phẩm đầu ra tự kiểm chứng: Luồng đăng ký văn phòng phẩm có bước xác nhận `jssp_confirm_wizard`

**Tags:** #im2_script_java_frameworks #day3 #imart_form_submit #japanese_confirm_screen #action_routing_jssp

---

## Day 4 — Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạch sẽ dễ bảo trì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`): Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên tr; Day 2 (Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động): Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự ; Day 3 (Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình): Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager` (Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của người đăng nhập.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói tiện ích kiểm tra đầu vào và trả về JSON chuẩn `ssjs_common_validators.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói tiện ích kiểm tra đầu vào và trả về JSON chuẩn `ssjs_common_validators.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạch sẽ dễ bảo trì.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói tiện ích kiểm tra đầu vào và trả về JSON chuẩn `ssjs_common_validators.js`
- Sản phẩm đầu ra tự kiểm chứng: Gói tiện ích kiểm tra đầu vào và trả về JSON chuẩn `ssjs_common_validators.js`

**Tags:** #im2_script_java_frameworks #day4 #ssjs_modulization #json_ajax_endpoint #code_reuse_jssp

---

## Day 5 — Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của người đăng nhập.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`): Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên tr; Day 2 (Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động): Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự ; Day 3 (Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình): Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghi; Day 4 (Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax): Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Kỹ Thuật Gỡ Lỗi Trực Tiếp `SSJS` Trên `eBuilder`: Đặt Điểm Dừng `Breakpoint`, Soi Biến `Scope` & Bẫy Chuyển Đổi Kiểu Số/Chuỗi Trong Rhino (Phát hiện lỗi ngầm khi nối đối tượng Java `java.lang.String` với chuỗi gốc JavaScript làm sai phép so sánh `===`.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun quản lý ngữ cảnh phiên & đa ngôn ngữ `ssjs_context_i18n_demo`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun quản lý ngữ cảnh phiên & đa ngôn ngữ `ssjs_context_i18n_demo`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của người đăng nhập.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun quản lý ngữ cảnh phiên & đa ngôn ngữ `ssjs_context_i18n_demo`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun quản lý ngữ cảnh phiên & đa ngôn ngữ `ssjs_context_i18n_demo`

**Tags:** #im2_script_java_frameworks #day5 #account_context_im #client_session_scope #message_manager_i18n

---

## Day 6 — Kỹ Thuật Gỡ Lỗi Trực Tiếp `SSJS` Trên `eBuilder`: Đặt Điểm Dừng `Breakpoint`, Soi Biến `Scope` & Bẫy Chuyển Đổi Kiểu Số/Chuỗi Trong Rhino
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát hiện lỗi ngầm khi nối đối tượng Java `java.lang.String` với chuỗi gốc JavaScript làm sai phép so sánh `===`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động): Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự ; Day 3 (Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình): Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghi; Day 4 (Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax): Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạ; Day 5 (Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager`): Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của người 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ bài tập gỡ 5 lỗi tương tác kiểu Java–Rhino `rhino_type_trap_fixes.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ bài tập gỡ 5 lỗi tương tác kiểu Java–Rhino `rhino_type_trap_fixes.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát hiện lỗi ngầm khi nối đối tượng Java `java.lang.String` với chuỗi gốc JavaScript làm sai p
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Gỡ Lỗi Trực Tiếp `SSJS` Trên `eBuilder`: Đặt Điểm Dừng `Breakpoint`, Soi Biến `Scope` & Bẫy Chuyển Đổi Kiểu Số/Chuỗi Trong Rhino
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện lỗi ngầm khi nối đối tượng Java `java.lang.String` với chuỗi gốc JavaScript làm sai phép so sánh `===`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ bài tập gỡ 5 lỗi tương tác kiểu Java–Rhino `rhino_type_trap_fixes.js`
- Sản phẩm đầu ra tự kiểm chứng: Bộ bài tập gỡ 5 lỗi tương tác kiểu Java–Rhino `rhino_type_trap_fixes.js`

**Tags:** #im2_script_java_frameworks #day6 #ssjs_remote_debug #java_js_string_trap #rhino_pitfalls

---

## Day 7 — Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào của trình duyệt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết (Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòng chi tiết nào vi ph)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tầng truy xuất kho dữ liệu danh mục thiết bị an toàn `ssjs_asset_dao.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tầng truy xuất kho dữ liệu danh mục thiết bị an toàn `ssjs_asset_dao.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào của trình duyệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tầng truy xuất kho dữ liệu danh mục thiết bị an toàn `ssjs_asset_dao.js`
- Sản phẩm đầu ra tự kiểm chứng: Tầng truy xuất kho dữ liệu danh mục thiết bị an toàn `ssjs_asset_dao.js`

**Tags:** #im2_script_java_frameworks #day7 #tenant_database_api #parameterized_sql_ssjs #resultset_mapping

---

## Day 8 — Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòng chi tiết nào vi phạm ràng buộc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`): Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn (Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu dài khi người dùng bấ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun lưu phiếu mượn thiết bị nhiều dòng nguyên tử `ssjs_atomic_voucher.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun lưu phiếu mượn thiết bị nhiều dòng nguyên tử `ssjs_atomic_voucher.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòng chi tiết nào vi phạm ràng buộc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun lưu phiếu mượn thiết bị nhiều dòng nguyên tử `ssjs_atomic_voucher.js`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun lưu phiếu mượn thiết bị nhiều dòng nguyên tử `ssjs_atomic_voucher.js`

**Tags:** #im2_script_java_frameworks #day8 #ssjs_transaction_api #master_detail_commit #rollback_safety

---

## Day 9 — Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu dài khi người dùng bấm xác nhận.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`): Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào; Day 8 (Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết): Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi (Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát khi cần.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tải lên và tải xuống chứng từ đính kèm `ssjs_secure_attachment.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tải lên và tải xuống chứng từ đính kèm `ssjs_secure_attachment.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu dài khi người dùng bấm xác nhận.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tải lên và tải xuống chứng từ đính kèm `ssjs_secure_attachment.js`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tải lên và tải xuống chứng từ đính kèm `ssjs_secure_attachment.js`

**Tags:** #im2_script_java_frameworks #day9 #public_storage_api #session_storage_temp #safe_file_upload

---

## Day 10 — Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát khi cần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`): Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào; Day 8 (Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết): Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòn; Day 9 (Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn): Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally` (Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài nguyên tệp/kết nối mọi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ gửi thư thông báo tự động có lưu nhật ký `ssjs_mail_dispatcher.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ gửi thư thông báo tự động có lưu nhật ký `ssjs_mail_dispatcher.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát khi cần.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ gửi thư thông báo tự động có lưu nhật ký `ssjs_mail_dispatcher.js`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ gửi thư thông báo tự động có lưu nhật ký `ssjs_mail_dispatcher.js`

**Tags:** #im2_script_java_frameworks #day10 #im_mail_sender #bilingual_mail_tpl #delivery_audit_log

---

## Day 11 — Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài nguyên tệp/kết nối mọi nhánh lỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`): Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào; Day 8 (Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết): Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòn; Day 9 (Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn): Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu d; Day 10 (Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi): Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu (Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun chạy hoàn chỉnh.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung kiểm định an toàn trang kịch bản `ssjs_csrf_resource_guard.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung kiểm định an toàn trang kịch bản `ssjs_csrf_resource_guard.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài nguyên tệp/kết nối mọi nhánh lỗi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung kiểm định an toàn trang kịch bản `ssjs_csrf_resource_guard.js`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung kiểm định an toàn trang kịch bản `ssjs_csrf_resource_guard.js`

**Tags:** #im2_script_java_frameworks #day11 #onetime_token_csrf #connection_leak_ssjs #defensive_jssp

---

## Day 12 — Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun chạy hoàn chỉnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết): Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòn; Day 9 (Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn): Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu d; Day 10 (Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi): Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát ; Day 11 (Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`): Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài ng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Ôn Tập Tích Lũy Chương 1: Hệ Thống Hóa Vòng Đời `JSSP`, Thẻ `<imart>`, `TenantDatabase`, `PublicStorage` & Chống Lỗi CSRF (Tổng kết phương pháp viết mã kịch bản máy chủ gọn sạch, dễ gỡ lỗi và quản lý chặt chẽ kết nối cơ sở dữ liệu.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng đặt phòng họp nội bộ viết bằng `SSJS` `ssjs_meeting_room_app`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng đặt phòng họp nội bộ viết bằng `SSJS` `ssjs_meeting_room_app`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun chạy hoàn chỉnh.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng đặt phòng họp nội bộ viết bằng `SSJS` `ssjs_meeting_room_app`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng đặt phòng họp nội bộ viết bằng `SSJS` `ssjs_meeting_room_app`

**Tags:** #im2_script_java_frameworks #day12 #room_booking_jssp #schedule_conflict_sql #ssjs_fullstack_lab

---

## Day 13 — Ôn Tập Tích Lũy Chương 1: Hệ Thống Hóa Vòng Đời `JSSP`, Thẻ `<imart>`, `TenantDatabase`, `PublicStorage` & Chống Lỗi CSRF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 1: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng kết phương pháp viết mã kịch bản máy chủ gọn sạch, dễ gỡ lỗi và quản lý chặt chẽ kết nối cơ sở dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 9 (Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn): Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu d; Day 10 (Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi): Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát ; Day 11 (Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`): Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài ng; Day 12 (Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu): Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun chạy h
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung mẫu phát triển nhanh mô-đun kịch bản `ch01_ssjs_starter_kit`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung mẫu phát triển nhanh mô-đun kịch bản `ch01_ssjs_starter_kit`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng kết phương pháp viết mã kịch bản máy chủ gọn sạch, dễ gỡ lỗi và quản lý chặt chẽ kết nối c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Hệ Thống Hóa Vòng Đời `JSSP`, Thẻ `<imart>`, `TenantDatabase`, `PublicStorage` & Chống Lỗi CSRF
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng kết phương pháp viết mã kịch bản máy chủ gọn sạch, dễ gỡ lỗi và quản lý chặt chẽ kết nối cơ sở dữ liệu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung mẫu phát triển nhanh mô-đun kịch bản `ch01_ssjs_starter_kit`
- Sản phẩm đầu ra tự kiểm chứng: Khung mẫu phát triển nhanh mô-đun kịch bản `ch01_ssjs_starter_kit`

**Tags:** #im2_script_java_frameworks #day13 #review #jssp_ssjs #tenant_database #public_storage

---

# Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts`

## Day 14 — Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp xử lý nghiệp vụ Java.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton` (Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn dữ liệu giữa hai ngư)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tra cứu danh mục nhà cung cấp theo chuẩn `im-JavaEE` `vendor_javaee_module`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tra cứu danh mục nhà cung cấp theo chuẩn `im-JavaEE` `vendor_javaee_module`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp xử lý nghiệp vụ Java.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tra cứu danh mục nhà cung cấp theo chuẩn `im-JavaEE` `vendor_javaee_module`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tra cứu danh mục nhà cung cấp theo chuẩn `im-JavaEE` `vendor_javaee_module`

**Tags:** #im2_script_java_frameworks #day14 #im_javaee_framework #service_controller #jsp_view_helper

---

## Day 15 — Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn dữ liệu giữa hai người dùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP): Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào (Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL và xác thực bằng chú)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ cấu hình `Seasar2` và bài kiểm chứng cô lập trạng thái đa luồng `s2container_scope_lab`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ cấu hình `Seasar2` và bài kiểm chứng cô lập trạng thái đa luồng `s2container_scope_lab`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn dữ liệu giữa hai người dùng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ cấu hình `Seasar2` và bài kiểm chứng cô lập trạng thái đa luồng `s2container_scope_lab`
- Sản phẩm đầu ra tự kiểm chứng: Bộ cấu hình `Seasar2` và bài kiểm chứng cô lập trạng thái đa luồng `s2container_scope_lab`

**Tags:** #im2_script_java_frameworks #day15 #seasar2_dicon #smart_deploy #singleton_thread_safety

---

## Day 16 — Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL và xác thực bằng chú thích.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP): Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp ; Day 15 (Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`): Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2` (Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặc thêm trường vào hệ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ quản lý phiếu yêu cầu mua hàng trên `SAStruts` `purchase_req_sastruts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ quản lý phiếu yêu cầu mua hàng trên `SAStruts` `purchase_req_sastruts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL và xác thực bằng chú thích.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ quản lý phiếu yêu cầu mua hàng trên `SAStruts` `purchase_req_sastruts`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ quản lý phiếu yêu cầu mua hàng trên `SAStruts` `purchase_req_sastruts`

**Tags:** #im2_script_java_frameworks #day16 #sastruts_action #execute_annotation #actionform_validation

---

## Day 17 — Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặc thêm trường vào hệ thống lâu năm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP): Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp ; Day 15 (Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`): Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn ; Day 16 (Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào): Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`) (Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng nhau trong cơ sở dữ liệu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ tay tra cứu và bản vá mẫu cho mô-đun `Struts` di sản `legacy_struts_patch_lab`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ tay tra cứu và bản vá mẫu cho mô-đun `Struts` di sản `legacy_struts_patch_lab`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặc thêm trường vào hệ thống lâu năm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ tay tra cứu và bản vá mẫu cho mô-đun `Struts` di sản `legacy_struts_patch_lab`
- Sản phẩm đầu ra tự kiểm chứng: Sổ tay tra cứu và bản vá mẫu cho mô-đun `Struts` di sản `legacy_struts_patch_lab`

**Tags:** #im2_script_java_frameworks #day17 #struts_integration_im #mascot_ui_bridge #legacy_java_maint

---

## Day 18 — Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng nhau trong cơ sở dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP): Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp ; Day 15 (Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`): Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn ; Day 16 (Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào): Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL ; Day 17 (Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`): Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Gỡ Bẫy `SAStruts` & `Seasar2`: Lỗi `ClassCastException` Khi `Hotdeploy`, Lệch Tên Thuộc Tính camelCase & Mất Ngữ Cảnh Tenant Trong Luồng Phụ (Cấu hình đúng ranh giới nạp lớp trong quá trình phát triển và truyền tường minh ngữ cảnh tài khoản khi tách tác vụ xử lý)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ lọc kiểm soát trình tự màn hình & chống gửi trùng `im72_token_sequence_guard`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ lọc kiểm soát trình tự màn hình & chống gửi trùng `im72_token_sequence_guard`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng nhau trong cơ sở dữ liệu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ lọc kiểm soát trình tự màn hình & chống gửi trùng `im72_token_sequence_guard`
- Sản phẩm đầu ra tự kiểm chứng: Bộ lọc kiểm soát trình tự màn hình & chống gửi trùng `im72_token_sequence_guard`

**Tags:** #im2_script_java_frameworks #day18 #double_submit_guard #screen_transition_check #unauthorized_access_spec

---

## Day 19 — Gỡ Bẫy `SAStruts` & `Seasar2`: Lỗi `ClassCastException` Khi `Hotdeploy`, Lệch Tên Thuộc Tính camelCase & Mất Ngữ Cảnh Tenant Trong Luồng Phụ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình đúng ranh giới nạp lớp trong quá trình phát triển và truyền tường minh ngữ cảnh tài khoản khi tách tác vụ xử lý.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`): Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn ; Day 16 (Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào): Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL ; Day 17 (Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`): Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặ; Day 18 (Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`)): Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng nhau
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập tình huống tái hiện và khắc phục lỗi nạp lớp `s2_hotdeploy_troubleshooter`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập tình huống tái hiện và khắc phục lỗi nạp lớp `s2_hotdeploy_troubleshooter`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình đúng ranh giới nạp lớp trong quá trình phát triển và truyền tường minh ngữ cảnh tài kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `SAStruts` & `Seasar2`: Lỗi `ClassCastException` Khi `Hotdeploy`, Lệch Tên Thuộc Tính camelCase & Mất Ngữ Cảnh Tenant Trong Luồng Phụ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình đúng ranh giới nạp lớp trong quá trình phát triển và truyền tường minh ngữ cảnh tài khoản khi tách tác vụ xử lý.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập tình huống tái hiện và khắc phục lỗi nạp lớp `s2_hotdeploy_troubleshooter`
- Sản phẩm đầu ra tự kiểm chứng: Tập tình huống tái hiện và khắc phục lỗi nạp lớp `s2_hotdeploy_troubleshooter`

**Tags:** #im2_script_java_frameworks #day19 #hotdeploy_classloader #property_naming_s2 #tenant_context_thread

---

## Day 20 — Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi đè đồng thời.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn (Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghép điều kiện tìm kiếm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp kho lưu trữ danh mục hợp đồng viết bằng `S2JDBC` `ContractJdbcService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp kho lưu trữ danh mục hợp đồng viết bằng `S2JDBC` `ContractJdbcService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chốn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi đè đồng thời.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp kho lưu trữ danh mục hợp đồng viết bằng `S2JDBC` `ContractJdbcService.java`
- Sản phẩm đầu ra tự kiểm chứng: Lớp kho lưu trữ danh mục hợp đồng viết bằng `S2JDBC` `ContractJdbcService.java`

**Tags:** #im2_script_java_frameworks #day20 #s2jdbc_manager #optimistic_version_lock #fluent_java_query

---

## Day 21 — Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghép điều kiện tìm kiếm động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao): Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi (Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (`iterate`).)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 8 tệp truy vấn báo cáo động chuẩn `Two-Way SQL` `vendor_search_2waysql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 8 tệp truy vấn báo cáo động chuẩn `Two-Way SQL` `vendor_search_2waysql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghép điều kiện tìm kiếm động.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 8 tệp truy vấn báo cáo động chuẩn `Two-Way SQL` `vendor_search_2waysql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ 8 tệp truy vấn báo cáo động chuẩn `Two-Way SQL` `vendor_search_2waysql`

**Tags:** #im2_script_java_frameworks #day21 #twoway_sql_japan #s2dao_sql_files #safe_bind_comments

---

## Day 22 — Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (`iterate`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao): Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi; Day 21 (Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn): Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghé
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn (Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết nối an toàn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kết xuất và cập nhật lô 50.000 dòng `S2BatchChunkProcessor.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kết xuất và cập nhật lô 50.000 dòng `S2BatchChunkProcessor.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (`iterate`).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kết xuất và cập nhật lô 50.000 dòng `S2BatchChunkProcessor.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kết xuất và cập nhật lô 50.000 dòng `S2BatchChunkProcessor.java`

**Tags:** #im2_script_java_frameworks #day22 #s2jdbc_batch_ops #cursor_iteration #server_pagination_im

---

## Day 23 — Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết nối an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao): Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi; Day 21 (Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn): Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghé; Day 22 (Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi): Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test (Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để lại rác.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ đồng bộ tỷ giá và danh mục vật tư qua `SOAP` `im72_soap_sync_service`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ đồng bộ tỷ giá và danh mục vật tư qua `SOAP` `im72_soap_sync_service`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết nối an toàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ đồng bộ tỷ giá và danh mục vật tư qua `SOAP` `im72_soap_sync_service`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ đồng bộ tỷ giá và danh mục vật tư qua `SOAP` `im72_soap_sync_service`

**Tags:** #im2_script_java_frameworks #day23 #im_webservice_guide #axis2_soap_wsdl #ws_timeout_handling

---

## Day 24 — Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để lại rác.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao): Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi; Day 21 (Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn): Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghé; Day 22 (Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi): Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (; Day 23 (Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn): Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp (Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùng và chuẩn hóa cột sắp xế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động tầng truy xuất dữ liệu `ContractServiceS2Test.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động tầng truy xuất dữ liệu `ContractServiceS2Test.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để lại rác.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động tầng truy xuất dữ liệu `ContractServiceS2Test.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động tầng truy xuất dữ liệu `ContractServiceS2Test.java`

**Tags:** #im2_script_java_frameworks #day24 #s2junit4_testing #transactional_test_rollback #twoway_sql_verify

---

## Day 25 — Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùng và chuẩn hóa cột sắp xếp an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn): Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghé; Day 22 (Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi): Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (; Day 23 (Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn): Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết ; Day 24 (Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test): Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `im-JavaEE`, `Seasar2 DI`, `SAStruts`, `S2JDBC` & Quy Chuẩn Two-Way SQL (Hệ thống hóa trọn bộ kỹ năng bảo trì và phát triển ứng dụng Java trên nền tảng intra-mart Ver.7.2.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ quét kiểm định an toàn tệp `Two-Way SQL` `scan_2waysql_safety.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ quét kiểm định an toàn tệp `Two-Way SQL` `scan_2waysql_safety.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùng và chuẩn hóa cột sắp xếp an toàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ quét kiểm định an toàn tệp `Two-Way SQL` `scan_2waysql_safety.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ quét kiểm định an toàn tệp `Two-Way SQL` `scan_2waysql_safety.py`

**Tags:** #im2_script_java_frameworks #day25 #twoway_dollar_hazard #s2jdbc_n_plus_1 #timestamp_mapping_fix

---

## Day 26 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `im-JavaEE`, `Seasar2 DI`, `SAStruts`, `S2JDBC` & Quy Chuẩn Two-Way SQL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 2: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa trọn bộ kỹ năng bảo trì và phát triển ứng dụng Java trên nền tảng intra-mart Ver.7.2.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi): Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (; Day 23 (Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn): Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết ; Day 24 (Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test): Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để ; Day 25 (Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp): Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùng và 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung mô-đun nghiệp vụ chuẩn `SAStruts + S2JDBC` `ch02_im72_java_reference`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung mô-đun nghiệp vụ chuẩn `SAStruts + S2JDBC` `ch02_im72_java_reference`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa trọn bộ kỹ năng bảo trì và phát triển ứng dụng Java trên nền tảng intra-mart Ver.7
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `im-JavaEE`, `Seasar2 DI`, `SAStruts`, `S2JDBC` & Quy Chuẩn Two-Way SQL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa trọn bộ kỹ năng bảo trì và phát triển ứng dụng Java trên nền tảng intra-mart Ver.7.2.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung mô-đun nghiệp vụ chuẩn `SAStruts + S2JDBC` `ch02_im72_java_reference`
- Sản phẩm đầu ra tự kiểm chứng: Khung mô-đun nghiệp vụ chuẩn `SAStruts + S2JDBC` `ch02_im72_java_reference`

**Tags:** #im2_script_java_frameworks #day26 #review #im_javaee #sastruts_s2jdbc #twoway_sql

---

# Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API

## Day 27 — Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `Spring IoC`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường (Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn ngữ chính xác từng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung dự án phân tầng chuẩn `TERASOLUNA` trên `iAP` `iap_terasoluna_blueprint`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung dự án phân tầng chuẩn `TERASOLUNA` trên `iAP` `iap_terasoluna_blueprint`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `Spring IoC`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung dự án phân tầng chuẩn `TERASOLUNA` trên `iAP` `iap_terasoluna_blueprint`
- Sản phẩm đầu ra tự kiểm chứng: Khung dự án phân tầng chuẩn `TERASOLUNA` trên `iAP` `iap_terasoluna_blueprint`

**Tags:** #im2_script_java_frameworks #day27 #terasoluna_gfw #spring_ioc_iap #layered_domain_arch

---

## Day 28 — Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn ngữ chính xác từng ô nhập.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra): Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `S
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA` (Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm trọng (ghi nhật ký v)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ điều khiển và kiểm tra hợp lệ hồ sơ ngân sách `BudgetRequestController.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ điều khiển và kiểm tra hợp lệ hồ sơ ngân sách `BudgetRequestController.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn ngữ chính xác từng ô nhập.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ điều khiển và kiểm tra hợp lệ hồ sơ ngân sách `BudgetRequestController.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ điều khiển và kiểm tra hợp lệ hồ sơ ngân sách `BudgetRequestController.java`

**Tags:** #im2_script_java_frameworks #day28 #spring_mvc_iap #jakarta_bean_validation #cross_field_validator

---

## Day 29 — Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm trọng (ghi nhật ký và chuyển trang lỗi).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra): Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `S; Day 28 (Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường): Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI` (Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn vào nền tảng.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cơ chế bắt ngoại lệ toàn cục & bảng mã lỗi nghiệp vụ `GlobalExceptionResolverConfig.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cơ chế bắt ngoại lệ toàn cục & bảng mã lỗi nghiệp vụ `GlobalExceptionResolverConfig.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm trọng (ghi nhật ký và chuyển trang lỗi).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cơ chế bắt ngoại lệ toàn cục & bảng mã lỗi nghiệp vụ `GlobalExceptionResolverConfig.java`
- Sản phẩm đầu ra tự kiểm chứng: Cơ chế bắt ngoại lệ toàn cục & bảng mã lỗi nghiệp vụ `GlobalExceptionResolverConfig.java`

**Tags:** #im2_script_java_frameworks #day29 #business_exception_gfw #result_messages_iap #central_error_handling

---

## Day 30 — Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn vào nền tảng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra): Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `S; Day 28 (Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường): Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn; Day 29 (Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`): Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider) (Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và Oracle trong dự án lớn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ API quản lý danh mục dự án kèm đặc tả OpenAPI `ProjectRestApiController.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ API quản lý danh mục dự án kèm đặc tả OpenAPI `ProjectRestApiController.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an to
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn vào nền tảng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ API quản lý danh mục dự án kèm đặc tả OpenAPI `ProjectRestApiController.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ API quản lý danh mục dự án kèm đặc tả OpenAPI `ProjectRestApiController.java`

**Tags:** #im2_script_java_frameworks #day30 #iap_rest_api #openapi_contract_iap #token_auth_filter

---

## Day 31 — Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và Oracle trong dự án lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra): Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `S; Day 28 (Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường): Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn; Day 29 (Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`): Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm ; Day 30 (Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`): Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn và
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Kiểm Thử Đơn Vị & Tích Hợp Trên `iAP`: Kết Hợp `JUnit 5`, `Mockito` Cho `Domain Service` & Kiểm Chứng MyBatis Mapper Trên DB Thực Hành (Xây dựng lưới an toàn kiểm thử tự động chạy dưới 10 giây trước mỗi lần đóng gói mô-đun bàn giao.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ `MyBatis3 Mapper` quản lý sổ cái chi phí phòng ban `ExpenseLedgerMapper.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ `MyBatis3 Mapper` quản lý sổ cái chi phí phòng ban `ExpenseLedgerMapper.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và Oracle trong dự án lớn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ `MyBatis3 Mapper` quản lý sổ cái chi phí phòng ban `ExpenseLedgerMapper.xml`
- Sản phẩm đầu ra tự kiểm chứng: Bộ `MyBatis3 Mapper` quản lý sổ cái chi phí phòng ban `ExpenseLedgerMapper.xml`

**Tags:** #im2_script_java_frameworks #day31 #mybatis3_iap #dynamic_xml_mapper #database_id_provider

---

## Day 32 — Kiểm Thử Đơn Vị & Tích Hợp Trên `iAP`: Kết Hợp `JUnit 5`, `Mockito` Cho `Domain Service` & Kiểm Chứng MyBatis Mapper Trên DB Thực Hành
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng lưới an toàn kiểm thử tự động chạy dưới 10 giây trước mỗi lần đóng gói mô-đun bàn giao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường): Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn; Day 29 (Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`): Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm ; Day 30 (Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`): Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn và; Day 31 (Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider)): Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và Orac
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động tầng Domain & Mapper `ExpenseDomainServiceTest.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động tầng Domain & Mapper `ExpenseDomainServiceTest.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng lưới an toàn kiểm thử tự động chạy dưới 10 giây trước mỗi lần đóng gói mô-đun bàn giao
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Đơn Vị & Tích Hợp Trên `iAP`: Kết Hợp `JUnit 5`, `Mockito` Cho `Domain Service` & Kiểm Chứng MyBatis Mapper Trên DB Thực Hành
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng lưới an toàn kiểm thử tự động chạy dưới 10 giây trước mỗi lần đóng gói mô-đun bàn giao.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động tầng Domain & Mapper `ExpenseDomainServiceTest.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động tầng Domain & Mapper `ExpenseDomainServiceTest.java`

**Tags:** #im2_script_java_frameworks #day32 #junit5_mockito_iap #mybatis_slice_test #domain_service_verify

---

## Day 33 — Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác nhau.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version` (Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dưới cơ sở dữ liệu.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chặn tự động đóng dấu kiểm toán bản ghi `IapAuditColumnsInterceptor.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chặn tự động đóng dấu kiểm toán bản ghi `IapAuditColumnsInterceptor.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác nhau.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chặn tự động đóng dấu kiểm toán bản ghi `IapAuditColumnsInterceptor.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ chặn tự động đóng dấu kiểm toán bản ghi `IapAuditColumnsInterceptor.java`

**Tags:** #im2_script_java_frameworks #day33 #mybatis_interceptor #audit_columns_auto #iap_account_context

---

## Day 34 — Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dưới cơ sở dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP): Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant (Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu giữa hai Tenant.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun duyệt ngân sách chống gửi đúp và chống sửa đè `SafeBudgetApprovalService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun duyệt ngân sách chống gửi đúp và chống sửa đè `SafeBudgetApprovalService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dưới cơ sở dữ liệu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun duyệt ngân sách chống gửi đúp và chống sửa đè `SafeBudgetApprovalService.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun duyệt ngân sách chống gửi đúp và chống sửa đè `SafeBudgetApprovalService.java`

**Tags:** #im2_script_java_frameworks #day34 #transaction_token_gfw #optimistic_locking_sql #concurrent_edit_guard

---

## Day 35 — Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu giữa hai Tenant.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP): Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác n; Day 34 (Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`): Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dướ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn (Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `readOnly = true`.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp dịch vụ bộ nhớ đệm an toàn đa Tenant `TenantScopedCacheService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp dịch vụ bộ nhớ đệm an toàn đa Tenant `TenantScopedCacheService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu giữa hai Tenant.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp dịch vụ bộ nhớ đệm an toàn đa Tenant `TenantScopedCacheService.java`
- Sản phẩm đầu ra tự kiểm chứng: Lớp dịch vụ bộ nhớ đệm an toàn đa Tenant `TenantScopedCacheService.java`

**Tags:** #im2_script_java_frameworks #day35 #iap_cache_manager #tenant_isolated_cache #cache_invalidation

---

## Day 36 — Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `readOnly = true`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP): Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác n; Day 34 (Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`): Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dướ; Day 35 (Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant): Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`) (Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả dự án mới lẫn dự án nâng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản kiểm chứng và tối ưu bộ nhớ `MyBatisStreamingExportService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản kiểm chứng và tối ưu bộ nhớ `MyBatisStreamingExportService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `readOnly = true`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản kiểm chứng và tối ưu bộ nhớ `MyBatisStreamingExportService.java`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản kiểm chứng và tối ưu bộ nhớ `MyBatisStreamingExportService.java`

**Tags:** #im2_script_java_frameworks #day36 #mybatis_l1_cache_bug #spring_tx_boundary #streaming_result_handler

---

## Day 37 — Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả dự án mới lẫn dự án nâng cấp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP): Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác n; Day 34 (Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`): Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dướ; Day 35 (Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant): Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu; Day 36 (Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn): Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `r
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Kiến Trúc `TERASOLUNA`, `Spring MVC`, `MyBatis3`, `REST API` & Kiểm Soát Đồng Thời Trên iAP (Tổng hợp chuẩn mực viết mã Java doanh nghiệp sạch, an toàn kiểu và có kiểm thử tự động trên nền tảng iAP Accel Platform.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cặp mã nguồn song song 7.2 và iAP cho cùng bài toán `dual_stack_voucher_kata`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cặp mã nguồn song song 7.2 và iAP cho cùng bài toán `dual_stack_voucher_kata`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả dự án mới lẫn dự án nâng cấp.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cặp mã nguồn song song 7.2 và iAP cho cùng bài toán `dual_stack_voucher_kata`
- Sản phẩm đầu ra tự kiểm chứng: Cặp mã nguồn song song 7.2 và iAP cho cùng bài toán `dual_stack_voucher_kata`

**Tags:** #im2_script_java_frameworks #day37 #sastruts_to_spring #s2jdbc_to_mybatis #framework_comparison

---

## Day 38 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Kiến Trúc `TERASOLUNA`, `Spring MVC`, `MyBatis3`, `REST API` & Kiểm Soát Đồng Thời Trên iAP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 3: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp chuẩn mực viết mã Java doanh nghiệp sạch, an toàn kiểu và có kiểm thử tự động trên nền tảng iAP Accel Platform.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`): Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dướ; Day 35 (Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant): Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu; Day 36 (Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn): Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `r; Day 37 (Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`)): Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả dự án
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu khung dự án chuẩn `TERASOLUNA` sẵn sàng nhân bản `ch03_iap_spring_template`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu khung dự án chuẩn `TERASOLUNA` sẵn sàng nhân bản `ch03_iap_spring_template`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp chuẩn mực viết mã Java doanh nghiệp sạch, an toàn kiểu và có kiểm thử tự động trên nền
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Kiến Trúc `TERASOLUNA`, `Spring MVC`, `MyBatis3`, `REST API` & Kiểm Soát Đồng Thời Trên iAP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp chuẩn mực viết mã Java doanh nghiệp sạch, an toàn kiểu và có kiểm thử tự động trên nền tảng iAP Accel Platform.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu khung dự án chuẩn `TERASOLUNA` sẵn sàng nhân bản `ch03_iap_spring_template`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu khung dự án chuẩn `TERASOLUNA` sẵn sàng nhân bản `ch03_iap_spring_template`

**Tags:** #im2_script_java_frameworks #day38 #review #terasoluna_spring #mybatis3_mapper #iap_rest_api

---

# Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2

## Day 39 — Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục bộ để tránh khóa chéo kéo dài.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn (Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vận hành của trình lập)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun đồng bộ bút toán sang CSDL kế toán phụ trợ (chuẩn TT200 năm 2025–2026) `MultiDbOutboxRelay.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun đồng bộ bút toán sang CSDL kế toán phụ trợ (chuẩn TT200 năm 2025–2026) `MultiDbOutboxRelay.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục bộ để tránh khóa chéo kéo dài.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun đồng bộ bút toán sang CSDL kế toán phụ trợ (chuẩn TT200 năm 2025–2026) `MultiDbOutboxRelay.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun đồng bộ bút toán sang CSDL kế toán phụ trợ (chuẩn TT200 năm 2025–2026) `MultiDbOutboxRelay.java`

**Tags:** #im2_script_java_frameworks #day39 #multi_datasource_im #transactional_outbox #jta_distributed_tx

---

## Day 40 — Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vận hành của trình lập lịch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)): Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị (Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm bảo bước trước thành)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tác vụ tổng hợp doanh số và công nợ cuối ngày `NightlyReceivableSummaryJob.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tác vụ tổng hợp doanh số và công nợ cuối ngày `NightlyReceivableSummaryJob.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vận hành của trình lập lịch.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tác vụ tổng hợp doanh số và công nợ cuối ngày `NightlyReceivableSummaryJob.java`
- Sản phẩm đầu ra tự kiểm chứng: Tác vụ tổng hợp doanh số và công nợ cuối ngày `NightlyReceivableSummaryJob.java`

**Tags:** #im2_script_java_frameworks #day40 #im_job_scheduler #cron_batch_job #job_execution_log

---

## Day 41 — Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm bảo bước trước thành công mới chạy bước sau.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)): Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục b; Day 40 (Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn): Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vậ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu (Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi trường cụm đa máy chủ.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định nghĩa mạng lưới tác vụ chạy đêm và kịch bản cảnh báo `closing_jobnet_pipeline.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định nghĩa mạng lưới tác vụ chạy đêm và kịch bản cảnh báo `closing_jobnet_pipeline.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm bảo bước trước thành công mới chạy bước sau.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định nghĩa mạng lưới tác vụ chạy đêm và kịch bản cảnh báo `closing_jobnet_pipeline.xml`
- Sản phẩm đầu ra tự kiểm chứng: Định nghĩa mạng lưới tác vụ chạy đêm và kịch bản cảnh báo `closing_jobnet_pipeline.xml`

**Tags:** #im2_script_java_frameworks #day41 #im_jobnet_dag #batch_dependency_flow #failure_alert_hook

---

## Day 42 — Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi trường cụm đa máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)): Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục b; Day 40 (Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn): Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vậ; Day 41 (Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị): Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL (Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi giao dịch ghi lô lớn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung thực thi lô dữ liệu lớn có điểm lưu phục hồi `ResumableChunkJobRunner.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung thực thi lô dữ liệu lớn có điểm lưu phục hồi `ResumableChunkJobRunner.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi trường cụm đa máy chủ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung thực thi lô dữ liệu lớn có điểm lưu phục hồi `ResumableChunkJobRunner.java`
- Sản phẩm đầu ra tự kiểm chứng: Khung thực thi lô dữ liệu lớn có điểm lưu phục hồi `ResumableChunkJobRunner.java`

**Tags:** #im2_script_java_frameworks #day42 #idempotent_batch #chunk_checkpoint #cluster_job_mutex

---

## Day 43 — Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi giao dịch ghi lô lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)): Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục b; Day 40 (Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn): Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vậ; Day 41 (Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị): Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm ; Day 42 (Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu): Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn (Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chính – sản xuất Nhật Bản.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản tái hiện và khử khóa chờ trong tác vụ lô `batch_lock_contention_fix.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản tái hiện và khử khóa chờ trong tác vụ lô `batch_lock_contention_fix.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi giao dịch ghi lô lớn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản tái hiện và khử khóa chờ trong tác vụ lô `batch_lock_contention_fix.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản tái hiện và khử khóa chờ trong tác vụ lô `batch_lock_contention_fix.java`

**Tags:** #im2_script_java_frameworks #day43 #batch_lock_ordering #long_tx_timeout #job_window_planning

---

## Day 44 — Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chính – sản xuất Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn): Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vậ; Day 41 (Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị): Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm ; Day 42 (Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu): Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi tr; Day 43 (Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL): Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi gi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đa Nguồn Dữ Liệu, Giao Dịch An Toàn & Điều Phối `Jobnet` Lũy Đẳng (Hệ thống hóa năng lực lập trình phía máy chủ từ Script Model, SAStruts/S2JDBC tới TERASOLUNA Spring/MyBatis và Batch.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình & kịch bản chạy bù tác vụ đối soát `jobnet_recovery_drill_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình & kịch bản chạy bù tác vụ đối soát `jobnet_recovery_drill_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chín
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chính – sản xuất Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình & kịch bản chạy bù tác vụ đối soát `jobnet_recovery_drill_pack`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình & kịch bản chạy bù tác vụ đối soát `jobnet_recovery_drill_pack`

**Tags:** #im2_script_java_frameworks #day44 #job_rerun_recovery #batch_monitoring_ui #reconciliation_check

---

## Day 45 — Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đa Nguồn Dữ Liệu, Giao Dịch An Toàn & Điều Phối `Jobnet` Lũy Đẳng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa năng lực lập trình phía máy chủ từ Script Model, SAStruts/S2JDBC tới TERASOLUNA Spring/MyBatis và Batch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị): Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm ; Day 42 (Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu): Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi tr; Day 43 (Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL): Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi gi; Day 44 (Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn): Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chính – s
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung chuẩn phát triển dịch vụ nền và tác vụ lô `ch04_backend_batch_kit`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung chuẩn phát triển dịch vụ nền và tác vụ lô `ch04_backend_batch_kit`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa năng lực lập trình phía máy chủ từ Script Model, SAStruts/S2JDBC tới TERASOLUNA Sp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đa Nguồn Dữ Liệu, Giao Dịch An Toàn & Điều Phối `Jobnet` Lũy Đẳng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa năng lực lập trình phía máy chủ từ Script Model, SAStruts/S2JDBC tới TERASOLUNA Spring/MyBatis và Batch.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung chuẩn phát triển dịch vụ nền và tác vụ lô `ch04_backend_batch_kit`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung chuẩn phát triển dịch vụ nền và tác vụ lô `ch04_backend_batch_kit`

**Tags:** #im2_script_java_frameworks #day45 #review #multi_datasource #im_jobnet #idempotent_batch

---

## Day 46 — Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều kiện hiệu năng cao.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp (Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập theo phòng ban trên `A)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lược đồ CSDL và tầng kho lưu trữ `cap2_contract_ledger_repo`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lược đồ CSDL và tầng kho lưu trữ `cap2_contract_ledger_repo`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều kiện hiệu năng cao.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lược đồ CSDL và tầng kho lưu trữ `cap2_contract_ledger_repo`
- Sản phẩm đầu ra tự kiểm chứng: Lược đồ CSDL và tầng kho lưu trữ `cap2_contract_ledger_repo`

**Tags:** #im2_script_java_frameworks #day46 #contract_db_schema #optimistic_version_col #ledger_mybatis_repo

---

## Day 47 — Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập theo phòng ban trên `Access Security`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`): Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage` (Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc song song với dữ liệu s)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ ứng dụng quản lý hợp đồng trực tuyến `cap2_contract_web_service`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ ứng dụng quản lý hợp đồng trực tuyến `cap2_contract_web_service`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập theo phòng ban trên `Access Security`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ ứng dụng quản lý hợp đồng trực tuyến `cap2_contract_web_service`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ ứng dụng quản lý hợp đồng trực tuyến `cap2_contract_web_service`

**Tags:** #im2_script_java_frameworks #day47 #contract_lifecycle_svc #token_guarded_forms #dept_scoped_access

---

## Day 48 — Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc song song với dữ liệu số.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`): Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều ; Day 47 (Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp): Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số (Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.000 dòng, tự phục hồi nếu n)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun xem chứng từ PDF & tra cứu nhanh `cap2_ssjs_voucher_viewer`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun xem chứng từ PDF & tra cứu nhanh `cap2_ssjs_voucher_viewer`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gố
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc song song với dữ liệu số.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun xem chứng từ PDF & tra cứu nhanh `cap2_ssjs_voucher_viewer`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun xem chứng từ PDF & tra cứu nhanh `cap2_ssjs_voucher_viewer`

**Tags:** #im2_script_java_frameworks #day48 #ssjs_voucher_portal #pdf_public_storage #hybrid_ssjs_java

---

## Day 49 — Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.000 dòng, tự phục hồi nếu ngắt quãng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`): Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều ; Day 47 (Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp): Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập th; Day 48 (Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`): Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc son
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Capstone Khóa 2 (Ngày 5/5): Kiểm Thử Tự Động `JUnit 5` Toàn Luồng, Kiểm Toán Rò Rỉ Kết Nối & Đóng Gói Bàn Giao Phân Hệ Khóa 2 (Xác minh 100% ca kiểm thử nghiệp vụ, kiểm tra không còn câu lệnh ghép chuỗi nguy hiểm và xuất hồ sơ bàn giao kỹ thuật.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chuỗi tác vụ đối soát công nợ tự động `cap2_nightly_reconcile_jobnet`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chuỗi tác vụ đối soát công nợ tự động `cap2_nightly_reconcile_jobnet`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.00
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.000 dòng, tự phục hồi nếu ngắt quãng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chuỗi tác vụ đối soát công nợ tự động `cap2_nightly_reconcile_jobnet`
- Sản phẩm đầu ra tự kiểm chứng: Chuỗi tác vụ đối soát công nợ tự động `cap2_nightly_reconcile_jobnet`

**Tags:** #im2_script_java_frameworks #day49 #receivable_reconcile #chunked_outbox_sync #discrepancy_mailer

---

## Day 50 — Capstone Khóa 2 (Ngày 5/5): Kiểm Thử Tự Động `JUnit 5` Toàn Luồng, Kiểm Toán Rò Rỉ Kết Nối & Đóng Gói Bàn Giao Phân Hệ Khóa 2
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 2: Script Development Model, JavaEE (Seasar2/SAStruts/S2JDBC), iAP TERASOLUNA Spring MVC + MyBatis3 & Batch Jobnet | Chương: Chương 4: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác minh 100% ca kiểm thử nghiệp vụ, kiểm tra không còn câu lệnh ghép chuỗi nguy hiểm và xuất hồ sơ bàn giao kỹ thuật.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`): Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều ; Day 47 (Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp): Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập th; Day 48 (Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`): Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc son; Day 49 (Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số): Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.000 dòn
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói sản phẩm hoàn chỉnh đã kiểm thử tự động `cap2_enterprise_contract_v1`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói sản phẩm hoàn chỉnh đã kiểm thử tự động `cap2_enterprise_contract_v1`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác minh 100% ca kiểm thử nghiệp vụ, kiểm tra không còn câu lệnh ghép chuỗi nguy hiểm và xuất h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 5/5): Kiểm Thử Tự Động `JUnit 5` Toàn Luồng, Kiểm Toán Rò Rỉ Kết Nối & Đóng Gói Bàn Giao Phân Hệ Khóa 2
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh 100% ca kiểm thử nghiệp vụ, kiểm tra không còn câu lệnh ghép chuỗi nguy hiểm và xuất hồ sơ bàn giao kỹ thuật.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói sản phẩm hoàn chỉnh đã kiểm thử tự động `cap2_enterprise_contract_v1`
- Sản phẩm đầu ra tự kiểm chứng: Gói sản phẩm hoàn chỉnh đã kiểm thử tự động `cap2_enterprise_contract_v1`

**Tags:** #im2_script_java_frameworks #day50 #e2e_service_tests #sql_safety_verified #module_release_pack

---
