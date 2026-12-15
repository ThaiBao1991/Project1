# Giáo trình: Khóa 1: HTML5/CSS3 Từ Số 0, Tư Duy Lập Trình JS → ES2026, Máy Ảo V8 JIT, Chuẩn Intl Tiếng Việt, Browser APIs & Giải Thuật DSA

- **Lĩnh vực:** HTML5/CSS3 Foundations, JavaScript Core to ES2026, V8 JIT Internals, Vietnamese Intl, Browser APIs & DSA
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 9 Chương · 139 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Tự tay dựng giao diện HTML5 ngữ nghĩa & CSS3 hiện đại (Flexbox, Grid/Subgrid, Container Queries, biến CSS) chuẩn tiếp cận không phụ thuộc framework.
- Nắm chắc tư duy lập trình, cơ chế thực thi JavaScript từ Closure, Prototype, Event Loop tới trình biên dịch JIT của máy ảo V8 và chuẩn ES2025–ES2026.
- Xây dựng ứng dụng Web hiệu năng cao 60fps với Web Components, IndexedDB, OPFS, Web Streams và đa luồng `SharedArrayBuffer`/`Atomics`.
- Cài đặt thành thạo bộ cấu trúc dữ liệu & giải thuật tối ưu V8 cùng động cơ Reactive Signals, Keyed Virtual DOM, Router và Test Runner thuần JS.

## Chương 1: Chương 1: Kiến Trúc Web, Giao Thức HTTP, UTF-8, HTML5 Ngữ Nghĩa & Làm Chủ CSS3 Hiện Đại Từ Con Số 0 (Day 1–18 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng nền móng vững chắc từ con số 0: hiểu hành trình tải trang, mã hóa tiếng Việt UTF-8, cấu trúc cây HTML5 chuẩn tiếp cận và toàn bộ hệ thống bố cục CSS3 hiện đại trước khi viết JavaScript.
### Unit: Hành trình một URL, Giao thức HTTP, Đường ống dựng trang & Trạm làm việc hiện đại (5 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Hành Trình Gõ URL: Phân Giải DNS, Bắt Tay TCP 3 Bước & Thiết Lập Kênh Mã Hóa TLS 1.3
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bản Tin HTTP/1.1 → HTTP/3: Phương Thức, Nhóm Mã Trạng Thái & Cơ Chế Đệm `Cache-Control` / `ETag`
- **Day 3** [concept · 60p · 🖼️ `diagram_mermaid`]: Đường Ống Dựng Trang Trình Duyệt (Critical Rendering Path): DOM, CSSOM, Layout, Paint & Composite
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảng Mã Unicode, UTF-8 Trên Mạng vs UTF-16 Trong JS & Chuẩn Hóa Dấu Tiếng Việt (`NFC` vs `NFD`)
- **Day 5** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Lập Trạm Làm Việc Chuẩn 2026: Node.js 24 LTS, Bun, Git Nhánh Sạch & Trình Gỡ Lỗi DevTools
### Unit: HTML5 ngữ nghĩa từ số 0, Cây tiếp cận Accessibility, Phần tử Top-Layer & Biểu mẫu chuẩn (4 ngày · chiến lược `component`)
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Tài Liệu HTML5 Ngữ Nghĩa, Thuộc Tính `data-*` & Cây Tiếp Cận (`Accessibility Tree`)
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảng Dữ Liệu Chuẩn Tiếp Cận (`thead`/`scope`), Hình Ảnh Đáp Ứng `picture`/`srcset` & Nhúng Phương Tiện An Toàn
- **Day 8** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phần Tử Tương Tác Bản Địa Mới Của HTML: `<dialog>` Modal, `Popover API` & Accordion Độc Quyền
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Mẫu HTML5 Hiện Đại, Đối Tượng `FormData` & Cơ Chế Kiểm Tra Hợp Lệ Bản Địa (`Constraint Validation`)
### Unit: Làm chủ CSS3 từ con số 0: Box Model, Typography, Flexbox, Grid/Subgrid, Responsive, `@layer` & Chẩn đoán lỗi bố cục (9 ngày · chiến lược `component`)
- **Day 10** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu CSS Box Model (`box-sizing`), Độ Đặc Hiệu Bộ Chọn & Quản Lý Thứ Tự Ưu Tiên Bằng `@layer`
- **Day 11** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Chữ Co Giãn Mượt Với `clamp()`, Đơn Vị Khung Nhìn Mới (`dvh`/`svh`) & Biến CSS Động (`--token`)
- **Day 12** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Bố Cục 1 Chiều `CSS Flexbox`: Trục Chính/Phụ, Cơ Chế Co Giãn `flex: 1 1 auto` & 8 Mẫu Thanh Điều Hướng/Thẻ Thực Tế
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Bố Cục 2 Chiều `CSS Grid` (Phần 1): Lưới Tự Động `auto-fit`/`minmax` & Phân Vùng Trực Quan Bằng `grid-template-areas`
- **Day 14** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Bố Cục 2 Chiều `CSS Grid` (Phần 2): Căn Chỉnh Thẳng Hàng Tuyệt Đối Giữa Các Thẻ Con Bằng `subgrid`
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Đáp Ứng `Mobile-First`, `@container` Container Queries & Tương Tác Chuột vs Cảm Ứng (`@media (hover: hover)`)
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyển Động Mượt Với `transition`/`@keyframes`, Bộ Chọn Cha `:has()` & Neo Vị Trí Bằng `CSS Anchor Positioning`
- **Day 17** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán & Gỡ 10 Bẫy CSS Thực Tế: Tràn Ngang Ẩn, Sập Lề `Margin Collapse`, Kẹt `position: sticky` & Vỡ `z-index`
- **Day 18** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Đường Ống Web, UTF-8 Tiếng Việt, HTML5 Top-Layer & Hệ Bố Cục CSS3

## Chương 2: Chương 2: Nhập Môn Tư Duy Lập Trình & Nền Tảng JavaScript Từ Con Số 0 — Biến, Kiểu, Vòng Lặp, Chuỗi, Mảng, Object & Gỡ Lỗi (Day 19–38 · Độ khó 2/5)
> **Mục tiêu:** Dành trọn vẹn thời lượng rèn tư duy thuật toán nhập môn, nắm chắc từng kiểu dữ liệu, cấu trúc điều khiển và kỹ năng đọc lỗi cho người mới.
### Unit: Biến, Kiểu nguyên thủy, Số học dấu phẩy động IEEE-754, BigInt & Toán tử logic/rẽ nhánh (7 ngày · chiến lược `component`)
- **Day 19** [concept · 60p · 🖼️ `diagram_mermaid`]: Chế Độ Nghiêm Ngặt `'use strict'` & Phạm Vi Khối Của Khai Báo Biến Hiện Đại (`let` vs `const`)
- **Day 20** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Nâng Khai Báo `Hoisting` & Giải Phẫu Vùng Chết Tạm Thời (`Temporal Dead Zone` — `TDZ`)
- **Day 21** [worked_example · 60p · 🖼️ `diagram_mermaid`]: 7 Kiểu Nguyên Thủy, Bảng Chuyển Đổi Ngầm Định & So Sánh Chặt `===` vs `Object.is`
- **Day 22** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Số Thực 64-Bit `IEEE-754`, Giới Hạn `MAX_SAFE_INTEGER` & Cộng Chính Xác `Math.sumPrecise` (ES2026)
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Số Nguyên Lớn Tùy Ý `BigInt` Cho ID 64-Bit/Tiền Tệ & Mặt Nạ Quyền Hạn Với Toán Tử Bitwise
- **Day 24** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Toán Tử Hiện Đại (`?.`, `??`, `??=`), Biểu Thức Ngắn Mạch & Mẫu Rẽ Nhánh Sạch `Guard Clauses`
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Rèn Tư Duy Vòng Lặp (`for`, `while`, `for...of`), Biến Cờ/Bộ Tích Lũy & Vết Từng Bước Giải Bài Toán Cơ Bản
### Unit: Chuỗi, Biểu thức chính quy, Mảng bất biến, Đối tượng, Xử lý ngoại lệ & Kỹ năng gỡ lỗi thực tế (13 ngày · chiến lược `component`)
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Xử Lý Chuỗi Trong JS: Cắt Tách `slice`/`split`, Thay Thế Toàn Bộ `replaceAll` & Căn Đệm Chuẩn Định Dạng
- **Day 27** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Ngôn Ngữ Miền Con An Toàn Bằng Hàm Gắn Nhãn Chuỗi Mẫu (`Tagged Template Literals`)
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: Biểu Thức Chính Quy Nền Tảng (`RegExp`): Lớp Ký Tự, Định Lượng Lười Biếng & Nhóm Bắt Có Tên `(?<name>...)`
- **Day 29** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Thức Chính Quy Hiện Đại ES2025: Cờ Tập Hợp Unicode `/v`, Chữ Cái Tiếng Việt & Hàm `RegExp.escape`
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Mảng (Phần 1): Tư Duy Biến Đổi Dữ Liệu Khai Báo Với Chuỗi `map`, `filter` & Tìm Kiếm `find`
- **Day 31** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Mảng (Phần 2): Gom Tích Lũy Đa Năng Bằng `reduce`, Làm Phẳng Mảng Lồng `flatMap` & Kiểm Tra Điều Kiện `some`/`every`
- **Day 32** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Mảng (Phần 3): Nhóm Phương Thức Bất Biến Mới (`toSorted`, `toSpliced`, `with`) & Gom Nhóm Tự Động `Object.groupBy`
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đối Tượng (`Object`), Giải Nén Sâu Có Mặc Định, `Object.entries` & Sao Chép Sâu Chuẩn Web Với `structuredClone`
- **Day 34** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `JSON.parse` & `JSON.stringify`: Tùy Biến Hàm `replacer` / `reviver` Để Bảo Toàn Kiểu Ngày Tháng Và Số Lớn
- **Day 35** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Xử Lý Ngoại Lệ: `try/catch/finally`, Phân Cấp `Custom Error`, Chuỗi Nguyên Nhân `{ cause }` & `Error.isError`
- **Day 36** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đọc Hiểu `Stack Trace` & Gỡ 10 Bẫy Nhập Môn Kinh Điển Của JS (Đột Biến Tham Chiếu, So Sánh Lỏng, Quên `return`, `parseInt`)
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Luyện Tay Tổng Hợp: Giải 6 Bài Toán Thực Tế Kết Hợp Chuỗi, Mảng, Bảng Tần Suất & Định Dạng Báo Cáo
- **Day 38** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Nền Tảng Biến, Số Học, Chuỗi/Regex `/v`, Mảng Bất Biến & Gỡ Lỗi

## Chương 3: Chương 3: Hàm Bậc Cao, Lexical Scope, Closure, Ngữ Cảnh `this`, Chuỗi Prototype, Class `#private` & Decorators (Day 39–53 · Độ khó 2/5)
> **Mục tiêu:** Hiểu thấu cơ chế đóng gói bộ nhớ của Closure, lập trình hàm, 4 quy tắc ràng buộc `this`, chuỗi ủy quyền nguyên mẫu và OOP hiện đại.
### Unit: Execution Context, Closure, Lập trình hàm, Điều tiết tần suất gọi & Đệ quy an toàn ngăn xếp (8 ngày · chiến lược `component`)
- **Day 39** [concept · 60p · 🖼️ `diagram_mermaid`]: Khai Báo Hàm vs Biểu Thức Hàm vs Arrow Function, Tham Số Mặc Định & Mẫu Đối Số `Options Object`
- **Day 40** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Execution Context, Lexical Environment & Cách `Closure` Đóng Gói Trạng Thái Riêng Tư Trên Heap
- **Day 41** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Ghi Nhớ Kết Quả (`Memoization` Đa Tham Số) & Phòng Tránh Bẫy Closure Giữ Kẹt Đối Tượng Lớn Trên RAM
- **Day 42** [concept · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Hàm Trong JS (Phần 1): Hàm Thuần Khiết (`Pure Functions`), Áp Dụng Từng Phần `partial` & Kỹ Thuật `currying`
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Hàm Trong JS (Phần 2): Ghép Nối Đường Ống Biến Đổi Dữ Liệu Đọc Xuôi Bằng `pipe` & `compose` Bất Đồng Bộ
- **Day 44** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Tiết Sự Kiện (Phần 1): Tự Cài Đặt Hàm `debounce` Đầy Đủ Tùy Chọn Sườn Đầu `leading`, Sườn Cuối, Hủy `cancel` & Xả `flush`
- **Day 45** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Tiết Sự Kiện (Phần 2): Tự Cài Đặt Hàm `throttle` Theo Đồng Hồ Đơn Điệu & Điều Tiết Bám Nhịp Khung Hình `requestAnimationFrame`
- **Day 46** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đệ Quy Trên Cây/JSON Lồng Sâu & Khử Tràn `Call Stack` Bằng Kỹ Thuật `Trampoline` / Ngăn Xếp Tường Minh
### Unit: 4 quy tắc `this`, Property Descriptors, Chuỗi ủy quyền Prototype, ES Classes `#private` & Stage 3 Decorators (7 ngày · chiến lược `component`)
- **Day 47** [concept · 60p · 🖼️ `diagram_mermaid`]: 4 Quy Tắc Xác Định `this` & Tự Viết Lại `myCall`, `myApply`, `myBind` Chuẩn Đặc Tả
- **Day 48** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Siêu Thuộc Tính `Property Descriptors`, Bộ Truy Cập `Getter/Setter` Tính Trễ & Đóng Băng Đệ Quy `deepFreeze`
- **Day 49** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuỗi Ủy Quyền `[[Prototype]]`, Từ Điển Sạch `Object.create(null)` & Tự Cài Đặt Toán Tử `new` + `instanceof`
- **Day 50** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: ES Classes Hiện Đại: Trường Riêng Tư Cứng `#private`, Khối `static {}`, `extends`/`super` & Tổ Hợp Hành Vi Mixin
- **Day 51** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Mới ECMAScript Stage 3 `Decorators`: Trang Trí Class, Method, Getter/Setter & `accessor` Tự Động
- **Day 52** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Về `this` & `Class`: Mất Ngữ Cảnh Khi Truyền Callback, Thứ Tự Khởi Tạo Trường Lớp Con & Bẫy Sao Chép Phương Thức Arrow
- **Day 53** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Closure, Hàm Bậc Cao, `this`/Prototype & Class `#private` + Decorators

## Chương 4: Chương 4: Siêu Lập Trình & Chuẩn Mới ES2025/ES2026 — Symbol, Generators, Iterator Helpers, Đại Số Set, Proxy/Reflect, WeakRef, Temporal & `using` (Day 54–67 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ từng giao thức mở rộng bên trong ngôn ngữ và trọn bộ thế hệ API chuẩn hóa mới nhất 2025–2026 theo từng ngày độc lập.
### Unit: Well-Known Symbols, Generators hai chiều, ES2025 Iterator Helpers & Đại số tập hợp Set/Map mới (6 ngày · chiến lược `component`)
- **Day 54** [concept · 60p · 🖼️ `diagram_mermaid`]: `Symbol` Duy Nhất, Kho Toàn Cục `Symbol.for` & Tùy Biến Đối Tượng Qua Well-Known Symbols (`iterator`, `toPrimitive`)
- **Day 55** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hàm Sinh `function*`, Truyền Dữ Liệu Hai Chiều Qua `yield`, Ủy Quyền Đệ Quy `yield*` & Hủy Dọn `.return()`
- **Day 56** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuẩn ES2025 `Iterator Helpers` (Phần 1): Biến Đổi Lười Biếng `.map()`, `.filter()`, `.flatMap()` Không Tạo Mảng Tạm
- **Day 57** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn ES2025 `Iterator Helpers` (Phần 2): Cắt Ngắn `.take()` / `.drop()` & Thu Gọn `.reduce()` Trên Dòng Vô Hạn
- **Day 58** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đại Số Tập Hợp Trên `Set` ES2025: Các Phép Toán Gốc `union`, `intersection`, `difference` & Kiểm Tra Quan Hệ Tập Con
- **Day 59** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Mới `Map.getOrInsertComputed` (ES2026) & Phân Nhóm Dữ Liệu Tức Thì Với `Object.groupBy` / `Map.groupBy`
### Unit: Proxy & Reflect, Tham chiếu yếu thân thiện GC, Chuẩn thời gian Temporal API & Quản lý tài nguyên `using` (8 ngày · chiến lược `component`)
- **Day 60** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Siêu Lập Trình Với `Proxy` & `Reflect`: 13 Bẫy Can Thiệp, Chuyển Tiếp `receiver` Chuẩn & `Proxy.revocable`
- **Day 61** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `WeakMap` & `WeakSet` Cho Siêu Dữ Liệu Gắn Kèm Đối Tượng/Nút DOM Không Ngăn Thu Gom Rác
- **Day 62** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `WeakRef` & `FinalizationRegistry`: Xây Dựng Bộ Nhớ Đệm Thông Minh Tự Nhường RAM Khi Hệ Thống Thiếu Bộ Nhớ
- **Day 63** [concept · 60p · 🖼️ `diagram_mermaid`]: `Temporal` API (Phần 1): Mốc Vật Lý `Temporal.Instant` vs Giờ Địa Phương `Temporal.ZonedDateTime` (IANA & Đổi Giờ DST)
- **Day 64** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Temporal` API (Phần 2): `PlainDate`, `PlainTime`, Số Học Khoảng Thời Gian `Temporal.Duration` & Làm Tròn Chu Kỳ
- **Day 65** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tài Nguyên Tường Minh (ES2025/2026): `using`, `await using`, `Symbol.dispose` & `DisposableStack`
- **Day 66** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Khi Dùng `Proxy` Với `#private` Fields, Bất Biến Thuộc Tính & Sai Lầm Thường Gặp Khi Chuyển Từ `Date` Sang `Temporal`
- **Day 67** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Iterator Helpers, Đại Số `Set`, `Proxy`/`WeakRef`, `Temporal` & `using`

## Chương 5: Chương 5: Bất Đồng Bộ Chuyên Sâu — Event Loop, Tự Viết Promise A+, Điều Phối Đồng Thời, `AbortController` & Web Streams (Day 68–82 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ tuyệt đối mô hình bất đồng bộ không chặn, tự chế tạo Promise từ gốc và kiểm soát áp lực ngược trên dòng dữ liệu lớn.
### Unit: Giải phẫu hàng đợi Event Loop, Tự viết Promise chuẩn Promises/A+ & Bộ kết hợp đồng thời hiện đại (6 ngày · chiến lược `component`)
- **Day 68** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Event Loop Chi Tiết: Call Stack, Macrotask, Microtask (`queueMicrotask`), `requestAnimationFrame` & `requestIdleCallback`
- **Day 69** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt `MyPromise` Chuẩn `Promises/A+` (Phần 1): Máy Trạng Thái Một Chiều, Hàng Đợi Phản Hồi Bất Đồng Bộ & Nối Chuỗi `.then`
- **Day 70** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt `MyPromise` (Phần 2): Thủ Tục Giải Quyết Đệ Quy `[[Resolve]]`, Mở Gói `Thenable` & Chống Tham Chiếu Vòng
- **Day 71** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt `MyPromise` (Phần 3): Lan Truyền Lỗi `.catch()`, Bảo Toàn Giá Trị Qua `.finally()` & Bắt Lỗi Rơi Toàn Cục
- **Day 72** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Viết & Đối Chiếu 4 Bộ Kết Hợp Đồng Thời: `Promise.all`, `allSettled`, `race` & `Promise.any`
- **Day 73** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Hiện Đại Với `Promise.withResolvers()` & Chuẩn Hóa Bắt Đầu Chuỗi Bằng `Promise.try()` (ES2025)
### Unit: Điều phối `async/await`, Semaphore Pool, Retry Jitter, `AbortController`, Async Iterators & Chuẩn Web Streams (9 ngày · chiến lược `component`)
- **Day 74** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Máy Trạng Thái Đằng Sau `async/await`, Tối Ưu Chạy Song Song Hợp Lý & Gỡ Bẫy Kinh Điển `Array.forEach(async ...)`
- **Day 75** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Soát Mức Độ Song Song Với `Semaphore`, `Mutex` Bất Đồng Bộ & Hàng Đợi Giới Hạn Luồng (`Concurrency Pool`)
- **Day 76** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chiến Lược Chịu Lỗi Mạng Tạm Thời: Thử Lại Luỹ Thừa Có Nhiễu (`Exponential Backoff + Full Jitter`) & Yêu Cầu Phòng Hờ (`Hedging`)
- **Day 77** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Hủy Tác Vụ Chuẩn Hóa Với `AbortController`, `AbortSignal.timeout(ms)` & Ghép Tín Hiệu `AbortSignal.any()`
- **Day 78** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Thức `Symbol.asyncIterator`, Hàm Sinh Bất Đồng Bộ `async function*` & Vòng Lặp Kéo `for await...of`
- **Day 79** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thu Gom Luồng Bất Đồng Bộ Với `Array.fromAsync` (ES2026) & Ghép Trộn Đa Dòng Sự Kiện Theo Thời Gian Thực
- **Day 80** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `Web Streams API` (Phần 1): `ReadableStream`, `WritableStream` & Cơ Chế Điều Tiết Áp Lực Ngược (`Backpressure`)
- **Day 81** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `Web Streams API` (Phần 2): Tách Dòng Qua `TransformStream` & Nén Gzip Trực Tiếp Với `CompressionStream`
- **Day 82** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Event Loop, Promise A+, Semaphore Pool, `AbortSignal` & `Web Streams`

## Chương 6: Chương 6: Máy Ảo V8 JIT Nội Tại, Hệ Module ESM/Import Maps, Nhị Phân Cấp Byte & Quốc Tế Hóa `Intl` Tiếng Việt (Day 83–92 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu cách V8 biên dịch mã máy tối ưu, thao tác trực tiếp bộ đệm nhị phân và xử lý chuẩn xác tiếng Việt đa quốc gia.
### Unit: Đường ống biên dịch V8 JIT, Hidden Classes / Inline Caches, Bộ thu gom rác Orinoco & Hệ thống Module hiện đại (5 ngày · chiến lược `component`)
- **Day 83** [concept · 60p · 🖼️ `diagram_mermaid`]: Bên Trong Máy Ảo `V8` (Phần 1): Từ Cây Cú Pháp AST Sang Bytecode `Ignition` & Trình Biên Dịch Nhanh `Sparkplug`
- **Day 84** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bên Trong Máy Ảo `V8` (Phần 2): Biên Dịch Đầu Cơ `Maglev` / `TurboFan` & Chẩn Đoán Hủy Tối Ưu (`Deopt Bailout`)
- **Day 85** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Hidden Classes` (Maps/Shapes), `Inline Caches` (Monomorphic vs Megamorphic) & Phân Loại Lưu Trữ Mảng Trong V8
- **Day 86** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Bộ Thu Gom Rác Phân Thế Hệ `Orinoco` Của V8 & Quy Trình Chụp So Sánh `Heap Snapshot` Săn Rò Rỉ Bộ Nhớ
- **Day 87** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `ES Modules`: Live Bindings vs CommonJS, Top-Level `await`, Import Attributes (`type: 'json'`) & Browser `Import Maps`
### Unit: Bộ nhớ nhị phân (ArrayBuffer, DataView, Float16Array, Base64/Hex) & Bộ chuẩn Quốc tế hóa `Intl` cho Tiếng Việt (5 ngày · chiến lược `component`)
- **Day 88** [concept · 60p · 🖼️ `diagram_mermaid`]: `ArrayBuffer` Co Giãn Kích Thước, Các Góc Nhìn `TypedArray`, `Float16Array` (ES2025) & Đọc Ghi Khung `DataView`
- **Day 89** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Mã Hóa Nhị Phân ↔ Chuỗi: `TextDecoderStream` Chống Vỡ Ký Tự Đa Byte & `Uint8Array` Base64/Hex (ES2026)
- **Day 90** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `Intl.Collator('vi')`: Sắp Xếp Họ Tên Tiếng Việt Đúng Chuẩn Từ Điển & Tìm Kiếm Không Dấu Tốc Độ Cao
- **Day 91** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tách Từ Tiếng Việt Với `Intl.Segmenter` Cùng Hệ Định Dạng Tiền Tệ/Thời Gian Tương Đối `NumberFormat` & `RelativeTimeFormat`
- **Day 92** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Tối Ưu `V8 JIT`, Hệ Module `ESM`, Bộ Đệm Nhị Phân & Bộ Công Cụ `Intl` Tiếng Việt

## Chương 7: Chương 7: Làm Chủ Browser Platform — DOM 60fps, Sự Kiện, Observers, Web Components, Lưu Trữ IndexedDB/OPFS & Đa Luồng Atomics (Day 93–109 · Độ khó 2/5)
> **Mục tiêu:** Đi từ thao tác DOM cơ bản tới ảo hóa danh sách lớn, thành phần chuẩn W3C, kho dữ liệu hàng gigabyte và xử lý song song đa nhân.
### Unit: Cây DOM từ cơ bản tới ảo hóa 60fps, Hệ thống sự kiện, Bộ quan sát bất đồng bộ & Chuẩn Web Components (9 ngày · chiến lược `component`)
- **Day 93** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thao Tác Cây DOM Chuẩn Mực: Truy Vấn Phần Tử, `DocumentFragment`, `<template>` & Dựng Giao Diện An Toàn Với `replaceChildren()`
- **Day 94** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Bẫy `Forced Synchronous Layout` (`Layout Thrashing`) & Tự Viết Danh Sách Cuộn Ảo Hóa (`Virtual List`) 100.000 Dòng
- **Day 95** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lan Truyền Sự Kiện 3 Pha (Capture → Target → Bubble), Ủy Quyền Sự Kiện (`Event Delegation`) & Dọn Sạch Listener Bằng `{ signal }`
- **Day 96** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Pointer Events` Hợp Nhất Chuột / Cảm Ứng / Bút Cảm Ứng, Khóa Tia `setPointerCapture` & Kéo Thả / Chia Khung Mượt Mà
- **Day 97** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `IntersectionObserver` (Tải Trễ Ảnh / Cuộn Vô Tận / Mục Lục Tự Sáng) & `ResizeObserver` Đáp Ứng Khung Chứa
- **Day 98** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Theo Dõi Biến Đổi Cây Với `MutationObserver` & Tô Sáng Chú Thích Văn Bản Qua `Selection` / `Range API`
- **Day 99** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sao Chép Đa Định Dạng Với `Async Clipboard API` & Điều Hướng Một Trang Hiện Đại Qua `Navigation API`
- **Day 100** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `Web Components` (Phần 1): Vòng Đời Custom Elements, Cô Lập Cây Giao Diện `Shadow DOM` & Khe Nội Dung `<slot>`
- **Day 101** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `Web Components` (Phần 2): Chia Sẻ Bảng Kiểu `adoptedStyleSheets` & Tích Hợp Biểu Mẫu Qua `ElementInternals`
### Unit: Fetch/SSE/WebSocket trình duyệt, Kho lưu trữ IndexedDB & OPFS, Web Workers và Bộ nhớ chia sẻ đa nhân Atomics (8 ngày · chiến lược `component`)
- **Day 102** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp HTTP Trình Duyệt: Đọc Tiến Độ Luồng Tải Trên `fetch`, Chính Sách Cùng Nguồn & Cơ Chế Kiểm Tra `CORS`
- **Day 103** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kênh Đẩy Thời Gian Thực Phía Khách: Nhận Dòng Sự Kiện `EventSource` (`SSE`) & `WebSocket` Tự Kết Nối Lại
- **Day 104** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Hạn Mức `navigator.storage` & Thiết Kế Cơ Sở Dữ Liệu Giao Dịch `IndexedDB` (Nâng Cấp Phiên Bản & Chỉ Mục Ghép)
- **Day 105** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hệ Tệp Riêng Hiệu Năng Cao `OPFS` (`Origin Private File System`): Đọc/Ghi Cấp Đĩa Bằng `createSyncAccessHandle()` Trong Worker
- **Day 106** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đa Luồng Trình Duyệt Với `Dedicated Worker`: Bể Luồng Tái Sử Dụng & Chuyển Giao Vùng Nhớ `Transferable` Zero-Copy
- **Day 107** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phối Hợp Đa Tab Trình Duyệt Với `SharedWorker`, Kênh Quảng Bá `BroadcastChannel` & Bầu Chọn Đầu Đàn `Web Locks`
- **Day 108** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Song Song Đa Nhân Chia Sẻ Bộ Nhớ Với `SharedArrayBuffer`, Cô Lập Nguồn Chéo (`COOP`/`COEP`) & Đồng Bộ Bằng `Atomics`
- **Day 109** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 7: Kiểm Chứng DOM Ảo Hóa, Web Components, `IndexedDB`/`OPFS` & Đa Luồng `Worker`/`Atomics`

## Chương 8: Chương 8: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Dàn Trải Trong JavaScript (Tối Ưu Trực Tiếp Cho Máy Ảo V8) (Day 110–127 · Độ khó 2/5)
> **Mục tiêu:** Đi bài bản từ các mẫu giải thuật mảng/con trỏ cơ bản tới cây, đống, đồ thị, quy hoạch động và thuật toán văn bản thực tế trong phần mềm.
### Unit: Độ phức tạp thực nghiệm, Hai con trỏ, Cửa sổ trượt, Mảng cộng dồn, Bảng băm, Hàng đợi vòng, Ngăn xếp đơn điệu & LRU Cache (5 ngày · chiến lược `component`)
- **Day 110** [concept · 60p · 🖼️ `diagram_mermaid`]: Đo Chuẩn `Big-O` Thực Nghiệm Trên V8 (`performance.now`), Chi Phí Ẩn Của `Array.shift()`/`splice()` & Cấp Phát Sẵn Vùng Nhớ
- **Day 111** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mẫu Giải Thuật Hai Con Trỏ (`Two Pointers`): Đối Đầu Hai Đầu, Nhanh–Chậm (`Floyd Cycle`) & Hợp Nhất Dãy Đã Sắp Xếp
- **Day 112** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Cửa Sổ Trượt Động (`Sliding Window`), Mảng Cộng Dồn (`Prefix Sum`) & Mảng Hiệu (`Difference Array`)
- **Day 113** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Đặt Hàng Đợi Vòng `CircularDeque` $O(1)$ & Ngăn Xếp/Hàng Đợi Đơn Điệu (`Monotonic Stack` / `Deque`)
- **Day 114** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Danh Sách Liên Kết Kép Kết Hợp `Map` Để Xây Dựng Bộ Nhớ Đệm `LRU Cache` & `LFU Cache` Có Hạn Dùng `TTL` Chuẩn $O(1)$
### Unit: Tìm kiếm nhị phân nâng cao, Quay lui cắt nhánh, Cây cân bằng AVL, Trie/Radix, Đống nhị phân & Segment/Fenwick Tree (6 ngày · chiến lược `component`)
- **Day 115** [concept · 60p · 🖼️ `diagram_mermaid`]: Tìm Kiếm Nhị Phân Trên Không Gian Đáp Án Đơn Điệu, Hiểu `TimSort` Nội Tại & Tìm Top-K Với `QuickSelect` Trung Bình $O(n)$
- **Day 116** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Thuật Quay Lui Có Cắt Nhánh Sớm (`Backtracking & Branch Pruning`): Xếp Lịch Ràng Buộc & Sinh Cấu Hình Hợp Lệ
- **Day 117** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cây Nhị Phân Duyệt Không Đệ Quy & Cây Tìm Kiếm Tự Cân Bằng `AVL Tree` (Phép Xoay Đơn/Kép & Truy Vấn Khoảng `[lo, hi]`)
- **Day 118** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cây Tiền Tố `Trie` & Cây Nén `Radix Tree` Cho Gợi Ý Từ Khóa Tiếng Việt Tức Thì Và Khớp Đường Dẫn Động Của Router
- **Day 119** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đống Nhị Phân (`Binary Heap`) Trên Mảng Phẳng & Hàng Đợi Ưu Tiên Có Cập Nhật Khóa (`Indexed Priority Queue`)
- **Day 120** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cây Chỉ Số Nhị Phân `Fenwick Tree (BIT)` & Cây Phân Đoạn `Segment Tree` Cho Tổng/Cực Trị Khoảng Động Cập Nhật Tức Thì
### Unit: Đồ thị BFS/DFS/TopoSort, Dijkstra/A*, Union-Find, Quy hoạch động 1D/2D & Thuật toán văn bản Myers Diff / Bloom Filter (7 ngày · chiến lược `component`)
- **Day 121** [concept · 60p · 🖼️ `diagram_mermaid`]: Biểu Diễn Đồ Thị, Duyệt `BFS`/`DFS`, Phát Hiện Chu Trình Có Hướng (3 Màu) & Sắp Xếp Topo (`Kahn`) Cho Đồ Thị Tác Vụ
- **Day 122** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đường Đi Ngắn Nhất Có Trọng Số (`Dijkstra` & `A*`), Tập Rời Rạc `Union-Find` & Cây Khung Nhỏ Nhất `Kruskal`
- **Day 123** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quy Hoạch Động Thực Chiến (Phần 1): Chuyển Đổi Đệ Quy Có Nhớ Sang Lập Bảng Dưới Lên & Tối Ưu Không Gian Trên `TypedArray`
- **Day 124** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quy Hoạch Động Thực Chiến (Phần 2): Quy Hoạch 2 Chiều, Phân Bổ Ngân Sách (`Knapsack`), Chuỗi Con Chung `LCS` & Khoảng Cách `Levenshtein`
- **Day 125** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thuật Toán Văn Bản & Xác Suất: So Sánh Khác Biệt Dòng Kiểu Git (`Myers Diff`), Băm Lăn `Rabin-Karp` & Bộ Lọc `Bloom Filter`
- **Day 126** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hiệu Năng Giải Thuật Trong JS: Nối Chuỗi Trong Vòng Lặp, Đệ Quy Tràn Stack, Băm Va Chạm & Tạo Rác Tạm Quá Mức
- **Day 127** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 8: Kiểm Chứng Trọn Bộ Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Trên V8

## Chương 9: Chương 9: Phòng Lab Tự Chế Động Cơ Từ Con Số 0 & Đồ Án Tổng Kết Khóa 1 (`VanillaStudio` 0 Thư Viện Ngoài) (Day 128–139 · Độ khó 2/5)
> **Mục tiêu:** Tự tay chế tạo từng động cơ nền tảng đứng sau các framework hiện đại và khép lại Khóa 1 bằng một ứng dụng hoàn chỉnh không dùng gói bên thứ ba.
### Unit: Tự viết Pub/Sub Middleware, Reactive Signals, Virtual DOM Keyed Reconciler, SPA Router & Test Runner bằng thuần JS (9 ngày · chiến lược `component`)
- **Day 128** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Hệ Thống `Typed Event Bus` & Đường Ống `Middleware` Bất Đồng Bộ Kiểu `compose(ctx, next)`
- **Day 129** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Động Cơ `Reactive Signals` (Phần 1): Đồ Thị Theo Dõi Phụ Thuộc Tự Động `createSignal` & `createEffect`
- **Day 130** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Động Cơ `Reactive Signals` (Phần 2): Lan Truyền Không Chớp Lỗi Hình Thoi (`Glitch-Free`), `createMemo` & `batch`
- **Day 131** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo `Virtual DOM` (Phần 1): Hàm Tạo Nút Ảo `h()`, Gắn Cây Thực `mount()` & Vá Thuộc Tính / Sự Kiện Thông Minh
- **Day 132** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo `Virtual DOM` (Phần 2): Thuật Toán Đối Chiếu Có Khóa Hai Đầu & Di Chuyển Nút Tối Tiểu Bằng `LIS`
- **Day 133** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Bộ Định Tuyến `SPA Router`: Khớp Đường Dẫn Động Bằng `Radix Trie`, Canh Cổng Chuyển Trang & Tải Mô-đun Trễ
- **Day 134** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Khung Kiểm Thử Độc Lập (`Test Runner`): Cây `describe`/`it`, Bộ Khẳng Định `expect` & Báo Cáo Chi Tiết
- **Day 135** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Khi Tự Viết UI Engine: Vòng Lặp Phản Ứng Vô Tận, Rò Rỉ Sự Kiện Nút Đã Xóa & Mất Trạng Thái Ô Gõ Tiếng Việt (`IME`)
- **Day 136** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 9: Kiểm Chứng Hệ Động Cơ Tự Chế (`Signals`, `Keyed VDOM`, `Radix Router` & `Test Runner`)
### Unit: Đồ án Tổng kết Khóa 1: Xây dựng Trạm Tri Thức Ngoại Tuyến Đa Tab `VanillaStudio` (100% Thuần Web Standards) (3 ngày · chiến lược `component`)
- **Day 137** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Phần 1): Kho Dữ Liệu `IndexedDB` + `OPFS` & Chỉ Mục Tìm Kiếm Tiếng Việt Không Dấu (`Radix Trie` + `Intl`)
- **Day 138** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Phần 2): Giao Diện `Web Components` + `Reactive Signals`, Bố Cục `CSS Grid`/`Subgrid` & Danh Sách Ảo 60fps
- **Day 139** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Phần 3): Đồng Bộ Đa Tab `Web Locks`, Phân Tích Nền Trên `Worker`, Lịch Sử `Myers Diff` + `Temporal` & Kiểm Thử Toàn Diện
