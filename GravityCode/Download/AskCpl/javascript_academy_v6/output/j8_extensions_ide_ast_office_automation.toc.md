# Giáo trình: Khóa 8: Chrome Extension MV3, VS Code Extension & LSP/Tree-sitter, Tự Viết Compiler/Bytecode VM/Codemods, Unified/MDX, Apps Script/Office.js/Figma & Crawlee

- **Lĩnh vực:** Browser Extensions MV3, VS Code/LSP/Tree-sitter, Compilers/Bytecode VM/Codemods, Unified/MDX, Google Apps Script/Office.js/Figma & Crawlee
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 6 Chương · 57 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Xây dựng Chrome/Edge Extension Manifest V3 sống bền qua chu kỳ ngủ đông, cô lập CSS bằng Shadow DOM và tương thích Trusted Types CSP.
- Phát triển VS Code Extension hoàn chỉnh kèm máy chủ ngôn ngữ LSP và Tree-sitter gợi ý, nhảy tới định nghĩa và đổi tên toàn dự án.
- Tự cài đặt trình phân tích Pratt Parser + Type Checker + máy ảo Bytecode có ngân sách bước chạy, viết plugin AST và nâng cấp mã tự động bằng Codemods.
- Vận hành đường ống xuất bản MDX, plugin tự động hóa Google Workspace / Excel Office.js / Figma và bộ thu thập tài liệu Crawlee chuẩn mực.

## Chương 1: Chương 1: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` (Day 1–12 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từng mảng kỹ thuật giúp tiện ích mở rộng trình duyệt sống bền hàng trăm giờ qua chu kỳ ngủ đông, tương thích CSP nghiêm ngặt và tự động hóa cổng phức tạp.
### Unit: Cấu trúc Manifest V3, Vòng đời Service Worker không trạng thái bền, Port IPC chia mảnh, Cô lập ISOLATED/MAIN world & Shadow DOM CSP (6 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc `Manifest V3` Nền Tảng: Phân Tách Popup, Content Script, Quyền Hạn Tối Thiểu & Lưu Trữ Đồng Bộ `chrome.storage`
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Vòng Đời Ngủ Đông Của `Service Worker` Trong `MV3`: Đăng Ký Sự Kiện Đỉnh Tệp, `chrome.alarms` & Khóa Chống Đua Ghi Đa Tab
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Truyền Dữ Liệu Lớn Trong `MV3` Qua Kênh `chrome.runtime` `Port` Tự Kết Nối Lại & Chia Mảnh Tải Trọng Nhiều Megabyte
- **Day 4** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Mã Hóa Hai Chiều `UTF-8` ↔ `Base64` Bằng `TextEncoder`/`TextDecoder` Chống Phình Gấp Đôi Dữ Liệu Tiếng Việt Trong Tiện Ích
- **Day 5** [concept · 60p · 🖼️ `diagram_mermaid`]: Ranh Giới Thế Giới Kịch Bản Trong `MV3` (`ISOLATED` vs `MAIN` World) & Giao Tiếp Cầu Nối Có Kiểm Duyệt Chống Lộ Quyền
- **Day 6** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cô Lập Giao Diện Tiện Ích Bằng `Shadow DOM` & Tương Thích Tuyệt Đối Chính Sách Bảo Mật Nghiêm Ngặt `TrustedHTML` CSP
### Unit: Offscreen Document, Side Panel API, Quy tắc mạng declarativeNetRequest, Tự động hóa đa iframe & Xét duyệt Web Store (6 ngày · chiến lược `component`)
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Năng Lực Bổ Trợ `MV3` (Phần 1): Xử Lý Âm Thanh/Clipboard Qua `Offscreen Document` & Thanh Trợ Lý Bền Vững `Side Panel`
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Năng Lực Bổ Trợ `MV3` (Phần 2): Quản Lý Quy Tắc Lọc & Chuyển Hướng Mạng Tốc Độ Cao Với `declarativeNetRequest`
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Trình Gỡ Lỗi Với Bảng `DevTools` Tùy Chỉnh: Quan Sát Kênh Mạng & Trạng Thái Ứng Diện Theo Thời Gian Thực
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Tự Động Hóa Cổng Doanh Nghiệp Đa Tầng `iframe` Lồng Nhau & Mô Phỏng Chuỗi Sự Kiện Nhập Liệu Chuẩn Xác
- **Day 11** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Quyền Tối Thiểu `activeTab`, Chống Lỗi `Extension context invalidated` Khi Cập Nhật & Chuẩn Xét Duyệt Store
- **Day 12** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Service Worker`, `Shadow DOM`, `TrustedHTML`, `Side Panel` & Đa Khung Trong `MV3`

## Chương 2: Chương 2: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` (Day 13–22 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ kỹ nghệ chế tạo công cụ ngay bên trong trình soạn thảo mã nguồn: từ giao diện cây, bóng đèn sửa nhanh tới trí tuệ ngôn ngữ thời gian thực.
### Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter (10 ngày · chiến lược `component`)
- **Day 13** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Extension Host` Của `VS Code`: Kích Hoạt Lười Biếng, Đăng Ký Lệnh, Phím Tắt & Cây Điều Hướng `TreeDataProvider`
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Trực Tiếp Trên Trình Soạn Thảo (Phần 1): Bóng Đèn Sửa Nhanh `CodeActionProvider` & Tái Cấu Trúc Đoạn Đang Chọn
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Trình Soạn Thảo (Phần 2): Hiển Thị Chỉ Số Trực Tiếp Bằng `CodeLens` & Tô Nền Cảnh Báo Qua `TextEditorDecorationType`
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Bảng Giao Diện Tùy Biến Trong IDE Với `WebviewPanel`: Cầu Nối Tin Nhắn Có Kiểu, Lưu Trạng Thái & Khóa `Nonce CSP`
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Máy Chủ `Language Server Protocol (LSP)` (Phần 1): Giao Tiếp `JSON-RPC` & Đồng Bộ Thay Đổi Văn Bản Gia Tăng
- **Day 18** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Máy Chủ `LSP` (Phần 2): Gợi Ý Ngữ Cảnh `Completion`, Chú Thích Nổi `Hover` & Gạch Chân Chẩn Đoán Lỗi Thời Gian Thực
- **Day 19** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Máy Chủ `LSP` (Phần 3): Nhảy Tới Định Nghĩa (`Go to Definition`), Tìm Tham Chiếu & Đổi Tên Ký Hiệu Xuyên Nhiều Tệp
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Cú Pháp Gia Tăng Chịu Lỗi Gõ Dở Dưới 1ms Với `Tree-sitter` WASM & Truy Vấn Hình Mẫu `S-Expression`
- **Day 21** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Tiện Ích `.vsix` Độc Lập & Gỡ Bẫy Mất Định Danh Nhà Phát Hành, Nghẽn `Extension Host` Hoặc Đụng Phím Tắt
- **Day 22** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Tiện Ích `VS Code`, Giao Diện `Webview`, Máy Chủ `LSP` & Bộ Phân Tích `Tree-sitter`

## Chương 3: Chương 3: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` (Day 23–34 · Độ khó 2/5)
> **Mục tiêu:** Nắm trọn lý thuyết và thực hành chế tạo ngôn ngữ kịch bản an toàn, công cụ kiểm tra quy chuẩn riêng và di trú tự động hàng nghìn tệp mã nguồn.
### Unit: Tự viết Lexer, Pratt Parser sinh AST, Bảng ký hiệu & Type Checker tĩnh, Biên dịch Bytecode, Stack VM có ngân sách Gas & SourceMap (5 ngày · chiến lược `component`)
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 1): Bộ Quét Từ Tố Lưu Tọa Độ Dòng/Cột (`Lexer`) & Khung Báo Lỗi Cú Pháp Trực Quan
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 2): Bộ Phân Tích Độ Ưu Tiên Toán Tử `Pratt Parser` Sinh Cây `AST` & Tự Định Dạng Mã
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 3): Bảng Ký Hiệu Phân Cấp Phạm Vi & Trình Kiểm Tra Kiểu Tĩnh (`Static Type Checker`)
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 4): Thiết Kế Tập Lệnh `Bytecode` & Máy Ảo Ngăn Xếp Có Ngân Sách Bước Chạy Chống Lặp Vô Tận
- **Day 27** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 5): Dịch Mã Ngôn Ngữ Riêng Sang JavaScript Sạch & Sinh Bản Đồ Ánh Xạ `SourceMap` Chính Xác
### Unit: Viết luật ESLint có RuleFixer, Plugin Vite/Rollup, Babel AST Macro & Nâng cấp mã hàng loạt với jscodeshift / ts-morph (7 ngày · chiến lược `component`)
- **Day 28** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Quy Tắc Kiểm Tra Tĩnh Trên `ESLint` Kèm Bộ Tự Động Sửa Lỗi Mã Nguồn (`RuleFixer`) Cho Quy Chuẩn Kiến Trúc Đội Ngũ
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Viết Plugin Biến Đổi Cây Cú Pháp Lúc Biên Dịch Với `Babel` (`Visitor` Pattern): Tự Chèn Nhãn Gỡ Lỗi & Tối Ưu Biểu Thức Hằng
- **Day 30** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Plugin Cho `Vite` & `Rollup`: Quy Ước Mô-đun Ảo `\0virtual:`, Biến Đổi Tài Nguyên Lúc Đóng Gói & Nạp Nóng `HMR`
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nâng Cấp Mã Nguồn Hàng Loạt Với `jscodeshift`: Tìm Kiếm – Thay Thế Theo Cấu Trúc Cây Cú Pháp Giữ Nguyên Định Dạng Gốc
- **Day 32** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đại Phẫu Tái Cấu Trúc Nhận Biết Hệ Kiểu Xuyên Toàn Kho Mã Với `ts-morph` (Phân Biệt Trùng Tên Phương Thức Khác Lớp)
- **Day 33** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Khi Biến Đổi `AST` & Viết `Codemod`: Mất Chú Thích Đầu Tệp, Đụng Độ Tên Biến Mới Sinh & Lặp Vô Tận Visitor
- **Day 34** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Chuỗi `Pratt Parser` → `Type Checker` → `Bytecode VM` & Hệ Plugin/Codemod `AST`

## Chương 4: Chương 4: Đường Ống Xuất Bản Tri Thức Cấu Trúc Với Hệ Sinh Thái `Unified` — `Remark` (`mdast`), `Rehype` (`hast`), `Shiki` & `MDX v3` (Day 35–40 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ kiến trúc biên dịch tài liệu đứng sau các cổng hướng dẫn kỹ thuật, sách tương tác và nền tảng học tập hiện đại.
### Unit: Biến đổi cây cú pháp văn bản mdast/hast, Lọc sạch HTML, Tô màu mã nguồn Shiki hai chủ đề & Biên dịch tài liệu sống MDX v3 (6 ngày · chiến lược `component`)
- **Day 35** [concept · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `Unified` (Phần 1): Duyệt Cây Văn Bản `mdast` Với `Remark`, Tự Viết Plugin Khối Ghi Chú & Trích Xuất Mục Lục Tiếng Việt
- **Day 36** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `Unified` (Phần 2): Chuyển Đổi Sang Cây HTML `Rehype`, Dựng Toán `KaTeX` & Khóa An Toàn Với `rehype-sanitize`
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tô Sáng Mã Nguồn Chuẩn IDE Bằng `Shiki`: Hỗ Trợ Kép Chủ Đề Sáng/Tối Qua Biến CSS, Đánh Dấu Dòng Thay Đổi & Nút Sao Chép
- **Day 38** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biên Dịch Tài Liệu Kỹ Thuật Sống Với `MDX v3`: Nhúng Thành Phần Thực Hành Trực Tiếp & Bộ Đệm Băm Tệp Tăng Tốc Dựng Trang
- **Day 39** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Chỉ Mục Tìm Kiếm Ngoại Tuyến Tới Từng Đề Mục Con `###` (Hỗ Trợ Cả Có Dấu Lẫn Không Dấu Tiếng Việt)
- **Day 40** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Plugin `Remark`/`Rehype`, `Shiki` & Trình Dựng `MDX v3` Có Bộ Đệm Băm Tệp

## Chương 5: Chương 5: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` (Day 41–48 · Độ khó 2/5)
> **Mục tiêu:** Nhúng trực tiếp các quy trình tự động hóa thông minh vào bảng tính, trình soạn thảo văn bản và công cụ thiết kế giao diện hàng ngày.
### Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System (8 ngày · chiến lược `component`)
- **Day 41** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Google Apps Script` Chuyên Nghiệp Bằng TypeScript Với `clasp`: Quản Lý Mã Nguồn Git, Kiểm Thử Cục Bộ & Đẩy Phiên Bản
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Hóa `Google Sheets` Nhanh Gấp 100 Lần Bằng Đọc/Ghi Lô Mảng 2 Chiều & Xây Dựng Thanh Bên Giao Diện Tương Tác
- **Day 43** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa `Google Workspace`: Trộn Mẫu Hợp Đồng Xuất `PDF` (Năm 2026) & Cổng Webhook Có Khóa Độc Quyền `LockService`
- **Day 44** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Tiện Ích `Microsoft Excel` Với `Office.js` (Phần 1): Chuỗi Đồng Bộ Lô `context.sync()`, Bảng Động & Biểu Đồ Quản Trị
- **Day 45** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Tiện Ích `Excel` (Phần 2): Đăng Ký Hàm Bảng Tính Tùy Chỉnh `=CUSTOM()` Tự Động Cập Nhật Luồng Dữ Liệu Trực Tiếp
- **Day 46** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Tiện Ích `Microsoft Word` Với `Office.js`: Quản Lý Thẻ Điều Khoản `Content Controls` & Kiểm Duyệt Mẫu Hợp Đồng (Năm 2026)
- **Day 47** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng `Figma Plugin API`: Kiến Trúc Hai Luồng Hộp Cát, Duyệt `Auto-Layout` & Tự Sinh Mã Thành Phần Chuẩn Biến Thiết Kế
- **Day 48** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Tự Động Hóa Trên `Google Workspace`, `Microsoft Office.js` & `Figma Plugin`

## Chương 6: Chương 6: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 (Day 49–57 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng các đường ống thu thập và chuẩn hóa tài liệu công khai tôn trọng máy chủ đích, bền bỉ dài ngày không đơ trình duyệt.
### Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 (9 ngày · chiến lược `component`)
- **Day 49** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Thức `Chrome DevTools Protocol (CDP)` Cấp Thấp: Đánh Chặn Mạng Tốc Độ Cao, Giả Lập Mạng Yếu & Chụp Hồ Sơ Bộ Nhớ
- **Day 50** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Trang Động Phức Tạp Với `Playwright`: Xử Lý Cuộn Ảo Hóa Tải Dần & Tự Động Chụp Hồ Sơ `Trace` Khi Gặp Lỗi
- **Day 51** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Thu Thập Tài Liệu Lịch Sự Với `Crawlee`: Hàng Đợi Bền Đĩa, Tôn Trọng `robots.txt` & Tự Giảm Tốc Khi Đích Chậm
- **Day 52** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bóc Tách Văn Bản Kỹ Thuật Sạch Với `Readability` & `Turndown`: Giữ Trọn Vẹn Khối Mã Nguồn, Bảng Biểu Và Công Thức
- **Day 53** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Hiện & Khử Trùng Tài Liệu Gần Giống Nhau Ở Quy Mô Lớn Bằng Dấu Vân Tay `SimHash` & Khoảng Cách Bit `Hamming`
- **Day 54** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Vận Hành Trình Duyệt Dài Ngày: Tiến Trình Mồ Côi (`Zombie Chromium`), Đầy Thư Mục Tạm & Tái Chế Ngữ Cảnh Định Kỳ
- **Day 55** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Điều Khiển `CDP`, Hàng Đợi `Crawlee`, Bóc Tách `Markdown` & Quản Lý Bể Trình Duyệt
- **Day 56** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 8 (Phần 1): Hệ Sinh Thái Công Cụ Kỹ Sư `DevCraft Suite` — Tiện Ích `Chrome MV3` Side Panel Thu Thập Tài Liệu Sạch + Biên Dịch `Unified`/`MDX`/`Shiki`
- **Day 57** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 8 (Phần 2): Tiện Ích `VS Code` + `LSP` Tra Cứu Kho Tri Thức & Tự Sửa Quy Chuẩn Bằng `AST`, Kèm Xuất Báo Cáo Chất Lượng Lên `Sheets` / `Excel`
