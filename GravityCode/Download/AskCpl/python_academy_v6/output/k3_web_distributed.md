# Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps

> **Mã khóa:** `k3_web_distributed` · **Tổng số ngày:** 74 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** k1_core_library
> **Mục tiêu:** Làm chủ xây dựng web hiện đại và backend chịu tải cao bằng Python: từ HTML/CSS/JS tối thiểu, HTMX/NiceGUI/Reflex đến PostgreSQL/Redis, FastAPI, Django/DRF, GraphQL/gRPC, Kafka/Celery, Docker/K8s và Observability.

> **Lưu ý phần cứng / môi trường:** Chạy mượt trên máy cá nhân (RAM ≥ 8GB); Docker Desktop khuyến nghị cho Chương 5.

# Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python

## Day 1 — HTML5 Ngữ Nghĩa, Form, Accessibility & Cấu Trúc DOM Cho Python Dev
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Các thẻ cấu trúc (`header/main/nav/section`), form nhập liệu, thuộc tính ARIA và gửi dữ liệu chuẩn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: CSS3 Hiện Đại: Box Model, Flexbox, CSS Grid, Biến CSS & Responsive Mobile (Dựng bố cục 2 cột sidebar + nội dung co giãn mượt trên cả máy tính và điện thoại không cần framework nặng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trang mẫu `course_catalog.html` gồm biểu mẫu lọc dữ liệu chuẩn ngữ nghĩa chạy trực tiếp trên trình duyệt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trang mẫu `course_catalog.html` gồm biểu mẫu lọc dữ liệu chuẩn ngữ nghĩa chạy trực tiếp trên trình duyệt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Các thẻ cấu trúc (`header/main/nav/section`), form nhập liệu, thuộc tính ARIA và gửi dữ li
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: HTML5 Ngữ Nghĩa, Form, Accessibility & Cấu Trúc DOM Cho Python Dev
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Các thẻ cấu trúc (`header/main/nav/section`), form nhập liệu, thuộc tính ARIA và gửi dữ liệu chuẩn.
- Bài 2: Triển khai & kiểm chứng Trang mẫu `course_catalog.html` gồm biểu mẫu lọc dữ liệu chuẩn ngữ nghĩa chạy trực tiếp trên trình duyệt
- Sản phẩm đầu ra kiểm chứng: Trang mẫu `course_catalog.html` gồm biểu mẫu lọc dữ liệu chuẩn ngữ nghĩa chạy trực tiếp trên trình duyệt

**Tags:** #k3_web_distributed #day1 #html5 #dom #forms

---

## Day 2 — CSS3 Hiện Đại: Box Model, Flexbox, CSS Grid, Biến CSS & Responsive Mobile
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dựng bố cục 2 cột sidebar + nội dung co giãn mượt trên cả máy tính và điện thoại không cần framework nặng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (HTML5 Ngữ Nghĩa, Form, Accessibility & Cấu Trúc DOM Cho Python Dev): Các thẻ cấu trúc (`header/main/nav/section`), form nhập liệu, thuộc tính ARIA và gửi dữ liệu chuẩn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: JavaScript Tối Thiểu — Phần 1/2: DOM Events, Delegation, LocalStorage & Chống XSS `textContent` (Bắt sự kiện form/nút bấm sạch sẽ, lưu cài đặt người dùng cục bộ và tránh triệt để lỗ hổng chèn mã `innerHTML`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tệp `studio_layout.css` tạo giao diện dashboard sáng/tối đổi màu tức thì bằng CSS variables
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tệp `studio_layout.css` tạo giao diện dashboard sáng/tối đổi màu tức thì bằng CSS variables; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dựng bố cục 2 cột sidebar + nội dung co giãn mượt trên cả máy tính và điện thoại không cần
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: CSS3 Hiện Đại: Box Model, Flexbox, CSS Grid, Biến CSS & Responsive Mobile
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dựng bố cục 2 cột sidebar + nội dung co giãn mượt trên cả máy tính và điện thoại không cần framework nặng.
- Bài 2: Triển khai & kiểm chứng Tệp `studio_layout.css` tạo giao diện dashboard sáng/tối đổi màu tức thì bằng CSS variables
- Sản phẩm đầu ra kiểm chứng: Tệp `studio_layout.css` tạo giao diện dashboard sáng/tối đổi màu tức thì bằng CSS variables

**Tags:** #k3_web_distributed #day2 #css3 #flexbox #css_grid #responsive

---

## Day 3 — JavaScript Tối Thiểu — Phần 1/2: DOM Events, Delegation, LocalStorage & Chống XSS `textContent`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bắt sự kiện form/nút bấm sạch sẽ, lưu cài đặt người dùng cục bộ và tránh triệt để lỗ hổng chèn mã `innerHTML`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (HTML5 Ngữ Nghĩa, Form, Accessibility & Cấu Trúc DOM Cho Python Dev): Các thẻ cấu trúc (`header/main/nav/section`), form nhập liệu, thuộc tính ARIA và gửi dữ liệu chuẩn.; Day 2 (CSS3 Hiện Đại: Box Model, Flexbox, CSS Grid, Biến CSS & Responsive Mobile): Dựng bố cục 2 cột sidebar + nội dung co giãn mượt trên cả máy tính và điện thoại không cần framework
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: JavaScript Tối Thiểu — Phần 2/2: `fetch()` Async JSON, `EventSource` (SSE) & `WebSocket` Client (Gọi API bất đồng bộ bằng `async/await fetch`, xử lý lỗi HTTP rõ ràng và nhận luồng đẩy realtime có tự kết nối lại.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trang `interactive_filter.html` lọc danh sách 500 mục tức thì phía trình duyệt bằng JS thuần an toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trang `interactive_filter.html` lọc danh sách 500 mục tức thì phía trình duyệt bằng JS thuần an toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Bắt sự kiện form/nút bấm sạch sẽ, lưu cài đặt người dùng cục bộ và tránh triệt để lỗ hổng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: JavaScript Tối Thiểu — Phần 1/2: DOM Events, Delegation, LocalStorage & Chống XSS `textContent`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bắt sự kiện form/nút bấm sạch sẽ, lưu cài đặt người dùng cục bộ và tránh triệt để lỗ hổng chèn mã `innerHTML`.
- Bài 2: Triển khai & kiểm chứng Trang `interactive_filter.html` lọc danh sách 500 mục tức thì phía trình duyệt bằng JS thuần an toàn
- Sản phẩm đầu ra kiểm chứng: Trang `interactive_filter.html` lọc danh sách 500 mục tức thì phía trình duyệt bằng JS thuần an toàn

**Tags:** #k3_web_distributed #day3 #javascript #dom_events #xss_prevention

---

## Day 4 — JavaScript Tối Thiểu — Phần 2/2: `fetch()` Async JSON, `EventSource` (SSE) & `WebSocket` Client
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gọi API bất đồng bộ bằng `async/await fetch`, xử lý lỗi HTTP rõ ràng và nhận luồng đẩy realtime có tự kết nối lại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (HTML5 Ngữ Nghĩa, Form, Accessibility & Cấu Trúc DOM Cho Python Dev): Các thẻ cấu trúc (`header/main/nav/section`), form nhập liệu, thuộc tính ARIA và gửi dữ liệu chuẩn.; Day 2 (CSS3 Hiện Đại: Box Model, Flexbox, CSS Grid, Biến CSS & Responsive Mobile): Dựng bố cục 2 cột sidebar + nội dung co giãn mượt trên cả máy tính và điện thoại không cần framework; Day 3 (JavaScript Tối Thiểu — Phần 1/2: DOM Events, Delegation, LocalStorage & Chống XSS `textContent`): Bắt sự kiện form/nút bấm sạch sẽ, lưu cài đặt người dùng cục bộ và tránh triệt để lỗ hổng chèn mã `i
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Gọi API Từ Python Chuẩn Sản Xuất Với `httpx` (Async, HTTP/2, Retry & Connection Pool) (So sánh `requests` vs `httpx.AsyncClient`, thiết lập timeout 4 tầng và giới hạn kết nối đồng thời.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trang `live_monitor.html` kết nối API cục bộ cập nhật danh sách tác vụ và nhận sự kiện SSE/WebSocket mượt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trang `live_monitor.html` kết nối API cục bộ cập nhật danh sách tác vụ và nhận sự kiện SSE/WebSocket mượt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Gọi API bất đồng bộ bằng `async/await fetch`, xử lý lỗi HTTP rõ ràng và nhận luồng đẩy rea
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: JavaScript Tối Thiểu — Phần 2/2: `fetch()` Async JSON, `EventSource` (SSE) & `WebSocket` Client
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gọi API bất đồng bộ bằng `async/await fetch`, xử lý lỗi HTTP rõ ràng và nhận luồng đẩy realtime có tự kết nối lại.
- Bài 2: Triển khai & kiểm chứng Trang `live_monitor.html` kết nối API cục bộ cập nhật danh sách tác vụ và nhận sự kiện SSE/WebSocket mượt
- Sản phẩm đầu ra kiểm chứng: Trang `live_monitor.html` kết nối API cục bộ cập nhật danh sách tác vụ và nhận sự kiện SSE/WebSocket mượt

**Tags:** #k3_web_distributed #day4 #fetch_api #event_source #websocket_client

---

## Day 5 — Gọi API Từ Python Chuẩn Sản Xuất Với `httpx` (Async, HTTP/2, Retry & Connection Pool)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh `requests` vs `httpx.AsyncClient`, thiết lập timeout 4 tầng và giới hạn kết nối đồng thời.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (HTML5 Ngữ Nghĩa, Form, Accessibility & Cấu Trúc DOM Cho Python Dev): Các thẻ cấu trúc (`header/main/nav/section`), form nhập liệu, thuộc tính ARIA và gửi dữ liệu chuẩn.; Day 2 (CSS3 Hiện Đại: Box Model, Flexbox, CSS Grid, Biến CSS & Responsive Mobile): Dựng bố cục 2 cột sidebar + nội dung co giãn mượt trên cả máy tính và điện thoại không cần framework; Day 3 (JavaScript Tối Thiểu — Phần 1/2: DOM Events, Delegation, LocalStorage & Chống XSS `textContent`): Bắt sự kiện form/nút bấm sạch sẽ, lưu cài đặt người dùng cục bộ và tránh triệt để lỗ hổng chèn mã `i; Day 4 (JavaScript Tối Thiểu — Phần 2/2: `fetch()` Async JSON, `EventSource` (SSE) & `WebSocket` Client): Gọi API bất đồng bộ bằng `async/await fetch`, xử lý lỗi HTTP rõ ràng và nhận luồng đẩy realtime có t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Template Động Phía Server Với `Jinja2`: Kế Thừa Layout, Macros, Filters & Auto-Escaping (Tổ chức giao diện tái sử dụng bằng `base.html`, macro nút/thẻ và kích hoạt tự động thoát ký tự HTML an toàn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Client `async_api_sdk.py` gọi song song 20 endpoint có retry exponential backoff và kiểm thử bằng `respx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Client `async_api_sdk.py` gọi song song 20 endpoint có retry exponential backoff và kiểm thử bằng `respx`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh `requests` vs `httpx.AsyncClient`, thiết lập timeout 4 tầng và giới hạn kết nối đồ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Gọi API Từ Python Chuẩn Sản Xuất Với `httpx` (Async, HTTP/2, Retry & Connection Pool)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh `requests` vs `httpx.AsyncClient`, thiết lập timeout 4 tầng và giới hạn kết nối đồng thời.
- Bài 2: Triển khai & kiểm chứng Client `async_api_sdk.py` gọi song song 20 endpoint có retry exponential backoff và kiểm thử bằng `respx`
- Sản phẩm đầu ra kiểm chứng: Client `async_api_sdk.py` gọi song song 20 endpoint có retry exponential backoff và kiểm thử bằng `respx`

**Tags:** #k3_web_distributed #day5 #httpx #http2 #async_client

---

## Day 6 — Template Động Phía Server Với `Jinja2`: Kế Thừa Layout, Macros, Filters & Auto-Escaping
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổ chức giao diện tái sử dụng bằng `base.html`, macro nút/thẻ và kích hoạt tự động thoát ký tự HTML an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 2 (CSS3 Hiện Đại: Box Model, Flexbox, CSS Grid, Biến CSS & Responsive Mobile): Dựng bố cục 2 cột sidebar + nội dung co giãn mượt trên cả máy tính và điện thoại không cần framework; Day 3 (JavaScript Tối Thiểu — Phần 1/2: DOM Events, Delegation, LocalStorage & Chống XSS `textContent`): Bắt sự kiện form/nút bấm sạch sẽ, lưu cài đặt người dùng cục bộ và tránh triệt để lỗ hổng chèn mã `i; Day 4 (JavaScript Tối Thiểu — Phần 2/2: `fetch()` Async JSON, `EventSource` (SSE) & `WebSocket` Client): Gọi API bất đồng bộ bằng `async/await fetch`, xử lý lỗi HTTP rõ ràng và nhận luồng đẩy realtime có t; Day 5 (Gọi API Từ Python Chuẩn Sản Xuất Với `httpx` (Async, HTTP/2, Retry & Connection Pool)): So sánh `requests` vs `httpx.AsyncClient`, thiết lập timeout 4 tầng và giới hạn kết nối đồng thời.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Tương Tác Web Mượt Không Cần SPA Nặng Với `HTMX` (`hx-get`/`hx-post`, Swap, Polling & Boost) (Cập nhật từng mảnh HTML trực tiếp từ Python backend, tìm kiếm gõ tới đâu lọc tới đó (debounce) và modal gọn nhẹ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ template `templates_kit/` gồm layout, phân trang và bảng dữ liệu kiểm thử render không dính XSS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ template `templates_kit/` gồm layout, phân trang và bảng dữ liệu kiểm thử render không dính XSS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổ chức giao diện tái sử dụng bằng `base.html`, macro nút/thẻ và kích hoạt tự động thoát k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Template Động Phía Server Với `Jinja2`: Kế Thừa Layout, Macros, Filters & Auto-Escaping
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổ chức giao diện tái sử dụng bằng `base.html`, macro nút/thẻ và kích hoạt tự động thoát ký tự HTML an toàn.
- Bài 2: Triển khai & kiểm chứng Bộ template `templates_kit/` gồm layout, phân trang và bảng dữ liệu kiểm thử render không dính XSS
- Sản phẩm đầu ra kiểm chứng: Bộ template `templates_kit/` gồm layout, phân trang và bảng dữ liệu kiểm thử render không dính XSS

**Tags:** #k3_web_distributed #day6 #jinja2 #ssr #templates

---

## Day 7 — Tương Tác Web Mượt Không Cần SPA Nặng Với `HTMX` (`hx-get`/`hx-post`, Swap, Polling & Boost)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cập nhật từng mảnh HTML trực tiếp từ Python backend, tìm kiếm gõ tới đâu lọc tới đó (debounce) và modal gọn nhẹ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 3 (JavaScript Tối Thiểu — Phần 1/2: DOM Events, Delegation, LocalStorage & Chống XSS `textContent`): Bắt sự kiện form/nút bấm sạch sẽ, lưu cài đặt người dùng cục bộ và tránh triệt để lỗ hổng chèn mã `i; Day 4 (JavaScript Tối Thiểu — Phần 2/2: `fetch()` Async JSON, `EventSource` (SSE) & `WebSocket` Client): Gọi API bất đồng bộ bằng `async/await fetch`, xử lý lỗi HTTP rõ ràng và nhận luồng đẩy realtime có t; Day 5 (Gọi API Từ Python Chuẩn Sản Xuất Với `httpx` (Async, HTTP/2, Retry & Connection Pool)): So sánh `requests` vs `httpx.AsyncClient`, thiết lập timeout 4 tầng và giới hạn kết nối đồng thời.; Day 6 (Template Động Phía Server Với `Jinja2`: Kế Thừa Layout, Macros, Filters & Auto-Escaping): Tổ chức giao diện tái sử dụng bằng `base.html`, macro nút/thẻ và kích hoạt tự động thoát ký tự HTML 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Micro-Framework `Flask`: Application Factory, Blueprints, Sessions & WSGI (Tổ chức ứng dụng Flask nhiều module sạch bằng Factory pattern, flash messages và cấu hình theo môi trường.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `htmx_todo_board/` thêm/lọc/sửa/kéo trạng thái công việc tức thì chỉ bằng HTML + Python
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `htmx_todo_board/` thêm/lọc/sửa/kéo trạng thái công việc tức thì chỉ bằng HTML + Python; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cập nhật từng mảnh HTML trực tiếp từ Python backend, tìm kiếm gõ tới đâu lọc tới đó (debou
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tương Tác Web Mượt Không Cần SPA Nặng Với `HTMX` (`hx-get`/`hx-post`, Swap, Polling & Boost)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cập nhật từng mảnh HTML trực tiếp từ Python backend, tìm kiếm gõ tới đâu lọc tới đó (debounce) và modal gọn nhẹ.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `htmx_todo_board/` thêm/lọc/sửa/kéo trạng thái công việc tức thì chỉ bằng HTML + Python
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `htmx_todo_board/` thêm/lọc/sửa/kéo trạng thái công việc tức thì chỉ bằng HTML + Python

**Tags:** #k3_web_distributed #day7 #htmx #hypermedia #partial_render

---

## Day 8 — Micro-Framework `Flask`: Application Factory, Blueprints, Sessions & WSGI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổ chức ứng dụng Flask nhiều module sạch bằng Factory pattern, flash messages và cấu hình theo môi trường.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 4 (JavaScript Tối Thiểu — Phần 2/2: `fetch()` Async JSON, `EventSource` (SSE) & `WebSocket` Client): Gọi API bất đồng bộ bằng `async/await fetch`, xử lý lỗi HTTP rõ ràng và nhận luồng đẩy realtime có t; Day 5 (Gọi API Từ Python Chuẩn Sản Xuất Với `httpx` (Async, HTTP/2, Retry & Connection Pool)): So sánh `requests` vs `httpx.AsyncClient`, thiết lập timeout 4 tầng và giới hạn kết nối đồng thời.; Day 6 (Template Động Phía Server Với `Jinja2`: Kế Thừa Layout, Macros, Filters & Auto-Escaping): Tổ chức giao diện tái sử dụng bằng `base.html`, macro nút/thẻ và kích hoạt tự động thoát ký tự HTML ; Day 7 (Tương Tác Web Mượt Không Cần SPA Nặng Với `HTMX` (`hx-get`/`hx-post`, Swap, Polling & Boost)): Cập nhật từng mảnh HTML trực tiếp từ Python backend, tìm kiếm gõ tới đâu lọc tới đó (debounce) và mo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Web App Tương Tác Thuần Python: `NiceGUI` & `FastHTML` (Xây giao diện web phản ứng tức thì (nút bấm, bảng, biểu đồ, upload file) viết 100% bằng Python trên nền ASGI.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `flask_notes_portal/` chia 3 Blueprint (Auth, Notes, API) có test bằng `app.test_client()`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `flask_notes_portal/` chia 3 Blueprint (Auth, Notes, API) có test bằng `app.test_client()`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổ chức ứng dụng Flask nhiều module sạch bằng Factory pattern, flash messages và cấu hình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Micro-Framework `Flask`: Application Factory, Blueprints, Sessions & WSGI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổ chức ứng dụng Flask nhiều module sạch bằng Factory pattern, flash messages và cấu hình theo môi trường.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `flask_notes_portal/` chia 3 Blueprint (Auth, Notes, API) có test bằng `app.test_client()`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `flask_notes_portal/` chia 3 Blueprint (Auth, Notes, API) có test bằng `app.test_client()`

**Tags:** #k3_web_distributed #day8 #flask #blueprints #wsgi

---

## Day 9 — Web App Tương Tác Thuần Python: `NiceGUI` & `FastHTML`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây giao diện web phản ứng tức thì (nút bấm, bảng, biểu đồ, upload file) viết 100% bằng Python trên nền ASGI.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Gọi API Từ Python Chuẩn Sản Xuất Với `httpx` (Async, HTTP/2, Retry & Connection Pool)): So sánh `requests` vs `httpx.AsyncClient`, thiết lập timeout 4 tầng và giới hạn kết nối đồng thời.; Day 6 (Template Động Phía Server Với `Jinja2`: Kế Thừa Layout, Macros, Filters & Auto-Escaping): Tổ chức giao diện tái sử dụng bằng `base.html`, macro nút/thẻ và kích hoạt tự động thoát ký tự HTML ; Day 7 (Tương Tác Web Mượt Không Cần SPA Nặng Với `HTMX` (`hx-get`/`hx-post`, Swap, Polling & Boost)): Cập nhật từng mảnh HTML trực tiếp từ Python backend, tìm kiếm gõ tới đâu lọc tới đó (debounce) và mo; Day 8 (Micro-Framework `Flask`: Application Factory, Blueprints, Sessions & WSGI): Tổ chức ứng dụng Flask nhiều module sạch bằng Factory pattern, flash messages và cấu hình theo môi t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Giao Diện Demo Dữ Liệu & AI Trong 15 Phút Với `Streamlit` & `Gradio` (`Session State`, Caching) (Tối ưu cache tải mô hình (`@st.cache_resource`), tránh chạy lại toàn trang khi nhấn nút và xử lý upload nhiều tệp.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dashboard `nicegui_ops_panel.py` điều khiển tác vụ nền và hiển thị log trực tiếp qua WebSocket
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dashboard `nicegui_ops_panel.py` điều khiển tác vụ nền và hiển thị log trực tiếp qua WebSocket; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây giao diện web phản ứng tức thì (nút bấm, bảng, biểu đồ, upload file) viết 100% bằng Py
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Web App Tương Tác Thuần Python: `NiceGUI` & `FastHTML`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây giao diện web phản ứng tức thì (nút bấm, bảng, biểu đồ, upload file) viết 100% bằng Python trên nền ASGI.
- Bài 2: Triển khai & kiểm chứng Dashboard `nicegui_ops_panel.py` điều khiển tác vụ nền và hiển thị log trực tiếp qua WebSocket
- Sản phẩm đầu ra kiểm chứng: Dashboard `nicegui_ops_panel.py` điều khiển tác vụ nền và hiển thị log trực tiếp qua WebSocket

**Tags:** #k3_web_distributed #day9 #nicegui #fasthtml #python_ui

---

## Day 10 — Giao Diện Demo Dữ Liệu & AI Trong 15 Phút Với `Streamlit` & `Gradio` (`Session State`, Caching)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tối ưu cache tải mô hình (`@st.cache_resource`), tránh chạy lại toàn trang khi nhấn nút và xử lý upload nhiều tệp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Template Động Phía Server Với `Jinja2`: Kế Thừa Layout, Macros, Filters & Auto-Escaping): Tổ chức giao diện tái sử dụng bằng `base.html`, macro nút/thẻ và kích hoạt tự động thoát ký tự HTML ; Day 7 (Tương Tác Web Mượt Không Cần SPA Nặng Với `HTMX` (`hx-get`/`hx-post`, Swap, Polling & Boost)): Cập nhật từng mảnh HTML trực tiếp từ Python backend, tìm kiếm gõ tới đâu lọc tới đó (debounce) và mo; Day 8 (Micro-Framework `Flask`: Application Factory, Blueprints, Sessions & WSGI): Tổ chức ứng dụng Flask nhiều module sạch bằng Factory pattern, flash messages và cấu hình theo môi t; Day 9 (Web App Tương Tác Thuần Python: `NiceGUI` & `FastHTML`): Xây giao diện web phản ứng tức thì (nút bấm, bảng, biểu đồ, upload file) viết 100% bằng Python trên 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Full-Stack Reactive Thuần Python Biên Dịch Sang React Với `Reflex` (State, Event Handlers & Routing) (Xây ứng dụng đa trang hiện đại có quản lý state tách biệt Frontend/Backend hoàn toàn bằng code Python type-safe.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `gradio_ai_playground.py` gồm giao diện đa tab upload ảnh/văn bản và quản lý session state
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `gradio_ai_playground.py` gồm giao diện đa tab upload ảnh/văn bản và quản lý session state; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tối ưu cache tải mô hình (`@st.cache_resource`), tránh chạy lại toàn trang khi nhấn nút và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Diện Demo Dữ Liệu & AI Trong 15 Phút Với `Streamlit` & `Gradio` (`Session State`, Caching)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tối ưu cache tải mô hình (`@st.cache_resource`), tránh chạy lại toàn trang khi nhấn nút và xử lý upload nhiều tệp.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `gradio_ai_playground.py` gồm giao diện đa tab upload ảnh/văn bản và quản lý session state
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `gradio_ai_playground.py` gồm giao diện đa tab upload ảnh/văn bản và quản lý session state

**Tags:** #k3_web_distributed #day10 #streamlit #gradio #ai_web_ui

---

## Day 11 — Full-Stack Reactive Thuần Python Biên Dịch Sang React Với `Reflex` (State, Event Handlers & Routing)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây ứng dụng đa trang hiện đại có quản lý state tách biệt Frontend/Backend hoàn toàn bằng code Python type-safe.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Tương Tác Web Mượt Không Cần SPA Nặng Với `HTMX` (`hx-get`/`hx-post`, Swap, Polling & Boost)): Cập nhật từng mảnh HTML trực tiếp từ Python backend, tìm kiếm gõ tới đâu lọc tới đó (debounce) và mo; Day 8 (Micro-Framework `Flask`: Application Factory, Blueprints, Sessions & WSGI): Tổ chức ứng dụng Flask nhiều module sạch bằng Factory pattern, flash messages và cấu hình theo môi t; Day 9 (Web App Tương Tác Thuần Python: `NiceGUI` & `FastHTML`): Xây giao diện web phản ứng tức thì (nút bấm, bảng, biểu đồ, upload file) viết 100% bằng Python trên ; Day 10 (Giao Diện Demo Dữ Liệu & AI Trong 15 Phút Với `Streamlit` & `Gradio` (`Session State`, Caching)): Tối ưu cache tải mô hình (`@st.cache_resource`), tránh chạy lại toàn trang khi nhấn nút và xử lý upl
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Ôn Tập Tích Lũy Chương 1: So Sánh 5 Kiến Trúc Giao Diện Web Bằng Python (Tổng hợp HTML/CSS/JS tối thiểu, Jinja2+HTMX, Flask, NiceGUI và Streamlit/Reflex qua 15 câu hỏi kiến trúc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `reflex_analytics_portal/` gồm 3 trang, bảng lọc động và biểu đồ tương tác viết 100% Python
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `reflex_analytics_portal/` gồm 3 trang, bảng lọc động và biểu đồ tương tác viết 100% Python; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây ứng dụng đa trang hiện đại có quản lý state tách biệt Frontend/Backend hoàn toàn bằng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Full-Stack Reactive Thuần Python Biên Dịch Sang React Với `Reflex` (State, Event Handlers & Routing)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây ứng dụng đa trang hiện đại có quản lý state tách biệt Frontend/Backend hoàn toàn bằng code Python type-safe.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `reflex_analytics_portal/` gồm 3 trang, bảng lọc động và biểu đồ tương tác viết 100% Python
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `reflex_analytics_portal/` gồm 3 trang, bảng lọc động và biểu đồ tương tác viết 100% Python

**Tags:** #k3_web_distributed #day11 #reflex #fullstack_python #reactive_web

---

## Day 12 — Ôn Tập Tích Lũy Chương 1: So Sánh 5 Kiến Trúc Giao Diện Web Bằng Python
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python | Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp HTML/CSS/JS tối thiểu, Jinja2+HTMX, Flask, NiceGUI và Streamlit/Reflex qua 15 câu hỏi kiến trúc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (Micro-Framework `Flask`: Application Factory, Blueprints, Sessions & WSGI): Tổ chức ứng dụng Flask nhiều module sạch bằng Factory pattern, flash messages và cấu hình theo môi t; Day 9 (Web App Tương Tác Thuần Python: `NiceGUI` & `FastHTML`): Xây giao diện web phản ứng tức thì (nút bấm, bảng, biểu đồ, upload file) viết 100% bằng Python trên ; Day 10 (Giao Diện Demo Dữ Liệu & AI Trong 15 Phút Với `Streamlit` & `Gradio` (`Session State`, Caching)): Tối ưu cache tải mô hình (`@st.cache_resource`), tránh chạy lại toàn trang khi nhấn nút và xử lý upl; Day 11 (Full-Stack Reactive Thuần Python Biên Dịch Sang React Với `Reflex` (State, Event Handlers & Routing)): Xây ứng dụng đa trang hiện đại có quản lý state tách biệt Frontend/Backend hoàn toàn bằng code Pytho
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng ma trận chọn công nghệ Web UI + hoàn thiện giao diện responsive kết nối API thử nghiệm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng ma trận chọn công nghệ Web UI + hoàn thiện giao diện responsive kết nối API thử nghiệm; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp HTML/CSS/JS tối thiểu, Jinja2+HTMX, Flask, NiceGUI và Streamlit/Reflex qua 15 câu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: So Sánh 5 Kiến Trúc Giao Diện Web Bằng Python
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp HTML/CSS/JS tối thiểu, Jinja2+HTMX, Flask, NiceGUI và Streamlit/Reflex qua 15 câu hỏi kiến trúc.
- Bài 2: Triển khai & kiểm chứng Bảng ma trận chọn công nghệ Web UI + hoàn thiện giao diện responsive kết nối API thử nghiệm
- Sản phẩm đầu ra kiểm chứng: Bảng ma trận chọn công nghệ Web UI + hoàn thiện giao diện responsive kết nối API thử nghiệm

**Tags:** #k3_web_distributed #day12 #review #web_frontend #htmx

---

# Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL)

## Day 13 — Thiết Kế Cơ Sở Dữ Liệu Quan Hệ: Chuẩn Hóa 3NF, Khóa Ngoại, Ràng Buộc & Chống Dị Thường
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQL Nâng Cao & PostgreSQL Thực Chiến | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế sơ đồ ER cho hệ thống thương mại điện tử (Users, Orders, OrderItems, Payments) đảm bảo toàn vẹn dữ liệu.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: SQL Phân Tích Nâng Cao: `JOIN`, `CTE` Đệ Quy & Window Functions (`ROW_NUMBER`, `RANK`, LAG) (Tính doanh thu lũy kế, xếp hạng theo nhóm và truy vấn cây danh mục đa cấp bằng `WITH RECURSIVE`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tệp SQL `ecommerce_schema.sql` tạo 7 bảng đầy đủ ràng buộc `CHECK`/`UNIQUE`/`FOREIGN KEY` kèm sơ đồ Mermaid ER
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tệp SQL `ecommerce_schema.sql` tạo 7 bảng đầy đủ ràng buộc `CHECK`/`UNIQUE`/`FOREIGN KEY` kèm sơ đồ Mermaid ER; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế sơ đồ ER cho hệ thống thương mại điện tử (Users, Orders, OrderItems, Payments) đả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thiết Kế Cơ Sở Dữ Liệu Quan Hệ: Chuẩn Hóa 3NF, Khóa Ngoại, Ràng Buộc & Chống Dị Thường
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế sơ đồ ER cho hệ thống thương mại điện tử (Users, Orders, OrderItems, Payments) đảm bảo toàn vẹn dữ liệu.
- Bài 2: Triển khai & kiểm chứng Tệp SQL `ecommerce_schema.sql` tạo 7 bảng đầy đủ ràng buộc `CHECK`/`UNIQUE`/`FOREIGN KEY` kèm sơ đồ Mermaid ER
- Sản phẩm đầu ra kiểm chứng: Tệp SQL `ecommerce_schema.sql` tạo 7 bảng đầy đủ ràng buộc `CHECK`/`UNIQUE`/`FOREIGN KEY` kèm sơ đồ Mermaid ER

**Tags:** #k3_web_distributed #day13 #sql #3nf #schema_design

---

## Day 14 — SQL Phân Tích Nâng Cao: `JOIN`, `CTE` Đệ Quy & Window Functions (`ROW_NUMBER`, `RANK`, LAG)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQL Nâng Cao & PostgreSQL Thực Chiến | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính doanh thu lũy kế, xếp hạng theo nhóm và truy vấn cây danh mục đa cấp bằng `WITH RECURSIVE`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Thiết Kế Cơ Sở Dữ Liệu Quan Hệ: Chuẩn Hóa 3NF, Khóa Ngoại, Ràng Buộc & Chống Dị Thường): Thiết kế sơ đồ ER cho hệ thống thương mại điện tử (Users, Orders, OrderItems, Payments) đảm bảo toàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Chỉ Mục B-Tree, Composite Index, `EXPLAIN ANALYZE` & Tối Ưu Truy Vấn Chậm (Quy tắc cột trái nhất (leftmost prefix), covering index và phát hiện Full Table Scan gây nghẽn hệ thống.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ 10 truy vấn `analytics_queries.sql` chạy kiểm chứng trên SQLite/PostgreSQL với tập dữ liệu đơn hàng mẫu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ 10 truy vấn `analytics_queries.sql` chạy kiểm chứng trên SQLite/PostgreSQL với tập dữ liệu đơn hàng mẫu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính doanh thu lũy kế, xếp hạng theo nhóm và truy vấn cây danh mục đa cấp bằng `WITH RECUR
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: SQL Phân Tích Nâng Cao: `JOIN`, `CTE` Đệ Quy & Window Functions (`ROW_NUMBER`, `RANK`, LAG)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính doanh thu lũy kế, xếp hạng theo nhóm và truy vấn cây danh mục đa cấp bằng `WITH RECURSIVE`.
- Bài 2: Triển khai & kiểm chứng Bộ 10 truy vấn `analytics_queries.sql` chạy kiểm chứng trên SQLite/PostgreSQL với tập dữ liệu đơn hàng mẫu
- Sản phẩm đầu ra kiểm chứng: Bộ 10 truy vấn `analytics_queries.sql` chạy kiểm chứng trên SQLite/PostgreSQL với tập dữ liệu đơn hàng mẫu

**Tags:** #k3_web_distributed #day14 #cte #window_functions #sql_advanced

---

## Day 15 — Chỉ Mục B-Tree, Composite Index, `EXPLAIN ANALYZE` & Tối Ưu Truy Vấn Chậm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQL Nâng Cao & PostgreSQL Thực Chiến | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quy tắc cột trái nhất (leftmost prefix), covering index và phát hiện Full Table Scan gây nghẽn hệ thống.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Thiết Kế Cơ Sở Dữ Liệu Quan Hệ: Chuẩn Hóa 3NF, Khóa Ngoại, Ràng Buộc & Chống Dị Thường): Thiết kế sơ đồ ER cho hệ thống thương mại điện tử (Users, Orders, OrderItems, Payments) đảm bảo toàn; Day 14 (SQL Phân Tích Nâng Cao: `JOIN`, `CTE` Đệ Quy & Window Functions (`ROW_NUMBER`, `RANK`, LAG)): Tính doanh thu lũy kế, xếp hạng theo nhóm và truy vấn cây danh mục đa cấp bằng `WITH RECURSIVE`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Giao Dịch `ACID`, Mức Cô Lập (Isolation Levels) & Chống Race Condition (`SELECT FOR UPDATE`) (Ngăn lỗi bán vượt tồn kho (overselling) và trừ tiền 2 lần khi có 50 yêu cầu đồng thời.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lab `index_perf_lab.py` tạo 100.000 dòng dữ liệu và giảm thời gian truy vấn từ > 200ms xuống < 2ms nhờ đánh index
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lab `index_perf_lab.py` tạo 100.000 dòng dữ liệu và giảm thời gian truy vấn từ > 200ms xuống < 2ms nhờ đánh index; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quy tắc cột trái nhất (leftmost prefix), covering index và phát hiện Full Table Scan gây n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chỉ Mục B-Tree, Composite Index, `EXPLAIN ANALYZE` & Tối Ưu Truy Vấn Chậm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quy tắc cột trái nhất (leftmost prefix), covering index và phát hiện Full Table Scan gây nghẽn hệ thống.
- Bài 2: Triển khai & kiểm chứng Lab `index_perf_lab.py` tạo 100.000 dòng dữ liệu và giảm thời gian truy vấn từ > 200ms xuống < 2ms nhờ đánh index
- Sản phẩm đầu ra kiểm chứng: Lab `index_perf_lab.py` tạo 100.000 dòng dữ liệu và giảm thời gian truy vấn từ > 200ms xuống < 2ms nhờ đánh index

**Tags:** #k3_web_distributed #day15 #indexing #explain_analyze #query_tuning

---

## Day 16 — Giao Dịch `ACID`, Mức Cô Lập (Isolation Levels) & Chống Race Condition (`SELECT FOR UPDATE`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQL Nâng Cao & PostgreSQL Thực Chiến | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn lỗi bán vượt tồn kho (overselling) và trừ tiền 2 lần khi có 50 yêu cầu đồng thời.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Thiết Kế Cơ Sở Dữ Liệu Quan Hệ: Chuẩn Hóa 3NF, Khóa Ngoại, Ràng Buộc & Chống Dị Thường): Thiết kế sơ đồ ER cho hệ thống thương mại điện tử (Users, Orders, OrderItems, Payments) đảm bảo toàn; Day 14 (SQL Phân Tích Nâng Cao: `JOIN`, `CTE` Đệ Quy & Window Functions (`ROW_NUMBER`, `RANK`, LAG)): Tính doanh thu lũy kế, xếp hạng theo nhóm và truy vấn cây danh mục đa cấp bằng `WITH RECURSIVE`.; Day 15 (Chỉ Mục B-Tree, Composite Index, `EXPLAIN ANALYZE` & Tối Ưu Truy Vấn Chậm): Quy tắc cột trái nhất (leftmost prefix), covering index và phát hiện Full Table Scan gây nghẽn hệ th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Tính Năng Vượt Trội Của `PostgreSQL` — Phần 1/2: `JSONB` GIN Index & Full-Text Search Tiếng Việt (`pg_trgm`) (Lưu dữ liệu bán cấu trúc linh hoạt và tìm kiếm toàn văn có dấu/không dấu siêu nhanh ngay trong PostgreSQL.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `concurrency_stock_lab.py` tái hiện lỗi bán âm kho và sửa triệt để bằng khóa dòng + khóa lạc quan (version column)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `concurrency_stock_lab.py` tái hiện lỗi bán âm kho và sửa triệt để bằng khóa dòng + khóa lạc quan (version column); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn lỗi bán vượt tồn kho (overselling) và trừ tiền 2 lần khi có 50 yêu cầu đồng thời.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Dịch `ACID`, Mức Cô Lập (Isolation Levels) & Chống Race Condition (`SELECT FOR UPDATE`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn lỗi bán vượt tồn kho (overselling) và trừ tiền 2 lần khi có 50 yêu cầu đồng thời.
- Bài 2: Triển khai & kiểm chứng Script `concurrency_stock_lab.py` tái hiện lỗi bán âm kho và sửa triệt để bằng khóa dòng + khóa lạc quan (version column)
- Sản phẩm đầu ra kiểm chứng: Script `concurrency_stock_lab.py` tái hiện lỗi bán âm kho và sửa triệt để bằng khóa dòng + khóa lạc quan (version column)

**Tags:** #k3_web_distributed #day16 #acid #isolation_levels #locking

---

## Day 17 — Tính Năng Vượt Trội Của `PostgreSQL` — Phần 1/2: `JSONB` GIN Index & Full-Text Search Tiếng Việt (`pg_trgm`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQL Nâng Cao & PostgreSQL Thực Chiến | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lưu dữ liệu bán cấu trúc linh hoạt và tìm kiếm toàn văn có dấu/không dấu siêu nhanh ngay trong PostgreSQL.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Thiết Kế Cơ Sở Dữ Liệu Quan Hệ: Chuẩn Hóa 3NF, Khóa Ngoại, Ràng Buộc & Chống Dị Thường): Thiết kế sơ đồ ER cho hệ thống thương mại điện tử (Users, Orders, OrderItems, Payments) đảm bảo toàn; Day 14 (SQL Phân Tích Nâng Cao: `JOIN`, `CTE` Đệ Quy & Window Functions (`ROW_NUMBER`, `RANK`, LAG)): Tính doanh thu lũy kế, xếp hạng theo nhóm và truy vấn cây danh mục đa cấp bằng `WITH RECURSIVE`.; Day 15 (Chỉ Mục B-Tree, Composite Index, `EXPLAIN ANALYZE` & Tối Ưu Truy Vấn Chậm): Quy tắc cột trái nhất (leftmost prefix), covering index và phát hiện Full Table Scan gây nghẽn hệ th; Day 16 (Giao Dịch `ACID`, Mức Cô Lập (Isolation Levels) & Chống Race Condition (`SELECT FOR UPDATE`)): Ngăn lỗi bán vượt tồn kho (overselling) và trừ tiền 2 lần khi có 50 yêu cầu đồng thời.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: `PostgreSQL` — Phần 2/2: `pgvector` (HNSW Index), Table Partitioning & `Connection Pooling` (`PgBouncer`) (Kết hợp truy vấn quan hệ SQL với tìm kiếm vector ngữ nghĩa và chia bảng hàng chục triệu dòng theo tháng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ lệnh `pg_fts_jsonb.sql` tìm kiếm sản phẩm không dấu + lọc thuộc tính động JSONB dưới 5ms
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ lệnh `pg_fts_jsonb.sql` tìm kiếm sản phẩm không dấu + lọc thuộc tính động JSONB dưới 5ms; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Lưu dữ liệu bán cấu trúc linh hoạt và tìm kiếm toàn văn có dấu/không dấu siêu nhanh ngay t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tính Năng Vượt Trội Của `PostgreSQL` — Phần 1/2: `JSONB` GIN Index & Full-Text Search Tiếng Việt (`pg_trgm`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu dữ liệu bán cấu trúc linh hoạt và tìm kiếm toàn văn có dấu/không dấu siêu nhanh ngay trong PostgreSQL.
- Bài 2: Triển khai & kiểm chứng Bộ lệnh `pg_fts_jsonb.sql` tìm kiếm sản phẩm không dấu + lọc thuộc tính động JSONB dưới 5ms
- Sản phẩm đầu ra kiểm chứng: Bộ lệnh `pg_fts_jsonb.sql` tìm kiếm sản phẩm không dấu + lọc thuộc tính động JSONB dưới 5ms

**Tags:** #k3_web_distributed #day17 #postgresql #jsonb #full_text_search

---

## Day 18 — `PostgreSQL` — Phần 2/2: `pgvector` (HNSW Index), Table Partitioning & `Connection Pooling` (`PgBouncer`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQL Nâng Cao & PostgreSQL Thực Chiến | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp truy vấn quan hệ SQL với tìm kiếm vector ngữ nghĩa và chia bảng hàng chục triệu dòng theo tháng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (SQL Phân Tích Nâng Cao: `JOIN`, `CTE` Đệ Quy & Window Functions (`ROW_NUMBER`, `RANK`, LAG)): Tính doanh thu lũy kế, xếp hạng theo nhóm và truy vấn cây danh mục đa cấp bằng `WITH RECURSIVE`.; Day 15 (Chỉ Mục B-Tree, Composite Index, `EXPLAIN ANALYZE` & Tối Ưu Truy Vấn Chậm): Quy tắc cột trái nhất (leftmost prefix), covering index và phát hiện Full Table Scan gây nghẽn hệ th; Day 16 (Giao Dịch `ACID`, Mức Cô Lập (Isolation Levels) & Chống Race Condition (`SELECT FOR UPDATE`)): Ngăn lỗi bán vượt tồn kho (overselling) và trừ tiền 2 lần khi có 50 yêu cầu đồng thời.; Day 17 (Tính Năng Vượt Trội Của `PostgreSQL` — Phần 1/2: `JSONB` GIN Index & Full-Text Search Tiếng Việt (`pg_trgm`)): Lưu dữ liệu bán cấu trúc linh hoạt và tìm kiếm toàn văn có dấu/không dấu siêu nhanh ngay trong Postg
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lab `pg_vector_partition.sql` cài chỉ mục HNSW vector + bảng phân vùng theo ngày và đo tốc độ truy hồi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lab `pg_vector_partition.sql` cài chỉ mục HNSW vector + bảng phân vùng theo ngày và đo tốc độ truy hồi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết hợp truy vấn quan hệ SQL với tìm kiếm vector ngữ nghĩa và chia bảng hàng chục triệu dò
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `PostgreSQL` — Phần 2/2: `pgvector` (HNSW Index), Table Partitioning & `Connection Pooling` (`PgBouncer`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp truy vấn quan hệ SQL với tìm kiếm vector ngữ nghĩa và chia bảng hàng chục triệu dòng theo tháng.
- Bài 2: Triển khai & kiểm chứng Lab `pg_vector_partition.sql` cài chỉ mục HNSW vector + bảng phân vùng theo ngày và đo tốc độ truy hồi
- Sản phẩm đầu ra kiểm chứng: Lab `pg_vector_partition.sql` cài chỉ mục HNSW vector + bảng phân vùng theo ngày và đo tốc độ truy hồi

**Tags:** #k3_web_distributed #day18 #pgvector #table_partitioning #pgbouncer

---

## Day 19 — `SQLAlchemy 2.0` Hiện Đại — Phần 1/2: `Mapped[T]`, `mapped_column`, Quan Hệ 1-N / N-N & Async Session
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết ORM có kiểm tra kiểu tĩnh đầy đủ với `AsyncSession` (`asyncpg`/`aiosqlite`) không còn cú pháp cũ 1.x.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: `SQLAlchemy 2.0` — Phần 2/2: Repository Pattern, Unit of Work & Bulk Upsert Tốc Độ Cao (Tách biệt truy vấn dữ liệu khỏi tầng nghiệp vụ để dễ test và ghi hàng chục nghìn dòng trong < 1 giây.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `db/models.py` định nghĩa mô hình khóa học/bài học/người dùng đạt 0 lỗi `mypy --strict`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `db/models.py` định nghĩa mô hình khóa học/bài học/người dùng đạt 0 lỗi `mypy --strict`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết ORM có kiểm tra kiểu tĩnh đầy đủ với `AsyncSession` (`asyncpg`/`aiosqlite`) không còn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `SQLAlchemy 2.0` Hiện Đại — Phần 1/2: `Mapped[T]`, `mapped_column`, Quan Hệ 1-N / N-N & Async Session
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết ORM có kiểm tra kiểu tĩnh đầy đủ với `AsyncSession` (`asyncpg`/`aiosqlite`) không còn cú pháp cũ 1.x.
- Bài 2: Triển khai & kiểm chứng Module `db/models.py` định nghĩa mô hình khóa học/bài học/người dùng đạt 0 lỗi `mypy --strict`
- Sản phẩm đầu ra kiểm chứng: Module `db/models.py` định nghĩa mô hình khóa học/bài học/người dùng đạt 0 lỗi `mypy --strict`

**Tags:** #k3_web_distributed #day19 #sqlalchemy2 #async_orm #mapped_column

---

## Day 20 — `SQLAlchemy 2.0` — Phần 2/2: Repository Pattern, Unit of Work & Bulk Upsert Tốc Độ Cao
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách biệt truy vấn dữ liệu khỏi tầng nghiệp vụ để dễ test và ghi hàng chục nghìn dòng trong < 1 giây.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (`SQLAlchemy 2.0` Hiện Đại — Phần 1/2: `Mapped[T]`, `mapped_column`, Quan Hệ 1-N / N-N & Async Session): Viết ORM có kiểm tra kiểu tĩnh đầy đủ với `AsyncSession` (`asyncpg`/`aiosqlite`) không còn cú pháp c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Triệt Tiêu Lỗi `N+1 Queries`: `selectinload`, `joinedload`, `subqueryload` & Profiling SQL (Đếm chính xác số câu SQL phát sinh mỗi request để chặn nghẽn hiệu năng ORM khi dữ liệu lớn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `db/uow_repository.py` cài Unit of Work bất đồng bộ kèm bulk upsert `ON CONFLICT DO UPDATE`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `db/uow_repository.py` cài Unit of Work bất đồng bộ kèm bulk upsert `ON CONFLICT DO UPDATE`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách biệt truy vấn dữ liệu khỏi tầng nghiệp vụ để dễ test và ghi hàng chục nghìn dòng tron
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `SQLAlchemy 2.0` — Phần 2/2: Repository Pattern, Unit of Work & Bulk Upsert Tốc Độ Cao
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách biệt truy vấn dữ liệu khỏi tầng nghiệp vụ để dễ test và ghi hàng chục nghìn dòng trong < 1 giây.
- Bài 2: Triển khai & kiểm chứng Module `db/uow_repository.py` cài Unit of Work bất đồng bộ kèm bulk upsert `ON CONFLICT DO UPDATE`
- Sản phẩm đầu ra kiểm chứng: Module `db/uow_repository.py` cài Unit of Work bất đồng bộ kèm bulk upsert `ON CONFLICT DO UPDATE`

**Tags:** #k3_web_distributed #day20 #unit_of_work #repository_pattern #bulk_upsert

---

## Day 21 — Triệt Tiêu Lỗi `N+1 Queries`: `selectinload`, `joinedload`, `subqueryload` & Profiling SQL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đếm chính xác số câu SQL phát sinh mỗi request để chặn nghẽn hiệu năng ORM khi dữ liệu lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (`SQLAlchemy 2.0` Hiện Đại — Phần 1/2: `Mapped[T]`, `mapped_column`, Quan Hệ 1-N / N-N & Async Session): Viết ORM có kiểm tra kiểu tĩnh đầy đủ với `AsyncSession` (`asyncpg`/`aiosqlite`) không còn cú pháp c; Day 20 (`SQLAlchemy 2.0` — Phần 2/2: Repository Pattern, Unit of Work & Bulk Upsert Tốc Độ Cao): Tách biệt truy vấn dữ liệu khỏi tầng nghiệp vụ để dễ test và ghi hàng chục nghìn dòng trong < 1 giây
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Quản Lý Tiến Hóa Schema An Toàn Với `Alembic` & Zero-Downtime Migration (Expand-Contract) (Tạo migration tự động, viết bước `upgrade()`/`downgrade()` an toàn không khóa bảng khi hệ thống đang phục vụ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bài test `test_query_budget.py` khẳng định tải 50 chương + 500 bài học chỉ tốn đúng 2 câu SQL nhờ `selectinload`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bài test `test_query_budget.py` khẳng định tải 50 chương + 500 bài học chỉ tốn đúng 2 câu SQL nhờ `selectinload`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đếm chính xác số câu SQL phát sinh mỗi request để chặn nghẽn hiệu năng ORM khi dữ liệu lớn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Triệt Tiêu Lỗi `N+1 Queries`: `selectinload`, `joinedload`, `subqueryload` & Profiling SQL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đếm chính xác số câu SQL phát sinh mỗi request để chặn nghẽn hiệu năng ORM khi dữ liệu lớn.
- Bài 2: Triển khai & kiểm chứng Bài test `test_query_budget.py` khẳng định tải 50 chương + 500 bài học chỉ tốn đúng 2 câu SQL nhờ `selectinload`
- Sản phẩm đầu ra kiểm chứng: Bài test `test_query_budget.py` khẳng định tải 50 chương + 500 bài học chỉ tốn đúng 2 câu SQL nhờ `selectinload`

**Tags:** #k3_web_distributed #day21 #n_plus_1 #eager_loading #sqlalchemy_perf

---

## Day 22 — Quản Lý Tiến Hóa Schema An Toàn Với `Alembic` & Zero-Downtime Migration (Expand-Contract)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo migration tự động, viết bước `upgrade()`/`downgrade()` an toàn không khóa bảng khi hệ thống đang phục vụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (`SQLAlchemy 2.0` Hiện Đại — Phần 1/2: `Mapped[T]`, `mapped_column`, Quan Hệ 1-N / N-N & Async Session): Viết ORM có kiểm tra kiểu tĩnh đầy đủ với `AsyncSession` (`asyncpg`/`aiosqlite`) không còn cú pháp c; Day 20 (`SQLAlchemy 2.0` — Phần 2/2: Repository Pattern, Unit of Work & Bulk Upsert Tốc Độ Cao): Tách biệt truy vấn dữ liệu khỏi tầng nghiệp vụ để dễ test và ghi hàng chục nghìn dòng trong < 1 giây; Day 21 (Triệt Tiêu Lỗi `N+1 Queries`: `selectinload`, `joinedload`, `subqueryload` & Profiling SQL): Đếm chính xác số câu SQL phát sinh mỗi request để chặn nghẽn hiệu năng ORM khi dữ liệu lớn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: `Redis` — Phần 1/2: Cache-Aside, Write-Through, Chống Cache Stampede (Singleflight) & TTL Jitter (Ngăn thảm họa hàng nghìn request đồng thời đánh sập DB khi 1 khóa cache nóng vừa hết hạn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cấu hình `alembic/` thực hiện 3 vòng nâng cấp/hạ cấp schema tự động sạch trên DB thử nghiệm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cấu hình `alembic/` thực hiện 3 vòng nâng cấp/hạ cấp schema tự động sạch trên DB thử nghiệm; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo migration tự động, viết bước `upgrade()`/`downgrade()` an toàn không khóa bảng khi hệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quản Lý Tiến Hóa Schema An Toàn Với `Alembic` & Zero-Downtime Migration (Expand-Contract)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo migration tự động, viết bước `upgrade()`/`downgrade()` an toàn không khóa bảng khi hệ thống đang phục vụ.
- Bài 2: Triển khai & kiểm chứng Cấu hình `alembic/` thực hiện 3 vòng nâng cấp/hạ cấp schema tự động sạch trên DB thử nghiệm
- Sản phẩm đầu ra kiểm chứng: Cấu hình `alembic/` thực hiện 3 vòng nâng cấp/hạ cấp schema tự động sạch trên DB thử nghiệm

**Tags:** #k3_web_distributed #day22 #alembic #migrations #zero_downtime

---

## Day 23 — `Redis` — Phần 1/2: Cache-Aside, Write-Through, Chống Cache Stampede (Singleflight) & TTL Jitter
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn thảm họa hàng nghìn request đồng thời đánh sập DB khi 1 khóa cache nóng vừa hết hạn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (`SQLAlchemy 2.0` Hiện Đại — Phần 1/2: `Mapped[T]`, `mapped_column`, Quan Hệ 1-N / N-N & Async Session): Viết ORM có kiểm tra kiểu tĩnh đầy đủ với `AsyncSession` (`asyncpg`/`aiosqlite`) không còn cú pháp c; Day 20 (`SQLAlchemy 2.0` — Phần 2/2: Repository Pattern, Unit of Work & Bulk Upsert Tốc Độ Cao): Tách biệt truy vấn dữ liệu khỏi tầng nghiệp vụ để dễ test và ghi hàng chục nghìn dòng trong < 1 giây; Day 21 (Triệt Tiêu Lỗi `N+1 Queries`: `selectinload`, `joinedload`, `subqueryload` & Profiling SQL): Đếm chính xác số câu SQL phát sinh mỗi request để chặn nghẽn hiệu năng ORM khi dữ liệu lớn.; Day 22 (Quản Lý Tiến Hóa Schema An Toàn Với `Alembic` & Zero-Downtime Migration (Expand-Contract)): Tạo migration tự động, viết bước `upgrade()`/`downgrade()` an toàn không khóa bảng khi hệ thống đang
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: `Redis` — Phần 2/2: Sliding Window Rate Limiter (`Lua` Script), Distributed Lock & `Redis Streams` (Chạy thao tác nguyên tử trên Redis bằng kịch bản Lua để giới hạn tần suất chuẩn xác và truyền luồng sự kiện.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `redis_cache_guard.py` cài decorator cache-aside có jitter TTL và khóa chống stampede
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `redis_cache_guard.py` cài decorator cache-aside có jitter TTL và khóa chống stampede; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn thảm họa hàng nghìn request đồng thời đánh sập DB khi 1 khóa cache nóng vừa hết hạn.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Redis` — Phần 1/2: Cache-Aside, Write-Through, Chống Cache Stampede (Singleflight) & TTL Jitter
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn thảm họa hàng nghìn request đồng thời đánh sập DB khi 1 khóa cache nóng vừa hết hạn.
- Bài 2: Triển khai & kiểm chứng Module `redis_cache_guard.py` cài decorator cache-aside có jitter TTL và khóa chống stampede
- Sản phẩm đầu ra kiểm chứng: Module `redis_cache_guard.py` cài decorator cache-aside có jitter TTL và khóa chống stampede

**Tags:** #k3_web_distributed #day23 #redis #cache_stampede #caching

---

## Day 24 — `Redis` — Phần 2/2: Sliding Window Rate Limiter (`Lua` Script), Distributed Lock & `Redis Streams`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy thao tác nguyên tử trên Redis bằng kịch bản Lua để giới hạn tần suất chuẩn xác và truyền luồng sự kiện.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (`SQLAlchemy 2.0` — Phần 2/2: Repository Pattern, Unit of Work & Bulk Upsert Tốc Độ Cao): Tách biệt truy vấn dữ liệu khỏi tầng nghiệp vụ để dễ test và ghi hàng chục nghìn dòng trong < 1 giây; Day 21 (Triệt Tiêu Lỗi `N+1 Queries`: `selectinload`, `joinedload`, `subqueryload` & Profiling SQL): Đếm chính xác số câu SQL phát sinh mỗi request để chặn nghẽn hiệu năng ORM khi dữ liệu lớn.; Day 22 (Quản Lý Tiến Hóa Schema An Toàn Với `Alembic` & Zero-Downtime Migration (Expand-Contract)): Tạo migration tự động, viết bước `upgrade()`/`downgrade()` an toàn không khóa bảng khi hệ thống đang; Day 23 (`Redis` — Phần 1/2: Cache-Aside, Write-Through, Chống Cache Stampede (Singleflight) & TTL Jitter): Ngăn thảm họa hàng nghìn request đồng thời đánh sập DB khi 1 khóa cache nóng vừa hết hạn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: NoSQL Document Store Với `MongoDB` (`PyMongo Async` / `Beanie ODM`): Aggregation Pipeline (Khi nào chọn Document DB thay SQL, thiết kế nhúng vs tham chiếu và viết pipeline thống kê 4 tầng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `redis_rate_limiter.py` cài bộ giới hạn 60 req/phút chính xác nguyên tử kèm consumer group Redis Streams
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `redis_rate_limiter.py` cài bộ giới hạn 60 req/phút chính xác nguyên tử kèm consumer group Redis Streams; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy thao tác nguyên tử trên Redis bằng kịch bản Lua để giới hạn tần suất chuẩn xác và tru
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Redis` — Phần 2/2: Sliding Window Rate Limiter (`Lua` Script), Distributed Lock & `Redis Streams`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy thao tác nguyên tử trên Redis bằng kịch bản Lua để giới hạn tần suất chuẩn xác và truyền luồng sự kiện.
- Bài 2: Triển khai & kiểm chứng Module `redis_rate_limiter.py` cài bộ giới hạn 60 req/phút chính xác nguyên tử kèm consumer group Redis Streams
- Sản phẩm đầu ra kiểm chứng: Module `redis_rate_limiter.py` cài bộ giới hạn 60 req/phút chính xác nguyên tử kèm consumer group Redis Streams

**Tags:** #k3_web_distributed #day24 #redis_streams #rate_limiting #distributed_lock

---

## Day 25 — NoSQL Document Store Với `MongoDB` (`PyMongo Async` / `Beanie ODM`): Aggregation Pipeline
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khi nào chọn Document DB thay SQL, thiết kế nhúng vs tham chiếu và viết pipeline thống kê 4 tầng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 21 (Triệt Tiêu Lỗi `N+1 Queries`: `selectinload`, `joinedload`, `subqueryload` & Profiling SQL): Đếm chính xác số câu SQL phát sinh mỗi request để chặn nghẽn hiệu năng ORM khi dữ liệu lớn.; Day 22 (Quản Lý Tiến Hóa Schema An Toàn Với `Alembic` & Zero-Downtime Migration (Expand-Contract)): Tạo migration tự động, viết bước `upgrade()`/`downgrade()` an toàn không khóa bảng khi hệ thống đang; Day 23 (`Redis` — Phần 1/2: Cache-Aside, Write-Through, Chống Cache Stampede (Singleflight) & TTL Jitter): Ngăn thảm họa hàng nghìn request đồng thời đánh sập DB khi 1 khóa cache nóng vừa hết hạn.; Day 24 (`Redis` — Phần 2/2: Sliding Window Rate Limiter (`Lua` Script), Distributed Lock & `Redis Streams`): Chạy thao tác nguyên tử trên Redis bằng kịch bản Lua để giới hạn tần suất chuẩn xác và truyền luồng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Sao Lưu, Phục Hồi Tại Thời Điểm (`PITR`) & Diễn Tập Thảm Họa CSDL (Hiểu `pg_dump` vs WAL archiving, tự động hóa kiểm tra tệp backup có khôi phục được thật hay không.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `catalog_mongo_repo.py` cài CRUD bất đồng bộ và pipeline tổng hợp doanh số theo danh mục
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `catalog_mongo_repo.py` cài CRUD bất đồng bộ và pipeline tổng hợp doanh số theo danh mục; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khi nào chọn Document DB thay SQL, thiết kế nhúng vs tham chiếu và viết pipeline thống kê
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: NoSQL Document Store Với `MongoDB` (`PyMongo Async` / `Beanie ODM`): Aggregation Pipeline
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi nào chọn Document DB thay SQL, thiết kế nhúng vs tham chiếu và viết pipeline thống kê 4 tầng.
- Bài 2: Triển khai & kiểm chứng Module `catalog_mongo_repo.py` cài CRUD bất đồng bộ và pipeline tổng hợp doanh số theo danh mục
- Sản phẩm đầu ra kiểm chứng: Module `catalog_mongo_repo.py` cài CRUD bất đồng bộ và pipeline tổng hợp doanh số theo danh mục

**Tags:** #k3_web_distributed #day25 #mongodb #nosql #aggregation_pipeline

---

## Day 26 — Sao Lưu, Phục Hồi Tại Thời Điểm (`PITR`) & Diễn Tập Thảm Họa CSDL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu `pg_dump` vs WAL archiving, tự động hóa kiểm tra tệp backup có khôi phục được thật hay không.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 22 (Quản Lý Tiến Hóa Schema An Toàn Với `Alembic` & Zero-Downtime Migration (Expand-Contract)): Tạo migration tự động, viết bước `upgrade()`/`downgrade()` an toàn không khóa bảng khi hệ thống đang; Day 23 (`Redis` — Phần 1/2: Cache-Aside, Write-Through, Chống Cache Stampede (Singleflight) & TTL Jitter): Ngăn thảm họa hàng nghìn request đồng thời đánh sập DB khi 1 khóa cache nóng vừa hết hạn.; Day 24 (`Redis` — Phần 2/2: Sliding Window Rate Limiter (`Lua` Script), Distributed Lock & `Redis Streams`): Chạy thao tác nguyên tử trên Redis bằng kịch bản Lua để giới hạn tần suất chuẩn xác và truyền luồng ; Day 25 (NoSQL Document Store Với `MongoDB` (`PyMongo Async` / `Beanie ODM`): Aggregation Pipeline): Khi nào chọn Document DB thay SQL, thiết kế nhúng vs tham chiếu và viết pipeline thống kê 4 tầng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Ôn Tập Tích Lũy Chương 2: Kiến Trúc Lưu Trữ Đa Tầng (Postgres + Redis + Vector) (Tổng hợp thiết kế 3NF, tối ưu Index, tránh N+1, Migration và Caching qua 15 tình huống thực chiến kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `db_backup_verifier.py` tạo bản sao lưu nén, kiểm tra SHA-256 và diễn tập phục hồi tự động vào DB tạm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `db_backup_verifier.py` tạo bản sao lưu nén, kiểm tra SHA-256 và diễn tập phục hồi tự động vào DB tạm; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu `pg_dump` vs WAL archiving, tự động hóa kiểm tra tệp backup có khôi phục được thật ha
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Sao Lưu, Phục Hồi Tại Thời Điểm (`PITR`) & Diễn Tập Thảm Họa CSDL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu `pg_dump` vs WAL archiving, tự động hóa kiểm tra tệp backup có khôi phục được thật hay không.
- Bài 2: Triển khai & kiểm chứng Script `db_backup_verifier.py` tạo bản sao lưu nén, kiểm tra SHA-256 và diễn tập phục hồi tự động vào DB tạm
- Sản phẩm đầu ra kiểm chứng: Script `db_backup_verifier.py` tạo bản sao lưu nén, kiểm tra SHA-256 và diễn tập phục hồi tự động vào DB tạm

**Tags:** #k3_web_distributed #day26 #db_backup #pitr #disaster_recovery

---

## Day 27 — Ôn Tập Tích Lũy Chương 2: Kiến Trúc Lưu Trữ Đa Tầng (Postgres + Redis + Vector)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) | Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp thiết kế 3NF, tối ưu Index, tránh N+1, Migration và Caching qua 15 tình huống thực chiến kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (`Redis` — Phần 1/2: Cache-Aside, Write-Through, Chống Cache Stampede (Singleflight) & TTL Jitter): Ngăn thảm họa hàng nghìn request đồng thời đánh sập DB khi 1 khóa cache nóng vừa hết hạn.; Day 24 (`Redis` — Phần 2/2: Sliding Window Rate Limiter (`Lua` Script), Distributed Lock & `Redis Streams`): Chạy thao tác nguyên tử trên Redis bằng kịch bản Lua để giới hạn tần suất chuẩn xác và truyền luồng ; Day 25 (NoSQL Document Store Với `MongoDB` (`PyMongo Async` / `Beanie ODM`): Aggregation Pipeline): Khi nào chọn Document DB thay SQL, thiết kế nhúng vs tham chiếu và viết pipeline thống kê 4 tầng.; Day 26 (Sao Lưu, Phục Hồi Tại Thời Điểm (`PITR`) & Diễn Tập Thảm Họa CSDL): Hiểu `pg_dump` vs WAL archiving, tự động hóa kiểm tra tệp backup có khôi phục được thật hay không.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hoàn thiện lớp truy cập dữ liệu `storage_layer/` kết hợp SQLAlchemy 2.0 + Redis Cache đạt ≥ 90% coverage
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hoàn thiện lớp truy cập dữ liệu `storage_layer/` kết hợp SQLAlchemy 2.0 + Redis Cache đạt ≥ 90% coverage; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp thiết kế 3NF, tối ưu Index, tránh N+1, Migration và Caching qua 15 tình huống thự
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiến Trúc Lưu Trữ Đa Tầng (Postgres + Redis + Vector)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp thiết kế 3NF, tối ưu Index, tránh N+1, Migration và Caching qua 15 tình huống thực chiến kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Hoàn thiện lớp truy cập dữ liệu `storage_layer/` kết hợp SQLAlchemy 2.0 + Redis Cache đạt ≥ 90% coverage
- Sản phẩm đầu ra kiểm chứng: Hoàn thiện lớp truy cập dữ liệu `storage_layer/` kết hợp SQLAlchemy 2.0 + Redis Cache đạt ≥ 90% coverage

**Tags:** #k3_web_distributed #day27 #review #databases #sqlalchemy #redis

---

# Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime)

## Day 28 — Thiết Kế REST API Chuẩn Công Nghiệp: Tài Nguyên, Idempotency, Cursor Pagination & RFC 9457 Error
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tránh phân trang `OFFSET` chậm trên bảng triệu dòng, xử lý idempotency-key cho thanh toán và chuẩn hóa mã lỗi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: `FastAPI` & `Pydantic v2`: Xác Thực Dữ Liệu Tốc Độ Rust, Custom Validators & `pydantic-settings` (Tách sạch Schema đầu vào/đầu ra (`Create`/`Update`/`Public`), quản lý biến môi trường `.env` chặt kiểu ngay lúc khởi độn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản đặc tả OpenAPI + module `pagination_cursor.py` cài phân trang cursor mã hóa Base64 URL-safe
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bản đặc tả OpenAPI + module `pagination_cursor.py` cài phân trang cursor mã hóa Base64 URL-safe; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tránh phân trang `OFFSET` chậm trên bảng triệu dòng, xử lý idempotency-key cho thanh toán
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thiết Kế REST API Chuẩn Công Nghiệp: Tài Nguyên, Idempotency, Cursor Pagination & RFC 9457 Error
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh phân trang `OFFSET` chậm trên bảng triệu dòng, xử lý idempotency-key cho thanh toán và chuẩn hóa mã lỗi.
- Bài 2: Triển khai & kiểm chứng Bản đặc tả OpenAPI + module `pagination_cursor.py` cài phân trang cursor mã hóa Base64 URL-safe
- Sản phẩm đầu ra kiểm chứng: Bản đặc tả OpenAPI + module `pagination_cursor.py` cài phân trang cursor mã hóa Base64 URL-safe

**Tags:** #k3_web_distributed #day28 #rest_api #cursor_pagination #idempotency

---

## Day 29 — `FastAPI` & `Pydantic v2`: Xác Thực Dữ Liệu Tốc Độ Rust, Custom Validators & `pydantic-settings`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách sạch Schema đầu vào/đầu ra (`Create`/`Update`/`Public`), quản lý biến môi trường `.env` chặt kiểu ngay lúc khởi động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Thiết Kế REST API Chuẩn Công Nghiệp: Tài Nguyên, Idempotency, Cursor Pagination & RFC 9457 Error): Tránh phân trang `OFFSET` chậm trên bảng triệu dòng, xử lý idempotency-key cho thanh toán và chuẩn h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: `FastAPI` Chuẩn Kiến Trúc: Router Phân Tách, `Depends` Injection & `lifespan` Quản Lý Pool (Khởi tạo/đóng pool DB/Redis trong `lifespan`, dùng `Annotated[..., Depends(...)]` để dễ thay thế khi test.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `schemas/product_schemas.py` xác thực đơn hàng phức tạp kèm kiểm thử lỗi 422 chuẩn RFC 9457
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `schemas/product_schemas.py` xác thực đơn hàng phức tạp kèm kiểm thử lỗi 422 chuẩn RFC 9457; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách sạch Schema đầu vào/đầu ra (`Create`/`Update`/`Public`), quản lý biến môi trường `.en
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `FastAPI` & `Pydantic v2`: Xác Thực Dữ Liệu Tốc Độ Rust, Custom Validators & `pydantic-settings`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách sạch Schema đầu vào/đầu ra (`Create`/`Update`/`Public`), quản lý biến môi trường `.env` chặt kiểu ngay lúc khởi động.
- Bài 2: Triển khai & kiểm chứng Module `schemas/product_schemas.py` xác thực đơn hàng phức tạp kèm kiểm thử lỗi 422 chuẩn RFC 9457
- Sản phẩm đầu ra kiểm chứng: Module `schemas/product_schemas.py` xác thực đơn hàng phức tạp kèm kiểm thử lỗi 422 chuẩn RFC 9457

**Tags:** #k3_web_distributed #day29 #pydantic_v2 #fastapi #settings

---

## Day 30 — `FastAPI` Chuẩn Kiến Trúc: Router Phân Tách, `Depends` Injection & `lifespan` Quản Lý Pool
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khởi tạo/đóng pool DB/Redis trong `lifespan`, dùng `Annotated[..., Depends(...)]` để dễ thay thế khi test.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Thiết Kế REST API Chuẩn Công Nghiệp: Tài Nguyên, Idempotency, Cursor Pagination & RFC 9457 Error): Tránh phân trang `OFFSET` chậm trên bảng triệu dòng, xử lý idempotency-key cho thanh toán và chuẩn h; Day 29 (`FastAPI` & `Pydantic v2`: Xác Thực Dữ Liệu Tốc Độ Rust, Custom Validators & `pydantic-settings`): Tách sạch Schema đầu vào/đầu ra (`Create`/`Update`/`Public`), quản lý biến môi trường `.env` chặt ki
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Xác Thực & Phân Quyền An Toàn: `Argon2` Password Hashing, Access/Refresh JWT & RBAC (Băm mật khẩu bằng Argon2id, xoay vòng Refresh Token, thu hồi token đăng xuất và phân quyền theo vai trò.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung dịch vụ `fastapi_starter/` tổ chức theo domain (`routers/`, `services/`, `schemas/`, `deps.py`)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Khung dịch vụ `fastapi_starter/` tổ chức theo domain (`routers/`, `services/`, `schemas/`, `deps.py`); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khởi tạo/đóng pool DB/Redis trong `lifespan`, dùng `Annotated[..., Depends(...)]` để dễ th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `FastAPI` Chuẩn Kiến Trúc: Router Phân Tách, `Depends` Injection & `lifespan` Quản Lý Pool
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi tạo/đóng pool DB/Redis trong `lifespan`, dùng `Annotated[..., Depends(...)]` để dễ thay thế khi test.
- Bài 2: Triển khai & kiểm chứng Khung dịch vụ `fastapi_starter/` tổ chức theo domain (`routers/`, `services/`, `schemas/`, `deps.py`)
- Sản phẩm đầu ra kiểm chứng: Khung dịch vụ `fastapi_starter/` tổ chức theo domain (`routers/`, `services/`, `schemas/`, `deps.py`)

**Tags:** #k3_web_distributed #day30 #fastapi #dependency_injection #lifespan

---

## Day 31 — Xác Thực & Phân Quyền An Toàn: `Argon2` Password Hashing, Access/Refresh JWT & RBAC
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Băm mật khẩu bằng Argon2id, xoay vòng Refresh Token, thu hồi token đăng xuất và phân quyền theo vai trò.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Thiết Kế REST API Chuẩn Công Nghiệp: Tài Nguyên, Idempotency, Cursor Pagination & RFC 9457 Error): Tránh phân trang `OFFSET` chậm trên bảng triệu dòng, xử lý idempotency-key cho thanh toán và chuẩn h; Day 29 (`FastAPI` & `Pydantic v2`: Xác Thực Dữ Liệu Tốc Độ Rust, Custom Validators & `pydantic-settings`): Tách sạch Schema đầu vào/đầu ra (`Create`/`Update`/`Public`), quản lý biến môi trường `.env` chặt ki; Day 30 (`FastAPI` Chuẩn Kiến Trúc: Router Phân Tách, `Depends` Injection & `lifespan` Quản Lý Pool): Khởi tạo/đóng pool DB/Redis trong `lifespan`, dùng `Annotated[..., Depends(...)]` để dễ thay thế khi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: OAuth2 / OIDC (Đăng Nhập Google/GitHub), API Key & Nhập Môn Passkeys (WebAuthn) (Hiểu luồng Authorization Code + PKCE an toàn và quản lý API key băm (prefix + SHA-256) không lưu bản rõ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `auth_service.py` đầy đủ đăng ký/đăng nhập/làm mới token/đăng xuất + test chống token giả mạo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `auth_service.py` đầy đủ đăng ký/đăng nhập/làm mới token/đăng xuất + test chống token giả mạo; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Băm mật khẩu bằng Argon2id, xoay vòng Refresh Token, thu hồi token đăng xuất và phân quyền
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xác Thực & Phân Quyền An Toàn: `Argon2` Password Hashing, Access/Refresh JWT & RBAC
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Băm mật khẩu bằng Argon2id, xoay vòng Refresh Token, thu hồi token đăng xuất và phân quyền theo vai trò.
- Bài 2: Triển khai & kiểm chứng Module `auth_service.py` đầy đủ đăng ký/đăng nhập/làm mới token/đăng xuất + test chống token giả mạo
- Sản phẩm đầu ra kiểm chứng: Module `auth_service.py` đầy đủ đăng ký/đăng nhập/làm mới token/đăng xuất + test chống token giả mạo

**Tags:** #k3_web_distributed #day31 #jwt #argon2 #rbac #authentication

---

## Day 32 — OAuth2 / OIDC (Đăng Nhập Google/GitHub), API Key & Nhập Môn Passkeys (WebAuthn)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu luồng Authorization Code + PKCE an toàn và quản lý API key băm (prefix + SHA-256) không lưu bản rõ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Thiết Kế REST API Chuẩn Công Nghiệp: Tài Nguyên, Idempotency, Cursor Pagination & RFC 9457 Error): Tránh phân trang `OFFSET` chậm trên bảng triệu dòng, xử lý idempotency-key cho thanh toán và chuẩn h; Day 29 (`FastAPI` & `Pydantic v2`: Xác Thực Dữ Liệu Tốc Độ Rust, Custom Validators & `pydantic-settings`): Tách sạch Schema đầu vào/đầu ra (`Create`/`Update`/`Public`), quản lý biến môi trường `.env` chặt ki; Day 30 (`FastAPI` Chuẩn Kiến Trúc: Router Phân Tách, `Depends` Injection & `lifespan` Quản Lý Pool): Khởi tạo/đóng pool DB/Redis trong `lifespan`, dùng `Annotated[..., Depends(...)]` để dễ thay thế khi; Day 31 (Xác Thực & Phân Quyền An Toàn: `Argon2` Password Hashing, Access/Refresh JWT & RBAC): Băm mật khẩu bằng Argon2id, xoay vòng Refresh Token, thu hồi token đăng xuất và phân quyền theo vai 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Middleware, CORS An Toàn, Request-ID Correlation, Nén GZip & Giới Hạn Tốc Độ (Gắn mã `X-Request-ID` xuyên suốt log, cấu hình CORS đúng nguyên tắc và chặn payload quá lớn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `apikey_manager.py` phát hành, xác thực so sánh hằng thời gian (`hmac.compare_digest`) và thu hồi API key
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `apikey_manager.py` phát hành, xác thực so sánh hằng thời gian (`hmac.compare_digest`) và thu hồi API key; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu luồng Authorization Code + PKCE an toàn và quản lý API key băm (prefix + SHA-256) khô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: OAuth2 / OIDC (Đăng Nhập Google/GitHub), API Key & Nhập Môn Passkeys (WebAuthn)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu luồng Authorization Code + PKCE an toàn và quản lý API key băm (prefix + SHA-256) không lưu bản rõ.
- Bài 2: Triển khai & kiểm chứng Module `apikey_manager.py` phát hành, xác thực so sánh hằng thời gian (`hmac.compare_digest`) và thu hồi API key
- Sản phẩm đầu ra kiểm chứng: Module `apikey_manager.py` phát hành, xác thực so sánh hằng thời gian (`hmac.compare_digest`) và thu hồi API key

**Tags:** #k3_web_distributed #day32 #oauth2 #pkce #api_keys #webauthn

---

## Day 33 — Middleware, CORS An Toàn, Request-ID Correlation, Nén GZip & Giới Hạn Tốc Độ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gắn mã `X-Request-ID` xuyên suốt log, cấu hình CORS đúng nguyên tắc và chặn payload quá lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (`FastAPI` & `Pydantic v2`: Xác Thực Dữ Liệu Tốc Độ Rust, Custom Validators & `pydantic-settings`): Tách sạch Schema đầu vào/đầu ra (`Create`/`Update`/`Public`), quản lý biến môi trường `.env` chặt ki; Day 30 (`FastAPI` Chuẩn Kiến Trúc: Router Phân Tách, `Depends` Injection & `lifespan` Quản Lý Pool): Khởi tạo/đóng pool DB/Redis trong `lifespan`, dùng `Annotated[..., Depends(...)]` để dễ thay thế khi; Day 31 (Xác Thực & Phân Quyền An Toàn: `Argon2` Password Hashing, Access/Refresh JWT & RBAC): Băm mật khẩu bằng Argon2id, xoay vòng Refresh Token, thu hồi token đăng xuất và phân quyền theo vai ; Day 32 (OAuth2 / OIDC (Đăng Nhập Google/GitHub), API Key & Nhập Môn Passkeys (WebAuthn)): Hiểu luồng Authorization Code + PKCE an toàn và quản lý API key băm (prefix + SHA-256) không lưu bản
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Upload/Download Tệp Lớn Dạng Luồng (`StreamingResponse`) & Lưu Trữ Đối Tượng `S3`/`MinIO` Presigned URL (Truyền tệp hàng GB không ngốn RAM và cấp Presigned URL cho client tải trực tiếp lên MinIO/S3 giảm tải backend.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ middleware `api_middleware.py` ghi log thời gian xử lý JSON kèm request-id và rate-limit bảo vệ API
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ middleware `api_middleware.py` ghi log thời gian xử lý JSON kèm request-id và rate-limit bảo vệ API; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Gắn mã `X-Request-ID` xuyên suốt log, cấu hình CORS đúng nguyên tắc và chặn payload quá lớ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Middleware, CORS An Toàn, Request-ID Correlation, Nén GZip & Giới Hạn Tốc Độ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn mã `X-Request-ID` xuyên suốt log, cấu hình CORS đúng nguyên tắc và chặn payload quá lớn.
- Bài 2: Triển khai & kiểm chứng Bộ middleware `api_middleware.py` ghi log thời gian xử lý JSON kèm request-id và rate-limit bảo vệ API
- Sản phẩm đầu ra kiểm chứng: Bộ middleware `api_middleware.py` ghi log thời gian xử lý JSON kèm request-id và rate-limit bảo vệ API

**Tags:** #k3_web_distributed #day33 #middleware #cors #correlation_id

---

## Day 34 — Upload/Download Tệp Lớn Dạng Luồng (`StreamingResponse`) & Lưu Trữ Đối Tượng `S3`/`MinIO` Presigned URL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Truyền tệp hàng GB không ngốn RAM và cấp Presigned URL cho client tải trực tiếp lên MinIO/S3 giảm tải backend.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (`FastAPI` Chuẩn Kiến Trúc: Router Phân Tách, `Depends` Injection & `lifespan` Quản Lý Pool): Khởi tạo/đóng pool DB/Redis trong `lifespan`, dùng `Annotated[..., Depends(...)]` để dễ thay thế khi; Day 31 (Xác Thực & Phân Quyền An Toàn: `Argon2` Password Hashing, Access/Refresh JWT & RBAC): Băm mật khẩu bằng Argon2id, xoay vòng Refresh Token, thu hồi token đăng xuất và phân quyền theo vai ; Day 32 (OAuth2 / OIDC (Đăng Nhập Google/GitHub), API Key & Nhập Môn Passkeys (WebAuthn)): Hiểu luồng Authorization Code + PKCE an toàn và quản lý API key băm (prefix + SHA-256) không lưu bản; Day 33 (Middleware, CORS An Toàn, Request-ID Correlation, Nén GZip & Giới Hạn Tốc Độ): Gắn mã `X-Request-ID` xuyên suốt log, cấu hình CORS đúng nguyên tắc và chặn payload quá lớn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Đẩy Dữ Liệu Một Chiều Thời Gian Thực Với `Server-Sent Events (SSE)` & Tích Hợp Luồng AI Token (Hiểu ưu thế của SSE qua HTTP chuẩn (tự reconnect, `Last-Event-ID`) cho tiến trình dài và phát chữ LLM từng token.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `s3_presigned_service.py` cấp liên kết upload/download có chữ ký hết hạn sau 5 phút kèm giới hạn dung lượng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `s3_presigned_service.py` cấp liên kết upload/download có chữ ký hết hạn sau 5 phút kèm giới hạn dung lượng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Truyền tệp hàng GB không ngốn RAM và cấp Presigned URL cho client tải trực tiếp lên MinIO/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Upload/Download Tệp Lớn Dạng Luồng (`StreamingResponse`) & Lưu Trữ Đối Tượng `S3`/`MinIO` Presigned URL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền tệp hàng GB không ngốn RAM và cấp Presigned URL cho client tải trực tiếp lên MinIO/S3 giảm tải backend.
- Bài 2: Triển khai & kiểm chứng Module `s3_presigned_service.py` cấp liên kết upload/download có chữ ký hết hạn sau 5 phút kèm giới hạn dung lượng
- Sản phẩm đầu ra kiểm chứng: Module `s3_presigned_service.py` cấp liên kết upload/download có chữ ký hết hạn sau 5 phút kèm giới hạn dung lượng

**Tags:** #k3_web_distributed #day34 #streaming #s3_minio #presigned_url

---

## Day 35 — Đẩy Dữ Liệu Một Chiều Thời Gian Thực Với `Server-Sent Events (SSE)` & Tích Hợp Luồng AI Token
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu ưu thế của SSE qua HTTP chuẩn (tự reconnect, `Last-Event-ID`) cho tiến trình dài và phát chữ LLM từng token.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Xác Thực & Phân Quyền An Toàn: `Argon2` Password Hashing, Access/Refresh JWT & RBAC): Băm mật khẩu bằng Argon2id, xoay vòng Refresh Token, thu hồi token đăng xuất và phân quyền theo vai ; Day 32 (OAuth2 / OIDC (Đăng Nhập Google/GitHub), API Key & Nhập Môn Passkeys (WebAuthn)): Hiểu luồng Authorization Code + PKCE an toàn và quản lý API key băm (prefix + SHA-256) không lưu bản; Day 33 (Middleware, CORS An Toàn, Request-ID Correlation, Nén GZip & Giới Hạn Tốc Độ): Gắn mã `X-Request-ID` xuyên suốt log, cấu hình CORS đúng nguyên tắc và chặn payload quá lớn.; Day 34 (Upload/Download Tệp Lớn Dạng Luồng (`StreamingResponse`) & Lưu Trữ Đối Tượng `S3`/`MinIO` Presigned URL): Truyền tệp hàng GB không ngốn RAM và cấp Presigned URL cho client tải trực tiếp lên MinIO/S3 giảm tả
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Giao Tiếp Hai Chiều Thời Gian Thực Với `WebSocket` & Pub/Sub Đa Worker (Quản lý vòng đời kết nối WebSocket, heartbeat phát hiện mất mạng và đồng bộ phòng chat qua Redis Pub/Sub.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Endpoint `sse_progress_stream.py` đẩy tiến độ tác vụ và luồng văn bản từng mảnh kèm xử lý ngắt kết nối client sạch
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Endpoint `sse_progress_stream.py` đẩy tiến độ tác vụ và luồng văn bản từng mảnh kèm xử lý ngắt kết nối client sạch; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu ưu thế của SSE qua HTTP chuẩn (tự reconnect, `Last-Event-ID`) cho tiến trình dài và p
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đẩy Dữ Liệu Một Chiều Thời Gian Thực Với `Server-Sent Events (SSE)` & Tích Hợp Luồng AI Token
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu ưu thế của SSE qua HTTP chuẩn (tự reconnect, `Last-Event-ID`) cho tiến trình dài và phát chữ LLM từng token.
- Bài 2: Triển khai & kiểm chứng Endpoint `sse_progress_stream.py` đẩy tiến độ tác vụ và luồng văn bản từng mảnh kèm xử lý ngắt kết nối client sạch
- Sản phẩm đầu ra kiểm chứng: Endpoint `sse_progress_stream.py` đẩy tiến độ tác vụ và luồng văn bản từng mảnh kèm xử lý ngắt kết nối client sạch

**Tags:** #k3_web_distributed #day35 #sse #server_sent_events #ai_streaming

---

## Day 36 — Giao Tiếp Hai Chiều Thời Gian Thực Với `WebSocket` & Pub/Sub Đa Worker
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quản lý vòng đời kết nối WebSocket, heartbeat phát hiện mất mạng và đồng bộ phòng chat qua Redis Pub/Sub.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 32 (OAuth2 / OIDC (Đăng Nhập Google/GitHub), API Key & Nhập Môn Passkeys (WebAuthn)): Hiểu luồng Authorization Code + PKCE an toàn và quản lý API key băm (prefix + SHA-256) không lưu bản; Day 33 (Middleware, CORS An Toàn, Request-ID Correlation, Nén GZip & Giới Hạn Tốc Độ): Gắn mã `X-Request-ID` xuyên suốt log, cấu hình CORS đúng nguyên tắc và chặn payload quá lớn.; Day 34 (Upload/Download Tệp Lớn Dạng Luồng (`StreamingResponse`) & Lưu Trữ Đối Tượng `S3`/`MinIO` Presigned URL): Truyền tệp hàng GB không ngốn RAM và cấp Presigned URL cho client tải trực tiếp lên MinIO/S3 giảm tả; Day 35 (Đẩy Dữ Liệu Một Chiều Thời Gian Thực Với `Server-Sent Events (SSE)` & Tích Hợp Luồng AI Token): Hiểu ưu thế của SSE qua HTTP chuẩn (tự reconnect, `Last-Event-ID`) cho tiến trình dài và phát chữ LL
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Kiến Trúc `Multi-Tenant SaaS` (Row-Level Security, Tenant Context & Quota Theo Tổ Chức) (Cô lập tuyệt đối dữ liệu giữa các công ty khách hàng trên cùng 1 hệ thống bằng `contextvars` và bộ lọc truy vấn bắt buộc)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `ws_collab_hub.py` hỗ trợ nhiều phòng chat + trạng thái online/typing có test WebSocket tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `ws_collab_hub.py` hỗ trợ nhiều phòng chat + trạng thái online/typing có test WebSocket tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quản lý vòng đời kết nối WebSocket, heartbeat phát hiện mất mạng và đồng bộ phòng chat qua
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Tiếp Hai Chiều Thời Gian Thực Với `WebSocket` & Pub/Sub Đa Worker
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý vòng đời kết nối WebSocket, heartbeat phát hiện mất mạng và đồng bộ phòng chat qua Redis Pub/Sub.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `ws_collab_hub.py` hỗ trợ nhiều phòng chat + trạng thái online/typing có test WebSocket tự động
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `ws_collab_hub.py` hỗ trợ nhiều phòng chat + trạng thái online/typing có test WebSocket tự động

**Tags:** #k3_web_distributed #day36 #websockets #realtime #broadcast

---

## Day 37 — Kiến Trúc `Multi-Tenant SaaS` (Row-Level Security, Tenant Context & Quota Theo Tổ Chức)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cô lập tuyệt đối dữ liệu giữa các công ty khách hàng trên cùng 1 hệ thống bằng `contextvars` và bộ lọc truy vấn bắt buộc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Middleware, CORS An Toàn, Request-ID Correlation, Nén GZip & Giới Hạn Tốc Độ): Gắn mã `X-Request-ID` xuyên suốt log, cấu hình CORS đúng nguyên tắc và chặn payload quá lớn.; Day 34 (Upload/Download Tệp Lớn Dạng Luồng (`StreamingResponse`) & Lưu Trữ Đối Tượng `S3`/`MinIO` Presigned URL): Truyền tệp hàng GB không ngốn RAM và cấp Presigned URL cho client tải trực tiếp lên MinIO/S3 giảm tả; Day 35 (Đẩy Dữ Liệu Một Chiều Thời Gian Thực Với `Server-Sent Events (SSE)` & Tích Hợp Luồng AI Token): Hiểu ưu thế của SSE qua HTTP chuẩn (tự reconnect, `Last-Event-ID`) cho tiến trình dài và phát chữ LL; Day 36 (Giao Tiếp Hai Chiều Thời Gian Thực Với `WebSocket` & Pub/Sub Đa Worker): Quản lý vòng đời kết nối WebSocket, heartbeat phát hiện mất mạng và đồng bộ phòng chat qua Redis Pub
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: So Sánh `FastAPI` vs `Litestar` & Tầng Máy Chủ `ASGI` (`Uvicorn`, Granian Rust) (Hiểu giao thức ASGI 3.0 từ gốc và cách chọn số worker Uvicorn/Granian tối ưu theo nhân CPU.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `tenant_isolation.py` kèm bộ test khẳng định Tenant A không bao giờ đọc được bản ghi của Tenant B
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `tenant_isolation.py` kèm bộ test khẳng định Tenant A không bao giờ đọc được bản ghi của Tenant B; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cô lập tuyệt đối dữ liệu giữa các công ty khách hàng trên cùng 1 hệ thống bằng `contextvar
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `Multi-Tenant SaaS` (Row-Level Security, Tenant Context & Quota Theo Tổ Chức)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cô lập tuyệt đối dữ liệu giữa các công ty khách hàng trên cùng 1 hệ thống bằng `contextvars` và bộ lọc truy vấn bắt buộc.
- Bài 2: Triển khai & kiểm chứng Module `tenant_isolation.py` kèm bộ test khẳng định Tenant A không bao giờ đọc được bản ghi của Tenant B
- Sản phẩm đầu ra kiểm chứng: Module `tenant_isolation.py` kèm bộ test khẳng định Tenant A không bao giờ đọc được bản ghi của Tenant B

**Tags:** #k3_web_distributed #day37 #multi_tenant #saas #contextvars

---

## Day 38 — So Sánh `FastAPI` vs `Litestar` & Tầng Máy Chủ `ASGI` (`Uvicorn`, Granian Rust)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu giao thức ASGI 3.0 từ gốc và cách chọn số worker Uvicorn/Granian tối ưu theo nhân CPU.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (Upload/Download Tệp Lớn Dạng Luồng (`StreamingResponse`) & Lưu Trữ Đối Tượng `S3`/`MinIO` Presigned URL): Truyền tệp hàng GB không ngốn RAM và cấp Presigned URL cho client tải trực tiếp lên MinIO/S3 giảm tả; Day 35 (Đẩy Dữ Liệu Một Chiều Thời Gian Thực Với `Server-Sent Events (SSE)` & Tích Hợp Luồng AI Token): Hiểu ưu thế của SSE qua HTTP chuẩn (tự reconnect, `Last-Event-ID`) cho tiến trình dài và phát chữ LL; Day 36 (Giao Tiếp Hai Chiều Thời Gian Thực Với `WebSocket` & Pub/Sub Đa Worker): Quản lý vòng đời kết nối WebSocket, heartbeat phát hiện mất mạng và đồng bộ phòng chat qua Redis Pub; Day 37 (Kiến Trúc `Multi-Tenant SaaS` (Row-Level Security, Tenant Context & Quota Theo Tổ Chức)): Cô lập tuyệt đối dữ liệu giữa các công ty khách hàng trên cùng 1 hệ thống bằng `contextvars` và bộ l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Kiểm Thử Toàn Diện API Với `pytest-asyncio`, `httpx.ASGITransport` & Override Dependencies (Chạy test API siêu tốc trong bộ nhớ không cần bật cổng mạng thật, cô lập giao dịch DB bằng rollback sau mỗi test.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mini-app ASGI thuần 30 dòng + ứng dụng mẫu `Litestar` so sánh cấu trúc DI và tốc độ phản hồi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mini-app ASGI thuần 30 dòng + ứng dụng mẫu `Litestar` so sánh cấu trúc DI và tốc độ phản hồi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu giao thức ASGI 3.0 từ gốc và cách chọn số worker Uvicorn/Granian tối ưu theo nhân CPU
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: So Sánh `FastAPI` vs `Litestar` & Tầng Máy Chủ `ASGI` (`Uvicorn`, Granian Rust)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu giao thức ASGI 3.0 từ gốc và cách chọn số worker Uvicorn/Granian tối ưu theo nhân CPU.
- Bài 2: Triển khai & kiểm chứng Mini-app ASGI thuần 30 dòng + ứng dụng mẫu `Litestar` so sánh cấu trúc DI và tốc độ phản hồi
- Sản phẩm đầu ra kiểm chứng: Mini-app ASGI thuần 30 dòng + ứng dụng mẫu `Litestar` so sánh cấu trúc DI và tốc độ phản hồi

**Tags:** #k3_web_distributed #day38 #litestar #asgi #uvicorn #granian

---

## Day 39 — Kiểm Thử Toàn Diện API Với `pytest-asyncio`, `httpx.ASGITransport` & Override Dependencies
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy test API siêu tốc trong bộ nhớ không cần bật cổng mạng thật, cô lập giao dịch DB bằng rollback sau mỗi test.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Đẩy Dữ Liệu Một Chiều Thời Gian Thực Với `Server-Sent Events (SSE)` & Tích Hợp Luồng AI Token): Hiểu ưu thế của SSE qua HTTP chuẩn (tự reconnect, `Last-Event-ID`) cho tiến trình dài và phát chữ LL; Day 36 (Giao Tiếp Hai Chiều Thời Gian Thực Với `WebSocket` & Pub/Sub Đa Worker): Quản lý vòng đời kết nối WebSocket, heartbeat phát hiện mất mạng và đồng bộ phòng chat qua Redis Pub; Day 37 (Kiến Trúc `Multi-Tenant SaaS` (Row-Level Security, Tenant Context & Quota Theo Tổ Chức)): Cô lập tuyệt đối dữ liệu giữa các công ty khách hàng trên cùng 1 hệ thống bằng `contextvars` và bộ l; Day 38 (So Sánh `FastAPI` vs `Litestar` & Tầng Máy Chủ `ASGI` (`Uvicorn`, Granian Rust)): Hiểu giao thức ASGI 3.0 từ gốc và cách chọn số worker Uvicorn/Granian tối ưu theo nhân CPU.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test `test_api_e2e.py` gồm 15 kịch bản Auth + CRUD + phân quyền + lỗi biên chạy xong trong < 2 giây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test `test_api_e2e.py` gồm 15 kịch bản Auth + CRUD + phân quyền + lỗi biên chạy xong trong < 2 giây; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy test API siêu tốc trong bộ nhớ không cần bật cổng mạng thật, cô lập giao dịch DB bằng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Thử Toàn Diện API Với `pytest-asyncio`, `httpx.ASGITransport` & Override Dependencies
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy test API siêu tốc trong bộ nhớ không cần bật cổng mạng thật, cô lập giao dịch DB bằng rollback sau mỗi test.
- Bài 2: Triển khai & kiểm chứng Bộ test `test_api_e2e.py` gồm 15 kịch bản Auth + CRUD + phân quyền + lỗi biên chạy xong trong < 2 giây
- Sản phẩm đầu ra kiểm chứng: Bộ test `test_api_e2e.py` gồm 15 kịch bản Auth + CRUD + phân quyền + lỗi biên chạy xong trong < 2 giây

**Tags:** #k3_web_distributed #day39 #api_testing #asgi_transport #pytest_asyncio

---

## Day 40 — API `GraphQL` Chuẩn Type Hints Với `Strawberry` + DataLoader Chống N+1
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: GraphQL (`Strawberry`) & gRPC (`Protobuf`) Cho Microservices | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Định nghĩa Query/Mutation/Subscription bằng dataclass Python và gom truy vấn lồng nhau bằng `DataLoader`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: `gRPC` & Protocol Buffers (`protobuf`): Định Nghĩa `.proto`, Unary & Bidirectional Streaming (So sánh JSON/REST vs nhị phân Protobuf tốc độ cao và sinh code client/server Python tự động.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Endpoint `/graphql` tích hợp vào FastAPI cho phép truy vấn cây Khóa học → Chương → Bài học không bị N+1
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Endpoint `/graphql` tích hợp vào FastAPI cho phép truy vấn cây Khóa học → Chương → Bài học không bị N+1; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Định nghĩa Query/Mutation/Subscription bằng dataclass Python và gom truy vấn lồng nhau bằn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: API `GraphQL` Chuẩn Type Hints Với `Strawberry` + DataLoader Chống N+1
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Định nghĩa Query/Mutation/Subscription bằng dataclass Python và gom truy vấn lồng nhau bằng `DataLoader`.
- Bài 2: Triển khai & kiểm chứng Endpoint `/graphql` tích hợp vào FastAPI cho phép truy vấn cây Khóa học → Chương → Bài học không bị N+1
- Sản phẩm đầu ra kiểm chứng: Endpoint `/graphql` tích hợp vào FastAPI cho phép truy vấn cây Khóa học → Chương → Bài học không bị N+1

**Tags:** #k3_web_distributed #day40 #graphql #strawberry #dataloader

---

## Day 41 — `gRPC` & Protocol Buffers (`protobuf`): Định Nghĩa `.proto`, Unary & Bidirectional Streaming
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: GraphQL (`Strawberry`) & gRPC (`Protobuf`) Cho Microservices | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh JSON/REST vs nhị phân Protobuf tốc độ cao và sinh code client/server Python tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (API `GraphQL` Chuẩn Type Hints Với `Strawberry` + DataLoader Chống N+1): Định nghĩa Query/Mutation/Subscription bằng dataclass Python và gom truy vấn lồng nhau bằng `DataLoa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Thiết Kế Hệ Thống `Webhooks` Tin Cậy: Chữ Ký `HMAC-SHA256`, Chống Replay & Retry Hàng Đợi (Ký payload gửi đi kèm timestamp, xác minh phía nhận và xử lý gửi lại khi đối tác tạm ngưng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cặp dịch vụ `grpc_compute_svc/` (server + async client) truyền luồng dữ liệu nhị phân nhanh gấp 4× JSON
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cặp dịch vụ `grpc_compute_svc/` (server + async client) truyền luồng dữ liệu nhị phân nhanh gấp 4× JSON; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh JSON/REST vs nhị phân Protobuf tốc độ cao và sinh code client/server Python tự độn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `gRPC` & Protocol Buffers (`protobuf`): Định Nghĩa `.proto`, Unary & Bidirectional Streaming
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh JSON/REST vs nhị phân Protobuf tốc độ cao và sinh code client/server Python tự động.
- Bài 2: Triển khai & kiểm chứng Cặp dịch vụ `grpc_compute_svc/` (server + async client) truyền luồng dữ liệu nhị phân nhanh gấp 4× JSON
- Sản phẩm đầu ra kiểm chứng: Cặp dịch vụ `grpc_compute_svc/` (server + async client) truyền luồng dữ liệu nhị phân nhanh gấp 4× JSON

**Tags:** #k3_web_distributed #day41 #grpc #protobuf #rpc

---

## Day 42 — Thiết Kế Hệ Thống `Webhooks` Tin Cậy: Chữ Ký `HMAC-SHA256`, Chống Replay & Retry Hàng Đợi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: GraphQL (`Strawberry`) & gRPC (`Protobuf`) Cho Microservices | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ký payload gửi đi kèm timestamp, xác minh phía nhận và xử lý gửi lại khi đối tác tạm ngưng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (API `GraphQL` Chuẩn Type Hints Với `Strawberry` + DataLoader Chống N+1): Định nghĩa Query/Mutation/Subscription bằng dataclass Python và gom truy vấn lồng nhau bằng `DataLoa; Day 41 (`gRPC` & Protocol Buffers (`protobuf`): Định Nghĩa `.proto`, Unary & Bidirectional Streaming): So sánh JSON/REST vs nhị phân Protobuf tốc độ cao và sinh code client/server Python tự động.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Ôn Tập Tích Lũy Chương 3: Kiến Trúc API Đa Giao Thức (REST + WS + GraphQL + gRPC) (Tổng hợp FastAPI, bảo mật JWT/OAuth2, SSE/WebSocket, GraphQL và gRPC qua 15 bài toán tình huống kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `webhook_dispatcher.py` gửi/xác minh chữ ký HMAC-SHA256 chống replay trong cửa sổ 5 phút
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `webhook_dispatcher.py` gửi/xác minh chữ ký HMAC-SHA256 chống replay trong cửa sổ 5 phút; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ký payload gửi đi kèm timestamp, xác minh phía nhận và xử lý gửi lại khi đối tác tạm ngưng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thiết Kế Hệ Thống `Webhooks` Tin Cậy: Chữ Ký `HMAC-SHA256`, Chống Replay & Retry Hàng Đợi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ký payload gửi đi kèm timestamp, xác minh phía nhận và xử lý gửi lại khi đối tác tạm ngưng.
- Bài 2: Triển khai & kiểm chứng Module `webhook_dispatcher.py` gửi/xác minh chữ ký HMAC-SHA256 chống replay trong cửa sổ 5 phút
- Sản phẩm đầu ra kiểm chứng: Module `webhook_dispatcher.py` gửi/xác minh chữ ký HMAC-SHA256 chống replay trong cửa sổ 5 phút

**Tags:** #k3_web_distributed #day42 #webhooks #hmac #replay_protection

---

## Day 43 — Ôn Tập Tích Lũy Chương 3: Kiến Trúc API Đa Giao Thức (REST + WS + GraphQL + gRPC)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) | Unit: GraphQL (`Strawberry`) & gRPC (`Protobuf`) Cho Microservices | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp FastAPI, bảo mật JWT/OAuth2, SSE/WebSocket, GraphQL và gRPC qua 15 bài toán tình huống kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (API `GraphQL` Chuẩn Type Hints Với `Strawberry` + DataLoader Chống N+1): Định nghĩa Query/Mutation/Subscription bằng dataclass Python và gom truy vấn lồng nhau bằng `DataLoa; Day 41 (`gRPC` & Protocol Buffers (`protobuf`): Định Nghĩa `.proto`, Unary & Bidirectional Streaming): So sánh JSON/REST vs nhị phân Protobuf tốc độ cao và sinh code client/server Python tự động.; Day 42 (Thiết Kế Hệ Thống `Webhooks` Tin Cậy: Chữ Ký `HMAC-SHA256`, Chống Replay & Retry Hàng Đợi): Ký payload gửi đi kèm timestamp, xác minh phía nhận và xử lý gửi lại khi đối tác tạm ngưng.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hoàn thiện bộ API cốt lõi đa giao thức có tài liệu OpenAPI đầy đủ và pass 100% test tích hợp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hoàn thiện bộ API cốt lõi đa giao thức có tài liệu OpenAPI đầy đủ và pass 100% test tích hợp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp FastAPI, bảo mật JWT/OAuth2, SSE/WebSocket, GraphQL và gRPC qua 15 bài toán tình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiến Trúc API Đa Giao Thức (REST + WS + GraphQL + gRPC)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp FastAPI, bảo mật JWT/OAuth2, SSE/WebSocket, GraphQL và gRPC qua 15 bài toán tình huống kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Hoàn thiện bộ API cốt lõi đa giao thức có tài liệu OpenAPI đầy đủ và pass 100% test tích hợp
- Sản phẩm đầu ra kiểm chứng: Hoàn thiện bộ API cốt lõi đa giao thức có tài liệu OpenAPI đầy đủ và pass 100% test tích hợp

**Tags:** #k3_web_distributed #day43 #review #fastapi #api_architecture

---

# Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp

## Day 44 — Kiến Trúc `Django` MTV, Tổ Chức Multi-App & Cấu Hình Đa Môi Trường (Dev/Prod)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django ORM, Admin Tùy Biến, Auth & Views | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cấu trúc dự án Django sạch, tách `settings/base.py`, `dev.py`, `prod.py` và bảo vệ `SECRET_KEY`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Django ORM Chuyên Sâu: `Q`/`F` Objects, `annotate`, `Subquery`, select_related & prefetch_related (Viết truy vấn báo cáo phức tạp ngay ở tầng DB không lặp Python và tránh race condition bằng `F()`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khởi tạo dự án `lms_portal` gồm 3 app (`accounts`, `courses`, `billing`) chạy sạch cấu hình tách môi trường
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Khởi tạo dự án `lms_portal` gồm 3 app (`accounts`, `courses`, `billing`) chạy sạch cấu hình tách môi trường; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cấu trúc dự án Django sạch, tách `settings/base.py`, `dev.py`, `prod.py` và bảo vệ `SECRET
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `Django` MTV, Tổ Chức Multi-App & Cấu Hình Đa Môi Trường (Dev/Prod)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu trúc dự án Django sạch, tách `settings/base.py`, `dev.py`, `prod.py` và bảo vệ `SECRET_KEY`.
- Bài 2: Triển khai & kiểm chứng Khởi tạo dự án `lms_portal` gồm 3 app (`accounts`, `courses`, `billing`) chạy sạch cấu hình tách môi trường
- Sản phẩm đầu ra kiểm chứng: Khởi tạo dự án `lms_portal` gồm 3 app (`accounts`, `courses`, `billing`) chạy sạch cấu hình tách môi trường

**Tags:** #k3_web_distributed #day44 #django #mtv #project_layout

---

## Day 45 — Django ORM Chuyên Sâu: `Q`/`F` Objects, `annotate`, `Subquery`, select_related & prefetch_related
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django ORM, Admin Tùy Biến, Auth & Views | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết truy vấn báo cáo phức tạp ngay ở tầng DB không lặp Python và tránh race condition bằng `F()`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Kiến Trúc `Django` MTV, Tổ Chức Multi-App & Cấu Hình Đa Môi Trường (Dev/Prod)): Cấu trúc dự án Django sạch, tách `settings/base.py`, `dev.py`, `prod.py` và bảo vệ `SECRET_KEY`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Tùy Biến `AbstractUser` (Đăng Nhập Email), Permissions, Groups & Bảo Mật CSRF/XSS (Thiết lập Custom User ngay từ migration đầu tiên và tận dụng cơ chế chống CSRF/Clickjacking sẵn có.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `courses/selectors.py` tính bảng xếp hạng khóa học và tỷ lệ hoàn thành bằng 1 câu ORM tối ưu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `courses/selectors.py` tính bảng xếp hạng khóa học và tỷ lệ hoàn thành bằng 1 câu ORM tối ưu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết truy vấn báo cáo phức tạp ngay ở tầng DB không lặp Python và tránh race condition bằn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Django ORM Chuyên Sâu: `Q`/`F` Objects, `annotate`, `Subquery`, select_related & prefetch_related
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết truy vấn báo cáo phức tạp ngay ở tầng DB không lặp Python và tránh race condition bằng `F()`.
- Bài 2: Triển khai & kiểm chứng Module `courses/selectors.py` tính bảng xếp hạng khóa học và tỷ lệ hoàn thành bằng 1 câu ORM tối ưu
- Sản phẩm đầu ra kiểm chứng: Module `courses/selectors.py` tính bảng xếp hạng khóa học và tỷ lệ hoàn thành bằng 1 câu ORM tối ưu

**Tags:** #k3_web_distributed #day45 #django_orm #q_f_objects #prefetch_related

---

## Day 46 — Tùy Biến `AbstractUser` (Đăng Nhập Email), Permissions, Groups & Bảo Mật CSRF/XSS
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django ORM, Admin Tùy Biến, Auth & Views | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết lập Custom User ngay từ migration đầu tiên và tận dụng cơ chế chống CSRF/Clickjacking sẵn có.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Kiến Trúc `Django` MTV, Tổ Chức Multi-App & Cấu Hình Đa Môi Trường (Dev/Prod)): Cấu trúc dự án Django sạch, tách `settings/base.py`, `dev.py`, `prod.py` và bảo vệ `SECRET_KEY`.; Day 45 (Django ORM Chuyên Sâu: `Q`/`F` Objects, `annotate`, `Subquery`, select_related & prefetch_related): Viết truy vấn báo cáo phức tạp ngay ở tầng DB không lặp Python và tránh race condition bằng `F()`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Biến `Django Admin` Thành Hệ Quản Trị Doanh Nghiệp: Inlines, Actions, Filters & Tối Ưu Query (Tùy biến giao diện quản trị nội bộ siêu tốc với batch actions, xuất CSV và tránh chậm Admin do N+1.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** App `accounts/` hoàn chỉnh đăng nhập email, phân quyền Giảng viên/Học viên và test bảo mật CSRF
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: App `accounts/` hoàn chỉnh đăng nhập email, phân quyền Giảng viên/Học viên và test bảo mật CSRF; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết lập Custom User ngay từ migration đầu tiên và tận dụng cơ chế chống CSRF/Clickjackin
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tùy Biến `AbstractUser` (Đăng Nhập Email), Permissions, Groups & Bảo Mật CSRF/XSS
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập Custom User ngay từ migration đầu tiên và tận dụng cơ chế chống CSRF/Clickjacking sẵn có.
- Bài 2: Triển khai & kiểm chứng App `accounts/` hoàn chỉnh đăng nhập email, phân quyền Giảng viên/Học viên và test bảo mật CSRF
- Sản phẩm đầu ra kiểm chứng: App `accounts/` hoàn chỉnh đăng nhập email, phân quyền Giảng viên/Học viên và test bảo mật CSRF

**Tags:** #k3_web_distributed #day46 #django_auth #custom_user #csrf

---

## Day 47 — Biến `Django Admin` Thành Hệ Quản Trị Doanh Nghiệp: Inlines, Actions, Filters & Tối Ưu Query
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django ORM, Admin Tùy Biến, Auth & Views | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tùy biến giao diện quản trị nội bộ siêu tốc với batch actions, xuất CSV và tránh chậm Admin do N+1.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Kiến Trúc `Django` MTV, Tổ Chức Multi-App & Cấu Hình Đa Môi Trường (Dev/Prod)): Cấu trúc dự án Django sạch, tách `settings/base.py`, `dev.py`, `prod.py` và bảo vệ `SECRET_KEY`.; Day 45 (Django ORM Chuyên Sâu: `Q`/`F` Objects, `annotate`, `Subquery`, select_related & prefetch_related): Viết truy vấn báo cáo phức tạp ngay ở tầng DB không lặp Python và tránh race condition bằng `F()`.; Day 46 (Tùy Biến `AbstractUser` (Đăng Nhập Email), Permissions, Groups & Bảo Mật CSRF/XSS): Thiết lập Custom User ngay từ migration đầu tiên và tận dụng cơ chế chống CSRF/Clickjacking sẵn có.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Django Forms, `ModelForm`, Formsets, Class-Based Views (CBV) & Signals An Toàn (Tách logic nghiệp vụ vào `services.py` (tránh lạm dụng Signals gây luồng ẩn khó debug) và xác thực form sạch.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tệp `courses/admin.py` quản trị cây Khóa học → Chương inline kèm action duyệt hàng loạt và xuất báo cáo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tệp `courses/admin.py` quản trị cây Khóa học → Chương inline kèm action duyệt hàng loạt và xuất báo cáo; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tùy biến giao diện quản trị nội bộ siêu tốc với batch actions, xuất CSV và tránh chậm Admi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biến `Django Admin` Thành Hệ Quản Trị Doanh Nghiệp: Inlines, Actions, Filters & Tối Ưu Query
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tùy biến giao diện quản trị nội bộ siêu tốc với batch actions, xuất CSV và tránh chậm Admin do N+1.
- Bài 2: Triển khai & kiểm chứng Tệp `courses/admin.py` quản trị cây Khóa học → Chương inline kèm action duyệt hàng loạt và xuất báo cáo
- Sản phẩm đầu ra kiểm chứng: Tệp `courses/admin.py` quản trị cây Khóa học → Chương inline kèm action duyệt hàng loạt và xuất báo cáo

**Tags:** #k3_web_distributed #day47 #django_admin #backoffice #inlines

---

## Day 48 — Django Forms, `ModelForm`, Formsets, Class-Based Views (CBV) & Signals An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django ORM, Admin Tùy Biến, Auth & Views | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách logic nghiệp vụ vào `services.py` (tránh lạm dụng Signals gây luồng ẩn khó debug) và xác thực form sạch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Kiến Trúc `Django` MTV, Tổ Chức Multi-App & Cấu Hình Đa Môi Trường (Dev/Prod)): Cấu trúc dự án Django sạch, tách `settings/base.py`, `dev.py`, `prod.py` và bảo vệ `SECRET_KEY`.; Day 45 (Django ORM Chuyên Sâu: `Q`/`F` Objects, `annotate`, `Subquery`, select_related & prefetch_related): Viết truy vấn báo cáo phức tạp ngay ở tầng DB không lặp Python và tránh race condition bằng `F()`.; Day 46 (Tùy Biến `AbstractUser` (Đăng Nhập Email), Permissions, Groups & Bảo Mật CSRF/XSS): Thiết lập Custom User ngay từ migration đầu tiên và tận dụng cơ chế chống CSRF/Clickjacking sẵn có.; Day 47 (Biến `Django Admin` Thành Hệ Quản Trị Doanh Nghiệp: Inlines, Actions, Filters & Tối Ưu Query): Tùy biến giao diện quản trị nội bộ siêu tốc với batch actions, xuất CSV và tránh chậm Admin do N+1.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cổng nhập liệu `courses/views.py` dùng `ModelForm` + `inlineformset_factory` có kiểm thử giao diện
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cổng nhập liệu `courses/views.py` dùng `ModelForm` + `inlineformset_factory` có kiểm thử giao diện; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách logic nghiệp vụ vào `services.py` (tránh lạm dụng Signals gây luồng ẩn khó debug) và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Django Forms, `ModelForm`, Formsets, Class-Based Views (CBV) & Signals An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách logic nghiệp vụ vào `services.py` (tránh lạm dụng Signals gây luồng ẩn khó debug) và xác thực form sạch.
- Bài 2: Triển khai & kiểm chứng Cổng nhập liệu `courses/views.py` dùng `ModelForm` + `inlineformset_factory` có kiểm thử giao diện
- Sản phẩm đầu ra kiểm chứng: Cổng nhập liệu `courses/views.py` dùng `ModelForm` + `inlineformset_factory` có kiểm thử giao diện

**Tags:** #k3_web_distributed #day48 #django_forms #cbv #service_layer

---

## Day 49 — DRF `Serializer`, `ModelSerializer`, Nested Validation & `ViewSet`/`Router`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django REST Framework (DRF), Channels & Kiểm Thử Django | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách Serializer đọc vs ghi, kiểm tra ràng buộc đa trường và sinh bộ endpoint CRUD chuẩn trong vài chục dòng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: DRF Bảo Mật: SimpleJWT, Object-Level Permissions, Throttling & Tài Liệu `drf-spectacular` (Cài quyền sửa chỉ dành cho tác giả bài viết, giới hạn tần suất theo nhóm người dùng và xuất Swagger UI tự động.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** API `courses/api.py` cung cấp CRUD đầy đủ kèm phân trang, tìm kiếm và lọc động bằng `django-filter`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: API `courses/api.py` cung cấp CRUD đầy đủ kèm phân trang, tìm kiếm và lọc động bằng `django-filter`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách Serializer đọc vs ghi, kiểm tra ràng buộc đa trường và sinh bộ endpoint CRUD chuẩn tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: DRF `Serializer`, `ModelSerializer`, Nested Validation & `ViewSet`/`Router`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách Serializer đọc vs ghi, kiểm tra ràng buộc đa trường và sinh bộ endpoint CRUD chuẩn trong vài chục dòng.
- Bài 2: Triển khai & kiểm chứng API `courses/api.py` cung cấp CRUD đầy đủ kèm phân trang, tìm kiếm và lọc động bằng `django-filter`
- Sản phẩm đầu ra kiểm chứng: API `courses/api.py` cung cấp CRUD đầy đủ kèm phân trang, tìm kiếm và lọc động bằng `django-filter`

**Tags:** #k3_web_distributed #day49 #drf #serializers #viewsets

---

## Day 50 — DRF Bảo Mật: SimpleJWT, Object-Level Permissions, Throttling & Tài Liệu `drf-spectacular`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django REST Framework (DRF), Channels & Kiểm Thử Django | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài quyền sửa chỉ dành cho tác giả bài viết, giới hạn tần suất theo nhóm người dùng và xuất Swagger UI tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (DRF `Serializer`, `ModelSerializer`, Nested Validation & `ViewSet`/`Router`): Tách Serializer đọc vs ghi, kiểm tra ràng buộc đa trường và sinh bộ endpoint CRUD chuẩn trong vài ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: `Django Channels` (ASGI WebSocket) & Chiến Lược Cache Tầng View/Template/Low-Level (Thêm thông báo trực tiếp bằng Channels + Redis layer và vô hiệu hóa cache thông minh khi dữ liệu thay đổi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cấu hình `drf-spectacular` + custom permission `IsAuthorOrReadOnly` pass 10 test phân quyền
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cấu hình `drf-spectacular` + custom permission `IsAuthorOrReadOnly` pass 10 test phân quyền; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài quyền sửa chỉ dành cho tác giả bài viết, giới hạn tần suất theo nhóm người dùng và xuấ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: DRF Bảo Mật: SimpleJWT, Object-Level Permissions, Throttling & Tài Liệu `drf-spectacular`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài quyền sửa chỉ dành cho tác giả bài viết, giới hạn tần suất theo nhóm người dùng và xuất Swagger UI tự động.
- Bài 2: Triển khai & kiểm chứng Cấu hình `drf-spectacular` + custom permission `IsAuthorOrReadOnly` pass 10 test phân quyền
- Sản phẩm đầu ra kiểm chứng: Cấu hình `drf-spectacular` + custom permission `IsAuthorOrReadOnly` pass 10 test phân quyền

**Tags:** #k3_web_distributed #day50 #drf_jwt #throttling #openapi

---

## Day 51 — `Django Channels` (ASGI WebSocket) & Chiến Lược Cache Tầng View/Template/Low-Level
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django REST Framework (DRF), Channels & Kiểm Thử Django | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thêm thông báo trực tiếp bằng Channels + Redis layer và vô hiệu hóa cache thông minh khi dữ liệu thay đổi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (DRF `Serializer`, `ModelSerializer`, Nested Validation & `ViewSet`/`Router`): Tách Serializer đọc vs ghi, kiểm tra ràng buộc đa trường và sinh bộ endpoint CRUD chuẩn trong vài ch; Day 50 (DRF Bảo Mật: SimpleJWT, Object-Level Permissions, Throttling & Tài Liệu `drf-spectacular`): Cài quyền sửa chỉ dành cho tác giả bài viết, giới hạn tần suất theo nhóm người dùng và xuất Swagger 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Kiểm Thử Django Với `pytest-django` + `factory_boy` & Checklist Triển Khai Production (Tạo dữ liệu giả chuẩn bằng `factory_boy`, tối ưu static files với `WhiteNoise` và kiểm tra `manage.py check --deploy`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Consumer `notifications/consumers.py` đẩy thông báo đơn hàng mới theo thời gian thực tới nhóm quản trị
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Consumer `notifications/consumers.py` đẩy thông báo đơn hàng mới theo thời gian thực tới nhóm quản trị; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thêm thông báo trực tiếp bằng Channels + Redis layer và vô hiệu hóa cache thông minh khi d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Django Channels` (ASGI WebSocket) & Chiến Lược Cache Tầng View/Template/Low-Level
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thêm thông báo trực tiếp bằng Channels + Redis layer và vô hiệu hóa cache thông minh khi dữ liệu thay đổi.
- Bài 2: Triển khai & kiểm chứng Consumer `notifications/consumers.py` đẩy thông báo đơn hàng mới theo thời gian thực tới nhóm quản trị
- Sản phẩm đầu ra kiểm chứng: Consumer `notifications/consumers.py` đẩy thông báo đơn hàng mới theo thời gian thực tới nhóm quản trị

**Tags:** #k3_web_distributed #day51 #django_channels #django_cache #asgi

---

## Day 52 — Kiểm Thử Django Với `pytest-django` + `factory_boy` & Checklist Triển Khai Production
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django REST Framework (DRF), Channels & Kiểm Thử Django | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo dữ liệu giả chuẩn bằng `factory_boy`, tối ưu static files với `WhiteNoise` và kiểm tra `manage.py check --deploy`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (DRF `Serializer`, `ModelSerializer`, Nested Validation & `ViewSet`/`Router`): Tách Serializer đọc vs ghi, kiểm tra ràng buộc đa trường và sinh bộ endpoint CRUD chuẩn trong vài ch; Day 50 (DRF Bảo Mật: SimpleJWT, Object-Level Permissions, Throttling & Tài Liệu `drf-spectacular`): Cài quyền sửa chỉ dành cho tác giả bài viết, giới hạn tần suất theo nhóm người dùng và xuất Swagger ; Day 51 (`Django Channels` (ASGI WebSocket) & Chiến Lược Cache Tầng View/Template/Low-Level): Thêm thông báo trực tiếp bằng Channels + Redis layer và vô hiệu hóa cache thông minh khi dữ liệu tha
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Ôn Tập Tích Lũy Chương 4: Khi Nào Chọn Django + DRF vs FastAPI (So sánh toàn diện hệ sinh thái Django vs FastAPI và giải 15 câu hỏi kiến trúc backend kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test `tests/test_lms_api.py` dùng `factory_boy` + checklist hardening production đạt 0 cảnh báo deploy
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test `tests/test_lms_api.py` dùng `factory_boy` + checklist hardening production đạt 0 cảnh báo deploy; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo dữ liệu giả chuẩn bằng `factory_boy`, tối ưu static files với `WhiteNoise` và kiểm tra
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Thử Django Với `pytest-django` + `factory_boy` & Checklist Triển Khai Production
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo dữ liệu giả chuẩn bằng `factory_boy`, tối ưu static files với `WhiteNoise` và kiểm tra `manage.py check --deploy`.
- Bài 2: Triển khai & kiểm chứng Bộ test `tests/test_lms_api.py` dùng `factory_boy` + checklist hardening production đạt 0 cảnh báo deploy
- Sản phẩm đầu ra kiểm chứng: Bộ test `tests/test_lms_api.py` dùng `factory_boy` + checklist hardening production đạt 0 cảnh báo deploy

**Tags:** #k3_web_distributed #day52 #pytest_django #factory_boy #django_deploy

---

## Day 53 — Ôn Tập Tích Lũy Chương 4: Khi Nào Chọn Django + DRF vs FastAPI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp | Unit: Django REST Framework (DRF), Channels & Kiểm Thử Django | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh toàn diện hệ sinh thái Django vs FastAPI và giải 15 câu hỏi kiến trúc backend kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (DRF `Serializer`, `ModelSerializer`, Nested Validation & `ViewSet`/`Router`): Tách Serializer đọc vs ghi, kiểm tra ràng buộc đa trường và sinh bộ endpoint CRUD chuẩn trong vài ch; Day 50 (DRF Bảo Mật: SimpleJWT, Object-Level Permissions, Throttling & Tài Liệu `drf-spectacular`): Cài quyền sửa chỉ dành cho tác giả bài viết, giới hạn tần suất theo nhóm người dùng và xuất Swagger ; Day 51 (`Django Channels` (ASGI WebSocket) & Chiến Lược Cache Tầng View/Template/Low-Level): Thêm thông báo trực tiếp bằng Channels + Redis layer và vô hiệu hóa cache thông minh khi dữ liệu tha; Day 52 (Kiểm Thử Django Với `pytest-django` + `factory_boy` & Checklist Triển Khai Production): Tạo dữ liệu giả chuẩn bằng `factory_boy`, tối ưu static files với `WhiteNoise` và kiểm tra `manage.p
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tài liệu so sánh kỹ thuật + rà soát hiệu năng truy vấn trên dự án `lms_portal`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tài liệu so sánh kỹ thuật + rà soát hiệu năng truy vấn trên dự án `lms_portal`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh toàn diện hệ sinh thái Django vs FastAPI và giải 15 câu hỏi kiến trúc backend kèm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Khi Nào Chọn Django + DRF vs FastAPI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh toàn diện hệ sinh thái Django vs FastAPI và giải 15 câu hỏi kiến trúc backend kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Tài liệu so sánh kỹ thuật + rà soát hiệu năng truy vấn trên dự án `lms_portal`
- Sản phẩm đầu ra kiểm chứng: Tài liệu so sánh kỹ thuật + rà soát hiệu năng truy vấn trên dự án `lms_portal`

**Tags:** #k3_web_distributed #day53 #review #django #drf

---

# Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3

## Day 54 — Hàng Đợi Tác Vụ Nền Với `Celery` / `TaskIQ` — Phần 1/2: Broker, Retry Backoff, Idempotency & Result Backend
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Tác vụ nền & Kiến trúc Hướng Sự Kiện (Celery, Kafka, Event-Driven) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách việc gửi email, xuất báo cáo PDF, xử lý ảnh ra worker riêng; thiết kế tác vụ an toàn khi chạy lại nhiều lần.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Hàng Đợi Nâng Cao — Phần 2/2: Chuỗi Công Việc (`Chain`/`Chord`), Lịch `Beat`, Hàng Đợi Ưu Tiên & Giám Sát `Flower` (Điều phối nhiều tác vụ song song rồi gom tổng hợp (`chord`), tách queue nhanh/chậm để tác vụ nặng không làm nghẽn email )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Worker `tasks/report_worker.py` chạy tác vụ nền có retry lũy tiến, lưu tiến độ và chống chạy trùng bằng khóa idempotency
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Worker `tasks/report_worker.py` chạy tác vụ nền có retry lũy tiến, lưu tiến độ và chống chạy trùng bằng khóa idempotency; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách việc gửi email, xuất báo cáo PDF, xử lý ảnh ra worker riêng; thiết kế tác vụ an toàn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hàng Đợi Tác Vụ Nền Với `Celery` / `TaskIQ` — Phần 1/2: Broker, Retry Backoff, Idempotency & Result Backend
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách việc gửi email, xuất báo cáo PDF, xử lý ảnh ra worker riêng
- Bài 2: thiết kế tác vụ an toàn khi chạy lại nhiều lần.
- Sản phẩm đầu ra kiểm chứng: Worker `tasks/report_worker.py` chạy tác vụ nền có retry lũy tiến, lưu tiến độ và chống chạy trùng bằng khóa idempotency

**Tags:** #k3_web_distributed #day54 #celery #taskiq #background_jobs

---

## Day 55 — Hàng Đợi Nâng Cao — Phần 2/2: Chuỗi Công Việc (`Chain`/`Chord`), Lịch `Beat`, Hàng Đợi Ưu Tiên & Giám Sát `Flower`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Tác vụ nền & Kiến trúc Hướng Sự Kiện (Celery, Kafka, Event-Driven) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Điều phối nhiều tác vụ song song rồi gom tổng hợp (`chord`), tách queue nhanh/chậm để tác vụ nặng không làm nghẽn email OTP.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Hàng Đợi Tác Vụ Nền Với `Celery` / `TaskIQ` — Phần 1/2: Broker, Retry Backoff, Idempotency & Result Backend): Tách việc gửi email, xuất báo cáo PDF, xử lý ảnh ra worker riêng; thiết kế tác vụ an toàn khi chạy l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Luồng Sự Kiện Với `Apache Kafka` & `FastStream` (Producer, Consumer Groups, Partition & DLQ) (Xử lý hàng nghìn sự kiện/giây theo partition, quản lý offset commit và Dead Letter Queue (DLQ).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `tasks/etl_chord_workflow.py` tách 2 hàng đợi ưu tiên (`high`, `bulk`) kèm cấu hình giám sát Flower
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `tasks/etl_chord_workflow.py` tách 2 hàng đợi ưu tiên (`high`, `bulk`) kèm cấu hình giám sát Flower; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Điều phối nhiều tác vụ song song rồi gom tổng hợp (`chord`), tách queue nhanh/chậm để tác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hàng Đợi Nâng Cao — Phần 2/2: Chuỗi Công Việc (`Chain`/`Chord`), Lịch `Beat`, Hàng Đợi Ưu Tiên & Giám Sát `Flower`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Điều phối nhiều tác vụ song song rồi gom tổng hợp (`chord`), tách queue nhanh/chậm để tác vụ nặng không làm nghẽn email OTP.
- Bài 2: Triển khai & kiểm chứng Pipeline `tasks/etl_chord_workflow.py` tách 2 hàng đợi ưu tiên (`high`, `bulk`) kèm cấu hình giám sát Flower
- Sản phẩm đầu ra kiểm chứng: Pipeline `tasks/etl_chord_workflow.py` tách 2 hàng đợi ưu tiên (`high`, `bulk`) kèm cấu hình giám sát Flower

**Tags:** #k3_web_distributed #day55 #celery_chord #celery_beat #priority_queues

---

## Day 56 — Luồng Sự Kiện Với `Apache Kafka` & `FastStream` (Producer, Consumer Groups, Partition & DLQ)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Tác vụ nền & Kiến trúc Hướng Sự Kiện (Celery, Kafka, Event-Driven) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý hàng nghìn sự kiện/giây theo partition, quản lý offset commit và Dead Letter Queue (DLQ).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Hàng Đợi Tác Vụ Nền Với `Celery` / `TaskIQ` — Phần 1/2: Broker, Retry Backoff, Idempotency & Result Backend): Tách việc gửi email, xuất báo cáo PDF, xử lý ảnh ra worker riêng; thiết kế tác vụ an toàn khi chạy l; Day 55 (Hàng Đợi Nâng Cao — Phần 2/2: Chuỗi Công Việc (`Chain`/`Chord`), Lịch `Beat`, Hàng Đợi Ưu Tiên & Giám Sát `Flower`): Điều phối nhiều tác vụ song song rồi gom tổng hợp (`chord`), tách queue nhanh/chậm để tác vụ nặng kh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Kiến Trúc Hướng Sự Kiện: Transactional Outbox, Idempotent Consumer & Saga Pattern (Giải quyết bài toán ghi DB thành công nhưng gửi Kafka bị lỗi bằng bảng Outbox và điều phối giao dịch phân tán.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `event_stream_app.py` dùng `FastStream` xử lý luồng sự kiện đơn hàng có kiểm thử in-memory broker
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `event_stream_app.py` dùng `FastStream` xử lý luồng sự kiện đơn hàng có kiểm thử in-memory broker; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý hàng nghìn sự kiện/giây theo partition, quản lý offset commit và Dead Letter Queue (
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Luồng Sự Kiện Với `Apache Kafka` & `FastStream` (Producer, Consumer Groups, Partition & DLQ)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý hàng nghìn sự kiện/giây theo partition, quản lý offset commit và Dead Letter Queue (DLQ).
- Bài 2: Triển khai & kiểm chứng Dịch vụ `event_stream_app.py` dùng `FastStream` xử lý luồng sự kiện đơn hàng có kiểm thử in-memory broker
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `event_stream_app.py` dùng `FastStream` xử lý luồng sự kiện đơn hàng có kiểm thử in-memory broker

**Tags:** #k3_web_distributed #day56 #kafka #faststream #event_streaming

---

## Day 57 — Kiến Trúc Hướng Sự Kiện: Transactional Outbox, Idempotent Consumer & Saga Pattern
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Tác vụ nền & Kiến trúc Hướng Sự Kiện (Celery, Kafka, Event-Driven) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giải quyết bài toán ghi DB thành công nhưng gửi Kafka bị lỗi bằng bảng Outbox và điều phối giao dịch phân tán.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Hàng Đợi Tác Vụ Nền Với `Celery` / `TaskIQ` — Phần 1/2: Broker, Retry Backoff, Idempotency & Result Backend): Tách việc gửi email, xuất báo cáo PDF, xử lý ảnh ra worker riêng; thiết kế tác vụ an toàn khi chạy l; Day 55 (Hàng Đợi Nâng Cao — Phần 2/2: Chuỗi Công Việc (`Chain`/`Chord`), Lịch `Beat`, Hàng Đợi Ưu Tiên & Giám Sát `Flower`): Điều phối nhiều tác vụ song song rồi gom tổng hợp (`chord`), tách queue nhanh/chậm để tác vụ nặng kh; Day 56 (Luồng Sự Kiện Với `Apache Kafka` & `FastStream` (Producer, Consumer Groups, Partition & DLQ)): Xử lý hàng nghìn sự kiện/giây theo partition, quản lý offset commit và Dead Letter Queue (DLQ).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Hệ Thống Phân Tán Chịu Lỗi: `Circuit Breaker`, `Bulkhead`, `Retry Budget` & `Graceful Shutdown` (Ngăn lỗi dây chuyền (cascading failure) khi dịch vụ đối tác chậm và đóng sạch mọi kết nối đang dở khi nhận tín hiệu `SIG)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `outbox_relay.py` cài bảng Outbox trong SQLite/Postgres + worker đẩy sự kiện đảm bảo gửi ít nhất 1 lần
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `outbox_relay.py` cài bảng Outbox trong SQLite/Postgres + worker đẩy sự kiện đảm bảo gửi ít nhất 1 lần; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giải quyết bài toán ghi DB thành công nhưng gửi Kafka bị lỗi bằng bảng Outbox và điều phối
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Hướng Sự Kiện: Transactional Outbox, Idempotent Consumer & Saga Pattern
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết bài toán ghi DB thành công nhưng gửi Kafka bị lỗi bằng bảng Outbox và điều phối giao dịch phân tán.
- Bài 2: Triển khai & kiểm chứng Module `outbox_relay.py` cài bảng Outbox trong SQLite/Postgres + worker đẩy sự kiện đảm bảo gửi ít nhất 1 lần
- Sản phẩm đầu ra kiểm chứng: Module `outbox_relay.py` cài bảng Outbox trong SQLite/Postgres + worker đẩy sự kiện đảm bảo gửi ít nhất 1 lần

**Tags:** #k3_web_distributed #day57 #outbox_pattern #saga #event_driven

---

## Day 58 — Hệ Thống Phân Tán Chịu Lỗi: `Circuit Breaker`, `Bulkhead`, `Retry Budget` & `Graceful Shutdown`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Tác vụ nền & Kiến trúc Hướng Sự Kiện (Celery, Kafka, Event-Driven) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn lỗi dây chuyền (cascading failure) khi dịch vụ đối tác chậm và đóng sạch mọi kết nối đang dở khi nhận tín hiệu `SIGTERM`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Hàng Đợi Tác Vụ Nền Với `Celery` / `TaskIQ` — Phần 1/2: Broker, Retry Backoff, Idempotency & Result Backend): Tách việc gửi email, xuất báo cáo PDF, xử lý ảnh ra worker riêng; thiết kế tác vụ an toàn khi chạy l; Day 55 (Hàng Đợi Nâng Cao — Phần 2/2: Chuỗi Công Việc (`Chain`/`Chord`), Lịch `Beat`, Hàng Đợi Ưu Tiên & Giám Sát `Flower`): Điều phối nhiều tác vụ song song rồi gom tổng hợp (`chord`), tách queue nhanh/chậm để tác vụ nặng kh; Day 56 (Luồng Sự Kiện Với `Apache Kafka` & `FastStream` (Producer, Consumer Groups, Partition & DLQ)): Xử lý hàng nghìn sự kiện/giây theo partition, quản lý offset commit và Dead Letter Queue (DLQ).; Day 57 (Kiến Trúc Hướng Sự Kiện: Transactional Outbox, Idempotent Consumer & Saga Pattern): Giải quyết bài toán ghi DB thành công nhưng gửi Kafka bị lỗi bằng bảng Outbox và điều phối giao dịch
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `resilience_patterns.py` cài máy trạng thái Circuit Breaker (Closed/Open/Half-Open) kèm kiểm thử mô phỏng sập mạng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `resilience_patterns.py` cài máy trạng thái Circuit Breaker (Closed/Open/Half-Open) kèm kiểm thử mô phỏng sập mạng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn lỗi dây chuyền (cascading failure) khi dịch vụ đối tác chậm và đóng sạch mọi kết nối
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hệ Thống Phân Tán Chịu Lỗi: `Circuit Breaker`, `Bulkhead`, `Retry Budget` & `Graceful Shutdown`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn lỗi dây chuyền (cascading failure) khi dịch vụ đối tác chậm và đóng sạch mọi kết nối đang dở khi nhận tín hiệu `SIGTERM`.
- Bài 2: Triển khai & kiểm chứng Thư viện `resilience_patterns.py` cài máy trạng thái Circuit Breaker (Closed/Open/Half-Open) kèm kiểm thử mô phỏng sập mạng
- Sản phẩm đầu ra kiểm chứng: Thư viện `resilience_patterns.py` cài máy trạng thái Circuit Breaker (Closed/Open/Half-Open) kèm kiểm thử mô phỏng sập mạng

**Tags:** #k3_web_distributed #day58 #circuit_breaker #bulkhead #graceful_shutdown

---

## Day 59 — `Docker` Tối Ưu Cho Python: Multi-Stage Build Với `uv`, Non-Root User & Giảm Size Image 5×
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết `Dockerfile` tận dụng cache layer, chạy bằng user không phải root để tăng bảo mật và kiểm tra healthcheck.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: `Docker Compose` Đa Dịch Vụ & `Nginx`/`Caddy` Reverse Proxy + HTTPS Tự Động (Điều phối App + Postgres + Redis + Worker + Proxy trong 1 lệnh `docker compose up` có phụ thuộc healthcheck.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** `Dockerfile` + `.dockerignore` đóng gói dịch vụ FastAPI nhỏ gọn (< 150MB) chạy sạch không quyền root
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: `Dockerfile` + `.dockerignore` đóng gói dịch vụ FastAPI nhỏ gọn (< 150MB) chạy sạch không quyền root; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết `Dockerfile` tận dụng cache layer, chạy bằng user không phải root để tăng bảo mật và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Docker` Tối Ưu Cho Python: Multi-Stage Build Với `uv`, Non-Root User & Giảm Size Image 5×
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết `Dockerfile` tận dụng cache layer, chạy bằng user không phải root để tăng bảo mật và kiểm tra healthcheck.
- Bài 2: Triển khai & kiểm chứng `Dockerfile` + `.dockerignore` đóng gói dịch vụ FastAPI nhỏ gọn (< 150MB) chạy sạch không quyền root
- Sản phẩm đầu ra kiểm chứng: `Dockerfile` + `.dockerignore` đóng gói dịch vụ FastAPI nhỏ gọn (< 150MB) chạy sạch không quyền root

**Tags:** #k3_web_distributed #day59 #docker #multistage_build #container_security

---

## Day 60 — `Docker Compose` Đa Dịch Vụ & `Nginx`/`Caddy` Reverse Proxy + HTTPS Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Điều phối App + Postgres + Redis + Worker + Proxy trong 1 lệnh `docker compose up` có phụ thuộc healthcheck.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 59 (`Docker` Tối Ưu Cho Python: Multi-Stage Build Với `uv`, Non-Root User & Giảm Size Image 5×): Viết `Dockerfile` tận dụng cache layer, chạy bằng user không phải root để tăng bảo mật và kiểm tra h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: `Kubernetes` Thực Dụng — Phần 1/2: Pod, `Deployment`, `Service`, `ConfigMap`, Secret & Liveness/Readiness Probes (Triển khai rolling update không gián đoạn, tách biệt cấu hình khỏi image và khai báo giới hạn CPU/RAM chuẩn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** File `docker-compose.yml` + `Caddyfile` chạy trọn bộ cụm backend có giới hạn kết nối và nén phản hồi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: File `docker-compose.yml` + `Caddyfile` chạy trọn bộ cụm backend có giới hạn kết nối và nén phản hồi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Điều phối App + Postgres + Redis + Worker + Proxy trong 1 lệnh `docker compose up` có phụ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Docker Compose` Đa Dịch Vụ & `Nginx`/`Caddy` Reverse Proxy + HTTPS Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Điều phối App + Postgres + Redis + Worker + Proxy trong 1 lệnh `docker compose up` có phụ thuộc healthcheck.
- Bài 2: Triển khai & kiểm chứng File `docker-compose.yml` + `Caddyfile` chạy trọn bộ cụm backend có giới hạn kết nối và nén phản hồi
- Sản phẩm đầu ra kiểm chứng: File `docker-compose.yml` + `Caddyfile` chạy trọn bộ cụm backend có giới hạn kết nối và nén phản hồi

**Tags:** #k3_web_distributed #day60 #docker_compose #nginx #caddy #reverse_proxy

---

## Day 61 — `Kubernetes` Thực Dụng — Phần 1/2: Pod, `Deployment`, `Service`, `ConfigMap`, Secret & Liveness/Readiness Probes
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Triển khai rolling update không gián đoạn, tách biệt cấu hình khỏi image và khai báo giới hạn CPU/RAM chuẩn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 59 (`Docker` Tối Ưu Cho Python: Multi-Stage Build Với `uv`, Non-Root User & Giảm Size Image 5×): Viết `Dockerfile` tận dụng cache layer, chạy bằng user không phải root để tăng bảo mật và kiểm tra h; Day 60 (`Docker Compose` Đa Dịch Vụ & `Nginx`/`Caddy` Reverse Proxy + HTTPS Tự Động): Điều phối App + Postgres + Redis + Worker + Proxy trong 1 lệnh `docker compose up` có phụ thuộc heal
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: `Kubernetes` — Phần 2/2: `Ingress`, Tự Mở Rộng `HPA`, `Helm Chart` & Chiến Lược Blue-Green/Canary (Đóng gói ứng dụng đa môi trường bằng Helm values và phát hành phiên bản mới thử 10% lưu lượng trước khi mở 100%.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ manifest `k8s/base/` triển khai ứng dụng FastAPI kèm kiểm tra cú pháp bằng `kubeconform`/YAML schema
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ manifest `k8s/base/` triển khai ứng dụng FastAPI kèm kiểm tra cú pháp bằng `kubeconform`/YAML schema; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Triển khai rolling update không gián đoạn, tách biệt cấu hình khỏi image và khai báo giới
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Kubernetes` Thực Dụng — Phần 1/2: Pod, `Deployment`, `Service`, `ConfigMap`, Secret & Liveness/Readiness Probes
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Triển khai rolling update không gián đoạn, tách biệt cấu hình khỏi image và khai báo giới hạn CPU/RAM chuẩn.
- Bài 2: Triển khai & kiểm chứng Bộ manifest `k8s/base/` triển khai ứng dụng FastAPI kèm kiểm tra cú pháp bằng `kubeconform`/YAML schema
- Sản phẩm đầu ra kiểm chứng: Bộ manifest `k8s/base/` triển khai ứng dụng FastAPI kèm kiểm tra cú pháp bằng `kubeconform`/YAML schema

**Tags:** #k3_web_distributed #day61 #kubernetes #deployments #health_probes

---

## Day 62 — `Kubernetes` — Phần 2/2: `Ingress`, Tự Mở Rộng `HPA`, `Helm Chart` & Chiến Lược Blue-Green/Canary
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đóng gói ứng dụng đa môi trường bằng Helm values và phát hành phiên bản mới thử 10% lưu lượng trước khi mở 100%.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 59 (`Docker` Tối Ưu Cho Python: Multi-Stage Build Với `uv`, Non-Root User & Giảm Size Image 5×): Viết `Dockerfile` tận dụng cache layer, chạy bằng user không phải root để tăng bảo mật và kiểm tra h; Day 60 (`Docker Compose` Đa Dịch Vụ & `Nginx`/`Caddy` Reverse Proxy + HTTPS Tự Động): Điều phối App + Postgres + Redis + Worker + Proxy trong 1 lệnh `docker compose up` có phụ thuộc heal; Day 61 (`Kubernetes` Thực Dụng — Phần 1/2: Pod, `Deployment`, `Service`, `ConfigMap`, Secret & Liveness/Readiness Probes): Triển khai rolling update không gián đoạn, tách biệt cấu hình khỏi image và khai báo giới hạn CPU/RA
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: CI/CD Tự Động Với `GitHub Actions`: Lint → Test → Build Container → Deploy An Toàn (Thiết lập đường ống tự động chặn PR hỏng test/typing, quét lỗ hổng phụ thuộc (`pip-audit`) và gắn thẻ bản phát hành.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói `charts/fastapi-app/` có tham số hóa `values-dev.yaml`/`values-prod.yaml` và quy tắc HPA theo CPU/RAM
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói `charts/fastapi-app/` có tham số hóa `values-dev.yaml`/`values-prod.yaml` và quy tắc HPA theo CPU/RAM; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đóng gói ứng dụng đa môi trường bằng Helm values và phát hành phiên bản mới thử 10% lưu lư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Kubernetes` — Phần 2/2: `Ingress`, Tự Mở Rộng `HPA`, `Helm Chart` & Chiến Lược Blue-Green/Canary
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói ứng dụng đa môi trường bằng Helm values và phát hành phiên bản mới thử 10% lưu lượng trước khi mở 100%.
- Bài 2: Triển khai & kiểm chứng Gói `charts/fastapi-app/` có tham số hóa `values-dev.yaml`/`values-prod.yaml` và quy tắc HPA theo CPU/RAM
- Sản phẩm đầu ra kiểm chứng: Gói `charts/fastapi-app/` có tham số hóa `values-dev.yaml`/`values-prod.yaml` và quy tắc HPA theo CPU/RAM

**Tags:** #k3_web_distributed #day62 #helm #hpa #canary_deploy

---

## Day 63 — CI/CD Tự Động Với `GitHub Actions`: Lint → Test → Build Container → Deploy An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết lập đường ống tự động chặn PR hỏng test/typing, quét lỗ hổng phụ thuộc (`pip-audit`) và gắn thẻ bản phát hành.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 59 (`Docker` Tối Ưu Cho Python: Multi-Stage Build Với `uv`, Non-Root User & Giảm Size Image 5×): Viết `Dockerfile` tận dụng cache layer, chạy bằng user không phải root để tăng bảo mật và kiểm tra h; Day 60 (`Docker Compose` Đa Dịch Vụ & `Nginx`/`Caddy` Reverse Proxy + HTTPS Tự Động): Điều phối App + Postgres + Redis + Worker + Proxy trong 1 lệnh `docker compose up` có phụ thuộc heal; Day 61 (`Kubernetes` Thực Dụng — Phần 1/2: Pod, `Deployment`, `Service`, `ConfigMap`, Secret & Liveness/Readiness Probes): Triển khai rolling update không gián đoạn, tách biệt cấu hình khỏi image và khai báo giới hạn CPU/RA; Day 62 (`Kubernetes` — Phần 2/2: `Ingress`, Tự Mở Rộng `HPA`, `Helm Chart` & Chiến Lược Blue-Green/Canary): Đóng gói ứng dụng đa môi trường bằng Helm values và phát hành phiên bản mới thử 10% lưu lượng trước 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Quan Sát Hệ Thống — Phần 1/2: Nhật Ký Cấu Trúc `structlog` JSON & Chỉ Số `Prometheus` (RED Method) (Đo 3 chỉ số vàng Rate, Errors, Duration (Histogram P95/P99) và gắn ngữ cảnh request-id tự động vào mọi dòng log.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tệp `.github/workflows/ci_cd.yml` hoàn chỉnh chạy `ruff`, `mypy`, `pytest`, `pip-audit` và build Docker
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tệp `.github/workflows/ci_cd.yml` hoàn chỉnh chạy `ruff`, `mypy`, `pytest`, `pip-audit` và build Docker; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết lập đường ống tự động chặn PR hỏng test/typing, quét lỗ hổng phụ thuộc (`pip-audit`)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: CI/CD Tự Động Với `GitHub Actions`: Lint → Test → Build Container → Deploy An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập đường ống tự động chặn PR hỏng test/typing, quét lỗ hổng phụ thuộc (`pip-audit`) và gắn thẻ bản phát hành.
- Bài 2: Triển khai & kiểm chứng Tệp `.github/workflows/ci_cd.yml` hoàn chỉnh chạy `ruff`, `mypy`, `pytest`, `pip-audit` và build Docker
- Sản phẩm đầu ra kiểm chứng: Tệp `.github/workflows/ci_cd.yml` hoàn chỉnh chạy `ruff`, `mypy`, `pytest`, `pip-audit` và build Docker

**Tags:** #k3_web_distributed #day63 #cicd #github_actions #pip_audit

---

## Day 64 — Quan Sát Hệ Thống — Phần 1/2: Nhật Ký Cấu Trúc `structlog` JSON & Chỉ Số `Prometheus` (RED Method)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đo 3 chỉ số vàng Rate, Errors, Duration (Histogram P95/P99) và gắn ngữ cảnh request-id tự động vào mọi dòng log.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 60 (`Docker Compose` Đa Dịch Vụ & `Nginx`/`Caddy` Reverse Proxy + HTTPS Tự Động): Điều phối App + Postgres + Redis + Worker + Proxy trong 1 lệnh `docker compose up` có phụ thuộc heal; Day 61 (`Kubernetes` Thực Dụng — Phần 1/2: Pod, `Deployment`, `Service`, `ConfigMap`, Secret & Liveness/Readiness Probes): Triển khai rolling update không gián đoạn, tách biệt cấu hình khỏi image và khai báo giới hạn CPU/RA; Day 62 (`Kubernetes` — Phần 2/2: `Ingress`, Tự Mở Rộng `HPA`, `Helm Chart` & Chiến Lược Blue-Green/Canary): Đóng gói ứng dụng đa môi trường bằng Helm values và phát hành phiên bản mới thử 10% lưu lượng trước ; Day 63 (CI/CD Tự Động Với `GitHub Actions`: Lint → Test → Build Container → Deploy An Toàn): Thiết lập đường ống tự động chặn PR hỏng test/typing, quét lỗ hổng phụ thuộc (`pip-audit`) và gắn th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 65: Quan Sát Hệ Thống — Phần 2/2: Truy Vết Phân Tán `OpenTelemetry` Xuyên Suốt API → DB → Worker (Nhìn rõ từng span mili-giây đi qua FastAPI, SQLAlchemy, Redis và Celery để chẩn đoán chính xác điểm nghẽn sản xuất.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `metrics_logging.py` xuất endpoint `/metrics` chuẩn Prometheus kèm bộ lọc ẩn thông tin nhạy cảm trong log
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `metrics_logging.py` xuất endpoint `/metrics` chuẩn Prometheus kèm bộ lọc ẩn thông tin nhạy cảm trong log; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đo 3 chỉ số vàng Rate, Errors, Duration (Histogram P95/P99) và gắn ngữ cảnh request-id tự
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quan Sát Hệ Thống — Phần 1/2: Nhật Ký Cấu Trúc `structlog` JSON & Chỉ Số `Prometheus` (RED Method)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo 3 chỉ số vàng Rate, Errors, Duration (Histogram P95/P99) và gắn ngữ cảnh request-id tự động vào mọi dòng log.
- Bài 2: Triển khai & kiểm chứng Module `metrics_logging.py` xuất endpoint `/metrics` chuẩn Prometheus kèm bộ lọc ẩn thông tin nhạy cảm trong log
- Sản phẩm đầu ra kiểm chứng: Module `metrics_logging.py` xuất endpoint `/metrics` chuẩn Prometheus kèm bộ lọc ẩn thông tin nhạy cảm trong log

**Tags:** #k3_web_distributed #day64 #structlog #prometheus #red_metrics

---

## Day 65 — Quan Sát Hệ Thống — Phần 2/2: Truy Vết Phân Tán `OpenTelemetry` Xuyên Suốt API → DB → Worker
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nhìn rõ từng span mili-giây đi qua FastAPI, SQLAlchemy, Redis và Celery để chẩn đoán chính xác điểm nghẽn sản xuất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (`Kubernetes` Thực Dụng — Phần 1/2: Pod, `Deployment`, `Service`, `ConfigMap`, Secret & Liveness/Readiness Probes): Triển khai rolling update không gián đoạn, tách biệt cấu hình khỏi image và khai báo giới hạn CPU/RA; Day 62 (`Kubernetes` — Phần 2/2: `Ingress`, Tự Mở Rộng `HPA`, `Helm Chart` & Chiến Lược Blue-Green/Canary): Đóng gói ứng dụng đa môi trường bằng Helm values và phát hành phiên bản mới thử 10% lưu lượng trước ; Day 63 (CI/CD Tự Động Với `GitHub Actions`: Lint → Test → Build Container → Deploy An Toàn): Thiết lập đường ống tự động chặn PR hỏng test/typing, quét lỗ hổng phụ thuộc (`pip-audit`) và gắn th; Day 64 (Quan Sát Hệ Thống — Phần 1/2: Nhật Ký Cấu Trúc `structlog` JSON & Chỉ Số `Prometheus` (RED Method)): Đo 3 chỉ số vàng Rate, Errors, Duration (Histogram P95/P99) và gắn ngữ cảnh request-id tự động vào m
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 66: Kiểm Thử Chịu Tải Với `Locust` & Phân Tích Độ Trễ P95/P99 (Mô phỏng hàng trăm người dùng đồng thời, tìm điểm gãy (bottleneck) của DB pool/worker và tối ưu thông lượng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `telemetry_setup.py` xuất OpenTelemetry trace sang console/Jaeger cục bộ xuyên suốt các dịch vụ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `telemetry_setup.py` xuất OpenTelemetry trace sang console/Jaeger cục bộ xuyên suốt các dịch vụ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nhìn rõ từng span mili-giây đi qua FastAPI, SQLAlchemy, Redis và Celery để chẩn đoán chính
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Quan Sát Hệ Thống — Phần 2/2: Truy Vết Phân Tán `OpenTelemetry` Xuyên Suốt API → DB → Worker
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhìn rõ từng span mili-giây đi qua FastAPI, SQLAlchemy, Redis và Celery để chẩn đoán chính xác điểm nghẽn sản xuất.
- Bài 2: Triển khai & kiểm chứng Module `telemetry_setup.py` xuất OpenTelemetry trace sang console/Jaeger cục bộ xuyên suốt các dịch vụ
- Sản phẩm đầu ra kiểm chứng: Module `telemetry_setup.py` xuất OpenTelemetry trace sang console/Jaeger cục bộ xuyên suốt các dịch vụ

**Tags:** #k3_web_distributed #day65 #opentelemetry #distributed_tracing #observability

---

## Day 66 — Kiểm Thử Chịu Tải Với `Locust` & Phân Tích Độ Trễ P95/P99
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mô phỏng hàng trăm người dùng đồng thời, tìm điểm gãy (bottleneck) của DB pool/worker và tối ưu thông lượng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 62 (`Kubernetes` — Phần 2/2: `Ingress`, Tự Mở Rộng `HPA`, `Helm Chart` & Chiến Lược Blue-Green/Canary): Đóng gói ứng dụng đa môi trường bằng Helm values và phát hành phiên bản mới thử 10% lưu lượng trước ; Day 63 (CI/CD Tự Động Với `GitHub Actions`: Lint → Test → Build Container → Deploy An Toàn): Thiết lập đường ống tự động chặn PR hỏng test/typing, quét lỗ hổng phụ thuộc (`pip-audit`) và gắn th; Day 64 (Quan Sát Hệ Thống — Phần 1/2: Nhật Ký Cấu Trúc `structlog` JSON & Chỉ Số `Prometheus` (RED Method)): Đo 3 chỉ số vàng Rate, Errors, Duration (Histogram P95/P99) và gắn ngữ cảnh request-id tự động vào m; Day 65 (Quan Sát Hệ Thống — Phần 2/2: Truy Vết Phân Tán `OpenTelemetry` Xuyên Suốt API → DB → Worker): Nhìn rõ từng span mili-giây đi qua FastAPI, SQLAlchemy, Redis và Celery để chẩn đoán chính xác điểm 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kịch bản `locustfile.py` bắn tải hỗn hợp Đọc/Ghi và lập báo cáo tối ưu P95 latency
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Kịch bản `locustfile.py` bắn tải hỗn hợp Đọc/Ghi và lập báo cáo tối ưu P95 latency; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mô phỏng hàng trăm người dùng đồng thời, tìm điểm gãy (bottleneck) của DB pool/worker và t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Thử Chịu Tải Với `Locust` & Phân Tích Độ Trễ P95/P99
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mô phỏng hàng trăm người dùng đồng thời, tìm điểm gãy (bottleneck) của DB pool/worker và tối ưu thông lượng.
- Bài 2: Triển khai & kiểm chứng Kịch bản `locustfile.py` bắn tải hỗn hợp Đọc/Ghi và lập báo cáo tối ưu P95 latency
- Sản phẩm đầu ra kiểm chứng: Kịch bản `locustfile.py` bắn tải hỗn hợp Đọc/Ghi và lập báo cáo tối ưu P95 latency

**Tags:** #k3_web_distributed #day66 #locust #load_testing #p95_latency

---

## Day 67 — Capstone Khóa 3 — Ngày 1/8: Thiết Kế Kiến Trúc, Sơ Đồ ER & Đặc Tả API OpenAPI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chốt lược đồ dữ liệu, hợp đồng API REST + WebSocket và tách ranh giới dịch vụ cốt lõi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 68: Capstone Khóa 3 — Ngày 2/8: Tầng Lưu Trữ SQLAlchemy 2.0 + Alembic + Hệ Thống Auth JWT/RBAC (Triển khai models, migrations đầu tiên và xác thực Argon2id + Access/Refresh token.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tài liệu kiến trúc + `schema.sql` + bản nháp OpenAPI cho nền tảng `ShopPulse`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tài liệu kiến trúc + `schema.sql` + bản nháp OpenAPI cho nền tảng `ShopPulse`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chốt lược đồ dữ liệu, hợp đồng API REST + WebSocket và tách ranh giới dịch vụ cốt lõi.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 3 — Ngày 1/8: Thiết Kế Kiến Trúc, Sơ Đồ ER & Đặc Tả API OpenAPI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chốt lược đồ dữ liệu, hợp đồng API REST + WebSocket và tách ranh giới dịch vụ cốt lõi.
- Bài 2: Triển khai & kiểm chứng Tài liệu kiến trúc + `schema.sql` + bản nháp OpenAPI cho nền tảng `ShopPulse`
- Sản phẩm đầu ra kiểm chứng: Tài liệu kiến trúc + `schema.sql` + bản nháp OpenAPI cho nền tảng `ShopPulse`

**Tags:** #k3_web_distributed #day67 #capstone #api_design #er_diagram

---

## Day 68 — Capstone Khóa 3 — Ngày 2/8: Tầng Lưu Trữ SQLAlchemy 2.0 + Alembic + Hệ Thống Auth JWT/RBAC
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Triển khai models, migrations đầu tiên và xác thực Argon2id + Access/Refresh token.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Capstone Khóa 3 — Ngày 1/8: Thiết Kế Kiến Trúc, Sơ Đồ ER & Đặc Tả API OpenAPI): Chốt lược đồ dữ liệu, hợp đồng API REST + WebSocket và tách ranh giới dịch vụ cốt lõi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 69: Capstone Khóa 3 — Ngày 3/8: Nghiệp Vụ Đơn Hàng Chống Overselling & Cursor Pagination (Xây dựng API đặt hàng có khóa tồn kho an toàn giao dịch, idempotency-key và lọc tìm kiếm nhanh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ đăng nhập/phân quyền hoạt động kèm 10 unit test bảo mật
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ đăng nhập/phân quyền hoạt động kèm 10 unit test bảo mật; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Triển khai models, migrations đầu tiên và xác thực Argon2id + Access/Refresh token.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 3 — Ngày 2/8: Tầng Lưu Trữ SQLAlchemy 2.0 + Alembic + Hệ Thống Auth JWT/RBAC
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Triển khai models, migrations đầu tiên và xác thực Argon2id + Access/Refresh token.
- Bài 2: Triển khai & kiểm chứng Dịch vụ đăng nhập/phân quyền hoạt động kèm 10 unit test bảo mật
- Sản phẩm đầu ra kiểm chứng: Dịch vụ đăng nhập/phân quyền hoạt động kèm 10 unit test bảo mật

**Tags:** #k3_web_distributed #day68 #capstone #sqlalchemy2 #jwt

---

## Day 69 — Capstone Khóa 3 — Ngày 3/8: Nghiệp Vụ Đơn Hàng Chống Overselling & Cursor Pagination
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây dựng API đặt hàng có khóa tồn kho an toàn giao dịch, idempotency-key và lọc tìm kiếm nhanh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Capstone Khóa 3 — Ngày 1/8: Thiết Kế Kiến Trúc, Sơ Đồ ER & Đặc Tả API OpenAPI): Chốt lược đồ dữ liệu, hợp đồng API REST + WebSocket và tách ranh giới dịch vụ cốt lõi.; Day 68 (Capstone Khóa 3 — Ngày 2/8: Tầng Lưu Trữ SQLAlchemy 2.0 + Alembic + Hệ Thống Auth JWT/RBAC): Triển khai models, migrations đầu tiên và xác thực Argon2id + Access/Refresh token.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 70: Capstone Khóa 3 — Ngày 4/8: Tích Hợp Redis Cache, Rate Limit & WebSocket Thông Báo Realtime (Tăng tốc đọc danh mục bằng Redis và đẩy cập nhật trạng thái đơn hàng trực tiếp lên giao diện HTMX.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** API đặt hàng vượt qua bài test bắn 20 yêu cầu đồng thời vào cùng 1 sản phẩm còn 5 chiếc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: API đặt hàng vượt qua bài test bắn 20 yêu cầu đồng thời vào cùng 1 sản phẩm còn 5 chiếc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây dựng API đặt hàng có khóa tồn kho an toàn giao dịch, idempotency-key và lọc tìm kiếm n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 3 — Ngày 3/8: Nghiệp Vụ Đơn Hàng Chống Overselling & Cursor Pagination
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng API đặt hàng có khóa tồn kho an toàn giao dịch, idempotency-key và lọc tìm kiếm nhanh.
- Bài 2: Triển khai & kiểm chứng API đặt hàng vượt qua bài test bắn 20 yêu cầu đồng thời vào cùng 1 sản phẩm còn 5 chiếc
- Sản phẩm đầu ra kiểm chứng: API đặt hàng vượt qua bài test bắn 20 yêu cầu đồng thời vào cùng 1 sản phẩm còn 5 chiếc

**Tags:** #k3_web_distributed #day69 #capstone #transactions #idempotency

---

## Day 70 — Capstone Khóa 3 — Ngày 4/8: Tích Hợp Redis Cache, Rate Limit & WebSocket Thông Báo Realtime
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tăng tốc đọc danh mục bằng Redis và đẩy cập nhật trạng thái đơn hàng trực tiếp lên giao diện HTMX.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Capstone Khóa 3 — Ngày 1/8: Thiết Kế Kiến Trúc, Sơ Đồ ER & Đặc Tả API OpenAPI): Chốt lược đồ dữ liệu, hợp đồng API REST + WebSocket và tách ranh giới dịch vụ cốt lõi.; Day 68 (Capstone Khóa 3 — Ngày 2/8: Tầng Lưu Trữ SQLAlchemy 2.0 + Alembic + Hệ Thống Auth JWT/RBAC): Triển khai models, migrations đầu tiên và xác thực Argon2id + Access/Refresh token.; Day 69 (Capstone Khóa 3 — Ngày 3/8: Nghiệp Vụ Đơn Hàng Chống Overselling & Cursor Pagination): Xây dựng API đặt hàng có khóa tồn kho an toàn giao dịch, idempotency-key và lọc tìm kiếm nhanh.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 71: Capstone Khóa 3 — Ngày 5/8: Worker Nền (Celery/FastStream) + Outbox Xuất Hóa Đơn & Email (Tách tác vụ sinh hóa đơn PDF/gửi thông báo ra tiến trình nền có retry và lưu vết trạng thái.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Luồng thông báo realtime hoạt động trơn tru giữa API và giao diện web
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Luồng thông báo realtime hoạt động trơn tru giữa API và giao diện web; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tăng tốc đọc danh mục bằng Redis và đẩy cập nhật trạng thái đơn hàng trực tiếp lên giao di
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 3 — Ngày 4/8: Tích Hợp Redis Cache, Rate Limit & WebSocket Thông Báo Realtime
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tăng tốc đọc danh mục bằng Redis và đẩy cập nhật trạng thái đơn hàng trực tiếp lên giao diện HTMX.
- Bài 2: Triển khai & kiểm chứng Luồng thông báo realtime hoạt động trơn tru giữa API và giao diện web
- Sản phẩm đầu ra kiểm chứng: Luồng thông báo realtime hoạt động trơn tru giữa API và giao diện web

**Tags:** #k3_web_distributed #day70 #capstone #redis #websockets #htmx

---

## Day 71 — Capstone Khóa 3 — Ngày 5/8: Worker Nền (Celery/FastStream) + Outbox Xuất Hóa Đơn & Email
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách tác vụ sinh hóa đơn PDF/gửi thông báo ra tiến trình nền có retry và lưu vết trạng thái.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 67 (Capstone Khóa 3 — Ngày 1/8: Thiết Kế Kiến Trúc, Sơ Đồ ER & Đặc Tả API OpenAPI): Chốt lược đồ dữ liệu, hợp đồng API REST + WebSocket và tách ranh giới dịch vụ cốt lõi.; Day 68 (Capstone Khóa 3 — Ngày 2/8: Tầng Lưu Trữ SQLAlchemy 2.0 + Alembic + Hệ Thống Auth JWT/RBAC): Triển khai models, migrations đầu tiên và xác thực Argon2id + Access/Refresh token.; Day 69 (Capstone Khóa 3 — Ngày 3/8: Nghiệp Vụ Đơn Hàng Chống Overselling & Cursor Pagination): Xây dựng API đặt hàng có khóa tồn kho an toàn giao dịch, idempotency-key và lọc tìm kiếm nhanh.; Day 70 (Capstone Khóa 3 — Ngày 4/8: Tích Hợp Redis Cache, Rate Limit & WebSocket Thông Báo Realtime): Tăng tốc đọc danh mục bằng Redis và đẩy cập nhật trạng thái đơn hàng trực tiếp lên giao diện HTMX.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 72: Capstone Khóa 3 — Ngày 6/8: Giao Diện Người Dùng (`Jinja2`+`HTMX`) & Bảng Điều Khiển Quản Trị (Hoàn thiện trang xem sản phẩm, giỏ hàng, lịch sử đơn và bảng điều hành thống kê doanh thu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Worker nền xử lý xong sự kiện đơn hàng mới mà không làm chậm phản hồi API
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Worker nền xử lý xong sự kiện đơn hàng mới mà không làm chậm phản hồi API; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách tác vụ sinh hóa đơn PDF/gửi thông báo ra tiến trình nền có retry và lưu vết trạng thá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 3 — Ngày 5/8: Worker Nền (Celery/FastStream) + Outbox Xuất Hóa Đơn & Email
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách tác vụ sinh hóa đơn PDF/gửi thông báo ra tiến trình nền có retry và lưu vết trạng thái.
- Bài 2: Triển khai & kiểm chứng Worker nền xử lý xong sự kiện đơn hàng mới mà không làm chậm phản hồi API
- Sản phẩm đầu ra kiểm chứng: Worker nền xử lý xong sự kiện đơn hàng mới mà không làm chậm phản hồi API

**Tags:** #k3_web_distributed #day71 #capstone #worker #outbox

---

## Day 72 — Capstone Khóa 3 — Ngày 6/8: Giao Diện Người Dùng (`Jinja2`+`HTMX`) & Bảng Điều Khiển Quản Trị
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hoàn thiện trang xem sản phẩm, giỏ hàng, lịch sử đơn và bảng điều hành thống kê doanh thu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 68 (Capstone Khóa 3 — Ngày 2/8: Tầng Lưu Trữ SQLAlchemy 2.0 + Alembic + Hệ Thống Auth JWT/RBAC): Triển khai models, migrations đầu tiên và xác thực Argon2id + Access/Refresh token.; Day 69 (Capstone Khóa 3 — Ngày 3/8: Nghiệp Vụ Đơn Hàng Chống Overselling & Cursor Pagination): Xây dựng API đặt hàng có khóa tồn kho an toàn giao dịch, idempotency-key và lọc tìm kiếm nhanh.; Day 70 (Capstone Khóa 3 — Ngày 4/8: Tích Hợp Redis Cache, Rate Limit & WebSocket Thông Báo Realtime): Tăng tốc đọc danh mục bằng Redis và đẩy cập nhật trạng thái đơn hàng trực tiếp lên giao diện HTMX.; Day 71 (Capstone Khóa 3 — Ngày 5/8: Worker Nền (Celery/FastStream) + Outbox Xuất Hóa Đơn & Email): Tách tác vụ sinh hóa đơn PDF/gửi thông báo ra tiến trình nền có retry và lưu vết trạng thái.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 73: Capstone Khóa 3 — Ngày 7/8: Đóng Gói `Docker Compose` + Prometheus/Structlog + CI Workflow (Container hóa toàn bộ cụm dịch vụ, gắn metrics/logging JSON và đường ống GitHub Actions.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Giao diện web responsive đầy đủ luồng người mua và quản trị viên
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Giao diện web responsive đầy đủ luồng người mua và quản trị viên; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hoàn thiện trang xem sản phẩm, giỏ hàng, lịch sử đơn và bảng điều hành thống kê doanh thu.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 3 — Ngày 6/8: Giao Diện Người Dùng (`Jinja2`+`HTMX`) & Bảng Điều Khiển Quản Trị
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện trang xem sản phẩm, giỏ hàng, lịch sử đơn và bảng điều hành thống kê doanh thu.
- Bài 2: Triển khai & kiểm chứng Giao diện web responsive đầy đủ luồng người mua và quản trị viên
- Sản phẩm đầu ra kiểm chứng: Giao diện web responsive đầy đủ luồng người mua và quản trị viên

**Tags:** #k3_web_distributed #day72 #capstone #htmx #dashboard

---

## Day 73 — Capstone Khóa 3 — Ngày 7/8: Đóng Gói `Docker Compose` + Prometheus/Structlog + CI Workflow
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Container hóa toàn bộ cụm dịch vụ, gắn metrics/logging JSON và đường ống GitHub Actions.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 69 (Capstone Khóa 3 — Ngày 3/8: Nghiệp Vụ Đơn Hàng Chống Overselling & Cursor Pagination): Xây dựng API đặt hàng có khóa tồn kho an toàn giao dịch, idempotency-key và lọc tìm kiếm nhanh.; Day 70 (Capstone Khóa 3 — Ngày 4/8: Tích Hợp Redis Cache, Rate Limit & WebSocket Thông Báo Realtime): Tăng tốc đọc danh mục bằng Redis và đẩy cập nhật trạng thái đơn hàng trực tiếp lên giao diện HTMX.; Day 71 (Capstone Khóa 3 — Ngày 5/8: Worker Nền (Celery/FastStream) + Outbox Xuất Hóa Đơn & Email): Tách tác vụ sinh hóa đơn PDF/gửi thông báo ra tiến trình nền có retry và lưu vết trạng thái.; Day 72 (Capstone Khóa 3 — Ngày 6/8: Giao Diện Người Dùng (`Jinja2`+`HTMX`) & Bảng Điều Khiển Quản Trị): Hoàn thiện trang xem sản phẩm, giỏ hàng, lịch sử đơn và bảng điều hành thống kê doanh thu.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 74: Capstone Khóa 3 — Ngày 8/8: Kiểm Thử Tích Hợp, Chịu Tải `Locust` & Tổng Kết Khóa 3 (Chạy kiểm thử tự động toàn diện, đo tải Locust P95 và viết tài liệu vận hành triển khai.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cụm `docker compose` chạy 1 lệnh sạch kèm endpoint `/health` và `/metrics`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cụm `docker compose` chạy 1 lệnh sạch kèm endpoint `/health` và `/metrics`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Container hóa toàn bộ cụm dịch vụ, gắn metrics/logging JSON và đường ống GitHub Actions.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 3 — Ngày 7/8: Đóng Gói `Docker Compose` + Prometheus/Structlog + CI Workflow
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Container hóa toàn bộ cụm dịch vụ, gắn metrics/logging JSON và đường ống GitHub Actions.
- Bài 2: Triển khai & kiểm chứng Cụm `docker compose` chạy 1 lệnh sạch kèm endpoint `/health` và `/metrics`
- Sản phẩm đầu ra kiểm chứng: Cụm `docker compose` chạy 1 lệnh sạch kèm endpoint `/health` và `/metrics`

**Tags:** #k3_web_distributed #day73 #capstone #docker #observability

---

## Day 74 — Capstone Khóa 3 — Ngày 8/8: Kiểm Thử Tích Hợp, Chịu Tải `Locust` & Tổng Kết Khóa 3
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps | Chương: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 | Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy kiểm thử tự động toàn diện, đo tải Locust P95 và viết tài liệu vận hành triển khai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 70 (Capstone Khóa 3 — Ngày 4/8: Tích Hợp Redis Cache, Rate Limit & WebSocket Thông Báo Realtime): Tăng tốc đọc danh mục bằng Redis và đẩy cập nhật trạng thái đơn hàng trực tiếp lên giao diện HTMX.; Day 71 (Capstone Khóa 3 — Ngày 5/8: Worker Nền (Celery/FastStream) + Outbox Xuất Hóa Đơn & Email): Tách tác vụ sinh hóa đơn PDF/gửi thông báo ra tiến trình nền có retry và lưu vết trạng thái.; Day 72 (Capstone Khóa 3 — Ngày 6/8: Giao Diện Người Dùng (`Jinja2`+`HTMX`) & Bảng Điều Khiển Quản Trị): Hoàn thiện trang xem sản phẩm, giỏ hàng, lịch sử đơn và bảng điều hành thống kê doanh thu.; Day 73 (Capstone Khóa 3 — Ngày 7/8: Đóng Gói `Docker Compose` + Prometheus/Structlog + CI Workflow): Container hóa toàn bộ cụm dịch vụ, gắn metrics/logging JSON và đường ống GitHub Actions.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo kiểm thử + tải chịu đựng + gói triển khai sản xuất hoàn chỉnh của `ShopPulse`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo kiểm thử + tải chịu đựng + gói triển khai sản xuất hoàn chỉnh của `ShopPulse`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy kiểm thử tự động toàn diện, đo tải Locust P95 và viết tài liệu vận hành triển khai.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Khóa 3 — Ngày 8/8: Kiểm Thử Tích Hợp, Chịu Tải `Locust` & Tổng Kết Khóa 3
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy kiểm thử tự động toàn diện, đo tải Locust P95 và viết tài liệu vận hành triển khai.
- Bài 2: Triển khai & kiểm chứng Báo cáo kiểm thử + tải chịu đựng + gói triển khai sản xuất hoàn chỉnh của `ShopPulse`
- Sản phẩm đầu ra kiểm chứng: Báo cáo kiểm thử + tải chịu đựng + gói triển khai sản xuất hoàn chỉnh của `ShopPulse`

**Tags:** #k3_web_distributed #day74 #capstone #locust #production_ready

---
