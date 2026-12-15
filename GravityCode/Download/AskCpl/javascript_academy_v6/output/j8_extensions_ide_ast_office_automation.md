# Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee

> **Mã khóa:** `j8_extensions_ide_ast_office_automation` · **Tổng số ngày:** 57 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** j1_js_core_v8_internals, j2_typescript_architecture_testing
> **Mục tiêu:** Làm chủ dàn trải trọn vẹn mảng Công cụ Nhà phát triển, Trình biên dịch và Tự động hóa Văn phòng/Thiết kế bằng TypeScript: thiết kế `Chrome/Edge Extension Manifest V3` bền bỉ (Service Worker khóa lưu trữ, `Port` chia mảnh UTF-8, `Shadow DOM`, `TrustedHTML` CSP, `Side Panel`, đa `iframe`); viết `VS Code Extension`, máy chủ ngôn ngữ `LSP` và `Tree-sitter`; tự chế tạo trình biên dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Stack Bytecode VM`), viết plugin `ESLint`/`Vite`/`Babel` và `Codemods` (`jscodeshift`/`ts-morph`); xuất bản sách tương tác `Unified`/`Shiki`/`MDX v3`; tự động hóa `Google Apps Script`, `Microsoft Office.js` Excel/Word, `Figma Plugin` sinh code; và thu thập tri thức lịch sự với `Playwright`/`CDP` + `Crawlee`.

> **Lưu ý phần cứng / môi trường:** Chạy 100% trên máy cá nhân thông thường với VS Code / Antigravity, trình duyệt Chromium và Node.js 24+.

# Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe`

## Day 1 — Cấu Trúc `Manifest V3` Nền Tảng: Phân Tách Popup, Content Script, Quyền Hạn Tối Thiểu & Lưu Trữ Đồng Bộ `chrome.storage`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Cấu trúc Manifest V3, Vòng đời Service Worker không trạng thái bền, Port IPC chia mảnh, Cô lập ISOLATED/MAIN world & Shadow DOM CSP | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết lập khung dự án tiện ích mở rộng bằng TypeScript có nạp lại nhanh khi sửa mã và quản lý hạn mức dung lượng lưu trữ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Vòng Đời Ngủ Đông Của `Service Worker` Trong `MV3`: Đăng Ký Sự Kiện Đỉnh Tệp, `chrome.alarms` & Khóa Chống Đua Ghi Đa Tab (Giải quyết triệt để việc nền tiện ích tự tắt sau 30 giây nhàn rỗi và ngăn hai tab cùng ghi đè làm mất tiến độ của nhau.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích quản lý dấu trang và ghi chú nhanh chuẩn `Manifest V3` `mv3_quicknote_starter`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tiện ích quản lý dấu trang và ghi chú nhanh chuẩn `Manifest V3` `mv3_quicknote_starter`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thiết lập khung dự án tiện ích mở rộng bằng TypeScript có nạp lại nhanh khi sửa mã và quản lý h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Cấu Trúc `Manifest V3` Nền Tảng: Phân Tách Popup, Content Script, Quyền Hạn Tối Thiểu & Lưu Trữ Đồng Bộ `chrome.storage`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập khung dự án tiện ích mở rộng bằng TypeScript có nạp lại nhanh khi sửa mã và quản lý hạn mức dung lượng lưu trữ.
- Bài 2: Triển khai & kiểm chứng tự động Tiện ích quản lý dấu trang và ghi chú nhanh chuẩn `Manifest V3` `mv3_quicknote_starter`
- Sản phẩm đầu ra kiểm chứng: Tiện ích quản lý dấu trang và ghi chú nhanh chuẩn `Manifest V3` `mv3_quicknote_starter`

**Tags:** #j8_extensions_ide_ast_office_automation #day1 #manifest_v3 #chrome_storage_api #extension_architecture

---

## Day 2 — Vòng Đời Ngủ Đông Của `Service Worker` Trong `MV3`: Đăng Ký Sự Kiện Đỉnh Tệp, `chrome.alarms` & Khóa Chống Đua Ghi Đa Tab
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Cấu trúc Manifest V3, Vòng đời Service Worker không trạng thái bền, Port IPC chia mảnh, Cô lập ISOLATED/MAIN world & Shadow DOM CSP | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giải quyết triệt để việc nền tiện ích tự tắt sau 30 giây nhàn rỗi và ngăn hai tab cùng ghi đè làm mất tiến độ của nhau.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Cấu Trúc `Manifest V3` Nền Tảng: Phân Tách Popup, Content Script, Quyền Hạn Tối Thiểu & Lưu Trữ Đồng Bộ `chrome.storage`): Thiết lập khung dự án tiện ích mở rộng bằng TypeScript có nạp lại nhanh khi sửa mã và quản lý hạn mứ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Truyền Dữ Liệu Lớn Trong `MV3` Qua Kênh `chrome.runtime` `Port` Tự Kết Nối Lại & Chia Mảnh Tải Trọng Nhiều Megabyte (Ghép nối tin cậy các khối dữ liệu lớn giữa trang web và tiện ích nền không bao giờ vướng giới hạn kích thước một thông đ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nhân điều phối nền chịu ngủ đông & khóa ghi nguyên tử `mv3_resilient_worker.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Nhân điều phối nền chịu ngủ đông & khóa ghi nguyên tử `mv3_resilient_worker.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giải quyết triệt để việc nền tiện ích tự tắt sau 30 giây nhàn rỗi và ngăn hai tab cùng ghi đè l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Vòng Đời Ngủ Đông Của `Service Worker` Trong `MV3`: Đăng Ký Sự Kiện Đỉnh Tệp, `chrome.alarms` & Khóa Chống Đua Ghi Đa Tab
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết triệt để việc nền tiện ích tự tắt sau 30 giây nhàn rỗi và ngăn hai tab cùng ghi đè làm mất tiến độ của nhau.
- Bài 2: Triển khai & kiểm chứng tự động Nhân điều phối nền chịu ngủ đông & khóa ghi nguyên tử `mv3_resilient_worker.ts`
- Sản phẩm đầu ra kiểm chứng: Nhân điều phối nền chịu ngủ đông & khóa ghi nguyên tử `mv3_resilient_worker.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day2 #sw_persistence #storage_mutex #chrome_alarms

---

## Day 3 — Truyền Dữ Liệu Lớn Trong `MV3` Qua Kênh `chrome.runtime` `Port` Tự Kết Nối Lại & Chia Mảnh Tải Trọng Nhiều Megabyte
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Cấu trúc Manifest V3, Vòng đời Service Worker không trạng thái bền, Port IPC chia mảnh, Cô lập ISOLATED/MAIN world & Shadow DOM CSP | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghép nối tin cậy các khối dữ liệu lớn giữa trang web và tiện ích nền không bao giờ vướng giới hạn kích thước một thông điệp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Cấu Trúc `Manifest V3` Nền Tảng: Phân Tách Popup, Content Script, Quyền Hạn Tối Thiểu & Lưu Trữ Đồng Bộ `chrome.storage`): Thiết lập khung dự án tiện ích mở rộng bằng TypeScript có nạp lại nhanh khi sửa mã và quản lý hạn mứ; Day 2 (Vòng Đời Ngủ Đông Của `Service Worker` Trong `MV3`: Đăng Ký Sự Kiện Đỉnh Tệp, `chrome.alarms` & Khóa Chống Đua Ghi Đa Tab): Giải quyết triệt để việc nền tiện ích tự tắt sau 30 giây nhàn rỗi và ngăn hai tab cùng ghi đè làm mấ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Chuẩn Mã Hóa Hai Chiều `UTF-8` ↔ `Base64` Bằng `TextEncoder`/`TextDecoder` Chống Phình Gấp Đôi Dữ Liệu Tiếng Việt Trong Tiện Ích (Triệt tiêu hoàn toàn thảm họa hiểu nhầm chuỗi đa byte làm hỏng tiếng Việt và treo bộ nhớ khi lưu/đọc tự động nhiều vòng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lớp vận chuyển thông điệp hai chiều tự nối lại và ghép mảnh `mv3_chunked_port_bus.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Lớp vận chuyển thông điệp hai chiều tự nối lại và ghép mảnh `mv3_chunked_port_bus.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Ghép nối tin cậy các khối dữ liệu lớn giữa trang web và tiện ích nền không bao giờ vướng giới h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Truyền Dữ Liệu Lớn Trong `MV3` Qua Kênh `chrome.runtime` `Port` Tự Kết Nối Lại & Chia Mảnh Tải Trọng Nhiều Megabyte
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép nối tin cậy các khối dữ liệu lớn giữa trang web và tiện ích nền không bao giờ vướng giới hạn kích thước một thông điệp.
- Bài 2: Triển khai & kiểm chứng tự động Lớp vận chuyển thông điệp hai chiều tự nối lại và ghép mảnh `mv3_chunked_port_bus.ts`
- Sản phẩm đầu ra kiểm chứng: Lớp vận chuyển thông điệp hai chiều tự nối lại và ghép mảnh `mv3_chunked_port_bus.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day3 #chrome_runtime_port #chunked_ipc #long_lived_connections

---

## Day 4 — Chuẩn Mã Hóa Hai Chiều `UTF-8` ↔ `Base64` Bằng `TextEncoder`/`TextDecoder` Chống Phình Gấp Đôi Dữ Liệu Tiếng Việt Trong Tiện Ích
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Cấu trúc Manifest V3, Vòng đời Service Worker không trạng thái bền, Port IPC chia mảnh, Cô lập ISOLATED/MAIN world & Shadow DOM CSP | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Triệt tiêu hoàn toàn thảm họa hiểu nhầm chuỗi đa byte làm hỏng tiếng Việt và treo bộ nhớ khi lưu/đọc tự động nhiều vòng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Cấu Trúc `Manifest V3` Nền Tảng: Phân Tách Popup, Content Script, Quyền Hạn Tối Thiểu & Lưu Trữ Đồng Bộ `chrome.storage`): Thiết lập khung dự án tiện ích mở rộng bằng TypeScript có nạp lại nhanh khi sửa mã và quản lý hạn mứ; Day 2 (Vòng Đời Ngủ Đông Của `Service Worker` Trong `MV3`: Đăng Ký Sự Kiện Đỉnh Tệp, `chrome.alarms` & Khóa Chống Đua Ghi Đa Tab): Giải quyết triệt để việc nền tiện ích tự tắt sau 30 giây nhàn rỗi và ngăn hai tab cùng ghi đè làm mấ; Day 3 (Truyền Dữ Liệu Lớn Trong `MV3` Qua Kênh `chrome.runtime` `Port` Tự Kết Nối Lại & Chia Mảnh Tải Trọng Nhiều Megabyte): Ghép nối tin cậy các khối dữ liệu lớn giữa trang web và tiện ích nền không bao giờ vướng giới hạn kí
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Ranh Giới Thế Giới Kịch Bản Trong `MV3` (`ISOLATED` vs `MAIN` World) & Giao Tiếp Cầu Nối Có Kiểm Duyệt Chống Lộ Quyền (Nắm rõ khi nào cần chạy kịch bản trong ngữ cảnh trang chính và cách truyền thông điệp an toàn không để trang web mạo dan)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun lưu trữ và xuất tệp tiếng Việt đồng bộ hai chiều `mv3_utf8_base64_codec.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun lưu trữ và xuất tệp tiếng Việt đồng bộ hai chiều `mv3_utf8_base64_codec.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Triệt tiêu hoàn toàn thảm họa hiểu nhầm chuỗi đa byte làm hỏng tiếng Việt và treo bộ nhớ khi lư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chuẩn Mã Hóa Hai Chiều `UTF-8` ↔ `Base64` Bằng `TextEncoder`/`TextDecoder` Chống Phình Gấp Đôi Dữ Liệu Tiếng Việt Trong Tiện Ích
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Triệt tiêu hoàn toàn thảm họa hiểu nhầm chuỗi đa byte làm hỏng tiếng Việt và treo bộ nhớ khi lưu/đọc tự động nhiều vòng.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun lưu trữ và xuất tệp tiếng Việt đồng bộ hai chiều `mv3_utf8_base64_codec.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun lưu trữ và xuất tệp tiếng Việt đồng bộ hai chiều `mv3_utf8_base64_codec.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day4 #utf8_base64_codec #unicode_storage_safety #extension_persistence

---

## Day 5 — Ranh Giới Thế Giới Kịch Bản Trong `MV3` (`ISOLATED` vs `MAIN` World) & Giao Tiếp Cầu Nối Có Kiểm Duyệt Chống Lộ Quyền
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Cấu trúc Manifest V3, Vòng đời Service Worker không trạng thái bền, Port IPC chia mảnh, Cô lập ISOLATED/MAIN world & Shadow DOM CSP | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nắm rõ khi nào cần chạy kịch bản trong ngữ cảnh trang chính và cách truyền thông điệp an toàn không để trang web mạo danh tiện ích.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Cấu Trúc `Manifest V3` Nền Tảng: Phân Tách Popup, Content Script, Quyền Hạn Tối Thiểu & Lưu Trữ Đồng Bộ `chrome.storage`): Thiết lập khung dự án tiện ích mở rộng bằng TypeScript có nạp lại nhanh khi sửa mã và quản lý hạn mứ; Day 2 (Vòng Đời Ngủ Đông Của `Service Worker` Trong `MV3`: Đăng Ký Sự Kiện Đỉnh Tệp, `chrome.alarms` & Khóa Chống Đua Ghi Đa Tab): Giải quyết triệt để việc nền tiện ích tự tắt sau 30 giây nhàn rỗi và ngăn hai tab cùng ghi đè làm mấ; Day 3 (Truyền Dữ Liệu Lớn Trong `MV3` Qua Kênh `chrome.runtime` `Port` Tự Kết Nối Lại & Chia Mảnh Tải Trọng Nhiều Megabyte): Ghép nối tin cậy các khối dữ liệu lớn giữa trang web và tiện ích nền không bao giờ vướng giới hạn kí; Day 4 (Chuẩn Mã Hóa Hai Chiều `UTF-8` ↔ `Base64` Bằng `TextEncoder`/`TextDecoder` Chống Phình Gấp Đôi Dữ Liệu Tiếng Việt Trong Tiện Ích): Triệt tiêu hoàn toàn thảm họa hiểu nhầm chuỗi đa byte làm hỏng tiếng Việt và treo bộ nhớ khi lưu/đọc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Cô Lập Giao Diện Tiện Ích Bằng `Shadow DOM` & Tương Thích Tuyệt Đối Chính Sách Bảo Mật Nghiêm Ngặt `TrustedHTML` CSP (Chèn thanh công cụ nổi không bị CSS trang chủ làm hỏng kiểu dáng và dựng cây DOM sạch không bị chặn trên các cổng lớn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun cầu nối hai thế giới kịch bản có xác thực nguồn `mv3_world_bridge_guard.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun cầu nối hai thế giới kịch bản có xác thực nguồn `mv3_world_bridge_guard.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Nắm rõ khi nào cần chạy kịch bản trong ngữ cảnh trang chính và cách truyền thông điệp an toàn k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ranh Giới Thế Giới Kịch Bản Trong `MV3` (`ISOLATED` vs `MAIN` World) & Giao Tiếp Cầu Nối Có Kiểm Duyệt Chống Lộ Quyền
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm rõ khi nào cần chạy kịch bản trong ngữ cảnh trang chính và cách truyền thông điệp an toàn không để trang web mạo danh tiện ích.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun cầu nối hai thế giới kịch bản có xác thực nguồn `mv3_world_bridge_guard.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun cầu nối hai thế giới kịch bản có xác thực nguồn `mv3_world_bridge_guard.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day5 #isolated_main_world #content_script_security #window_message_guard

---

## Day 6 — Cô Lập Giao Diện Tiện Ích Bằng `Shadow DOM` & Tương Thích Tuyệt Đối Chính Sách Bảo Mật Nghiêm Ngặt `TrustedHTML` CSP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Cấu trúc Manifest V3, Vòng đời Service Worker không trạng thái bền, Port IPC chia mảnh, Cô lập ISOLATED/MAIN world & Shadow DOM CSP | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chèn thanh công cụ nổi không bị CSS trang chủ làm hỏng kiểu dáng và dựng cây DOM sạch không bị chặn trên các cổng lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 2 (Vòng Đời Ngủ Đông Của `Service Worker` Trong `MV3`: Đăng Ký Sự Kiện Đỉnh Tệp, `chrome.alarms` & Khóa Chống Đua Ghi Đa Tab): Giải quyết triệt để việc nền tiện ích tự tắt sau 30 giây nhàn rỗi và ngăn hai tab cùng ghi đè làm mấ; Day 3 (Truyền Dữ Liệu Lớn Trong `MV3` Qua Kênh `chrome.runtime` `Port` Tự Kết Nối Lại & Chia Mảnh Tải Trọng Nhiều Megabyte): Ghép nối tin cậy các khối dữ liệu lớn giữa trang web và tiện ích nền không bao giờ vướng giới hạn kí; Day 4 (Chuẩn Mã Hóa Hai Chiều `UTF-8` ↔ `Base64` Bằng `TextEncoder`/`TextDecoder` Chống Phình Gấp Đôi Dữ Liệu Tiếng Việt Trong Tiện Ích): Triệt tiêu hoàn toàn thảm họa hiểu nhầm chuỗi đa byte làm hỏng tiếng Việt và treo bộ nhớ khi lưu/đọc; Day 5 (Ranh Giới Thế Giới Kịch Bản Trong `MV3` (`ISOLATED` vs `MAIN` World) & Giao Tiếp Cầu Nối Có Kiểm Duyệt Chống Lộ Quyền): Nắm rõ khi nào cần chạy kịch bản trong ngữ cảnh trang chính và cách truyền thông điệp an toàn không 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung giao diện nổi bọc `Shadow DOM` an toàn CSP `mv3_shadow_csp_widget.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung giao diện nổi bọc `Shadow DOM` an toàn CSP `mv3_shadow_csp_widget.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chèn thanh công cụ nổi không bị CSS trang chủ làm hỏng kiểu dáng và dựng cây DOM sạch không bị
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Cô Lập Giao Diện Tiện Ích Bằng `Shadow DOM` & Tương Thích Tuyệt Đối Chính Sách Bảo Mật Nghiêm Ngặt `TrustedHTML` CSP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chèn thanh công cụ nổi không bị CSS trang chủ làm hỏng kiểu dáng và dựng cây DOM sạch không bị chặn trên các cổng lớn.
- Bài 2: Triển khai & kiểm chứng tự động Khung giao diện nổi bọc `Shadow DOM` an toàn CSP `mv3_shadow_csp_widget.ts`
- Sản phẩm đầu ra kiểm chứng: Khung giao diện nổi bọc `Shadow DOM` an toàn CSP `mv3_shadow_csp_widget.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day6 #shadow_dom_ui #trusted_types_csp #injected_ui_isolation

---

## Day 7 — Năng Lực Bổ Trợ `MV3` (Phần 1): Xử Lý Âm Thanh/Clipboard Qua `Offscreen Document` & Thanh Trợ Lý Bền Vững `Side Panel`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Offscreen Document, Side Panel API, Quy tắc mạng declarativeNetRequest, Tự động hóa đa iframe & Xét duyệt Web Store | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Duy trì bảng công cụ nghiên cứu đồng hành xuyên suốt khi chuyển qua lại giữa các tab mà không phải nạp lại trạng thái.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Năng Lực Bổ Trợ `MV3` (Phần 2): Quản Lý Quy Tắc Lọc & Chuyển Hướng Mạng Tốc Độ Cao Với `declarativeNetRequest` (Khai báo tập quy tắc tĩnh và động sửa tiêu đề yêu cầu hợp lệ mà trình duyệt thực thi ở tốc độ C++ không cần đánh thức Wo)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích thanh bên trợ lý tích hợp Offscreen xử lý nền `mv3_sidepanel_offscreen_app`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tiện ích thanh bên trợ lý tích hợp Offscreen xử lý nền `mv3_sidepanel_offscreen_app`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Duy trì bảng công cụ nghiên cứu đồng hành xuyên suốt khi chuyển qua lại giữa các tab mà không p
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Năng Lực Bổ Trợ `MV3` (Phần 1): Xử Lý Âm Thanh/Clipboard Qua `Offscreen Document` & Thanh Trợ Lý Bền Vững `Side Panel`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Duy trì bảng công cụ nghiên cứu đồng hành xuyên suốt khi chuyển qua lại giữa các tab mà không phải nạp lại trạng thái.
- Bài 2: Triển khai & kiểm chứng tự động Tiện ích thanh bên trợ lý tích hợp Offscreen xử lý nền `mv3_sidepanel_offscreen_app`
- Sản phẩm đầu ra kiểm chứng: Tiện ích thanh bên trợ lý tích hợp Offscreen xử lý nền `mv3_sidepanel_offscreen_app`

**Tags:** #j8_extensions_ide_ast_office_automation #day7 #offscreen_document #side_panel_api #companion_extension

---

## Day 8 — Năng Lực Bổ Trợ `MV3` (Phần 2): Quản Lý Quy Tắc Lọc & Chuyển Hướng Mạng Tốc Độ Cao Với `declarativeNetRequest`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Offscreen Document, Side Panel API, Quy tắc mạng declarativeNetRequest, Tự động hóa đa iframe & Xét duyệt Web Store | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khai báo tập quy tắc tĩnh và động sửa tiêu đề yêu cầu hợp lệ mà trình duyệt thực thi ở tốc độ C++ không cần đánh thức Worker.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Năng Lực Bổ Trợ `MV3` (Phần 1): Xử Lý Âm Thanh/Clipboard Qua `Offscreen Document` & Thanh Trợ Lý Bền Vững `Side Panel`): Duy trì bảng công cụ nghiên cứu đồng hành xuyên suốt khi chuyển qua lại giữa các tab mà không phải n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Mở Rộng Trình Gỡ Lỗi Với Bảng `DevTools` Tùy Chỉnh: Quan Sát Kênh Mạng & Trạng Thái Ứng Diện Theo Thời Gian Thực (Tạo thẻ kiểm tra chuyên biệt ngay bên trong cửa sổ F12 giúp đội ngũ kỹ sư soi dòng sự kiện nội bộ của sản phẩm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ quản lý quy tắc mạng phát triển nội bộ an toàn quyền riêng tư `mv3_dnr_header_manager.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ quản lý quy tắc mạng phát triển nội bộ an toàn quyền riêng tư `mv3_dnr_header_manager.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Khai báo tập quy tắc tĩnh và động sửa tiêu đề yêu cầu hợp lệ mà trình duyệt thực thi ở tốc độ C
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Năng Lực Bổ Trợ `MV3` (Phần 2): Quản Lý Quy Tắc Lọc & Chuyển Hướng Mạng Tốc Độ Cao Với `declarativeNetRequest`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khai báo tập quy tắc tĩnh và động sửa tiêu đề yêu cầu hợp lệ mà trình duyệt thực thi ở tốc độ C++ không cần đánh thức Worker.
- Bài 2: Triển khai & kiểm chứng tự động Bộ quản lý quy tắc mạng phát triển nội bộ an toàn quyền riêng tư `mv3_dnr_header_manager.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ quản lý quy tắc mạng phát triển nội bộ an toàn quyền riêng tư `mv3_dnr_header_manager.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day8 #declarative_net_request #network_rule_sets #privacy_preserving_ext

---

## Day 9 — Mở Rộng Trình Gỡ Lỗi Với Bảng `DevTools` Tùy Chỉnh: Quan Sát Kênh Mạng & Trạng Thái Ứng Diện Theo Thời Gian Thực
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Offscreen Document, Side Panel API, Quy tắc mạng declarativeNetRequest, Tự động hóa đa iframe & Xét duyệt Web Store | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo thẻ kiểm tra chuyên biệt ngay bên trong cửa sổ F12 giúp đội ngũ kỹ sư soi dòng sự kiện nội bộ của sản phẩm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Năng Lực Bổ Trợ `MV3` (Phần 1): Xử Lý Âm Thanh/Clipboard Qua `Offscreen Document` & Thanh Trợ Lý Bền Vững `Side Panel`): Duy trì bảng công cụ nghiên cứu đồng hành xuyên suốt khi chuyển qua lại giữa các tab mà không phải n; Day 8 (Năng Lực Bổ Trợ `MV3` (Phần 2): Quản Lý Quy Tắc Lọc & Chuyển Hướng Mạng Tốc Độ Cao Với `declarativeNetRequest`): Khai báo tập quy tắc tĩnh và động sửa tiêu đề yêu cầu hợp lệ mà trình duyệt thực thi ở tốc độ C++ kh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Kỹ Nghệ Tự Động Hóa Cổng Doanh Nghiệp Đa Tầng `iframe` Lồng Nhau & Mô Phỏng Chuỗi Sự Kiện Nhập Liệu Chuẩn Xác (Duyệt xuyên các khung con `all_frames: true`, kích hoạt đúng bộ lắng nghe trạng thái và chống trình duyệt giảm xung tab )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích mở rộng bảng điều khiển kiểm tra trạng thái trong `DevTools` `mv3_custom_devtools_panel`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tiện ích mở rộng bảng điều khiển kiểm tra trạng thái trong `DevTools` `mv3_custom_devtools_panel`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tạo thẻ kiểm tra chuyên biệt ngay bên trong cửa sổ F12 giúp đội ngũ kỹ sư soi dòng sự kiện nội
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Mở Rộng Trình Gỡ Lỗi Với Bảng `DevTools` Tùy Chỉnh: Quan Sát Kênh Mạng & Trạng Thái Ứng Diện Theo Thời Gian Thực
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo thẻ kiểm tra chuyên biệt ngay bên trong cửa sổ F12 giúp đội ngũ kỹ sư soi dòng sự kiện nội bộ của sản phẩm.
- Bài 2: Triển khai & kiểm chứng tự động Tiện ích mở rộng bảng điều khiển kiểm tra trạng thái trong `DevTools` `mv3_custom_devtools_panel`
- Sản phẩm đầu ra kiểm chứng: Tiện ích mở rộng bảng điều khiển kiểm tra trạng thái trong `DevTools` `mv3_custom_devtools_panel`

**Tags:** #j8_extensions_ide_ast_office_automation #day9 #devtools_panel_ext #inspected_window #developer_tooling_ext

---

## Day 10 — Kỹ Nghệ Tự Động Hóa Cổng Doanh Nghiệp Đa Tầng `iframe` Lồng Nhau & Mô Phỏng Chuỗi Sự Kiện Nhập Liệu Chuẩn Xác
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Offscreen Document, Side Panel API, Quy tắc mạng declarativeNetRequest, Tự động hóa đa iframe & Xét duyệt Web Store | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Duyệt xuyên các khung con `all_frames: true`, kích hoạt đúng bộ lắng nghe trạng thái và chống trình duyệt giảm xung tab ẩn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Năng Lực Bổ Trợ `MV3` (Phần 1): Xử Lý Âm Thanh/Clipboard Qua `Offscreen Document` & Thanh Trợ Lý Bền Vững `Side Panel`): Duy trì bảng công cụ nghiên cứu đồng hành xuyên suốt khi chuyển qua lại giữa các tab mà không phải n; Day 8 (Năng Lực Bổ Trợ `MV3` (Phần 2): Quản Lý Quy Tắc Lọc & Chuyển Hướng Mạng Tốc Độ Cao Với `declarativeNetRequest`): Khai báo tập quy tắc tĩnh và động sửa tiêu đề yêu cầu hợp lệ mà trình duyệt thực thi ở tốc độ C++ kh; Day 9 (Mở Rộng Trình Gỡ Lỗi Với Bảng `DevTools` Tùy Chỉnh: Quan Sát Kênh Mạng & Trạng Thái Ứng Diện Theo Thời Gian Thực): Tạo thẻ kiểm tra chuyên biệt ngay bên trong cửa sổ F12 giúp đội ngũ kỹ sư soi dòng sự kiện nội bộ củ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Kiểm Toán Quyền Tối Thiểu `activeTab`, Chống Lỗi `Extension context invalidated` Khi Cập Nhật & Chuẩn Xét Duyệt Store (Tự động phát hiện tiện ích vừa nâng cấp để tháo gỡ sạch các bộ lắng nghe mồ côi trên tab đang mở không quăng lỗi đỏ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình điều phối thao tác hàng loạt xuyên đa khung doanh nghiệp `mv3_nested_iframe_orchestrator.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình điều phối thao tác hàng loạt xuyên đa khung doanh nghiệp `mv3_nested_iframe_orchestrator.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Duyệt xuyên các khung con `all_frames: true`, kích hoạt đúng bộ lắng nghe trạng thái và chống t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kỹ Nghệ Tự Động Hóa Cổng Doanh Nghiệp Đa Tầng `iframe` Lồng Nhau & Mô Phỏng Chuỗi Sự Kiện Nhập Liệu Chuẩn Xác
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Duyệt xuyên các khung con `all_frames: true`, kích hoạt đúng bộ lắng nghe trạng thái và chống trình duyệt giảm xung tab ẩn.
- Bài 2: Triển khai & kiểm chứng tự động Trình điều phối thao tác hàng loạt xuyên đa khung doanh nghiệp `mv3_nested_iframe_orchestrator.ts`
- Sản phẩm đầu ra kiểm chứng: Trình điều phối thao tác hàng loạt xuyên đa khung doanh nghiệp `mv3_nested_iframe_orchestrator.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day10 #nested_iframes #synthetic_input_events #background_tab_throttling

---

## Day 11 — Kiểm Toán Quyền Tối Thiểu `activeTab`, Chống Lỗi `Extension context invalidated` Khi Cập Nhật & Chuẩn Xét Duyệt Store
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Offscreen Document, Side Panel API, Quy tắc mạng declarativeNetRequest, Tự động hóa đa iframe & Xét duyệt Web Store | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động phát hiện tiện ích vừa nâng cấp để tháo gỡ sạch các bộ lắng nghe mồ côi trên tab đang mở không quăng lỗi đỏ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Năng Lực Bổ Trợ `MV3` (Phần 1): Xử Lý Âm Thanh/Clipboard Qua `Offscreen Document` & Thanh Trợ Lý Bền Vững `Side Panel`): Duy trì bảng công cụ nghiên cứu đồng hành xuyên suốt khi chuyển qua lại giữa các tab mà không phải n; Day 8 (Năng Lực Bổ Trợ `MV3` (Phần 2): Quản Lý Quy Tắc Lọc & Chuyển Hướng Mạng Tốc Độ Cao Với `declarativeNetRequest`): Khai báo tập quy tắc tĩnh và động sửa tiêu đề yêu cầu hợp lệ mà trình duyệt thực thi ở tốc độ C++ kh; Day 9 (Mở Rộng Trình Gỡ Lỗi Với Bảng `DevTools` Tùy Chỉnh: Quan Sát Kênh Mạng & Trạng Thái Ứng Diện Theo Thời Gian Thực): Tạo thẻ kiểm tra chuyên biệt ngay bên trong cửa sổ F12 giúp đội ngũ kỹ sư soi dòng sự kiện nội bộ củ; Day 10 (Kỹ Nghệ Tự Động Hóa Cổng Doanh Nghiệp Đa Tầng `iframe` Lồng Nhau & Mô Phỏng Chuỗi Sự Kiện Nhập Liệu Chuẩn Xác): Duyệt xuyên các khung con `all_frames: true`, kích hoạt đúng bộ lắng nghe trạng thái và chống trình 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Service Worker`, `Shadow DOM`, `TrustedHTML`, `Side Panel` & Đa Khung Trong `MV3` (Tổng hợp trọn bộ kiến trúc tiện ích mở rộng bền bỉ chạy liên tục nhiều ngày không rò rỉ bộ nhớ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm định quyền hạn và tự phục hồi ngữ cảnh tiện ích `mv3_context_guard_audit.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ kiểm định quyền hạn và tự phục hồi ngữ cảnh tiện ích `mv3_context_guard_audit.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động phát hiện tiện ích vừa nâng cấp để tháo gỡ sạch các bộ lắng nghe mồ côi trên tab đang m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiểm Toán Quyền Tối Thiểu `activeTab`, Chống Lỗi `Extension context invalidated` Khi Cập Nhật & Chuẩn Xét Duyệt Store
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động phát hiện tiện ích vừa nâng cấp để tháo gỡ sạch các bộ lắng nghe mồ côi trên tab đang mở không quăng lỗi đỏ.
- Bài 2: Triển khai & kiểm chứng tự động Bộ kiểm định quyền hạn và tự phục hồi ngữ cảnh tiện ích `mv3_context_guard_audit.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm định quyền hạn và tự phục hồi ngữ cảnh tiện ích `mv3_context_guard_audit.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day11 #least_privilege_mv3 #context_invalidated_fix #webstore_review

---

## Day 12 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Service Worker`, `Shadow DOM`, `TrustedHTML`, `Side Panel` & Đa Khung Trong `MV3`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` | Unit: Offscreen Document, Side Panel API, Quy tắc mạng declarativeNetRequest, Tự động hóa đa iframe & Xét duyệt Web Store | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp trọn bộ kiến trúc tiện ích mở rộng bền bỉ chạy liên tục nhiều ngày không rò rỉ bộ nhớ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (Năng Lực Bổ Trợ `MV3` (Phần 2): Quản Lý Quy Tắc Lọc & Chuyển Hướng Mạng Tốc Độ Cao Với `declarativeNetRequest`): Khai báo tập quy tắc tĩnh và động sửa tiêu đề yêu cầu hợp lệ mà trình duyệt thực thi ở tốc độ C++ kh; Day 9 (Mở Rộng Trình Gỡ Lỗi Với Bảng `DevTools` Tùy Chỉnh: Quan Sát Kênh Mạng & Trạng Thái Ứng Diện Theo Thời Gian Thực): Tạo thẻ kiểm tra chuyên biệt ngay bên trong cửa sổ F12 giúp đội ngũ kỹ sư soi dòng sự kiện nội bộ củ; Day 10 (Kỹ Nghệ Tự Động Hóa Cổng Doanh Nghiệp Đa Tầng `iframe` Lồng Nhau & Mô Phỏng Chuỗi Sự Kiện Nhập Liệu Chuẩn Xác): Duyệt xuyên các khung con `all_frames: true`, kích hoạt đúng bộ lắng nghe trạng thái và chống trình ; Day 11 (Kiểm Toán Quyền Tối Thiểu `activeTab`, Chống Lỗi `Extension context invalidated` Khi Cập Nhật & Chuẩn Xét Duyệt Store): Tự động phát hiện tiện ích vừa nâng cấp để tháo gỡ sạch các bộ lắng nghe mồ côi trên tab đang mở khô
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói khởi tạo tiện ích trình duyệt chuẩn thương mại `ch01_mv3_store_ready_template`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Gói khởi tạo tiện ích trình duyệt chuẩn thương mại `ch01_mv3_store_ready_template`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tổng hợp trọn bộ kiến trúc tiện ích mở rộng bền bỉ chạy liên tục nhiều ngày không rò rỉ bộ nhớ.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Service Worker`, `Shadow DOM`, `TrustedHTML`, `Side Panel` & Đa Khung Trong `MV3`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp trọn bộ kiến trúc tiện ích mở rộng bền bỉ chạy liên tục nhiều ngày không rò rỉ bộ nhớ.
- Bài 2: Triển khai & kiểm chứng tự động Gói khởi tạo tiện ích trình duyệt chuẩn thương mại `ch01_mv3_store_ready_template`
- Sản phẩm đầu ra kiểm chứng: Gói khởi tạo tiện ích trình duyệt chuẩn thương mại `ch01_mv3_store_ready_template`

**Tags:** #j8_extensions_ide_ast_office_automation #day12 #review #chrome_extensions #manifest_v3 #csp_shadow_dom

---

# Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter`

## Day 13 — Kiến Trúc `Extension Host` Của `VS Code`: Kích Hoạt Lười Biếng, Đăng Ký Lệnh, Phím Tắt & Cây Điều Hướng `TreeDataProvider`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giữ thời gian khởi động của trình soạn thảo bằng 0ms cho tới đúng lúc mở dự án phù hợp và cập nhật từng nhánh cây mượt mà.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Tương Tác Trực Tiếp Trên Trình Soạn Thảo (Phần 1): Bóng Đèn Sửa Nhanh `CodeActionProvider` & Tái Cấu Trúc Đoạn Đang Chọn (Đề xuất thao tác sửa lỗi hoặc trích xuất hàm tự động ngay tại vị trí con trỏ chỉ bằng tổ hợp phím `Ctrl+.`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích thanh bên quản lý kiến trúc dự án & chạy tác vụ nhanh `vscode_workspace_navigator`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tiện ích thanh bên quản lý kiến trúc dự án & chạy tác vụ nhanh `vscode_workspace_navigator`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giữ thời gian khởi động của trình soạn thảo bằng 0ms cho tới đúng lúc mở dự án phù hợp và cập n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiến Trúc `Extension Host` Của `VS Code`: Kích Hoạt Lười Biếng, Đăng Ký Lệnh, Phím Tắt & Cây Điều Hướng `TreeDataProvider`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ thời gian khởi động của trình soạn thảo bằng 0ms cho tới đúng lúc mở dự án phù hợp và cập nhật từng nhánh cây mượt mà.
- Bài 2: Triển khai & kiểm chứng tự động Tiện ích thanh bên quản lý kiến trúc dự án & chạy tác vụ nhanh `vscode_workspace_navigator`
- Sản phẩm đầu ra kiểm chứng: Tiện ích thanh bên quản lý kiến trúc dự án & chạy tác vụ nhanh `vscode_workspace_navigator`

**Tags:** #j8_extensions_ide_ast_office_automation #day13 #vscode_extension_host #tree_data_provider #activation_events

---

## Day 14 — Tương Tác Trực Tiếp Trên Trình Soạn Thảo (Phần 1): Bóng Đèn Sửa Nhanh `CodeActionProvider` & Tái Cấu Trúc Đoạn Đang Chọn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đề xuất thao tác sửa lỗi hoặc trích xuất hàm tự động ngay tại vị trí con trỏ chỉ bằng tổ hợp phím `Ctrl+.`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Kiến Trúc `Extension Host` Của `VS Code`: Kích Hoạt Lười Biếng, Đăng Ký Lệnh, Phím Tắt & Cây Điều Hướng `TreeDataProvider`): Giữ thời gian khởi động của trình soạn thảo bằng 0ms cho tới đúng lúc mở dự án phù hợp và cập nhật t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Tương Tác Trình Soạn Thảo (Phần 2): Hiển Thị Chỉ Số Trực Tiếp Bằng `CodeLens` & Tô Nền Cảnh Báo Qua `TextEditorDecorationType` (Hiển thị số lượng nơi gọi hàm, nút bấm chạy kiểm thử đơn lẻ ngay phía trên tên hàm và chú thích độ phức tạp cuối dòng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ thao tác sửa mã nhanh tự động cho đội ngũ `vscode_quickfix_actions.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ thao tác sửa mã nhanh tự động cho đội ngũ `vscode_quickfix_actions.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đề xuất thao tác sửa lỗi hoặc trích xuất hàm tự động ngay tại vị trí con trỏ chỉ bằng tổ hợp ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tương Tác Trực Tiếp Trên Trình Soạn Thảo (Phần 1): Bóng Đèn Sửa Nhanh `CodeActionProvider` & Tái Cấu Trúc Đoạn Đang Chọn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đề xuất thao tác sửa lỗi hoặc trích xuất hàm tự động ngay tại vị trí con trỏ chỉ bằng tổ hợp phím `Ctrl+.`.
- Bài 2: Triển khai & kiểm chứng tự động Bộ thao tác sửa mã nhanh tự động cho đội ngũ `vscode_quickfix_actions.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ thao tác sửa mã nhanh tự động cho đội ngũ `vscode_quickfix_actions.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day14 #code_actions #workspace_edit_vscode #automated_quickfix

---

## Day 15 — Tương Tác Trình Soạn Thảo (Phần 2): Hiển Thị Chỉ Số Trực Tiếp Bằng `CodeLens` & Tô Nền Cảnh Báo Qua `TextEditorDecorationType`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiển thị số lượng nơi gọi hàm, nút bấm chạy kiểm thử đơn lẻ ngay phía trên tên hàm và chú thích độ phức tạp cuối dòng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Kiến Trúc `Extension Host` Của `VS Code`: Kích Hoạt Lười Biếng, Đăng Ký Lệnh, Phím Tắt & Cây Điều Hướng `TreeDataProvider`): Giữ thời gian khởi động của trình soạn thảo bằng 0ms cho tới đúng lúc mở dự án phù hợp và cập nhật t; Day 14 (Tương Tác Trực Tiếp Trên Trình Soạn Thảo (Phần 1): Bóng Đèn Sửa Nhanh `CodeActionProvider` & Tái Cấu Trúc Đoạn Đang Chọn): Đề xuất thao tác sửa lỗi hoặc trích xuất hàm tự động ngay tại vị trí con trỏ chỉ bằng tổ hợp phím `C
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Xây Dựng Bảng Giao Diện Tùy Biến Trong IDE Với `WebviewPanel`: Cầu Nối Tin Nhắn Có Kiểu, Lưu Trạng Thái & Khóa `Nonce CSP` (Nhúng biểu đồ kiến trúc hoặc trình thiết kế trực quan đồng bộ hai chiều với tệp mã nguồn đang mở một cách an toàn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích hiển thị chỉ số chất lượng mã trực quan `vscode_codelens_metrics`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tiện ích hiển thị chỉ số chất lượng mã trực quan `vscode_codelens_metrics`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiển thị số lượng nơi gọi hàm, nút bấm chạy kiểm thử đơn lẻ ngay phía trên tên hàm và chú thích
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tương Tác Trình Soạn Thảo (Phần 2): Hiển Thị Chỉ Số Trực Tiếp Bằng `CodeLens` & Tô Nền Cảnh Báo Qua `TextEditorDecorationType`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị số lượng nơi gọi hàm, nút bấm chạy kiểm thử đơn lẻ ngay phía trên tên hàm và chú thích độ phức tạp cuối dòng.
- Bài 2: Triển khai & kiểm chứng tự động Tiện ích hiển thị chỉ số chất lượng mã trực quan `vscode_codelens_metrics`
- Sản phẩm đầu ra kiểm chứng: Tiện ích hiển thị chỉ số chất lượng mã trực quan `vscode_codelens_metrics`

**Tags:** #j8_extensions_ide_ast_office_automation #day15 #codelens_provider #editor_decorations #inline_code_metrics

---

## Day 16 — Xây Dựng Bảng Giao Diện Tùy Biến Trong IDE Với `WebviewPanel`: Cầu Nối Tin Nhắn Có Kiểu, Lưu Trạng Thái & Khóa `Nonce CSP`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nhúng biểu đồ kiến trúc hoặc trình thiết kế trực quan đồng bộ hai chiều với tệp mã nguồn đang mở một cách an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Kiến Trúc `Extension Host` Của `VS Code`: Kích Hoạt Lười Biếng, Đăng Ký Lệnh, Phím Tắt & Cây Điều Hướng `TreeDataProvider`): Giữ thời gian khởi động của trình soạn thảo bằng 0ms cho tới đúng lúc mở dự án phù hợp và cập nhật t; Day 14 (Tương Tác Trực Tiếp Trên Trình Soạn Thảo (Phần 1): Bóng Đèn Sửa Nhanh `CodeActionProvider` & Tái Cấu Trúc Đoạn Đang Chọn): Đề xuất thao tác sửa lỗi hoặc trích xuất hàm tự động ngay tại vị trí con trỏ chỉ bằng tổ hợp phím `C; Day 15 (Tương Tác Trình Soạn Thảo (Phần 2): Hiển Thị Chỉ Số Trực Tiếp Bằng `CodeLens` & Tô Nền Cảnh Báo Qua `TextEditorDecorationType`): Hiển thị số lượng nơi gọi hàm, nút bấm chạy kiểm thử đơn lẻ ngay phía trên tên hàm và chú thích độ p
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Xây Dựng Máy Chủ `Language Server Protocol (LSP)` (Phần 1): Giao Tiếp `JSON-RPC` & Đồng Bộ Thay Đổi Văn Bản Gia Tăng (Tách toàn bộ phân tích nặng sang tiến trình riêng và cập nhật bộ đệm văn bản chính xác theo từng vùng ký tự người dùng v)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng trực quan hóa phụ thuộc mô-đun bên trong VS Code `vscode_secure_webview_graph`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bảng trực quan hóa phụ thuộc mô-đun bên trong VS Code `vscode_secure_webview_graph`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Nhúng biểu đồ kiến trúc hoặc trình thiết kế trực quan đồng bộ hai chiều với tệp mã nguồn đang m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xây Dựng Bảng Giao Diện Tùy Biến Trong IDE Với `WebviewPanel`: Cầu Nối Tin Nhắn Có Kiểu, Lưu Trạng Thái & Khóa `Nonce CSP`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhúng biểu đồ kiến trúc hoặc trình thiết kế trực quan đồng bộ hai chiều với tệp mã nguồn đang mở một cách an toàn.
- Bài 2: Triển khai & kiểm chứng tự động Bảng trực quan hóa phụ thuộc mô-đun bên trong VS Code `vscode_secure_webview_graph`
- Sản phẩm đầu ra kiểm chứng: Bảng trực quan hóa phụ thuộc mô-đun bên trong VS Code `vscode_secure_webview_graph`

**Tags:** #j8_extensions_ide_ast_office_automation #day16 #vscode_webview_csp #webview_messaging #custom_editors_ide

---

## Day 17 — Xây Dựng Máy Chủ `Language Server Protocol (LSP)` (Phần 1): Giao Tiếp `JSON-RPC` & Đồng Bộ Thay Đổi Văn Bản Gia Tăng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách toàn bộ phân tích nặng sang tiến trình riêng và cập nhật bộ đệm văn bản chính xác theo từng vùng ký tự người dùng vừa sửa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Kiến Trúc `Extension Host` Của `VS Code`: Kích Hoạt Lười Biếng, Đăng Ký Lệnh, Phím Tắt & Cây Điều Hướng `TreeDataProvider`): Giữ thời gian khởi động của trình soạn thảo bằng 0ms cho tới đúng lúc mở dự án phù hợp và cập nhật t; Day 14 (Tương Tác Trực Tiếp Trên Trình Soạn Thảo (Phần 1): Bóng Đèn Sửa Nhanh `CodeActionProvider` & Tái Cấu Trúc Đoạn Đang Chọn): Đề xuất thao tác sửa lỗi hoặc trích xuất hàm tự động ngay tại vị trí con trỏ chỉ bằng tổ hợp phím `C; Day 15 (Tương Tác Trình Soạn Thảo (Phần 2): Hiển Thị Chỉ Số Trực Tiếp Bằng `CodeLens` & Tô Nền Cảnh Báo Qua `TextEditorDecorationType`): Hiển thị số lượng nơi gọi hàm, nút bấm chạy kiểm thử đơn lẻ ngay phía trên tên hàm và chú thích độ p; Day 16 (Xây Dựng Bảng Giao Diện Tùy Biến Trong IDE Với `WebviewPanel`: Cầu Nối Tin Nhắn Có Kiểu, Lưu Trạng Thái & Khóa `Nonce CSP`): Nhúng biểu đồ kiến trúc hoặc trình thiết kế trực quan đồng bộ hai chiều với tệp mã nguồn đang mở một
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Xây Dựng Máy Chủ `LSP` (Phần 2): Gợi Ý Ngữ Cảnh `Completion`, Chú Thích Nổi `Hover` & Gạch Chân Chẩn Đoán Lỗi Thời Gian Thực (Trả danh sách từ khóa, chữ ký tham số hàm và tài liệu Markdown dưới 5ms ngay khi lập trình viên gõ dấu chấm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nhân giao thức và quản lý tài liệu mở cho máy chủ `LSP` `lsp_document_sync_core.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Nhân giao thức và quản lý tài liệu mở cho máy chủ `LSP` `lsp_document_sync_core.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tách toàn bộ phân tích nặng sang tiến trình riêng và cập nhật bộ đệm văn bản chính xác theo từn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xây Dựng Máy Chủ `Language Server Protocol (LSP)` (Phần 1): Giao Tiếp `JSON-RPC` & Đồng Bộ Thay Đổi Văn Bản Gia Tăng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách toàn bộ phân tích nặng sang tiến trình riêng và cập nhật bộ đệm văn bản chính xác theo từng vùng ký tự người dùng vừa sửa.
- Bài 2: Triển khai & kiểm chứng tự động Nhân giao thức và quản lý tài liệu mở cho máy chủ `LSP` `lsp_document_sync_core.ts`
- Sản phẩm đầu ra kiểm chứng: Nhân giao thức và quản lý tài liệu mở cho máy chủ `LSP` `lsp_document_sync_core.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day17 #language_server_protocol #incremental_text_sync #jsonrpc_transport

---

## Day 18 — Xây Dựng Máy Chủ `LSP` (Phần 2): Gợi Ý Ngữ Cảnh `Completion`, Chú Thích Nổi `Hover` & Gạch Chân Chẩn Đoán Lỗi Thời Gian Thực
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Trả danh sách từ khóa, chữ ký tham số hàm và tài liệu Markdown dưới 5ms ngay khi lập trình viên gõ dấu chấm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Tương Tác Trực Tiếp Trên Trình Soạn Thảo (Phần 1): Bóng Đèn Sửa Nhanh `CodeActionProvider` & Tái Cấu Trúc Đoạn Đang Chọn): Đề xuất thao tác sửa lỗi hoặc trích xuất hàm tự động ngay tại vị trí con trỏ chỉ bằng tổ hợp phím `C; Day 15 (Tương Tác Trình Soạn Thảo (Phần 2): Hiển Thị Chỉ Số Trực Tiếp Bằng `CodeLens` & Tô Nền Cảnh Báo Qua `TextEditorDecorationType`): Hiển thị số lượng nơi gọi hàm, nút bấm chạy kiểm thử đơn lẻ ngay phía trên tên hàm và chú thích độ p; Day 16 (Xây Dựng Bảng Giao Diện Tùy Biến Trong IDE Với `WebviewPanel`: Cầu Nối Tin Nhắn Có Kiểu, Lưu Trạng Thái & Khóa `Nonce CSP`): Nhúng biểu đồ kiến trúc hoặc trình thiết kế trực quan đồng bộ hai chiều với tệp mã nguồn đang mở một; Day 17 (Xây Dựng Máy Chủ `Language Server Protocol (LSP)` (Phần 1): Giao Tiếp `JSON-RPC` & Đồng Bộ Thay Đổi Văn Bản Gia Tăng): Tách toàn bộ phân tích nặng sang tiến trình riêng và cập nhật bộ đệm văn bản chính xác theo từng vùn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Xây Dựng Máy Chủ `LSP` (Phần 3): Nhảy Tới Định Nghĩa (`Go to Definition`), Tìm Tham Chiếu & Đổi Tên Ký Hiệu Xuyên Nhiều Tệp (Xây dựng đồ thị tham chiếu toàn không gian làm việc để trả về bản xem trước thay đổi an toàn trước khi đổi tên hàm hoặc )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy chủ ngôn ngữ gợi ý mã và tài liệu cho DSL quy trình `workflow_dsl_lsp_features.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Máy chủ ngôn ngữ gợi ý mã và tài liệu cho DSL quy trình `workflow_dsl_lsp_features.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Trả danh sách từ khóa, chữ ký tham số hàm và tài liệu Markdown dưới 5ms ngay khi lập trình viên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xây Dựng Máy Chủ `LSP` (Phần 2): Gợi Ý Ngữ Cảnh `Completion`, Chú Thích Nổi `Hover` & Gạch Chân Chẩn Đoán Lỗi Thời Gian Thực
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trả danh sách từ khóa, chữ ký tham số hàm và tài liệu Markdown dưới 5ms ngay khi lập trình viên gõ dấu chấm.
- Bài 2: Triển khai & kiểm chứng tự động Máy chủ ngôn ngữ gợi ý mã và tài liệu cho DSL quy trình `workflow_dsl_lsp_features.ts`
- Sản phẩm đầu ra kiểm chứng: Máy chủ ngôn ngữ gợi ý mã và tài liệu cho DSL quy trình `workflow_dsl_lsp_features.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day18 #lsp_completion #hover_documentation #realtime_diagnostics

---

## Day 19 — Xây Dựng Máy Chủ `LSP` (Phần 3): Nhảy Tới Định Nghĩa (`Go to Definition`), Tìm Tham Chiếu & Đổi Tên Ký Hiệu Xuyên Nhiều Tệp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây dựng đồ thị tham chiếu toàn không gian làm việc để trả về bản xem trước thay đổi an toàn trước khi đổi tên hàm hoặc biến.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (Tương Tác Trình Soạn Thảo (Phần 2): Hiển Thị Chỉ Số Trực Tiếp Bằng `CodeLens` & Tô Nền Cảnh Báo Qua `TextEditorDecorationType`): Hiển thị số lượng nơi gọi hàm, nút bấm chạy kiểm thử đơn lẻ ngay phía trên tên hàm và chú thích độ p; Day 16 (Xây Dựng Bảng Giao Diện Tùy Biến Trong IDE Với `WebviewPanel`: Cầu Nối Tin Nhắn Có Kiểu, Lưu Trạng Thái & Khóa `Nonce CSP`): Nhúng biểu đồ kiến trúc hoặc trình thiết kế trực quan đồng bộ hai chiều với tệp mã nguồn đang mở một; Day 17 (Xây Dựng Máy Chủ `Language Server Protocol (LSP)` (Phần 1): Giao Tiếp `JSON-RPC` & Đồng Bộ Thay Đổi Văn Bản Gia Tăng): Tách toàn bộ phân tích nặng sang tiến trình riêng và cập nhật bộ đệm văn bản chính xác theo từng vùn; Day 18 (Xây Dựng Máy Chủ `LSP` (Phần 2): Gợi Ý Ngữ Cảnh `Completion`, Chú Thích Nổi `Hover` & Gạch Chân Chẩn Đoán Lỗi Thời Gian Thực): Trả danh sách từ khóa, chữ ký tham số hàm và tài liệu Markdown dưới 5ms ngay khi lập trình viên gõ d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Phân Tích Cú Pháp Gia Tăng Chịu Lỗi Gõ Dở Dưới 1ms Với `Tree-sitter` WASM & Truy Vấn Hình Mẫu `S-Expression` (Giữ nguyên cây cú pháp của 99% tệp không đổi và khoanh vùng nút lỗi cục bộ để gợi ý thông minh không bị tắt khi gõ thiếu)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun điều hướng và tái cấu trúc đa tệp cho máy chủ `LSP` `lsp_workspace_refactor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun điều hướng và tái cấu trúc đa tệp cho máy chủ `LSP` `lsp_workspace_refactor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xây dựng đồ thị tham chiếu toàn không gian làm việc để trả về bản xem trước thay đổi an toàn tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xây Dựng Máy Chủ `LSP` (Phần 3): Nhảy Tới Định Nghĩa (`Go to Definition`), Tìm Tham Chiếu & Đổi Tên Ký Hiệu Xuyên Nhiều Tệp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng đồ thị tham chiếu toàn không gian làm việc để trả về bản xem trước thay đổi an toàn trước khi đổi tên hàm hoặc biến.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun điều hướng và tái cấu trúc đa tệp cho máy chủ `LSP` `lsp_workspace_refactor.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun điều hướng và tái cấu trúc đa tệp cho máy chủ `LSP` `lsp_workspace_refactor.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day19 #lsp_rename_refactor #go_to_definition #workspace_symbols

---

## Day 20 — Phân Tích Cú Pháp Gia Tăng Chịu Lỗi Gõ Dở Dưới 1ms Với `Tree-sitter` WASM & Truy Vấn Hình Mẫu `S-Expression`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giữ nguyên cây cú pháp của 99% tệp không đổi và khoanh vùng nút lỗi cục bộ để gợi ý thông minh không bị tắt khi gõ thiếu ngoặc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (Xây Dựng Bảng Giao Diện Tùy Biến Trong IDE Với `WebviewPanel`: Cầu Nối Tin Nhắn Có Kiểu, Lưu Trạng Thái & Khóa `Nonce CSP`): Nhúng biểu đồ kiến trúc hoặc trình thiết kế trực quan đồng bộ hai chiều với tệp mã nguồn đang mở một; Day 17 (Xây Dựng Máy Chủ `Language Server Protocol (LSP)` (Phần 1): Giao Tiếp `JSON-RPC` & Đồng Bộ Thay Đổi Văn Bản Gia Tăng): Tách toàn bộ phân tích nặng sang tiến trình riêng và cập nhật bộ đệm văn bản chính xác theo từng vùn; Day 18 (Xây Dựng Máy Chủ `LSP` (Phần 2): Gợi Ý Ngữ Cảnh `Completion`, Chú Thích Nổi `Hover` & Gạch Chân Chẩn Đoán Lỗi Thời Gian Thực): Trả danh sách từ khóa, chữ ký tham số hàm và tài liệu Markdown dưới 5ms ngay khi lập trình viên gõ d; Day 19 (Xây Dựng Máy Chủ `LSP` (Phần 3): Nhảy Tới Định Nghĩa (`Go to Definition`), Tìm Tham Chiếu & Đổi Tên Ký Hiệu Xuyên Nhiều Tệp): Xây dựng đồ thị tham chiếu toàn không gian làm việc để trả về bản xem trước thay đổi an toàn trước k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Đóng Gói Tiện Ích `.vsix` Độc Lập & Gỡ Bẫy Mất Định Danh Nhà Phát Hành, Nghẽn `Extension Host` Hoặc Đụng Phím Tắt (Kiểm định trọn vẹn manifest, kích thước gói đóng bằng esbuild và đo thời gian kích hoạt dưới 50ms trước khi phân phối.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy chủ ngôn ngữ tích hợp `Tree-sitter` tốc độ cao `treesitter_lsp_extension`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Máy chủ ngôn ngữ tích hợp `Tree-sitter` tốc độ cao `treesitter_lsp_extension`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giữ nguyên cây cú pháp của 99% tệp không đổi và khoanh vùng nút lỗi cục bộ để gợi ý thông minh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phân Tích Cú Pháp Gia Tăng Chịu Lỗi Gõ Dở Dưới 1ms Với `Tree-sitter` WASM & Truy Vấn Hình Mẫu `S-Expression`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ nguyên cây cú pháp của 99% tệp không đổi và khoanh vùng nút lỗi cục bộ để gợi ý thông minh không bị tắt khi gõ thiếu ngoặc.
- Bài 2: Triển khai & kiểm chứng tự động Máy chủ ngôn ngữ tích hợp `Tree-sitter` tốc độ cao `treesitter_lsp_extension`
- Sản phẩm đầu ra kiểm chứng: Máy chủ ngôn ngữ tích hợp `Tree-sitter` tốc độ cao `treesitter_lsp_extension`

**Tags:** #j8_extensions_ide_ast_office_automation #day20 #tree_sitter_wasm #error_recovery_parsing #sexp_queries

---

## Day 21 — Đóng Gói Tiện Ích `.vsix` Độc Lập & Gỡ Bẫy Mất Định Danh Nhà Phát Hành, Nghẽn `Extension Host` Hoặc Đụng Phím Tắt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kiểm định trọn vẹn manifest, kích thước gói đóng bằng esbuild và đo thời gian kích hoạt dưới 50ms trước khi phân phối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 17 (Xây Dựng Máy Chủ `Language Server Protocol (LSP)` (Phần 1): Giao Tiếp `JSON-RPC` & Đồng Bộ Thay Đổi Văn Bản Gia Tăng): Tách toàn bộ phân tích nặng sang tiến trình riêng và cập nhật bộ đệm văn bản chính xác theo từng vùn; Day 18 (Xây Dựng Máy Chủ `LSP` (Phần 2): Gợi Ý Ngữ Cảnh `Completion`, Chú Thích Nổi `Hover` & Gạch Chân Chẩn Đoán Lỗi Thời Gian Thực): Trả danh sách từ khóa, chữ ký tham số hàm và tài liệu Markdown dưới 5ms ngay khi lập trình viên gõ d; Day 19 (Xây Dựng Máy Chủ `LSP` (Phần 3): Nhảy Tới Định Nghĩa (`Go to Definition`), Tìm Tham Chiếu & Đổi Tên Ký Hiệu Xuyên Nhiều Tệp): Xây dựng đồ thị tham chiếu toàn không gian làm việc để trả về bản xem trước thay đổi an toàn trước k; Day 20 (Phân Tích Cú Pháp Gia Tăng Chịu Lỗi Gõ Dở Dưới 1ms Với `Tree-sitter` WASM & Truy Vấn Hình Mẫu `S-Expression`): Giữ nguyên cây cú pháp của 99% tệp không đổi và khoanh vùng nút lỗi cục bộ để gợi ý thông minh không
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Tiện Ích `VS Code`, Giao Diện `Webview`, Máy Chủ `LSP` & Bộ Phân Tích `Tree-sitter` (Kiểm thử đầu-cuối tiện ích trình soạn thảo từ gợi ý mã, chẩn đoán lỗi gạch chân đỏ tới đổi tên ký hiệu xuyên nhiều tệp.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Quy trình kiểm toán hiệu năng và đóng gói `.vsix` sạch lỗi `vsix_packager_audit.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Quy trình kiểm toán hiệu năng và đóng gói `.vsix` sạch lỗi `vsix_packager_audit.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kiểm định trọn vẹn manifest, kích thước gói đóng bằng esbuild và đo thời gian kích hoạt dưới 50
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đóng Gói Tiện Ích `.vsix` Độc Lập & Gỡ Bẫy Mất Định Danh Nhà Phát Hành, Nghẽn `Extension Host` Hoặc Đụng Phím Tắt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm định trọn vẹn manifest, kích thước gói đóng bằng esbuild và đo thời gian kích hoạt dưới 50ms trước khi phân phối.
- Bài 2: Triển khai & kiểm chứng tự động Quy trình kiểm toán hiệu năng và đóng gói `.vsix` sạch lỗi `vsix_packager_audit.ts`
- Sản phẩm đầu ra kiểm chứng: Quy trình kiểm toán hiệu năng và đóng gói `.vsix` sạch lỗi `vsix_packager_audit.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day21 #vsix_packaging #extension_host_perf #publisher_manifest

---

## Day 22 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Tiện Ích `VS Code`, Giao Diện `Webview`, Máy Chủ `LSP` & Bộ Phân Tích `Tree-sitter`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` | Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kiểm thử đầu-cuối tiện ích trình soạn thảo từ gợi ý mã, chẩn đoán lỗi gạch chân đỏ tới đổi tên ký hiệu xuyên nhiều tệp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Xây Dựng Máy Chủ `LSP` (Phần 2): Gợi Ý Ngữ Cảnh `Completion`, Chú Thích Nổi `Hover` & Gạch Chân Chẩn Đoán Lỗi Thời Gian Thực): Trả danh sách từ khóa, chữ ký tham số hàm và tài liệu Markdown dưới 5ms ngay khi lập trình viên gõ d; Day 19 (Xây Dựng Máy Chủ `LSP` (Phần 3): Nhảy Tới Định Nghĩa (`Go to Definition`), Tìm Tham Chiếu & Đổi Tên Ký Hiệu Xuyên Nhiều Tệp): Xây dựng đồ thị tham chiếu toàn không gian làm việc để trả về bản xem trước thay đổi an toàn trước k; Day 20 (Phân Tích Cú Pháp Gia Tăng Chịu Lỗi Gõ Dở Dưới 1ms Với `Tree-sitter` WASM & Truy Vấn Hình Mẫu `S-Expression`): Giữ nguyên cây cú pháp của 99% tệp không đổi và khoanh vùng nút lỗi cục bộ để gợi ý thông minh không; Day 21 (Đóng Gói Tiện Ích `.vsix` Độc Lập & Gỡ Bẫy Mất Định Danh Nhà Phát Hành, Nghẽn `Extension Host` Hoặc Đụng Phím Tắt): Kiểm định trọn vẹn manifest, kích thước gói đóng bằng esbuild và đo thời gian kích hoạt dưới 50ms tr
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ công cụ IDE thông minh đóng gói chuẩn sẵn sàng cài đặt `ch02_vscode_lsp_extension`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ công cụ IDE thông minh đóng gói chuẩn sẵn sàng cài đặt `ch02_vscode_lsp_extension`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kiểm thử đầu-cuối tiện ích trình soạn thảo từ gợi ý mã, chẩn đoán lỗi gạch chân đỏ tới đổi tên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Tiện Ích `VS Code`, Giao Diện `Webview`, Máy Chủ `LSP` & Bộ Phân Tích `Tree-sitter`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm thử đầu-cuối tiện ích trình soạn thảo từ gợi ý mã, chẩn đoán lỗi gạch chân đỏ tới đổi tên ký hiệu xuyên nhiều tệp.
- Bài 2: Triển khai & kiểm chứng tự động Bộ công cụ IDE thông minh đóng gói chuẩn sẵn sàng cài đặt `ch02_vscode_lsp_extension`
- Sản phẩm đầu ra kiểm chứng: Bộ công cụ IDE thông minh đóng gói chuẩn sẵn sàng cài đặt `ch02_vscode_lsp_extension`

**Tags:** #j8_extensions_ide_ast_office_automation #day22 #review #vscode_extension #lsp_server #tree_sitter

---

# Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods`

## Day 23 — Tự Chế Tạo Trình Biên Dịch (Phần 1): Bộ Quét Từ Tố Lưu Tọa Độ Dòng/Cột (`Lexer`) & Khung Báo Lỗi Cú Pháp Trực Quan
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Tự viết Lexer, Pratt Parser sinh AST, Bảng ký hiệu & Type Checker tĩnh, Biên dịch Bytecode, Stack VM có ngân sách Gas & SourceMap | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách dòng ký tự thô thành chuỗi thẻ từ vựng chính xác và in thông báo lỗi có mũi tên chỉ đúng cột ký tự không hợp lệ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Tự Chế Tạo Trình Biên Dịch (Phần 2): Bộ Phân Tích Độ Ưu Tiên Toán Tử `Pratt Parser` Sinh Cây `AST` & Tự Định Dạng Mã (Phân tích thanh thoát biểu thức toán học, lời gọi hàm lồng nhau và tái xuất mã nguồn chuẩn đẹp từ cây cú pháp trừu tượng)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ quét từ tố tốc độ cao kèm trình hiển thị chẩn đoán lỗi `diagnostic_lexer_core.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ quét từ tố tốc độ cao kèm trình hiển thị chẩn đoán lỗi `diagnostic_lexer_core.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tách dòng ký tự thô thành chuỗi thẻ từ vựng chính xác và in thông báo lỗi có mũi tên chỉ đúng c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Chế Tạo Trình Biên Dịch (Phần 1): Bộ Quét Từ Tố Lưu Tọa Độ Dòng/Cột (`Lexer`) & Khung Báo Lỗi Cú Pháp Trực Quan
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách dòng ký tự thô thành chuỗi thẻ từ vựng chính xác và in thông báo lỗi có mũi tên chỉ đúng cột ký tự không hợp lệ.
- Bài 2: Triển khai & kiểm chứng tự động Bộ quét từ tố tốc độ cao kèm trình hiển thị chẩn đoán lỗi `diagnostic_lexer_core.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ quét từ tố tốc độ cao kèm trình hiển thị chẩn đoán lỗi `diagnostic_lexer_core.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day23 #lexer_tokenizer #source_spans #compiler_diagnostics

---

## Day 24 — Tự Chế Tạo Trình Biên Dịch (Phần 2): Bộ Phân Tích Độ Ưu Tiên Toán Tử `Pratt Parser` Sinh Cây `AST` & Tự Định Dạng Mã
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Tự viết Lexer, Pratt Parser sinh AST, Bảng ký hiệu & Type Checker tĩnh, Biên dịch Bytecode, Stack VM có ngân sách Gas & SourceMap | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tích thanh thoát biểu thức toán học, lời gọi hàm lồng nhau và tái xuất mã nguồn chuẩn đẹp từ cây cú pháp trừu tượng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Tự Chế Tạo Trình Biên Dịch (Phần 1): Bộ Quét Từ Tố Lưu Tọa Độ Dòng/Cột (`Lexer`) & Khung Báo Lỗi Cú Pháp Trực Quan): Tách dòng ký tự thô thành chuỗi thẻ từ vựng chính xác và in thông báo lỗi có mũi tên chỉ đúng cột ký
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Tự Chế Tạo Trình Biên Dịch (Phần 3): Bảng Ký Hiệu Phân Cấp Phạm Vi & Trình Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) (Phát hiện biến chưa khai báo, cộng sai kiểu chuỗi với số hoặc truyền thiếu đối số hàm ngay trước khi chương trình được c)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình phân tích cú pháp kèm bộ định dạng mã tự động `pratt_ast_frontend.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình phân tích cú pháp kèm bộ định dạng mã tự động `pratt_ast_frontend.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Phân tích thanh thoát biểu thức toán học, lời gọi hàm lồng nhau và tái xuất mã nguồn chuẩn đẹp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Chế Tạo Trình Biên Dịch (Phần 2): Bộ Phân Tích Độ Ưu Tiên Toán Tử `Pratt Parser` Sinh Cây `AST` & Tự Định Dạng Mã
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích thanh thoát biểu thức toán học, lời gọi hàm lồng nhau và tái xuất mã nguồn chuẩn đẹp từ cây cú pháp trừu tượng.
- Bài 2: Triển khai & kiểm chứng tự động Trình phân tích cú pháp kèm bộ định dạng mã tự động `pratt_ast_frontend.ts`
- Sản phẩm đầu ra kiểm chứng: Trình phân tích cú pháp kèm bộ định dạng mã tự động `pratt_ast_frontend.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day24 #pratt_parser #abstract_syntax_tree #code_pretty_printer

---

## Day 25 — Tự Chế Tạo Trình Biên Dịch (Phần 3): Bảng Ký Hiệu Phân Cấp Phạm Vi & Trình Kiểm Tra Kiểu Tĩnh (`Static Type Checker`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Tự viết Lexer, Pratt Parser sinh AST, Bảng ký hiệu & Type Checker tĩnh, Biên dịch Bytecode, Stack VM có ngân sách Gas & SourceMap | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phát hiện biến chưa khai báo, cộng sai kiểu chuỗi với số hoặc truyền thiếu đối số hàm ngay trước khi chương trình được chạy.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Tự Chế Tạo Trình Biên Dịch (Phần 1): Bộ Quét Từ Tố Lưu Tọa Độ Dòng/Cột (`Lexer`) & Khung Báo Lỗi Cú Pháp Trực Quan): Tách dòng ký tự thô thành chuỗi thẻ từ vựng chính xác và in thông báo lỗi có mũi tên chỉ đúng cột ký; Day 24 (Tự Chế Tạo Trình Biên Dịch (Phần 2): Bộ Phân Tích Độ Ưu Tiên Toán Tử `Pratt Parser` Sinh Cây `AST` & Tự Định Dạng Mã): Phân tích thanh thoát biểu thức toán học, lời gọi hàm lồng nhau và tái xuất mã nguồn chuẩn đẹp từ câ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Tự Chế Tạo Trình Biên Dịch (Phần 4): Thiết Kế Tập Lệnh `Bytecode` & Máy Ảo Ngăn Xếp Có Ngân Sách Bước Chạy Chống Lặp Vô Tận (Cho phép người dùng viết công thức tính điểm tùy chỉnh chạy trong máy ảo hộp cát tuyệt đối không thể làm treo máy chủ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình kiểm tra kiểu và phạm vi cho ngôn ngữ công thức nghiệp vụ `formula_typechecker.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình kiểm tra kiểu và phạm vi cho ngôn ngữ công thức nghiệp vụ `formula_typechecker.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Phát hiện biến chưa khai báo, cộng sai kiểu chuỗi với số hoặc truyền thiếu đối số hàm ngay trướ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Chế Tạo Trình Biên Dịch (Phần 3): Bảng Ký Hiệu Phân Cấp Phạm Vi & Trình Kiểm Tra Kiểu Tĩnh (`Static Type Checker`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện biến chưa khai báo, cộng sai kiểu chuỗi với số hoặc truyền thiếu đối số hàm ngay trước khi chương trình được chạy.
- Bài 2: Triển khai & kiểm chứng tự động Trình kiểm tra kiểu và phạm vi cho ngôn ngữ công thức nghiệp vụ `formula_typechecker.ts`
- Sản phẩm đầu ra kiểm chứng: Trình kiểm tra kiểu và phạm vi cho ngôn ngữ công thức nghiệp vụ `formula_typechecker.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day25 #symbol_table_scopes #static_typechecker #semantic_analysis

---

## Day 26 — Tự Chế Tạo Trình Biên Dịch (Phần 4): Thiết Kế Tập Lệnh `Bytecode` & Máy Ảo Ngăn Xếp Có Ngân Sách Bước Chạy Chống Lặp Vô Tận
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Tự viết Lexer, Pratt Parser sinh AST, Bảng ký hiệu & Type Checker tĩnh, Biên dịch Bytecode, Stack VM có ngân sách Gas & SourceMap | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép người dùng viết công thức tính điểm tùy chỉnh chạy trong máy ảo hộp cát tuyệt đối không thể làm treo máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Tự Chế Tạo Trình Biên Dịch (Phần 1): Bộ Quét Từ Tố Lưu Tọa Độ Dòng/Cột (`Lexer`) & Khung Báo Lỗi Cú Pháp Trực Quan): Tách dòng ký tự thô thành chuỗi thẻ từ vựng chính xác và in thông báo lỗi có mũi tên chỉ đúng cột ký; Day 24 (Tự Chế Tạo Trình Biên Dịch (Phần 2): Bộ Phân Tích Độ Ưu Tiên Toán Tử `Pratt Parser` Sinh Cây `AST` & Tự Định Dạng Mã): Phân tích thanh thoát biểu thức toán học, lời gọi hàm lồng nhau và tái xuất mã nguồn chuẩn đẹp từ câ; Day 25 (Tự Chế Tạo Trình Biên Dịch (Phần 3): Bảng Ký Hiệu Phân Cấp Phạm Vi & Trình Kiểm Tra Kiểu Tĩnh (`Static Type Checker`)): Phát hiện biến chưa khai báo, cộng sai kiểu chuỗi với số hoặc truyền thiếu đối số hàm ngay trước khi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Tự Chế Tạo Trình Biên Dịch (Phần 5): Dịch Mã Ngôn Ngữ Riêng Sang JavaScript Sạch & Sinh Bản Đồ Ánh Xạ `SourceMap` Chính Xác (Giúp trình gỡ lỗi đặt điểm dừng trực tiếp trên dòng tệp ngôn ngữ gốc của người dùng thay vì tệp JS trung gian.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy ảo ngăn xếp thực thi quy tắc động an toàn `sandboxed_bytecode_vm.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Máy ảo ngăn xếp thực thi quy tắc động an toàn `sandboxed_bytecode_vm.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cho phép người dùng viết công thức tính điểm tùy chỉnh chạy trong máy ảo hộp cát tuyệt đối khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Chế Tạo Trình Biên Dịch (Phần 4): Thiết Kế Tập Lệnh `Bytecode` & Máy Ảo Ngăn Xếp Có Ngân Sách Bước Chạy Chống Lặp Vô Tận
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người dùng viết công thức tính điểm tùy chỉnh chạy trong máy ảo hộp cát tuyệt đối không thể làm treo máy chủ.
- Bài 2: Triển khai & kiểm chứng tự động Máy ảo ngăn xếp thực thi quy tắc động an toàn `sandboxed_bytecode_vm.ts`
- Sản phẩm đầu ra kiểm chứng: Máy ảo ngăn xếp thực thi quy tắc động an toàn `sandboxed_bytecode_vm.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day26 #bytecode_compiler #stack_virtual_machine #instruction_gas_limit

---

## Day 27 — Tự Chế Tạo Trình Biên Dịch (Phần 5): Dịch Mã Ngôn Ngữ Riêng Sang JavaScript Sạch & Sinh Bản Đồ Ánh Xạ `SourceMap` Chính Xác
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Tự viết Lexer, Pratt Parser sinh AST, Bảng ký hiệu & Type Checker tĩnh, Biên dịch Bytecode, Stack VM có ngân sách Gas & SourceMap | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giúp trình gỡ lỗi đặt điểm dừng trực tiếp trên dòng tệp ngôn ngữ gốc của người dùng thay vì tệp JS trung gian.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Tự Chế Tạo Trình Biên Dịch (Phần 1): Bộ Quét Từ Tố Lưu Tọa Độ Dòng/Cột (`Lexer`) & Khung Báo Lỗi Cú Pháp Trực Quan): Tách dòng ký tự thô thành chuỗi thẻ từ vựng chính xác và in thông báo lỗi có mũi tên chỉ đúng cột ký; Day 24 (Tự Chế Tạo Trình Biên Dịch (Phần 2): Bộ Phân Tích Độ Ưu Tiên Toán Tử `Pratt Parser` Sinh Cây `AST` & Tự Định Dạng Mã): Phân tích thanh thoát biểu thức toán học, lời gọi hàm lồng nhau và tái xuất mã nguồn chuẩn đẹp từ câ; Day 25 (Tự Chế Tạo Trình Biên Dịch (Phần 3): Bảng Ký Hiệu Phân Cấp Phạm Vi & Trình Kiểm Tra Kiểu Tĩnh (`Static Type Checker`)): Phát hiện biến chưa khai báo, cộng sai kiểu chuỗi với số hoặc truyền thiếu đối số hàm ngay trước khi; Day 26 (Tự Chế Tạo Trình Biên Dịch (Phần 4): Thiết Kế Tập Lệnh `Bytecode` & Máy Ảo Ngăn Xếp Có Ngân Sách Bước Chạy Chống Lặp Vô Tận): Cho phép người dùng viết công thức tính điểm tùy chỉnh chạy trong máy ảo hộp cát tuyệt đối không thể
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình dịch mã nguồn kèm bộ sinh `SourceMap` chuẩn `dsl_to_js_transpiler.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình dịch mã nguồn kèm bộ sinh `SourceMap` chuẩn `dsl_to_js_transpiler.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giúp trình gỡ lỗi đặt điểm dừng trực tiếp trên dòng tệp ngôn ngữ gốc của người dùng thay vì tệp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Chế Tạo Trình Biên Dịch (Phần 5): Dịch Mã Ngôn Ngữ Riêng Sang JavaScript Sạch & Sinh Bản Đồ Ánh Xạ `SourceMap` Chính Xác
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp trình gỡ lỗi đặt điểm dừng trực tiếp trên dòng tệp ngôn ngữ gốc của người dùng thay vì tệp JS trung gian.
- Bài 2: Triển khai & kiểm chứng tự động Trình dịch mã nguồn kèm bộ sinh `SourceMap` chuẩn `dsl_to_js_transpiler.ts`
- Sản phẩm đầu ra kiểm chứng: Trình dịch mã nguồn kèm bộ sinh `SourceMap` chuẩn `dsl_to_js_transpiler.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day27 #transpiler_codegen #sourcemap_generation #custom_dsl_debug

---

## Day 28 — Tự Viết Quy Tắc Kiểm Tra Tĩnh Trên `ESLint` Kèm Bộ Tự Động Sửa Lỗi Mã Nguồn (`RuleFixer`) Cho Quy Chuẩn Kiến Trúc Đội Ngũ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Viết luật ESLint có RuleFixer, Plugin Vite/Rollup, Babel AST Macro & Nâng cấp mã hàng loạt với jscodeshift / ts-morph | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động bắt và sửa các mẫu gọi API sai quy ước ngay khi lập trình viên bấm lưu tệp mà không tốn giờ bình duyệt thủ công.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Viết Plugin Biến Đổi Cây Cú Pháp Lúc Biên Dịch Với `Babel` (`Visitor` Pattern): Tự Chèn Nhãn Gỡ Lỗi & Tối Ưu Biểu Thức Hằng (Thao tác trực tiếp các nút cây cú pháp để gỡ bỏ mã chỉ dành cho môi trường phát triển khỏi bản đóng gói sản xuất.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ quy tắc `ESLint` tự sửa lỗi riêng kèm kiểm thử `RuleTester` `custom_eslint_autofix_pack.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ quy tắc `ESLint` tự sửa lỗi riêng kèm kiểm thử `RuleTester` `custom_eslint_autofix_pack.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động bắt và sửa các mẫu gọi API sai quy ước ngay khi lập trình viên bấm lưu tệp mà không tốn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Viết Quy Tắc Kiểm Tra Tĩnh Trên `ESLint` Kèm Bộ Tự Động Sửa Lỗi Mã Nguồn (`RuleFixer`) Cho Quy Chuẩn Kiến Trúc Đội Ngũ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động bắt và sửa các mẫu gọi API sai quy ước ngay khi lập trình viên bấm lưu tệp mà không tốn giờ bình duyệt thủ công.
- Bài 2: Triển khai & kiểm chứng tự động Bộ quy tắc `ESLint` tự sửa lỗi riêng kèm kiểm thử `RuleTester` `custom_eslint_autofix_pack.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ quy tắc `ESLint` tự sửa lỗi riêng kèm kiểm thử `RuleTester` `custom_eslint_autofix_pack.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day28 #eslint_custom_rules #eslint_rule_fixer #ast_linting

---

## Day 29 — Viết Plugin Biến Đổi Cây Cú Pháp Lúc Biên Dịch Với `Babel` (`Visitor` Pattern): Tự Chèn Nhãn Gỡ Lỗi & Tối Ưu Biểu Thức Hằng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Viết luật ESLint có RuleFixer, Plugin Vite/Rollup, Babel AST Macro & Nâng cấp mã hàng loạt với jscodeshift / ts-morph | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thao tác trực tiếp các nút cây cú pháp để gỡ bỏ mã chỉ dành cho môi trường phát triển khỏi bản đóng gói sản xuất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Tự Viết Quy Tắc Kiểm Tra Tĩnh Trên `ESLint` Kèm Bộ Tự Động Sửa Lỗi Mã Nguồn (`RuleFixer`) Cho Quy Chuẩn Kiến Trúc Đội Ngũ): Tự động bắt và sửa các mẫu gọi API sai quy ước ngay khi lập trình viên bấm lưu tệp mà không tốn giờ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Xây Dựng Plugin Cho `Vite` & `Rollup`: Quy Ước Mô-đun Ảo `\0virtual:`, Biến Đổi Tài Nguyên Lúc Đóng Gói & Nạp Nóng `HMR` (Tự động quét thư mục sinh bảng định tuyến hoặc biên dịch tệp dữ liệu chuyên biệt thành mô-đun ES có kiểu ngay lúc phát t)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Plugin biến đổi cú pháp tự động lúc đóng gói `babel_compile_transform.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Plugin biến đổi cú pháp tự động lúc đóng gói `babel_compile_transform.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thao tác trực tiếp các nút cây cú pháp để gỡ bỏ mã chỉ dành cho môi trường phát triển khỏi bản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Viết Plugin Biến Đổi Cây Cú Pháp Lúc Biên Dịch Với `Babel` (`Visitor` Pattern): Tự Chèn Nhãn Gỡ Lỗi & Tối Ưu Biểu Thức Hằng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thao tác trực tiếp các nút cây cú pháp để gỡ bỏ mã chỉ dành cho môi trường phát triển khỏi bản đóng gói sản xuất.
- Bài 2: Triển khai & kiểm chứng tự động Plugin biến đổi cú pháp tự động lúc đóng gói `babel_compile_transform.ts`
- Sản phẩm đầu ra kiểm chứng: Plugin biến đổi cú pháp tự động lúc đóng gói `babel_compile_transform.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day29 #babel_ast_visitor #compile_time_macros #dead_branch_removal

---

## Day 30 — Xây Dựng Plugin Cho `Vite` & `Rollup`: Quy Ước Mô-đun Ảo `\0virtual:`, Biến Đổi Tài Nguyên Lúc Đóng Gói & Nạp Nóng `HMR`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Viết luật ESLint có RuleFixer, Plugin Vite/Rollup, Babel AST Macro & Nâng cấp mã hàng loạt với jscodeshift / ts-morph | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động quét thư mục sinh bảng định tuyến hoặc biên dịch tệp dữ liệu chuyên biệt thành mô-đun ES có kiểu ngay lúc phát triển.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Tự Viết Quy Tắc Kiểm Tra Tĩnh Trên `ESLint` Kèm Bộ Tự Động Sửa Lỗi Mã Nguồn (`RuleFixer`) Cho Quy Chuẩn Kiến Trúc Đội Ngũ): Tự động bắt và sửa các mẫu gọi API sai quy ước ngay khi lập trình viên bấm lưu tệp mà không tốn giờ ; Day 29 (Viết Plugin Biến Đổi Cây Cú Pháp Lúc Biên Dịch Với `Babel` (`Visitor` Pattern): Tự Chèn Nhãn Gỡ Lỗi & Tối Ưu Biểu Thức Hằng): Thao tác trực tiếp các nút cây cú pháp để gỡ bỏ mã chỉ dành cho môi trường phát triển khỏi bản đóng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Nâng Cấp Mã Nguồn Hàng Loạt Với `jscodeshift`: Tìm Kiếm – Thay Thế Theo Cấu Trúc Cây Cú Pháp Giữ Nguyên Định Dạng Gốc (Chuyển đổi hàng trăm tệp từ cú pháp thư viện cũ sang chuẩn mới một cách chính xác mà biểu thức chính quy thông thường kh)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói plugin mô-đun ảo và nạp tài nguyên tùy chỉnh cho `Vite` `vite_virtual_routes_plugin.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Gói plugin mô-đun ảo và nạp tài nguyên tùy chỉnh cho `Vite` `vite_virtual_routes_plugin.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động quét thư mục sinh bảng định tuyến hoặc biên dịch tệp dữ liệu chuyên biệt thành mô-đun E
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xây Dựng Plugin Cho `Vite` & `Rollup`: Quy Ước Mô-đun Ảo `\0virtual:`, Biến Đổi Tài Nguyên Lúc Đóng Gói & Nạp Nóng `HMR`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động quét thư mục sinh bảng định tuyến hoặc biên dịch tệp dữ liệu chuyên biệt thành mô-đun ES có kiểu ngay lúc phát triển.
- Bài 2: Triển khai & kiểm chứng tự động Gói plugin mô-đun ảo và nạp tài nguyên tùy chỉnh cho `Vite` `vite_virtual_routes_plugin.ts`
- Sản phẩm đầu ra kiểm chứng: Gói plugin mô-đun ảo và nạp tài nguyên tùy chỉnh cho `Vite` `vite_virtual_routes_plugin.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day30 #vite_virtual_modules #rollup_plugin_hooks #build_time_codegen

---

## Day 31 — Nâng Cấp Mã Nguồn Hàng Loạt Với `jscodeshift`: Tìm Kiếm – Thay Thế Theo Cấu Trúc Cây Cú Pháp Giữ Nguyên Định Dạng Gốc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Viết luật ESLint có RuleFixer, Plugin Vite/Rollup, Babel AST Macro & Nâng cấp mã hàng loạt với jscodeshift / ts-morph | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển đổi hàng trăm tệp từ cú pháp thư viện cũ sang chuẩn mới một cách chính xác mà biểu thức chính quy thông thường không làm nổi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Tự Viết Quy Tắc Kiểm Tra Tĩnh Trên `ESLint` Kèm Bộ Tự Động Sửa Lỗi Mã Nguồn (`RuleFixer`) Cho Quy Chuẩn Kiến Trúc Đội Ngũ): Tự động bắt và sửa các mẫu gọi API sai quy ước ngay khi lập trình viên bấm lưu tệp mà không tốn giờ ; Day 29 (Viết Plugin Biến Đổi Cây Cú Pháp Lúc Biên Dịch Với `Babel` (`Visitor` Pattern): Tự Chèn Nhãn Gỡ Lỗi & Tối Ưu Biểu Thức Hằng): Thao tác trực tiếp các nút cây cú pháp để gỡ bỏ mã chỉ dành cho môi trường phát triển khỏi bản đóng ; Day 30 (Xây Dựng Plugin Cho `Vite` & `Rollup`: Quy Ước Mô-đun Ảo `\0virtual:`, Biến Đổi Tài Nguyên Lúc Đóng Gói & Nạp Nóng `HMR`): Tự động quét thư mục sinh bảng định tuyến hoặc biên dịch tệp dữ liệu chuyên biệt thành mô-đun ES có 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Đại Phẫu Tái Cấu Trúc Nhận Biết Hệ Kiểu Xuyên Toàn Kho Mã Với `ts-morph` (Phân Biệt Trùng Tên Phương Thức Khác Lớp) (Sử dụng thông tin kiểu thực tế để chỉ đổi đúng phương thức của lớp mục tiêu trên kho mã 2.000 tệp trong vài chục giây.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kịch bản chuyển đổi cú pháp hàng loạt `jscodeshift_api_migrator.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ kịch bản chuyển đổi cú pháp hàng loạt `jscodeshift_api_migrator.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chuyển đổi hàng trăm tệp từ cú pháp thư viện cũ sang chuẩn mới một cách chính xác mà biểu thức
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Nâng Cấp Mã Nguồn Hàng Loạt Với `jscodeshift`: Tìm Kiếm – Thay Thế Theo Cấu Trúc Cây Cú Pháp Giữ Nguyên Định Dạng Gốc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển đổi hàng trăm tệp từ cú pháp thư viện cũ sang chuẩn mới một cách chính xác mà biểu thức chính quy thông thường không làm nổi.
- Bài 2: Triển khai & kiểm chứng tự động Bộ kịch bản chuyển đổi cú pháp hàng loạt `jscodeshift_api_migrator.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ kịch bản chuyển đổi cú pháp hàng loạt `jscodeshift_api_migrator.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day31 #jscodeshift_codemods #structural_search_replace #codebase_upgrade

---

## Day 32 — Đại Phẫu Tái Cấu Trúc Nhận Biết Hệ Kiểu Xuyên Toàn Kho Mã Với `ts-morph` (Phân Biệt Trùng Tên Phương Thức Khác Lớp)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Viết luật ESLint có RuleFixer, Plugin Vite/Rollup, Babel AST Macro & Nâng cấp mã hàng loạt với jscodeshift / ts-morph | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Sử dụng thông tin kiểu thực tế để chỉ đổi đúng phương thức của lớp mục tiêu trên kho mã 2.000 tệp trong vài chục giây.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Tự Viết Quy Tắc Kiểm Tra Tĩnh Trên `ESLint` Kèm Bộ Tự Động Sửa Lỗi Mã Nguồn (`RuleFixer`) Cho Quy Chuẩn Kiến Trúc Đội Ngũ): Tự động bắt và sửa các mẫu gọi API sai quy ước ngay khi lập trình viên bấm lưu tệp mà không tốn giờ ; Day 29 (Viết Plugin Biến Đổi Cây Cú Pháp Lúc Biên Dịch Với `Babel` (`Visitor` Pattern): Tự Chèn Nhãn Gỡ Lỗi & Tối Ưu Biểu Thức Hằng): Thao tác trực tiếp các nút cây cú pháp để gỡ bỏ mã chỉ dành cho môi trường phát triển khỏi bản đóng ; Day 30 (Xây Dựng Plugin Cho `Vite` & `Rollup`: Quy Ước Mô-đun Ảo `\0virtual:`, Biến Đổi Tài Nguyên Lúc Đóng Gói & Nạp Nóng `HMR`): Tự động quét thư mục sinh bảng định tuyến hoặc biên dịch tệp dữ liệu chuyên biệt thành mô-đun ES có ; Day 31 (Nâng Cấp Mã Nguồn Hàng Loạt Với `jscodeshift`: Tìm Kiếm – Thay Thế Theo Cấu Trúc Cây Cú Pháp Giữ Nguyên Định Dạng Gốc): Chuyển đổi hàng trăm tệp từ cú pháp thư viện cũ sang chuẩn mới một cách chính xác mà biểu thức chính
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Gỡ Bẫy Khi Biến Đổi `AST` & Viết `Codemod`: Mất Chú Thích Đầu Tệp, Đụng Độ Tên Biến Mới Sinh & Lặp Vô Tận Visitor (Áp dụng kiểm thử chụp nhanh đầu vào/đầu ra và kiểm tra biên dịch lại ngay sau mỗi đợt biến đổi mã tự động.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ tái cấu trúc nhận biết kiểu tự động `tsmorph_enterprise_codemods.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Công cụ tái cấu trúc nhận biết kiểu tự động `tsmorph_enterprise_codemods.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Sử dụng thông tin kiểu thực tế để chỉ đổi đúng phương thức của lớp mục tiêu trên kho mã 2.000 t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Phẫu Tái Cấu Trúc Nhận Biết Hệ Kiểu Xuyên Toàn Kho Mã Với `ts-morph` (Phân Biệt Trùng Tên Phương Thức Khác Lớp)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng thông tin kiểu thực tế để chỉ đổi đúng phương thức của lớp mục tiêu trên kho mã 2.000 tệp trong vài chục giây.
- Bài 2: Triển khai & kiểm chứng tự động Công cụ tái cấu trúc nhận biết kiểu tự động `tsmorph_enterprise_codemods.ts`
- Sản phẩm đầu ra kiểm chứng: Công cụ tái cấu trúc nhận biết kiểu tự động `tsmorph_enterprise_codemods.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day32 #ts_morph_refactoring #type_aware_codemod #automated_migration

---

## Day 33 — Gỡ Bẫy Khi Biến Đổi `AST` & Viết `Codemod`: Mất Chú Thích Đầu Tệp, Đụng Độ Tên Biến Mới Sinh & Lặp Vô Tận Visitor
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Viết luật ESLint có RuleFixer, Plugin Vite/Rollup, Babel AST Macro & Nâng cấp mã hàng loạt với jscodeshift / ts-morph | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Áp dụng kiểm thử chụp nhanh đầu vào/đầu ra và kiểm tra biên dịch lại ngay sau mỗi đợt biến đổi mã tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Viết Plugin Biến Đổi Cây Cú Pháp Lúc Biên Dịch Với `Babel` (`Visitor` Pattern): Tự Chèn Nhãn Gỡ Lỗi & Tối Ưu Biểu Thức Hằng): Thao tác trực tiếp các nút cây cú pháp để gỡ bỏ mã chỉ dành cho môi trường phát triển khỏi bản đóng ; Day 30 (Xây Dựng Plugin Cho `Vite` & `Rollup`: Quy Ước Mô-đun Ảo `\0virtual:`, Biến Đổi Tài Nguyên Lúc Đóng Gói & Nạp Nóng `HMR`): Tự động quét thư mục sinh bảng định tuyến hoặc biên dịch tệp dữ liệu chuyên biệt thành mô-đun ES có ; Day 31 (Nâng Cấp Mã Nguồn Hàng Loạt Với `jscodeshift`: Tìm Kiếm – Thay Thế Theo Cấu Trúc Cây Cú Pháp Giữ Nguyên Định Dạng Gốc): Chuyển đổi hàng trăm tệp từ cú pháp thư viện cũ sang chuẩn mới một cách chính xác mà biểu thức chính; Day 32 (Đại Phẫu Tái Cấu Trúc Nhận Biết Hệ Kiểu Xuyên Toàn Kho Mã Với `ts-morph` (Phân Biệt Trùng Tên Phương Thức Khác Lớp)): Sử dụng thông tin kiểu thực tế để chỉ đổi đúng phương thức của lớp mục tiêu trên kho mã 2.000 tệp tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Chuỗi `Pratt Parser` → `Type Checker` → `Bytecode VM` & Hệ Plugin/Codemod `AST` (Tổng hợp trọn bộ kỹ nghệ ngôn ngữ từ đọc mã nguồn thô tới thực thi hộp cát và biến đổi codebase quy mô lớn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung kiểm định an toàn bất biến cho kịch bản Codemod `codemod_safety_harness.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung kiểm định an toàn bất biến cho kịch bản Codemod `codemod_safety_harness.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Áp dụng kiểm thử chụp nhanh đầu vào/đầu ra và kiểm tra biên dịch lại ngay sau mỗi đợt biến đổi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Khi Biến Đổi `AST` & Viết `Codemod`: Mất Chú Thích Đầu Tệp, Đụng Độ Tên Biến Mới Sinh & Lặp Vô Tận Visitor
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng kiểm thử chụp nhanh đầu vào/đầu ra và kiểm tra biên dịch lại ngay sau mỗi đợt biến đổi mã tự động.
- Bài 2: Triển khai & kiểm chứng tự động Khung kiểm định an toàn bất biến cho kịch bản Codemod `codemod_safety_harness.ts`
- Sản phẩm đầu ra kiểm chứng: Khung kiểm định an toàn bất biến cho kịch bản Codemod `codemod_safety_harness.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day33 #ast_hygiene #comment_preservation #visitor_infinite_loop

---

## Day 34 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Chuỗi `Pratt Parser` → `Type Checker` → `Bytecode VM` & Hệ Plugin/Codemod `AST`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` | Unit: Viết luật ESLint có RuleFixer, Plugin Vite/Rollup, Babel AST Macro & Nâng cấp mã hàng loạt với jscodeshift / ts-morph | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp trọn bộ kỹ nghệ ngôn ngữ từ đọc mã nguồn thô tới thực thi hộp cát và biến đổi codebase quy mô lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Xây Dựng Plugin Cho `Vite` & `Rollup`: Quy Ước Mô-đun Ảo `\0virtual:`, Biến Đổi Tài Nguyên Lúc Đóng Gói & Nạp Nóng `HMR`): Tự động quét thư mục sinh bảng định tuyến hoặc biên dịch tệp dữ liệu chuyên biệt thành mô-đun ES có ; Day 31 (Nâng Cấp Mã Nguồn Hàng Loạt Với `jscodeshift`: Tìm Kiếm – Thay Thế Theo Cấu Trúc Cây Cú Pháp Giữ Nguyên Định Dạng Gốc): Chuyển đổi hàng trăm tệp từ cú pháp thư viện cũ sang chuẩn mới một cách chính xác mà biểu thức chính; Day 32 (Đại Phẫu Tái Cấu Trúc Nhận Biết Hệ Kiểu Xuyên Toàn Kho Mã Với `ts-morph` (Phân Biệt Trùng Tên Phương Thức Khác Lớp)): Sử dụng thông tin kiểu thực tế để chỉ đổi đúng phương thức của lớp mục tiêu trên kho mã 2.000 tệp tr; Day 33 (Gỡ Bẫy Khi Biến Đổi `AST` & Viết `Codemod`: Mất Chú Thích Đầu Tệp, Đụng Độ Tên Biến Mới Sinh & Lặp Vô Tận Visitor): Áp dụng kiểm thử chụp nhanh đầu vào/đầu ra và kiểm tra biên dịch lại ngay sau mỗi đợt biến đổi mã tự
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ bàn thợ chế tạo ngôn ngữ và công cụ chuyển đổi mã `ch03_language_tooling_suite`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ bàn thợ chế tạo ngôn ngữ và công cụ chuyển đổi mã `ch03_language_tooling_suite`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tổng hợp trọn bộ kỹ nghệ ngôn ngữ từ đọc mã nguồn thô tới thực thi hộp cát và biến đổi codebase
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Chuỗi `Pratt Parser` → `Type Checker` → `Bytecode VM` & Hệ Plugin/Codemod `AST`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp trọn bộ kỹ nghệ ngôn ngữ từ đọc mã nguồn thô tới thực thi hộp cát và biến đổi codebase quy mô lớn.
- Bài 2: Triển khai & kiểm chứng tự động Bộ bàn thợ chế tạo ngôn ngữ và công cụ chuyển đổi mã `ch03_language_tooling_suite`
- Sản phẩm đầu ra kiểm chứng: Bộ bàn thợ chế tạo ngôn ngữ và công cụ chuyển đổi mã `ch03_language_tooling_suite`

**Tags:** #j8_extensions_ide_ast_office_automation #day34 #review #compiler_vm #ast_plugins #codemods

---

# Chương 4: Đường Ống Xuất Bản Tri Thức Cấu Trúc Với Hệ Sinh Thái `Unified` — `Remark` (`mdast`), `Rehype` (`hast`), `Shiki` & `MDX v3`

## Day 35 — Đường Ống `Unified` (Phần 1): Duyệt Cây Văn Bản `mdast` Với `Remark`, Tự Viết Plugin Khối Ghi Chú & Trích Xuất Mục Lục Tiếng Việt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 4: Đường Ống Xuất Bản Tri Thức Cấu Trúc Với Hệ Sinh Thái `Unified` — `Remark` (`mdast`), `Rehype` (`hast`), `Shiki` & `MDX v3` | Unit: Biến đổi cây cú pháp văn bản mdast/hast, Lọc sạch HTML, Tô màu mã nguồn Shiki hai chủ đề & Biên dịch tài liệu sống MDX v3 | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến cú pháp khối tùy chỉnh thành cấu trúc ngữ nghĩa giàu thông tin và sinh mã neo tiêu đề tiếng Việt không trùng lặp.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Đường Ống `Unified` (Phần 2): Chuyển Đổi Sang Cây HTML `Rehype`, Dựng Toán `KaTeX` & Khóa An Toàn Với `rehype-sanitize` (Đảm bảo mọi công thức toán học hiển thị sắc nét và chặn đứng mọi thẻ kịch bản lạ lọt vào nội dung bài viết.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ plugin `Remark` mở rộng cú pháp tài liệu kỹ thuật `remark_callout_toc_plugins.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ plugin `Remark` mở rộng cú pháp tài liệu kỹ thuật `remark_callout_toc_plugins.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Biến cú pháp khối tùy chỉnh thành cấu trúc ngữ nghĩa giàu thông tin và sinh mã neo tiêu đề tiến
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đường Ống `Unified` (Phần 1): Duyệt Cây Văn Bản `mdast` Với `Remark`, Tự Viết Plugin Khối Ghi Chú & Trích Xuất Mục Lục Tiếng Việt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến cú pháp khối tùy chỉnh thành cấu trúc ngữ nghĩa giàu thông tin và sinh mã neo tiêu đề tiếng Việt không trùng lặp.
- Bài 2: Triển khai & kiểm chứng tự động Bộ plugin `Remark` mở rộng cú pháp tài liệu kỹ thuật `remark_callout_toc_plugins.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ plugin `Remark` mở rộng cú pháp tài liệu kỹ thuật `remark_callout_toc_plugins.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day35 #unified_pipeline #remark_mdast #markdown_directives

---

## Day 36 — Đường Ống `Unified` (Phần 2): Chuyển Đổi Sang Cây HTML `Rehype`, Dựng Toán `KaTeX` & Khóa An Toàn Với `rehype-sanitize`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 4: Đường Ống Xuất Bản Tri Thức Cấu Trúc Với Hệ Sinh Thái `Unified` — `Remark` (`mdast`), `Rehype` (`hast`), `Shiki` & `MDX v3` | Unit: Biến đổi cây cú pháp văn bản mdast/hast, Lọc sạch HTML, Tô màu mã nguồn Shiki hai chủ đề & Biên dịch tài liệu sống MDX v3 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo mọi công thức toán học hiển thị sắc nét và chặn đứng mọi thẻ kịch bản lạ lọt vào nội dung bài viết.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Đường Ống `Unified` (Phần 1): Duyệt Cây Văn Bản `mdast` Với `Remark`, Tự Viết Plugin Khối Ghi Chú & Trích Xuất Mục Lục Tiếng Việt): Biến cú pháp khối tùy chỉnh thành cấu trúc ngữ nghĩa giàu thông tin và sinh mã neo tiêu đề tiếng Việ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Tô Sáng Mã Nguồn Chuẩn IDE Bằng `Shiki`: Hỗ Trợ Kép Chủ Đề Sáng/Tối Qua Biến CSS, Đánh Dấu Dòng Thay Đổi & Nút Sao Chép (Kết xuất màu cú pháp chính xác bằng ngữ pháp TextMate lúc đóng gói với 0 byte thư viện tô màu phải tải xuống trình duyệt)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun biên dịch HTML sạch và công thức toán học `rehype_katex_sanitizer.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun biên dịch HTML sạch và công thức toán học `rehype_katex_sanitizer.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đảm bảo mọi công thức toán học hiển thị sắc nét và chặn đứng mọi thẻ kịch bản lạ lọt vào nội du
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đường Ống `Unified` (Phần 2): Chuyển Đổi Sang Cây HTML `Rehype`, Dựng Toán `KaTeX` & Khóa An Toàn Với `rehype-sanitize`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo mọi công thức toán học hiển thị sắc nét và chặn đứng mọi thẻ kịch bản lạ lọt vào nội dung bài viết.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun biên dịch HTML sạch và công thức toán học `rehype_katex_sanitizer.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun biên dịch HTML sạch và công thức toán học `rehype_katex_sanitizer.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day36 #rehype_sanitize #katex_rendering #safe_html_pipeline

---

## Day 37 — Tô Sáng Mã Nguồn Chuẩn IDE Bằng `Shiki`: Hỗ Trợ Kép Chủ Đề Sáng/Tối Qua Biến CSS, Đánh Dấu Dòng Thay Đổi & Nút Sao Chép
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 4: Đường Ống Xuất Bản Tri Thức Cấu Trúc Với Hệ Sinh Thái `Unified` — `Remark` (`mdast`), `Rehype` (`hast`), `Shiki` & `MDX v3` | Unit: Biến đổi cây cú pháp văn bản mdast/hast, Lọc sạch HTML, Tô màu mã nguồn Shiki hai chủ đề & Biên dịch tài liệu sống MDX v3 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết xuất màu cú pháp chính xác bằng ngữ pháp TextMate lúc đóng gói với 0 byte thư viện tô màu phải tải xuống trình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Đường Ống `Unified` (Phần 1): Duyệt Cây Văn Bản `mdast` Với `Remark`, Tự Viết Plugin Khối Ghi Chú & Trích Xuất Mục Lục Tiếng Việt): Biến cú pháp khối tùy chỉnh thành cấu trúc ngữ nghĩa giàu thông tin và sinh mã neo tiêu đề tiếng Việ; Day 36 (Đường Ống `Unified` (Phần 2): Chuyển Đổi Sang Cây HTML `Rehype`, Dựng Toán `KaTeX` & Khóa An Toàn Với `rehype-sanitize`): Đảm bảo mọi công thức toán học hiển thị sắc nét và chặn đứng mọi thẻ kịch bản lạ lọt vào nội dung bà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Biên Dịch Tài Liệu Kỹ Thuật Sống Với `MDX v3`: Nhúng Thành Phần Thực Hành Trực Tiếp & Bộ Đệm Băm Tệp Tăng Tốc Dựng Trang (Cho phép người đọc chỉnh sửa tham số ví dụ sống ngay bên trong bài viết mà thời gian biên dịch lại toàn kho dưới 1 giây.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ trình bày khối mã nguồn hai chủ đề siêu nhẹ `shiki_dual_theme_blocks.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ trình bày khối mã nguồn hai chủ đề siêu nhẹ `shiki_dual_theme_blocks.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết xuất màu cú pháp chính xác bằng ngữ pháp TextMate lúc đóng gói với 0 byte thư viện tô màu p
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tô Sáng Mã Nguồn Chuẩn IDE Bằng `Shiki`: Hỗ Trợ Kép Chủ Đề Sáng/Tối Qua Biến CSS, Đánh Dấu Dòng Thay Đổi & Nút Sao Chép
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết xuất màu cú pháp chính xác bằng ngữ pháp TextMate lúc đóng gói với 0 byte thư viện tô màu phải tải xuống trình duyệt.
- Bài 2: Triển khai & kiểm chứng tự động Bộ trình bày khối mã nguồn hai chủ đề siêu nhẹ `shiki_dual_theme_blocks.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ trình bày khối mã nguồn hai chủ đề siêu nhẹ `shiki_dual_theme_blocks.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day37 #shiki_dual_themes #textmate_grammars #zero_client_highlight

---

## Day 38 — Biên Dịch Tài Liệu Kỹ Thuật Sống Với `MDX v3`: Nhúng Thành Phần Thực Hành Trực Tiếp & Bộ Đệm Băm Tệp Tăng Tốc Dựng Trang
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 4: Đường Ống Xuất Bản Tri Thức Cấu Trúc Với Hệ Sinh Thái `Unified` — `Remark` (`mdast`), `Rehype` (`hast`), `Shiki` & `MDX v3` | Unit: Biến đổi cây cú pháp văn bản mdast/hast, Lọc sạch HTML, Tô màu mã nguồn Shiki hai chủ đề & Biên dịch tài liệu sống MDX v3 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép người đọc chỉnh sửa tham số ví dụ sống ngay bên trong bài viết mà thời gian biên dịch lại toàn kho dưới 1 giây.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Đường Ống `Unified` (Phần 1): Duyệt Cây Văn Bản `mdast` Với `Remark`, Tự Viết Plugin Khối Ghi Chú & Trích Xuất Mục Lục Tiếng Việt): Biến cú pháp khối tùy chỉnh thành cấu trúc ngữ nghĩa giàu thông tin và sinh mã neo tiêu đề tiếng Việ; Day 36 (Đường Ống `Unified` (Phần 2): Chuyển Đổi Sang Cây HTML `Rehype`, Dựng Toán `KaTeX` & Khóa An Toàn Với `rehype-sanitize`): Đảm bảo mọi công thức toán học hiển thị sắc nét và chặn đứng mọi thẻ kịch bản lạ lọt vào nội dung bà; Day 37 (Tô Sáng Mã Nguồn Chuẩn IDE Bằng `Shiki`: Hỗ Trợ Kép Chủ Đề Sáng/Tối Qua Biến CSS, Đánh Dấu Dòng Thay Đổi & Nút Sao Chép): Kết xuất màu cú pháp chính xác bằng ngữ pháp TextMate lúc đóng gói với 0 byte thư viện tô màu phải t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Xây Dựng Chỉ Mục Tìm Kiếm Ngoại Tuyến Tới Từng Đề Mục Con `###` (Hỗ Trợ Cả Có Dấu Lẫn Không Dấu Tiếng Việt) (Gõ từ khóa bất kỳ nhảy thẳng tới đúng đoạn tiêu đề con chứa câu trả lời kèm tô sáng ngữ cảnh trích dẫn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ biên dịch sách kỹ thuật tương tác có bộ đệm `mdx3_cached_compiler.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Động cơ biên dịch sách kỹ thuật tương tác có bộ đệm `mdx3_cached_compiler.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cho phép người đọc chỉnh sửa tham số ví dụ sống ngay bên trong bài viết mà thời gian biên dịch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Biên Dịch Tài Liệu Kỹ Thuật Sống Với `MDX v3`: Nhúng Thành Phần Thực Hành Trực Tiếp & Bộ Đệm Băm Tệp Tăng Tốc Dựng Trang
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người đọc chỉnh sửa tham số ví dụ sống ngay bên trong bài viết mà thời gian biên dịch lại toàn kho dưới 1 giây.
- Bài 2: Triển khai & kiểm chứng tự động Động cơ biên dịch sách kỹ thuật tương tác có bộ đệm `mdx3_cached_compiler.ts`
- Sản phẩm đầu ra kiểm chứng: Động cơ biên dịch sách kỹ thuật tương tác có bộ đệm `mdx3_cached_compiler.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day38 #mdx_v3 #interactive_docs #content_hash_cache

---

## Day 39 — Xây Dựng Chỉ Mục Tìm Kiếm Ngoại Tuyến Tới Từng Đề Mục Con `###` (Hỗ Trợ Cả Có Dấu Lẫn Không Dấu Tiếng Việt)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 4: Đường Ống Xuất Bản Tri Thức Cấu Trúc Với Hệ Sinh Thái `Unified` — `Remark` (`mdast`), `Rehype` (`hast`), `Shiki` & `MDX v3` | Unit: Biến đổi cây cú pháp văn bản mdast/hast, Lọc sạch HTML, Tô màu mã nguồn Shiki hai chủ đề & Biên dịch tài liệu sống MDX v3 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gõ từ khóa bất kỳ nhảy thẳng tới đúng đoạn tiêu đề con chứa câu trả lời kèm tô sáng ngữ cảnh trích dẫn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 35 (Đường Ống `Unified` (Phần 1): Duyệt Cây Văn Bản `mdast` Với `Remark`, Tự Viết Plugin Khối Ghi Chú & Trích Xuất Mục Lục Tiếng Việt): Biến cú pháp khối tùy chỉnh thành cấu trúc ngữ nghĩa giàu thông tin và sinh mã neo tiêu đề tiếng Việ; Day 36 (Đường Ống `Unified` (Phần 2): Chuyển Đổi Sang Cây HTML `Rehype`, Dựng Toán `KaTeX` & Khóa An Toàn Với `rehype-sanitize`): Đảm bảo mọi công thức toán học hiển thị sắc nét và chặn đứng mọi thẻ kịch bản lạ lọt vào nội dung bà; Day 37 (Tô Sáng Mã Nguồn Chuẩn IDE Bằng `Shiki`: Hỗ Trợ Kép Chủ Đề Sáng/Tối Qua Biến CSS, Đánh Dấu Dòng Thay Đổi & Nút Sao Chép): Kết xuất màu cú pháp chính xác bằng ngữ pháp TextMate lúc đóng gói với 0 byte thư viện tô màu phải t; Day 38 (Biên Dịch Tài Liệu Kỹ Thuật Sống Với `MDX v3`: Nhúng Thành Phần Thực Hành Trực Tiếp & Bộ Đệm Băm Tệp Tăng Tốc Dựng Trang): Cho phép người đọc chỉnh sửa tham số ví dụ sống ngay bên trong bài viết mà thời gian biên dịch lại t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Plugin `Remark`/`Rehype`, `Shiki` & Trình Dựng `MDX v3` Có Bộ Đệm Băm Tệp (Tăng tốc biên dịch hàng nghìn trang tài liệu nhờ lưu đệm theo mã băm nội dung và kiểm tra tự động mọi liên kết chéo bị g)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nền tảng tra cứu tài liệu phân đoạn tức thì `mdx3_interactive_handbook`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Nền tảng tra cứu tài liệu phân đoạn tức thì `mdx3_interactive_handbook`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Gõ từ khóa bất kỳ nhảy thẳng tới đúng đoạn tiêu đề con chứa câu trả lời kèm tô sáng ngữ cảnh tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xây Dựng Chỉ Mục Tìm Kiếm Ngoại Tuyến Tới Từng Đề Mục Con `###` (Hỗ Trợ Cả Có Dấu Lẫn Không Dấu Tiếng Việt)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gõ từ khóa bất kỳ nhảy thẳng tới đúng đoạn tiêu đề con chứa câu trả lời kèm tô sáng ngữ cảnh trích dẫn.
- Bài 2: Triển khai & kiểm chứng tự động Nền tảng tra cứu tài liệu phân đoạn tức thì `mdx3_interactive_handbook`
- Sản phẩm đầu ra kiểm chứng: Nền tảng tra cứu tài liệu phân đoạn tức thì `mdx3_interactive_handbook`

**Tags:** #j8_extensions_ide_ast_office_automation #day39 #section_search_index #heading_anchor_search #offline_doc_search

---

## Day 40 — Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Plugin `Remark`/`Rehype`, `Shiki` & Trình Dựng `MDX v3` Có Bộ Đệm Băm Tệp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 4: Đường Ống Xuất Bản Tri Thức Cấu Trúc Với Hệ Sinh Thái `Unified` — `Remark` (`mdast`), `Rehype` (`hast`), `Shiki` & `MDX v3` | Unit: Biến đổi cây cú pháp văn bản mdast/hast, Lọc sạch HTML, Tô màu mã nguồn Shiki hai chủ đề & Biên dịch tài liệu sống MDX v3 | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tăng tốc biên dịch hàng nghìn trang tài liệu nhờ lưu đệm theo mã băm nội dung và kiểm tra tự động mọi liên kết chéo bị gãy.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 36 (Đường Ống `Unified` (Phần 2): Chuyển Đổi Sang Cây HTML `Rehype`, Dựng Toán `KaTeX` & Khóa An Toàn Với `rehype-sanitize`): Đảm bảo mọi công thức toán học hiển thị sắc nét và chặn đứng mọi thẻ kịch bản lạ lọt vào nội dung bà; Day 37 (Tô Sáng Mã Nguồn Chuẩn IDE Bằng `Shiki`: Hỗ Trợ Kép Chủ Đề Sáng/Tối Qua Biến CSS, Đánh Dấu Dòng Thay Đổi & Nút Sao Chép): Kết xuất màu cú pháp chính xác bằng ngữ pháp TextMate lúc đóng gói với 0 byte thư viện tô màu phải t; Day 38 (Biên Dịch Tài Liệu Kỹ Thuật Sống Với `MDX v3`: Nhúng Thành Phần Thực Hành Trực Tiếp & Bộ Đệm Băm Tệp Tăng Tốc Dựng Trang): Cho phép người đọc chỉnh sửa tham số ví dụ sống ngay bên trong bài viết mà thời gian biên dịch lại t; Day 39 (Xây Dựng Chỉ Mục Tìm Kiếm Ngoại Tuyến Tới Từng Đề Mục Con `###` (Hỗ Trợ Cả Có Dấu Lẫn Không Dấu Tiếng Việt)): Gõ từ khóa bất kỳ nhảy thẳng tới đúng đoạn tiêu đề con chứa câu trả lời kèm tô sáng ngữ cảnh trích d
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống xuất bản tài liệu kỹ thuật kiểm tra liên kết tự động `ch04_docs_publishing_engine`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ thống xuất bản tài liệu kỹ thuật kiểm tra liên kết tự động `ch04_docs_publishing_engine`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tăng tốc biên dịch hàng nghìn trang tài liệu nhờ lưu đệm theo mã băm nội dung và kiểm tra tự độ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Plugin `Remark`/`Rehype`, `Shiki` & Trình Dựng `MDX v3` Có Bộ Đệm Băm Tệp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tăng tốc biên dịch hàng nghìn trang tài liệu nhờ lưu đệm theo mã băm nội dung và kiểm tra tự động mọi liên kết chéo bị gãy.
- Bài 2: Triển khai & kiểm chứng tự động Hệ thống xuất bản tài liệu kỹ thuật kiểm tra liên kết tự động `ch04_docs_publishing_engine`
- Sản phẩm đầu ra kiểm chứng: Hệ thống xuất bản tài liệu kỹ thuật kiểm tra liên kết tự động `ch04_docs_publishing_engine`

**Tags:** #j8_extensions_ide_ast_office_automation #day40 #review #unified_remark #shiki #mdx3

---

# Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API`

## Day 41 — Phát Triển `Google Apps Script` Chuyên Nghiệp Bằng TypeScript Với `clasp`: Quản Lý Mã Nguồn Git, Kiểm Thử Cục Bộ & Đẩy Phiên Bản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` | Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thoát khỏi trình sửa mã trực tuyến đơn sơ để áp dụng trọn vẹn kiểm tra kiểu chặt chẽ và quy trình bình duyệt mã nguồn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Tối Ưu Hóa `Google Sheets` Nhanh Gấp 100 Lần Bằng Đọc/Ghi Lô Mảng 2 Chiều & Xây Dựng Thanh Bên Giao Diện Tương Tác (Giảm thời gian chạy kịch bản xử lý 30.000 ô từ 5 phút xuống 1.2 giây nhờ gom đọc/ghi một lần duy nhất.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung dự án `Apps Script` viết bằng TypeScript chuẩn hóa `gas_clasp_ts_template`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung dự án `Apps Script` viết bằng TypeScript chuẩn hóa `gas_clasp_ts_template`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thoát khỏi trình sửa mã trực tuyến đơn sơ để áp dụng trọn vẹn kiểm tra kiểu chặt chẽ và quy trì
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển `Google Apps Script` Chuyên Nghiệp Bằng TypeScript Với `clasp`: Quản Lý Mã Nguồn Git, Kiểm Thử Cục Bộ & Đẩy Phiên Bản
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thoát khỏi trình sửa mã trực tuyến đơn sơ để áp dụng trọn vẹn kiểm tra kiểu chặt chẽ và quy trình bình duyệt mã nguồn.
- Bài 2: Triển khai & kiểm chứng tự động Khung dự án `Apps Script` viết bằng TypeScript chuẩn hóa `gas_clasp_ts_template`
- Sản phẩm đầu ra kiểm chứng: Khung dự án `Apps Script` viết bằng TypeScript chuẩn hóa `gas_clasp_ts_template`

**Tags:** #j8_extensions_ide_ast_office_automation #day41 #google_apps_script #clasp_typescript #workspace_dev_flow

---

## Day 42 — Tối Ưu Hóa `Google Sheets` Nhanh Gấp 100 Lần Bằng Đọc/Ghi Lô Mảng 2 Chiều & Xây Dựng Thanh Bên Giao Diện Tương Tác
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` | Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giảm thời gian chạy kịch bản xử lý 30.000 ô từ 5 phút xuống 1.2 giây nhờ gom đọc/ghi một lần duy nhất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Phát Triển `Google Apps Script` Chuyên Nghiệp Bằng TypeScript Với `clasp`: Quản Lý Mã Nguồn Git, Kiểm Thử Cục Bộ & Đẩy Phiên Bản): Thoát khỏi trình sửa mã trực tuyến đơn sơ để áp dụng trọn vẹn kiểm tra kiểu chặt chẽ và quy trình bì
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Tự Động Hóa `Google Workspace`: Trộn Mẫu Hợp Đồng Xuất `PDF` (Năm 2026) & Cổng Webhook Có Khóa Độc Quyền `LockService` (Ngăn chặn lỗi hai yêu cầu đến cùng giây ghi đè lên cùng một dòng bảng tính và tự động chia chặng tác vụ vượt trần 6 phút)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói công cụ làm sạch và đối chiếu sổ liệu lớn trên Google Sheets `gas_sheets_turbo_kit.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Gói công cụ làm sạch và đối chiếu sổ liệu lớn trên Google Sheets `gas_sheets_turbo_kit.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giảm thời gian chạy kịch bản xử lý 30.000 ô từ 5 phút xuống 1.2 giây nhờ gom đọc/ghi một lần du
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tối Ưu Hóa `Google Sheets` Nhanh Gấp 100 Lần Bằng Đọc/Ghi Lô Mảng 2 Chiều & Xây Dựng Thanh Bên Giao Diện Tương Tác
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm thời gian chạy kịch bản xử lý 30.000 ô từ 5 phút xuống 1.2 giây nhờ gom đọc/ghi một lần duy nhất.
- Bài 2: Triển khai & kiểm chứng tự động Gói công cụ làm sạch và đối chiếu sổ liệu lớn trên Google Sheets `gas_sheets_turbo_kit.ts`
- Sản phẩm đầu ra kiểm chứng: Gói công cụ làm sạch và đối chiếu sổ liệu lớn trên Google Sheets `gas_sheets_turbo_kit.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day42 #sheets_batch_io #custom_sheets_sidebar #spreadsheet_perf

---

## Day 43 — Tự Động Hóa `Google Workspace`: Trộn Mẫu Hợp Đồng Xuất `PDF` (Năm 2026) & Cổng Webhook Có Khóa Độc Quyền `LockService`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` | Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn chặn lỗi hai yêu cầu đến cùng giây ghi đè lên cùng một dòng bảng tính và tự động chia chặng tác vụ vượt trần 6 phút.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Phát Triển `Google Apps Script` Chuyên Nghiệp Bằng TypeScript Với `clasp`: Quản Lý Mã Nguồn Git, Kiểm Thử Cục Bộ & Đẩy Phiên Bản): Thoát khỏi trình sửa mã trực tuyến đơn sơ để áp dụng trọn vẹn kiểm tra kiểu chặt chẽ và quy trình bì; Day 42 (Tối Ưu Hóa `Google Sheets` Nhanh Gấp 100 Lần Bằng Đọc/Ghi Lô Mảng 2 Chiều & Xây Dựng Thanh Bên Giao Diện Tương Tác): Giảm thời gian chạy kịch bản xử lý 30.000 ô từ 5 phút xuống 1.2 giây nhờ gom đọc/ghi một lần duy nhấ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Phát Triển Tiện Ích `Microsoft Excel` Với `Office.js` (Phần 1): Chuỗi Đồng Bộ Lô `context.sync()`, Bảng Động & Biểu Đồ Quản Trị (Tự động tạo trang báo cáo định dạng chuẩn không làm nháy màn hình Excel trên cả Windows, macOS và trình duyệt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống phát hành chứng từ PDF & điều phối phê duyệt tự động `gas_workflow_webhook_hub.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ thống phát hành chứng từ PDF & điều phối phê duyệt tự động `gas_workflow_webhook_hub.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Ngăn chặn lỗi hai yêu cầu đến cùng giây ghi đè lên cùng một dòng bảng tính và tự động chia chặn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Động Hóa `Google Workspace`: Trộn Mẫu Hợp Đồng Xuất `PDF` (Năm 2026) & Cổng Webhook Có Khóa Độc Quyền `LockService`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn chặn lỗi hai yêu cầu đến cùng giây ghi đè lên cùng một dòng bảng tính và tự động chia chặng tác vụ vượt trần 6 phút.
- Bài 2: Triển khai & kiểm chứng tự động Hệ thống phát hành chứng từ PDF & điều phối phê duyệt tự động `gas_workflow_webhook_hub.ts`
- Sản phẩm đầu ra kiểm chứng: Hệ thống phát hành chứng từ PDF & điều phối phê duyệt tự động `gas_workflow_webhook_hub.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day43 #workspace_automation #gas_lock_service #docs_pdf_merge

---

## Day 44 — Phát Triển Tiện Ích `Microsoft Excel` Với `Office.js` (Phần 1): Chuỗi Đồng Bộ Lô `context.sync()`, Bảng Động & Biểu Đồ Quản Trị
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` | Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động tạo trang báo cáo định dạng chuẩn không làm nháy màn hình Excel trên cả Windows, macOS và trình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Phát Triển `Google Apps Script` Chuyên Nghiệp Bằng TypeScript Với `clasp`: Quản Lý Mã Nguồn Git, Kiểm Thử Cục Bộ & Đẩy Phiên Bản): Thoát khỏi trình sửa mã trực tuyến đơn sơ để áp dụng trọn vẹn kiểm tra kiểu chặt chẽ và quy trình bì; Day 42 (Tối Ưu Hóa `Google Sheets` Nhanh Gấp 100 Lần Bằng Đọc/Ghi Lô Mảng 2 Chiều & Xây Dựng Thanh Bên Giao Diện Tương Tác): Giảm thời gian chạy kịch bản xử lý 30.000 ô từ 5 phút xuống 1.2 giây nhờ gom đọc/ghi một lần duy nhấ; Day 43 (Tự Động Hóa `Google Workspace`: Trộn Mẫu Hợp Đồng Xuất `PDF` (Năm 2026) & Cổng Webhook Có Khóa Độc Quyền `LockService`): Ngăn chặn lỗi hai yêu cầu đến cùng giây ghi đè lên cùng một dòng bảng tính và tự động chia chặng tác
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Phát Triển Tiện Ích `Excel` (Phần 2): Đăng Ký Hàm Bảng Tính Tùy Chỉnh `=CUSTOM()` Tự Động Cập Nhật Luồng Dữ Liệu Trực Tiếp (Cho phép nhân viên tài chính gõ hàm lấy tỷ giá hoặc tồn kho thời gian thực ngay trong ô Excel như hàm có sẵn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích tự động lập báo cáo quản trị trên Excel (chuẩn năm 2026) `officejs_excel_report_addin.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tiện ích tự động lập báo cáo quản trị trên Excel (chuẩn năm 2026) `officejs_excel_report_addin.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động tạo trang báo cáo định dạng chuẩn không làm nháy màn hình Excel trên cả Windows, macOS
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển Tiện Ích `Microsoft Excel` Với `Office.js` (Phần 1): Chuỗi Đồng Bộ Lô `context.sync()`, Bảng Động & Biểu Đồ Quản Trị
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động tạo trang báo cáo định dạng chuẩn không làm nháy màn hình Excel trên cả Windows, macOS và trình duyệt.
- Bài 2: Triển khai & kiểm chứng tự động Tiện ích tự động lập báo cáo quản trị trên Excel (chuẩn năm 2026) `officejs_excel_report_addin.ts`
- Sản phẩm đầu ra kiểm chứng: Tiện ích tự động lập báo cáo quản trị trên Excel (chuẩn năm 2026) `officejs_excel_report_addin.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day44 #office_js_excel #batch_context_sync #excel_table_automation

---

## Day 45 — Phát Triển Tiện Ích `Excel` (Phần 2): Đăng Ký Hàm Bảng Tính Tùy Chỉnh `=CUSTOM()` Tự Động Cập Nhật Luồng Dữ Liệu Trực Tiếp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` | Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép nhân viên tài chính gõ hàm lấy tỷ giá hoặc tồn kho thời gian thực ngay trong ô Excel như hàm có sẵn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Phát Triển `Google Apps Script` Chuyên Nghiệp Bằng TypeScript Với `clasp`: Quản Lý Mã Nguồn Git, Kiểm Thử Cục Bộ & Đẩy Phiên Bản): Thoát khỏi trình sửa mã trực tuyến đơn sơ để áp dụng trọn vẹn kiểm tra kiểu chặt chẽ và quy trình bì; Day 42 (Tối Ưu Hóa `Google Sheets` Nhanh Gấp 100 Lần Bằng Đọc/Ghi Lô Mảng 2 Chiều & Xây Dựng Thanh Bên Giao Diện Tương Tác): Giảm thời gian chạy kịch bản xử lý 30.000 ô từ 5 phút xuống 1.2 giây nhờ gom đọc/ghi một lần duy nhấ; Day 43 (Tự Động Hóa `Google Workspace`: Trộn Mẫu Hợp Đồng Xuất `PDF` (Năm 2026) & Cổng Webhook Có Khóa Độc Quyền `LockService`): Ngăn chặn lỗi hai yêu cầu đến cùng giây ghi đè lên cùng một dòng bảng tính và tự động chia chặng tác; Day 44 (Phát Triển Tiện Ích `Microsoft Excel` Với `Office.js` (Phần 1): Chuỗi Đồng Bộ Lô `context.sync()`, Bảng Động & Biểu Đồ Quản Trị): Tự động tạo trang báo cáo định dạng chuẩn không làm nháy màn hình Excel trên cả Windows, macOS và tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Phát Triển Tiện Ích `Microsoft Word` Với `Office.js`: Quản Lý Thẻ Điều Khoản `Content Controls` & Kiểm Duyệt Mẫu Hợp Đồng (Năm 2026) (Chèn, khóa và đối chiếu tự động các điều khoản bắt buộc trong văn bản pháp lý doanh nghiệp trên cả Word Desktop lẫn Web.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ hàm bảng tính đẩy luồng trực tiếp cho Excel `officejs_streaming_functions.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ hàm bảng tính đẩy luồng trực tiếp cho Excel `officejs_streaming_functions.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cho phép nhân viên tài chính gõ hàm lấy tỷ giá hoặc tồn kho thời gian thực ngay trong ô Excel n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển Tiện Ích `Excel` (Phần 2): Đăng Ký Hàm Bảng Tính Tùy Chỉnh `=CUSTOM()` Tự Động Cập Nhật Luồng Dữ Liệu Trực Tiếp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép nhân viên tài chính gõ hàm lấy tỷ giá hoặc tồn kho thời gian thực ngay trong ô Excel như hàm có sẵn.
- Bài 2: Triển khai & kiểm chứng tự động Bộ hàm bảng tính đẩy luồng trực tiếp cho Excel `officejs_streaming_functions.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ hàm bảng tính đẩy luồng trực tiếp cho Excel `officejs_streaming_functions.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day45 #excel_custom_functions #streaming_cells_excel #spreadsheet_formulas_addin

---

## Day 46 — Phát Triển Tiện Ích `Microsoft Word` Với `Office.js`: Quản Lý Thẻ Điều Khoản `Content Controls` & Kiểm Duyệt Mẫu Hợp Đồng (Năm 2026)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` | Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chèn, khóa và đối chiếu tự động các điều khoản bắt buộc trong văn bản pháp lý doanh nghiệp trên cả Word Desktop lẫn Web.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 42 (Tối Ưu Hóa `Google Sheets` Nhanh Gấp 100 Lần Bằng Đọc/Ghi Lô Mảng 2 Chiều & Xây Dựng Thanh Bên Giao Diện Tương Tác): Giảm thời gian chạy kịch bản xử lý 30.000 ô từ 5 phút xuống 1.2 giây nhờ gom đọc/ghi một lần duy nhấ; Day 43 (Tự Động Hóa `Google Workspace`: Trộn Mẫu Hợp Đồng Xuất `PDF` (Năm 2026) & Cổng Webhook Có Khóa Độc Quyền `LockService`): Ngăn chặn lỗi hai yêu cầu đến cùng giây ghi đè lên cùng một dòng bảng tính và tự động chia chặng tác; Day 44 (Phát Triển Tiện Ích `Microsoft Excel` Với `Office.js` (Phần 1): Chuỗi Đồng Bộ Lô `context.sync()`, Bảng Động & Biểu Đồ Quản Trị): Tự động tạo trang báo cáo định dạng chuẩn không làm nháy màn hình Excel trên cả Windows, macOS và tr; Day 45 (Phát Triển Tiện Ích `Excel` (Phần 2): Đăng Ký Hàm Bảng Tính Tùy Chỉnh `=CUSTOM()` Tự Động Cập Nhật Luồng Dữ Liệu Trực Tiếp): Cho phép nhân viên tài chính gõ hàm lấy tỷ giá hoặc tồn kho thời gian thực ngay trong ô Excel như hà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Xây Dựng `Figma Plugin API`: Kiến Trúc Hai Luồng Hộp Cát, Duyệt `Auto-Layout` & Tự Sinh Mã Thành Phần Chuẩn Biến Thiết Kế (Quét bản vẽ phát hiện màu sắc/khoảng cách lệch chuẩn hệ thống thiết kế và xuất thẳng mã giao diện sạch trong 1 cú nhấp.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích rà soát và điền tự động điều khoản hợp đồng trên Word `officejs_word_clause_checker.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tiện ích rà soát và điền tự động điều khoản hợp đồng trên Word `officejs_word_clause_checker.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chèn, khóa và đối chiếu tự động các điều khoản bắt buộc trong văn bản pháp lý doanh nghiệp trên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển Tiện Ích `Microsoft Word` Với `Office.js`: Quản Lý Thẻ Điều Khoản `Content Controls` & Kiểm Duyệt Mẫu Hợp Đồng (Năm 2026)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chèn, khóa và đối chiếu tự động các điều khoản bắt buộc trong văn bản pháp lý doanh nghiệp trên cả Word Desktop lẫn Web.
- Bài 2: Triển khai & kiểm chứng tự động Tiện ích rà soát và điền tự động điều khoản hợp đồng trên Word `officejs_word_clause_checker.ts`
- Sản phẩm đầu ra kiểm chứng: Tiện ích rà soát và điền tự động điều khoản hợp đồng trên Word `officejs_word_clause_checker.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day46 #word_content_controls #officejs_word_addin #legal_doc_automation

---

## Day 47 — Xây Dựng `Figma Plugin API`: Kiến Trúc Hai Luồng Hộp Cát, Duyệt `Auto-Layout` & Tự Sinh Mã Thành Phần Chuẩn Biến Thiết Kế
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` | Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quét bản vẽ phát hiện màu sắc/khoảng cách lệch chuẩn hệ thống thiết kế và xuất thẳng mã giao diện sạch trong 1 cú nhấp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 43 (Tự Động Hóa `Google Workspace`: Trộn Mẫu Hợp Đồng Xuất `PDF` (Năm 2026) & Cổng Webhook Có Khóa Độc Quyền `LockService`): Ngăn chặn lỗi hai yêu cầu đến cùng giây ghi đè lên cùng một dòng bảng tính và tự động chia chặng tác; Day 44 (Phát Triển Tiện Ích `Microsoft Excel` Với `Office.js` (Phần 1): Chuỗi Đồng Bộ Lô `context.sync()`, Bảng Động & Biểu Đồ Quản Trị): Tự động tạo trang báo cáo định dạng chuẩn không làm nháy màn hình Excel trên cả Windows, macOS và tr; Day 45 (Phát Triển Tiện Ích `Excel` (Phần 2): Đăng Ký Hàm Bảng Tính Tùy Chỉnh `=CUSTOM()` Tự Động Cập Nhật Luồng Dữ Liệu Trực Tiếp): Cho phép nhân viên tài chính gõ hàm lấy tỷ giá hoặc tồn kho thời gian thực ngay trong ô Excel như hà; Day 46 (Phát Triển Tiện Ích `Microsoft Word` Với `Office.js`: Quản Lý Thẻ Điều Khoản `Content Controls` & Kiểm Duyệt Mẫu Hợp Đồng (Năm 2026)): Chèn, khóa và đối chiếu tự động các điều khoản bắt buộc trong văn bản pháp lý doanh nghiệp trên cả W
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Tự Động Hóa Trên `Google Workspace`, `Microsoft Office.js` & `Figma Plugin` (Kết nối luồng dữ liệu xuyên suốt từ bảng tính nghiệp vụ, văn bản hợp đồng tới hệ thống thiết kế sản phẩm.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Plugin kiểm toán chuẩn thiết kế và sinh mã thành phần trong Figma `figma_design_lint_codegen`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Plugin kiểm toán chuẩn thiết kế và sinh mã thành phần trong Figma `figma_design_lint_codegen`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Quét bản vẽ phát hiện màu sắc/khoảng cách lệch chuẩn hệ thống thiết kế và xuất thẳng mã giao di
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xây Dựng `Figma Plugin API`: Kiến Trúc Hai Luồng Hộp Cát, Duyệt `Auto-Layout` & Tự Sinh Mã Thành Phần Chuẩn Biến Thiết Kế
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quét bản vẽ phát hiện màu sắc/khoảng cách lệch chuẩn hệ thống thiết kế và xuất thẳng mã giao diện sạch trong 1 cú nhấp.
- Bài 2: Triển khai & kiểm chứng tự động Plugin kiểm toán chuẩn thiết kế và sinh mã thành phần trong Figma `figma_design_lint_codegen`
- Sản phẩm đầu ra kiểm chứng: Plugin kiểm toán chuẩn thiết kế và sinh mã thành phần trong Figma `figma_design_lint_codegen`

**Tags:** #j8_extensions_ide_ast_office_automation #day47 #figma_plugin_api #auto_layout_codegen #design_variables_sync

---

## Day 48 — Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Tự Động Hóa Trên `Google Workspace`, `Microsoft Office.js` & `Figma Plugin`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` | Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối luồng dữ liệu xuyên suốt từ bảng tính nghiệp vụ, văn bản hợp đồng tới hệ thống thiết kế sản phẩm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 44 (Phát Triển Tiện Ích `Microsoft Excel` Với `Office.js` (Phần 1): Chuỗi Đồng Bộ Lô `context.sync()`, Bảng Động & Biểu Đồ Quản Trị): Tự động tạo trang báo cáo định dạng chuẩn không làm nháy màn hình Excel trên cả Windows, macOS và tr; Day 45 (Phát Triển Tiện Ích `Excel` (Phần 2): Đăng Ký Hàm Bảng Tính Tùy Chỉnh `=CUSTOM()` Tự Động Cập Nhật Luồng Dữ Liệu Trực Tiếp): Cho phép nhân viên tài chính gõ hàm lấy tỷ giá hoặc tồn kho thời gian thực ngay trong ô Excel như hà; Day 46 (Phát Triển Tiện Ích `Microsoft Word` Với `Office.js`: Quản Lý Thẻ Điều Khoản `Content Controls` & Kiểm Duyệt Mẫu Hợp Đồng (Năm 2026)): Chèn, khóa và đối chiếu tự động các điều khoản bắt buộc trong văn bản pháp lý doanh nghiệp trên cả W; Day 47 (Xây Dựng `Figma Plugin API`: Kiến Trúc Hai Luồng Hộp Cát, Duyệt `Auto-Layout` & Tự Sinh Mã Thành Phần Chuẩn Biến Thiết Kế): Quét bản vẽ phát hiện màu sắc/khoảng cách lệch chuẩn hệ thống thiết kế và xuất thẳng mã giao diện sạ
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ ba tiện ích nâng cao năng suất doanh nghiệp `ch05_office_design_automation_pack`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ ba tiện ích nâng cao năng suất doanh nghiệp `ch05_office_design_automation_pack`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết nối luồng dữ liệu xuyên suốt từ bảng tính nghiệp vụ, văn bản hợp đồng tới hệ thống thiết kế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Tự Động Hóa Trên `Google Workspace`, `Microsoft Office.js` & `Figma Plugin`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối luồng dữ liệu xuyên suốt từ bảng tính nghiệp vụ, văn bản hợp đồng tới hệ thống thiết kế sản phẩm.
- Bài 2: Triển khai & kiểm chứng tự động Bộ ba tiện ích nâng cao năng suất doanh nghiệp `ch05_office_design_automation_pack`
- Sản phẩm đầu ra kiểm chứng: Bộ ba tiện ích nâng cao năng suất doanh nghiệp `ch05_office_design_automation_pack`

**Tags:** #j8_extensions_ide_ast_office_automation #day48 #review #google_apps_script #office_js #figma_plugins

---

# Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8

## Day 49 — Giao Thức `Chrome DevTools Protocol (CDP)` Cấp Thấp: Đánh Chặn Mạng Tốc Độ Cao, Giả Lập Mạng Yếu & Chụp Hồ Sơ Bộ Nhớ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 | Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gọi trực tiếp các miền lệnh nội tại của nhân Chromium để tắt tải tài nguyên thừa giảm 80% băng thông thu thập.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Tự Động Hóa Trang Động Phức Tạp Với `Playwright`: Xử Lý Cuộn Ảo Hóa Tải Dần & Tự Động Chụp Hồ Sơ `Trace` Khi Gặp Lỗi (Đợi thông minh theo sự ổn định của dữ liệu thay vì ngủ cứng và lưu trọn vẹn ảnh chụp cây DOM khi trang đích đổi giao diệ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ điều khiển phiên `CDP` tiết kiệm tài nguyên tối đa `cdp_lowlevel_interceptor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ điều khiển phiên `CDP` tiết kiệm tài nguyên tối đa `cdp_lowlevel_interceptor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Gọi trực tiếp các miền lệnh nội tại của nhân Chromium để tắt tải tài nguyên thừa giảm 80% băng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giao Thức `Chrome DevTools Protocol (CDP)` Cấp Thấp: Đánh Chặn Mạng Tốc Độ Cao, Giả Lập Mạng Yếu & Chụp Hồ Sơ Bộ Nhớ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gọi trực tiếp các miền lệnh nội tại của nhân Chromium để tắt tải tài nguyên thừa giảm 80% băng thông thu thập.
- Bài 2: Triển khai & kiểm chứng tự động Bộ điều khiển phiên `CDP` tiết kiệm tài nguyên tối đa `cdp_lowlevel_interceptor.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ điều khiển phiên `CDP` tiết kiệm tài nguyên tối đa `cdp_lowlevel_interceptor.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day49 #chrome_devtools_protocol #resource_blocking #network_emulation

---

## Day 50 — Tự Động Hóa Trang Động Phức Tạp Với `Playwright`: Xử Lý Cuộn Ảo Hóa Tải Dần & Tự Động Chụp Hồ Sơ `Trace` Khi Gặp Lỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 | Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đợi thông minh theo sự ổn định của dữ liệu thay vì ngủ cứng và lưu trọn vẹn ảnh chụp cây DOM khi trang đích đổi giao diện.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (Giao Thức `Chrome DevTools Protocol (CDP)` Cấp Thấp: Đánh Chặn Mạng Tốc Độ Cao, Giả Lập Mạng Yếu & Chụp Hồ Sơ Bộ Nhớ): Gọi trực tiếp các miền lệnh nội tại của nhân Chromium để tắt tải tài nguyên thừa giảm 80% băng thông
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Điều Phối Thu Thập Tài Liệu Lịch Sự Với `Crawlee`: Hàng Đợi Bền Đĩa, Tôn Trọng `robots.txt` & Tự Giảm Tốc Khi Đích Chậm (Thiết kế bộ thu thập nối tiếp được ngay từ điểm dừng nếu mất điện mà không bao giờ gây quá tải cho máy chủ tài liệu nguồ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình chạy tác vụ trình duyệt tự chẩn đoán sự cố `playwright_resilient_runner.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình chạy tác vụ trình duyệt tự chẩn đoán sự cố `playwright_resilient_runner.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đợi thông minh theo sự ổn định của dữ liệu thay vì ngủ cứng và lưu trọn vẹn ảnh chụp cây DOM kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Động Hóa Trang Động Phức Tạp Với `Playwright`: Xử Lý Cuộn Ảo Hóa Tải Dần & Tự Động Chụp Hồ Sơ `Trace` Khi Gặp Lỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đợi thông minh theo sự ổn định của dữ liệu thay vì ngủ cứng và lưu trọn vẹn ảnh chụp cây DOM khi trang đích đổi giao diện.
- Bài 2: Triển khai & kiểm chứng tự động Trình chạy tác vụ trình duyệt tự chẩn đoán sự cố `playwright_resilient_runner.ts`
- Sản phẩm đầu ra kiểm chứng: Trình chạy tác vụ trình duyệt tự chẩn đoán sự cố `playwright_resilient_runner.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day50 #playwright_automation #virtual_scroll_scraping #failure_trace_capture

---

## Day 51 — Điều Phối Thu Thập Tài Liệu Lịch Sự Với `Crawlee`: Hàng Đợi Bền Đĩa, Tôn Trọng `robots.txt` & Tự Giảm Tốc Khi Đích Chậm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 | Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế bộ thu thập nối tiếp được ngay từ điểm dừng nếu mất điện mà không bao giờ gây quá tải cho máy chủ tài liệu nguồn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (Giao Thức `Chrome DevTools Protocol (CDP)` Cấp Thấp: Đánh Chặn Mạng Tốc Độ Cao, Giả Lập Mạng Yếu & Chụp Hồ Sơ Bộ Nhớ): Gọi trực tiếp các miền lệnh nội tại của nhân Chromium để tắt tải tài nguyên thừa giảm 80% băng thông; Day 50 (Tự Động Hóa Trang Động Phức Tạp Với `Playwright`: Xử Lý Cuộn Ảo Hóa Tải Dần & Tự Động Chụp Hồ Sơ `Trace` Khi Gặp Lỗi): Đợi thông minh theo sự ổn định của dữ liệu thay vì ngủ cứng và lưu trọn vẹn ảnh chụp cây DOM khi tra
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Bóc Tách Văn Bản Kỹ Thuật Sạch Với `Readability` & `Turndown`: Giữ Trọn Vẹn Khối Mã Nguồn, Bảng Biểu Và Công Thức (Loại bỏ sạch thanh điều hướng, quảng cáo và chân trang rác để tạo kho tài liệu Markdown chất lượng cao.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống đồng bộ sơ đồ trang và hàng đợi thu thập lịch sự `crawlee_polite_scheduler.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ thống đồng bộ sơ đồ trang và hàng đợi thu thập lịch sự `crawlee_polite_scheduler.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thiết kế bộ thu thập nối tiếp được ngay từ điểm dừng nếu mất điện mà không bao giờ gây quá tải
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Điều Phối Thu Thập Tài Liệu Lịch Sự Với `Crawlee`: Hàng Đợi Bền Đĩa, Tôn Trọng `robots.txt` & Tự Giảm Tốc Khi Đích Chậm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế bộ thu thập nối tiếp được ngay từ điểm dừng nếu mất điện mà không bao giờ gây quá tải cho máy chủ tài liệu nguồn.
- Bài 2: Triển khai & kiểm chứng tự động Hệ thống đồng bộ sơ đồ trang và hàng đợi thu thập lịch sự `crawlee_polite_scheduler.ts`
- Sản phẩm đầu ra kiểm chứng: Hệ thống đồng bộ sơ đồ trang và hàng đợi thu thập lịch sự `crawlee_polite_scheduler.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day51 #crawlee_queues #polite_crawling #adaptive_autoscaled_pool

---

## Day 52 — Bóc Tách Văn Bản Kỹ Thuật Sạch Với `Readability` & `Turndown`: Giữ Trọn Vẹn Khối Mã Nguồn, Bảng Biểu Và Công Thức
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 | Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Loại bỏ sạch thanh điều hướng, quảng cáo và chân trang rác để tạo kho tài liệu Markdown chất lượng cao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (Giao Thức `Chrome DevTools Protocol (CDP)` Cấp Thấp: Đánh Chặn Mạng Tốc Độ Cao, Giả Lập Mạng Yếu & Chụp Hồ Sơ Bộ Nhớ): Gọi trực tiếp các miền lệnh nội tại của nhân Chromium để tắt tải tài nguyên thừa giảm 80% băng thông; Day 50 (Tự Động Hóa Trang Động Phức Tạp Với `Playwright`: Xử Lý Cuộn Ảo Hóa Tải Dần & Tự Động Chụp Hồ Sơ `Trace` Khi Gặp Lỗi): Đợi thông minh theo sự ổn định của dữ liệu thay vì ngủ cứng và lưu trọn vẹn ảnh chụp cây DOM khi tra; Day 51 (Điều Phối Thu Thập Tài Liệu Lịch Sự Với `Crawlee`: Hàng Đợi Bền Đĩa, Tôn Trọng `robots.txt` & Tự Giảm Tốc Khi Đích Chậm): Thiết kế bộ thu thập nối tiếp được ngay từ điểm dừng nếu mất điện mà không bao giờ gây quá tải cho m
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Phát Hiện & Khử Trùng Tài Liệu Gần Giống Nhau Ở Quy Mô Lớn Bằng Dấu Vân Tay `SimHash` & Khoảng Cách Bit `Hamming` (Loại bỏ tức thì các trang tài liệu trùng nội dung 95% chỉ khác phiên bản đường dẫn giúp kho tri thức luôn cô đọng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun trích xuất bài viết sang Markdown chuẩn mực `clean_docs_markdown_extractor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun trích xuất bài viết sang Markdown chuẩn mực `clean_docs_markdown_extractor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Loại bỏ sạch thanh điều hướng, quảng cáo và chân trang rác để tạo kho tài liệu Markdown chất lư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Bóc Tách Văn Bản Kỹ Thuật Sạch Với `Readability` & `Turndown`: Giữ Trọn Vẹn Khối Mã Nguồn, Bảng Biểu Và Công Thức
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ sạch thanh điều hướng, quảng cáo và chân trang rác để tạo kho tài liệu Markdown chất lượng cao.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun trích xuất bài viết sang Markdown chuẩn mực `clean_docs_markdown_extractor.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun trích xuất bài viết sang Markdown chuẩn mực `clean_docs_markdown_extractor.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day52 #mozilla_readability #turndown_markdown #codeblock_preservation

---

## Day 53 — Phát Hiện & Khử Trùng Tài Liệu Gần Giống Nhau Ở Quy Mô Lớn Bằng Dấu Vân Tay `SimHash` & Khoảng Cách Bit `Hamming`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 | Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Loại bỏ tức thì các trang tài liệu trùng nội dung 95% chỉ khác phiên bản đường dẫn giúp kho tri thức luôn cô đọng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (Giao Thức `Chrome DevTools Protocol (CDP)` Cấp Thấp: Đánh Chặn Mạng Tốc Độ Cao, Giả Lập Mạng Yếu & Chụp Hồ Sơ Bộ Nhớ): Gọi trực tiếp các miền lệnh nội tại của nhân Chromium để tắt tải tài nguyên thừa giảm 80% băng thông; Day 50 (Tự Động Hóa Trang Động Phức Tạp Với `Playwright`: Xử Lý Cuộn Ảo Hóa Tải Dần & Tự Động Chụp Hồ Sơ `Trace` Khi Gặp Lỗi): Đợi thông minh theo sự ổn định của dữ liệu thay vì ngủ cứng và lưu trọn vẹn ảnh chụp cây DOM khi tra; Day 51 (Điều Phối Thu Thập Tài Liệu Lịch Sự Với `Crawlee`: Hàng Đợi Bền Đĩa, Tôn Trọng `robots.txt` & Tự Giảm Tốc Khi Đích Chậm): Thiết kế bộ thu thập nối tiếp được ngay từ điểm dừng nếu mất điện mà không bao giờ gây quá tải cho m; Day 52 (Bóc Tách Văn Bản Kỹ Thuật Sạch Với `Readability` & `Turndown`: Giữ Trọn Vẹn Khối Mã Nguồn, Bảng Biểu Và Công Thức): Loại bỏ sạch thanh điều hướng, quảng cáo và chân trang rác để tạo kho tài liệu Markdown chất lượng c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Gỡ Bẫy Vận Hành Trình Duyệt Dài Ngày: Tiến Trình Mồ Côi (`Zombie Chromium`), Đầy Thư Mục Tạm & Tái Chế Ngữ Cảnh Định Kỳ (Thiết lập cơ chế đóng/mở mới ngữ cảnh trình duyệt sau mỗi chặng trang để giữ mức RAM phẳng suốt 24/7.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ lọc trùng lặp gần đúng tốc độ cao `simhash_document_deduper.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Động cơ lọc trùng lặp gần đúng tốc độ cao `simhash_document_deduper.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Loại bỏ tức thì các trang tài liệu trùng nội dung 95% chỉ khác phiên bản đường dẫn giúp kho tri
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Hiện & Khử Trùng Tài Liệu Gần Giống Nhau Ở Quy Mô Lớn Bằng Dấu Vân Tay `SimHash` & Khoảng Cách Bit `Hamming`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ tức thì các trang tài liệu trùng nội dung 95% chỉ khác phiên bản đường dẫn giúp kho tri thức luôn cô đọng.
- Bài 2: Triển khai & kiểm chứng tự động Động cơ lọc trùng lặp gần đúng tốc độ cao `simhash_document_deduper.ts`
- Sản phẩm đầu ra kiểm chứng: Động cơ lọc trùng lặp gần đúng tốc độ cao `simhash_document_deduper.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day53 #simhash_dedup #hamming_distance #corpus_cleaning

---

## Day 54 — Gỡ Bẫy Vận Hành Trình Duyệt Dài Ngày: Tiến Trình Mồ Côi (`Zombie Chromium`), Đầy Thư Mục Tạm & Tái Chế Ngữ Cảnh Định Kỳ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 | Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết lập cơ chế đóng/mở mới ngữ cảnh trình duyệt sau mỗi chặng trang để giữ mức RAM phẳng suốt 24/7.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 50 (Tự Động Hóa Trang Động Phức Tạp Với `Playwright`: Xử Lý Cuộn Ảo Hóa Tải Dần & Tự Động Chụp Hồ Sơ `Trace` Khi Gặp Lỗi): Đợi thông minh theo sự ổn định của dữ liệu thay vì ngủ cứng và lưu trọn vẹn ảnh chụp cây DOM khi tra; Day 51 (Điều Phối Thu Thập Tài Liệu Lịch Sự Với `Crawlee`: Hàng Đợi Bền Đĩa, Tôn Trọng `robots.txt` & Tự Giảm Tốc Khi Đích Chậm): Thiết kế bộ thu thập nối tiếp được ngay từ điểm dừng nếu mất điện mà không bao giờ gây quá tải cho m; Day 52 (Bóc Tách Văn Bản Kỹ Thuật Sạch Với `Readability` & `Turndown`: Giữ Trọn Vẹn Khối Mã Nguồn, Bảng Biểu Và Công Thức): Loại bỏ sạch thanh điều hướng, quảng cáo và chân trang rác để tạo kho tài liệu Markdown chất lượng c; Day 53 (Phát Hiện & Khử Trùng Tài Liệu Gần Giống Nhau Ở Quy Mô Lớn Bằng Dấu Vân Tay `SimHash` & Khoảng Cách Bit `Hamming`): Loại bỏ tức thì các trang tài liệu trùng nội dung 95% chỉ khác phiên bản đường dẫn giúp kho tri thức
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Điều Khiển `CDP`, Hàng Đợi `Crawlee`, Bóc Tách `Markdown` & Quản Lý Bể Trình Duyệt (Tổng hợp quy trình xây dựng kho tri thức ngoại tuyến sạch, chuẩn cấu trúc và vận hành êm ái trên máy cấu hình vừa.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ giám sát vòng đời & tái chế trình duyệt chạy bền dài ngày `browser_pool_watchdog.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ giám sát vòng đời & tái chế trình duyệt chạy bền dài ngày `browser_pool_watchdog.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thiết lập cơ chế đóng/mở mới ngữ cảnh trình duyệt sau mỗi chặng trang để giữ mức RAM phẳng suốt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Vận Hành Trình Duyệt Dài Ngày: Tiến Trình Mồ Côi (`Zombie Chromium`), Đầy Thư Mục Tạm & Tái Chế Ngữ Cảnh Định Kỳ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập cơ chế đóng/mở mới ngữ cảnh trình duyệt sau mỗi chặng trang để giữ mức RAM phẳng suốt 24/7.
- Bài 2: Triển khai & kiểm chứng tự động Bộ giám sát vòng đời & tái chế trình duyệt chạy bền dài ngày `browser_pool_watchdog.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ giám sát vòng đời & tái chế trình duyệt chạy bền dài ngày `browser_pool_watchdog.ts`

**Tags:** #j8_extensions_ide_ast_office_automation #day54 #zombie_chromium_cleanup #context_recycling #headless_memory_cap

---

## Day 55 — Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Điều Khiển `CDP`, Hàng Đợi `Crawlee`, Bóc Tách `Markdown` & Quản Lý Bể Trình Duyệt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 | Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp quy trình xây dựng kho tri thức ngoại tuyến sạch, chuẩn cấu trúc và vận hành êm ái trên máy cấu hình vừa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Điều Phối Thu Thập Tài Liệu Lịch Sự Với `Crawlee`: Hàng Đợi Bền Đĩa, Tôn Trọng `robots.txt` & Tự Giảm Tốc Khi Đích Chậm): Thiết kế bộ thu thập nối tiếp được ngay từ điểm dừng nếu mất điện mà không bao giờ gây quá tải cho m; Day 52 (Bóc Tách Văn Bản Kỹ Thuật Sạch Với `Readability` & `Turndown`: Giữ Trọn Vẹn Khối Mã Nguồn, Bảng Biểu Và Công Thức): Loại bỏ sạch thanh điều hướng, quảng cáo và chân trang rác để tạo kho tài liệu Markdown chất lượng c; Day 53 (Phát Hiện & Khử Trùng Tài Liệu Gần Giống Nhau Ở Quy Mô Lớn Bằng Dấu Vân Tay `SimHash` & Khoảng Cách Bit `Hamming`): Loại bỏ tức thì các trang tài liệu trùng nội dung 95% chỉ khác phiên bản đường dẫn giúp kho tri thức; Day 54 (Gỡ Bẫy Vận Hành Trình Duyệt Dài Ngày: Tiến Trình Mồ Côi (`Zombie Chromium`), Đầy Thư Mục Tạm & Tái Chế Ngữ Cảnh Định Kỳ): Thiết lập cơ chế đóng/mở mới ngữ cảnh trình duyệt sau mỗi chặng trang để giữ mức RAM phẳng suốt 24/7
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Capstone Khóa 8 (Phần 1): Hệ Sinh Thái Công Cụ Kỹ Sư `DevCraft Suite` — Tiện Ích `Chrome MV3` Side Panel Thu Thập Tài Liệu Sạch + Biên Dịch `Unified`/`MDX`/`Shiki` (Lưu bất kỳ trang đặc tả kỹ thuật đang mở về kho tri thức cá nhân chuẩn MDX có tô sáng mã nguồn, mục lục tiếng Việt và tư)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung thu thập và chuẩn hóa tài liệu kỹ thuật tự động `ch06_knowledge_harvester_core`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung thu thập và chuẩn hóa tài liệu kỹ thuật tự động `ch06_knowledge_harvester_core`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tổng hợp quy trình xây dựng kho tri thức ngoại tuyến sạch, chuẩn cấu trúc và vận hành êm ái trê
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Điều Khiển `CDP`, Hàng Đợi `Crawlee`, Bóc Tách `Markdown` & Quản Lý Bể Trình Duyệt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp quy trình xây dựng kho tri thức ngoại tuyến sạch, chuẩn cấu trúc và vận hành êm ái trên máy cấu hình vừa.
- Bài 2: Triển khai & kiểm chứng tự động Khung thu thập và chuẩn hóa tài liệu kỹ thuật tự động `ch06_knowledge_harvester_core`
- Sản phẩm đầu ra kiểm chứng: Khung thu thập và chuẩn hóa tài liệu kỹ thuật tự động `ch06_knowledge_harvester_core`

**Tags:** #j8_extensions_ide_ast_office_automation #day55 #review #cdp_playwright #crawlee #clean_markdown

---

## Day 56 — Capstone Khóa 8 (Phần 1): Hệ Sinh Thái Công Cụ Kỹ Sư `DevCraft Suite` — Tiện Ích `Chrome MV3` Side Panel Thu Thập Tài Liệu Sạch + Biên Dịch `Unified`/`MDX`/`Shiki`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 | Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lưu bất kỳ trang đặc tả kỹ thuật đang mở về kho tri thức cá nhân chuẩn MDX có tô sáng mã nguồn, mục lục tiếng Việt và tương thích mọi chính sách CSP.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 52 (Bóc Tách Văn Bản Kỹ Thuật Sạch Với `Readability` & `Turndown`: Giữ Trọn Vẹn Khối Mã Nguồn, Bảng Biểu Và Công Thức): Loại bỏ sạch thanh điều hướng, quảng cáo và chân trang rác để tạo kho tài liệu Markdown chất lượng c; Day 53 (Phát Hiện & Khử Trùng Tài Liệu Gần Giống Nhau Ở Quy Mô Lớn Bằng Dấu Vân Tay `SimHash` & Khoảng Cách Bit `Hamming`): Loại bỏ tức thì các trang tài liệu trùng nội dung 95% chỉ khác phiên bản đường dẫn giúp kho tri thức; Day 54 (Gỡ Bẫy Vận Hành Trình Duyệt Dài Ngày: Tiến Trình Mồ Côi (`Zombie Chromium`), Đầy Thư Mục Tạm & Tái Chế Ngữ Cảnh Định Kỳ): Thiết lập cơ chế đóng/mở mới ngữ cảnh trình duyệt sau mỗi chặng trang để giữ mức RAM phẳng suốt 24/7; Day 55 (Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Điều Khiển `CDP`, Hàng Đợi `Crawlee`, Bóc Tách `Markdown` & Quản Lý Bể Trình Duyệt): Tổng hợp quy trình xây dựng kho tri thức ngoại tuyến sạch, chuẩn cấu trúc và vận hành êm ái trên máy
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Capstone Khóa 8 (Phần 2): Tiện Ích `VS Code` + `LSP` Tra Cứu Kho Tri Thức & Tự Sửa Quy Chuẩn Bằng `AST`, Kèm Xuất Báo Cáo Chất Lượng Lên `Sheets` / `Excel` (Gợi ý ví dụ chuẩn ngay trong hộp `Hover`/`CodeAction` của IDE, chạy quy tắc AST tự sửa lỗi và đồng bộ bảng chỉ số kỹ thu)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ Tiện ích Trình duyệt MV3 + Bộ biên dịch xuất bản `Unified` của `DevCraft Suite`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ Tiện ích Trình duyệt MV3 + Bộ biên dịch xuất bản `Unified` của `DevCraft Suite`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Lưu bất kỳ trang đặc tả kỹ thuật đang mở về kho tri thức cá nhân chuẩn MDX có tô sáng mã nguồn,
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Capstone Khóa 8 (Phần 1): Hệ Sinh Thái Công Cụ Kỹ Sư `DevCraft Suite` — Tiện Ích `Chrome MV3` Side Panel Thu Thập Tài Liệu Sạch + Biên Dịch `Unified`/`MDX`/`Shiki`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu bất kỳ trang đặc tả kỹ thuật đang mở về kho tri thức cá nhân chuẩn MDX có tô sáng mã nguồn, mục lục tiếng Việt và tương thích mọi chính sách CSP.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ Tiện ích Trình duyệt MV3 + Bộ biên dịch xuất bản `Unified` của `DevCraft Suite`
- Sản phẩm đầu ra kiểm chứng: Phân hệ Tiện ích Trình duyệt MV3 + Bộ biên dịch xuất bản `Unified` của `DevCraft Suite`

**Tags:** #j8_extensions_ide_ast_office_automation #day56 #capstone #devcraft_clipper #mv3_sidepanel #unified_mdx

---

## Day 57 — Capstone Khóa 8 (Phần 2): Tiện Ích `VS Code` + `LSP` Tra Cứu Kho Tri Thức & Tự Sửa Quy Chuẩn Bằng `AST`, Kèm Xuất Báo Cáo Chất Lượng Lên `Sheets` / `Excel`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee | Chương: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 | Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gợi ý ví dụ chuẩn ngay trong hộp `Hover`/`CodeAction` của IDE, chạy quy tắc AST tự sửa lỗi và đồng bộ bảng chỉ số kỹ thuật sang bảng tính văn phòng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Phát Hiện & Khử Trùng Tài Liệu Gần Giống Nhau Ở Quy Mô Lớn Bằng Dấu Vân Tay `SimHash` & Khoảng Cách Bit `Hamming`): Loại bỏ tức thì các trang tài liệu trùng nội dung 95% chỉ khác phiên bản đường dẫn giúp kho tri thức; Day 54 (Gỡ Bẫy Vận Hành Trình Duyệt Dài Ngày: Tiến Trình Mồ Côi (`Zombie Chromium`), Đầy Thư Mục Tạm & Tái Chế Ngữ Cảnh Định Kỳ): Thiết lập cơ chế đóng/mở mới ngữ cảnh trình duyệt sau mỗi chặng trang để giữ mức RAM phẳng suốt 24/7; Day 55 (Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Điều Khiển `CDP`, Hàng Đợi `Crawlee`, Bóc Tách `Markdown` & Quản Lý Bể Trình Duyệt): Tổng hợp quy trình xây dựng kho tri thức ngoại tuyến sạch, chuẩn cấu trúc và vận hành êm ái trên máy; Day 56 (Capstone Khóa 8 (Phần 1): Hệ Sinh Thái Công Cụ Kỹ Sư `DevCraft Suite` — Tiện Ích `Chrome MV3` Side Panel Thu Thập Tài Liệu Sạch + Biên Dịch `Unified`/`MDX`/`Shiki`): Lưu bất kỳ trang đặc tả kỹ thuật đang mở về kho tri thức cá nhân chuẩn MDX có tô sáng mã nguồn, mục 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Toàn bộ hệ sinh thái `DevCraft Suite v1.0` vận hành ăn khớp từ Trình duyệt, VS Code LSP tới Bảng tính
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Toàn bộ hệ sinh thái `DevCraft Suite v1.0` vận hành ăn khớp từ Trình duyệt, VS Code LSP tới Bảng tính; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Gợi ý ví dụ chuẩn ngay trong hộp `Hover`/`CodeAction` của IDE, chạy quy tắc AST tự sửa lỗi và đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Capstone Khóa 8 (Phần 2): Tiện Ích `VS Code` + `LSP` Tra Cứu Kho Tri Thức & Tự Sửa Quy Chuẩn Bằng `AST`, Kèm Xuất Báo Cáo Chất Lượng Lên `Sheets` / `Excel`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gợi ý ví dụ chuẩn ngay trong hộp `Hover`/`CodeAction` của IDE, chạy quy tắc AST tự sửa lỗi và đồng bộ bảng chỉ số kỹ thuật sang bảng tính văn phòng.
- Bài 2: Triển khai & kiểm chứng tự động Toàn bộ hệ sinh thái `DevCraft Suite v1.0` vận hành ăn khớp từ Trình duyệt, VS Code LSP tới Bảng tính
- Sản phẩm đầu ra kiểm chứng: Toàn bộ hệ sinh thái `DevCraft Suite v1.0` vận hành ăn khớp từ Trình duyệt, VS Code LSP tới Bảng tính

**Tags:** #j8_extensions_ide_ast_office_automation #day57 #capstone #devcraft_lsp #ast_autofix #sheets_reporting

---
