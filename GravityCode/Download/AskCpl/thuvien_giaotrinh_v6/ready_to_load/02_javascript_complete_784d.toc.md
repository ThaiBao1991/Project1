# Giáo trình: Học Viện JavaScript & TypeScript Toàn Diện 2026 — Từ Con Số 0 Đến 100% Mọi Nền Tảng Thực Chiến

- **Lĩnh vực:** JavaScript & TypeScript Toàn Diện 2026 — HTML/CSS, Core/V8/DSA, TS7/RxJS/Testing, Multi-Framework/Storybook/SEO, Backend/DB/CMS/E-Commerce/FinTech/Temporal/Cloud, Canvas/WebRTC/OTT/GIS, 3D/WebGPU/Game, Mobile/Desktop/MiniApp/IoT, Extension/LSP/Compiler, AI/WebLLM/WASM/Web3
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 61 Chương · 784 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Tự tay dựng giao diện HTML5 ngữ nghĩa & CSS3 hiện đại (Flexbox, Grid/Subgrid, Container Queries, biến CSS) chuẩn tiếp cận không phụ thuộc framework.
- Nắm chắc tư duy lập trình, cơ chế thực thi JavaScript từ Closure, Prototype, Event Loop tới trình biên dịch JIT của máy ảo V8 và chuẩn ES2025–ES2026.
- Xây dựng ứng dụng Web hiệu năng cao 60fps với Web Components, IndexedDB, OPFS, Web Streams và đa luồng `SharedArrayBuffer`/`Atomics`.
- Cài đặt thành thạo bộ cấu trúc dữ liệu & giải thuật tối ưu V8 cùng động cơ Reactive Signals, Keyed Virtual DOM, Router và Test Runner thuần JS.
- Thiết kế hệ kiểu chặt chẽ từ cơ bản tới Type-Level Programming, kết hợp xác thực biên lúc chạy qua Zod/Valibot/Standard Schema và trình biên dịch `tsgo`.
- Điều phối mượt mà các luồng sự kiện bất đồng bộ phức tạp bằng `RxJS` không rò rỉ bộ nhớ và kiểm thử chính xác bằng sơ đồ Marble.
- Áp dụng thực dụng kiến trúc `Hexagonal`, `DDD`, `CQRS`, mô hình `Result<T, E>` và quản trị Monorepo đa gói phát hành chuẩn `attw`.
- Vận hành tháp kiểm thử không chập chờn từ Unit, Hợp đồng `Pact`, Tiếp cận `axe-core`, Property-Based `fast-check`, Mutation `Stryker` tới `k6` và `RUM SDK`.
- Làm chủ chuyên sâu cả React 19/Next.js, Vue 3.5/Nuxt, Svelte 5/SvelteKit, Angular Signals, SolidJS, Astro 5, Qwik, Lit và Micro-Frontends.
- Xây dựng hệ thống thành phần doanh nghiệp với Radix/shadcn, biểu mẫu lớn, bảng ảo 100.000 dòng, kéo-thả tiếp cận `dnd-kit` và kiểm thử tương tác trên `Storybook 8`.
- Tối ưu hóa SEO kỹ thuật (`JSON-LD`, Sitemap lớn, OG động), khả năng tiếp cận `WCAG 2.2`, đa ngôn ngữ hai chiều và chỉ số `INP`/`LCP`/`CLS`.
- Kiến trúc ứng dụng `PWA` và `Local-First` tốc độ 0ms hoạt động ngoại tuyến hoàn hảo bằng `CRDT Yjs` và `SQLite WASM` trên `OPFS`.
- Xây dựng dịch vụ hiệu năng cao chạy đa runtime (`Node 24`, `Bun`, `Deno 2`, `Cloudflare Workers`) cùng giao thức mạng tầng thấp và cổng điều phối chịu lỗi.
- Thiết kế và vận hành tầng dữ liệu đa mô hình (`PostgreSQL`, `MySQL`, `MongoDB`, `Redis`, `ClickHouse`, `Meilisearch`, `S3`) không gián đoạn khi nâng cấp lược đồ.
- Triển khai bảo mật chủ động (`E2EE`, `Passkeys`, `OWASP`), hệ quản trị nội dung `Headless CMS`, động cơ `E-Commerce` chống bán lố và lõi thanh toán `FinTech` `VietQR`/`Stripe`.
- Điều phối quy trình dài ngày bằng `Temporal.io`, sự kiện phân tán `Kafka`/`Outbox`, quan sát `OpenTelemetry` và triển khai tự động qua `Nginx`, `Docker`, `K8s` và `SST v3 IaC`.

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

## Chương 10: Chương 10: Hệ Thống Kiểu TypeScript Từ Cơ Bản Tới Chặt Chẽ — Cấu Hình Nghiêm Ngặt, Thu Hẹp Kiểu, `satisfies` & Khai Báo `.d.ts` (Day 140–153 · Độ khó 2/5)
> **Mục tiêu:** Đi từng bước vững chắc từ cú pháp chú thích kiểu cơ bản tới tư duy kiểu cấu trúc (Structural Typing) và mô hình hóa nghiệp vụ không kẽ hở.
### Unit: Cú pháp kiểu nền tảng, Mô hình xóa kiểu lúc chạy, Cấu hình `tsconfig` chuẩn sản xuất & Tập hợp kiểu (7 ngày · chiến lược `component`)
- **Day 140** [concept · 60p · 🖼️ `diagram_mermaid`]: Chú Thích Kiểu Nền Tảng, Suy Diễn Kiểu Tự Động (`Type Inference`), Mảng, Tham Số Hàm & Giá Trị Trả Về
- **Day 141** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bản Chất `Structural Typing`, Xóa Kiểu Lúc Chạy & Chạy Thẳng Tệp `.ts` Trên Node.js 24 (`erasableSyntaxOnly`)
- **Day 142** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Mã Nhóm Cờ Kiểm Tra Nghiêm Ngặt Trong `tsconfig.json`: `strict`, `noUncheckedIndexedAccess` & `exactOptionalPropertyTypes`
- **Day 143** [concept · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Phân Giải Mô-đun Trong TypeScript: `moduleResolution: 'NodeNext'` vs `'Bundler'` & Cờ `verbatimModuleSyntax`
- **Day 144** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lý Thuyết Tập Hợp Kiểu: Kiểu Vũ Trụ `unknown` (Thay Thế `any`), Kiểu Rỗng `never` & Kiểm Tra Vét Cạn (`assertNever`)
- **Day 145** [concept · 60p · 🖼️ `diagram_mermaid`]: Đối Chiếu Chuyên Sâu `interface` Với `type` Alias, Chữ Ký Chỉ Mục (`Index Signatures`) & Kế Thừa Giao Diện
- **Day 146** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bất Biến Cấp Kiểu Với `readonly` Sâu, Bộ Giá Trị Có Nhãn (`Labeled Tuples`) & Khẳng Định Hằng `as const` Thay Cho `enum`
### Unit: Kiểu đại số Discriminated Unions, Thu hẹp kiểu nâng cao, Toán tử `satisfies`, Overloads & Tệp `.d.ts` (7 ngày · chiến lược `component`)
- **Day 147** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Hóa Nghiệp Vụ Bằng `Discriminated Unions` (Kiểu Đại Số) — Khiến Trạng Thái Vô Lý Không Thể Biểu Diễn
- **Day 148** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Dòng Điều Khiển (`CFA`), Hàm Bảo Vệ Kiểu `x is T` Tự Suy Diễn & Hàm Khẳng Định `asserts x is T`
- **Day 149** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Toán Tử `satisfies`: Vừa Khóa Chặt Lược Đồ Khung Vừa Giữ Trọn Kiểu Cụ Thể Của Từng Khóa Con
- **Day 150** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chữ Ký Hàm Đa Hình (`Function Overloads`), Tham Số Ảo `this` & Thiết Kế Lớp Trừu Tượng `abstract` Trong TS
- **Day 151** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết Tệp Khai Báo `.d.ts` Cho Gói JS Thuần, `Declaration Merging` & Mở Rộng Mô-đun `Module Augmentation`
- **Day 152** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ 8 Lỗ Hổng Ép Kiểu Nguy Hiểm Trong TS: Lạm Dụng `as T`, Hậu Tố `!` & Ghi Đè Mảng Hiệp Biến
- **Day 153** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Cấu Hình Nghiêm Ngặt, `Discriminated Unions`, `Narrowing` & `satisfies`

## Chương 11: Chương 11: Lập Trình Cấp Kiểu (`Type-Level Programming`) — Generics, Variance, `infer`, Mapped & Template Literal Types, `Zod`/`Valibot` & `TS 7 tsgo` (Day 154–168 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ khả năng tính toán kiểu lúc biên dịch, đồng bộ liền mạch với kiểm duyệt dữ liệu lúc chạy và trình biên dịch gốc tốc độ cao `tsgo`.
### Unit: Generics ràng buộc sâu, Utility Types, Phương sai `in`/`out`, Conditional Types, `infer`, Mapped Types & Template Literal Types (8 ngày · chiến lược `component`)
- **Day 154** [concept · 60p · 🖼️ `diagram_mermaid`]: Nhập Môn `Generics` Trong TypeScript: Tham Số Kiểu, Giá Trị Mặc Định & Ràng Buộc Hợp Đồng Qua `extends`
- **Day 155** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Generics Nâng Cao: Ràng Buộc Chéo `keyof`, Truy Cập Kiểu Theo Chỉ Mục `T[K]` & Tham Số Kiểu Hằng `<const T>`
- **Day 156** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Lại Hệ `Utility Types` Chuẩn & Chế Tạo Biến Thể Khắt Khe (`StrictOmit`, `DeepReadonly`)
- **Day 157** [concept · 60p · 🖼️ `diagram_mermaid`]: Phương Sai Kiểu Thực Chiến: Hiệp Biến (`out`), Phản Biến (`in`), Bất Biến & Cờ `strictFunctionTypes`
- **Day 158** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểu Điều Kiện `Conditional Types`, Luật Phân Phối Trên Kiểu Hợp & Lọc Thành Phần Bằng `[T] extends [U]`
- **Day 159** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trích Xuất Kiểu Nội Tại Với Từ Khóa `infer` & Kỹ Thuật Đệ Quy Kiểu Có Đuôi (`Tail-Recursive Types`)
- **Day 160** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biến Đổi Cấu Trúc Đối Tượng Bằng `Mapped Types`: Đổi Tên Khóa Qua `as` & Gỡ Bỏ Bổ Từ `-readonly` / `-?`
- **Day 161** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Cú Pháp Chuỗi Lúc Biên Dịch Với `Template Literal Types`: Tách Tham Số Đường Dẫn & Đổi Kiểu Chữ
### Unit: Branded Types & NoInfer, Xác thực biên Zod / Valibot / Standard Schema, TypeScript Compiler API & Tối ưu tốc độ với `TS 7 tsgo` (7 ngày · chiến lược `component`)
- **Day 162** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giả Lập Kiểu Định Danh Với `Branded Types` & Tiện Ích Chặn Suy Diễn Sai Chỗ `NoInfer<T>`
- **Day 163** [concept · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Dữ Liệu Biên Với `Zod` (Phần 1): Đối Tượng, Hợp Phân Biệt, Suy Diễn `z.infer` & Kiểm Duyệt Biến Môi Trường
- **Day 164** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Dữ Liệu Biên Với `Zod` (Phần 2): Đường Ống Chuyển Đổi `pipe`/`transform` & Kiểm Tra Chéo `superRefine`
- **Day 165** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Dung Lượng Gói Phía Khách Với `Valibot` (< 1.5KB) & Giao Ước Chung Đa Thư Viện `Standard Schema v1`
- **Day 166** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Khai Thác `TypeScript Compiler API` (`ts.createProgram` & `TypeChecker`): Đọc Chữ Ký Kiểu Để Tự Sinh Tài Liệu Và Bộ Kiểm Tra
- **Day 167** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Hiệu Năng Kiểu (`--generateTrace`), Cờ `isolatedDeclarations` & Trình Biên Dịch Gốc Đa Nhân `TypeScript 7` (`tsgo`)
- **Day 168** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Lập Trình Cấp Kiểu, `Branded Types`, `Standard Schema` & Tối Ưu `tsgo`

## Chương 12: Chương 12: Lập Trình Phản Ứng Dòng Sự Kiện Với `RxJS` — Observables, Subjects, Toán Tử Làm Phẳng, Áp Lực Ngược & Kiểm Thử `Marble` (Day 169–177 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ tư duy xử lý luồng sự kiện bất đồng bộ phức tạp theo thời gian — nền tảng cốt lõi trong Angular, NestJS, WebSocket và bảng giao dịch trực tuyến.
### Unit: Observable đẩy đa giá trị, Subjects & Multicasting, 4 toán tử làm phẳng, Điều tiết thời gian, Tự viết toán tử riêng & Kiểm thử Marble (9 ngày · chiến lược `component`)
- **Day 169** [concept · 60p · 🖼️ `diagram_mermaid`]: Bản Chất `Observable`, Vòng Đời Hủy Dọn `Subscription` & Phân Biệt Dòng Lạnh (`Cold`) Với Dòng Nóng (`Hot`)
- **Day 170** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Các Toán Tử Khởi Tạo Dòng Sự Kiện (`fromEvent`, `interval`, `defer`) & Tổ Hợp Đường Ống `pipe()` Có Kiểu Mạnh
- **Day 171** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Đa Người Nghe Với `Subject`, `BehaviorSubject`, `ReplaySubject` & Chia Sẻ Luồng Qua `shareReplay`
- **Day 172** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Biệt & Thực Chiến 4 Toán Tử Làm Phẳng: `switchMap`, `mergeMap`, `concatMap` & `exhaustMap`
- **Day 173** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ghép Trộn Nhiều Luồng Đồng Bộ Trạng Thái Với `combineLatest`, `withLatestFrom` & `forkJoin` Trong `RxJS`
- **Day 174** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Soát Áp Lực Sự Kiện Dày Đặc Theo Thời Gian Với `debounceTime`, `auditTime` & Gom Lô `bufferTime`
- **Day 175** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chiến Lược Hồi Phục Lỗi Không Đứt Dòng Chính (`catchError`, `retry` Có Trễ Tăng Dần) & Tự Viết `Pipeable Operator` Có Kiểu Mạnh
- **Day 176** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Dòng Thời Gian Bằng `TestScheduler` (`Marble Diagrams`) & Săn Lùng Bẫy Rò Rỉ `Subscription` (`takeUntil`)
- **Day 177** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `Observable`, `Subjects`, Toán Tử Làm Phẳng, Hồi Phục Lỗi & Kiểm Thử `Marble`

## Chương 13: Chương 13: Kiến Trúc Phần Mềm (`SOLID`, `Hexagonal`, `DDD`, `CQRS`), Lập Trình Hàm (`Option`/`Result`/`Effect`) & Design Patterns Trong TS (Day 178–189 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng phần mềm có cấu trúc trong sáng, dễ kiểm thử cô lập và giữ tốc độ phát triển tính năng bền vững nhiều năm.
### Unit: Nguyên lý SOLID thực dụng, Đường ray `Option`/`Result`, Hệ thống `Effect`, IoC/DI nhẹ & Các mẫu thiết kế GoF hiện đại hóa (6 ngày · chiến lược `component`)
- **Day 178** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Áp Dụng Thực Dụng 5 Nguyên Lý `SOLID` & Ưu Tiên Tổ Hợp Giao Diện Nhỏ Hơn Cây Kế Thừa Sâu Trong TypeScript
- **Day 179** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Định Hướng Đường Ray: Tự Xây Dựng `Option<T>` & `Result<T, E>` Thay Thế Giá Trị Rỗng Và Lệnh `throw` Ngầm
- **Day 180** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Tác Dụng Phụ Có Kiểu (`Effect-TS` Pattern): Quản Lý Phụ Thuộc Theo Ngữ Cảnh, Hợp Kiểu Lỗi & Đồng Thời Có Cấu Trúc
- **Day 181** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Design Patterns Khởi Tạo Trong TS: `Step-Builder` Khóa Thứ Tự Gọi Bằng Hệ Kiểu & Nhà Máy Đa Hình `Factory`
- **Day 182** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Design Patterns Cấu Trúc Trong TS: `Adapter` Chuẩn Hóa Nhà Cung Cấp Ngoài, Hàm `Decorator` & Lớp Vỏ `Facade`
- **Day 183** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Design Patterns Hành Vi Trong TS: `Strategy` Hàm, `Command` Hoàn Tác `Undo/Redo` & Máy Trạng Thái Có Kiểu
### Unit: Kiến trúc Hexagonal (Ports & Adapters), DDD Chiến thuật, CQRS + Event Sourcing nền tảng & Cưỡng chế ranh giới tự động (6 ngày · chiến lược `component`)
- **Day 184** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Hexagonal (Ports & Adapters)` & `Clean Architecture`: Đảo Ngược Phụ Thuộc Giữa Miền Nghiệp Vụ Và Hạ Tầng
- **Day 185** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Domain-Driven Design (DDD)` Chiến Thuật: `Value Objects` Tự Xác Thực, `Aggregate Root` Bảo Vệ Bất Biến & `Domain Events`
- **Day 186** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tách Biệt Mô Hình Đọc/Ghi `CQRS` & Nguyên Lý Lưu Trữ Theo Chuỗi Sự Kiện (`Event Sourcing` + Chiếu Bản Đọc `Projections`)
- **Day 187** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổ Chức `Modular Monolith` Theo Lát Cắt Dọc (`Vertical Slices`) & Cưỡng Chế Ranh Giới Mô-đun Tự Động Với `dependency-cruiser`
- **Day 188** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Lỗi Kiến Trúc Thực Tế: Mô Hình Miền Thiếu Máu (`Anemic Domain`), Rò Rỉ ORM Ra Giao Diện & Trừu Tượng Hóa Quá Sớm
- **Day 189** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Đường Ray `Result`, Kiến Trúc `Hexagonal`, `DDD`/`CQRS` & Rào Chắn Phụ Thuộc

## Chương 14: Chương 14: Quản Trị Monorepo (`pnpm`/`Turborepo`), Bundlers Hiện Đại (`esbuild`, `Vite 6`, `Rolldown`), `Biome`/`ESLint 9` & Xuất Bản `npm`/`JSR` (Day 190–201 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ toàn bộ hạ tầng xây dựng, biên dịch tăng dần, kiểm tra mã tĩnh nhận biết kiểu và đóng gói thư viện chuẩn công nghiệp.
### Unit: Kho lưu trữ pnpm, Biên dịch tăng dần TS Project References, Đồ thị Turborepo, Vite 6, Rolldown & Biome + ESLint 9 (7 ngày · chiến lược `component`)
- **Day 190** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Kho Lưu Trữ `pnpm`, Cô Lập Symlink Chống Phụ Thuộc Ma, `Workspaces` & Đồng Bộ Phiên Bản Với `catalog:`
- **Day 191** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biên Dịch Tăng Dần Với `TypeScript Project References` (`composite: true`) & Điều Phối Đồ Thị Tác Vụ Đệm Thông Minh Bằng `Turborepo`
- **Day 192** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Tốc Độ Của `esbuild`: Tiền Đóng Gói Phụ Thuộc, Chuyển Đổi Cú Pháp `.ts`/`.tsx` & Ranh Giới Kiểm Tra Kiểu
- **Day 193** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Vite 6`: Phục Vụ Native ESM Tức Thì, `Environment API` Đa Đích & Giao Thức Cập Nhật Nóng `HMR` Giữ Trạng Thái
- **Day 194** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trình Đóng Gói Tốc Độ Rust `Rolldown`, Chia Nhỏ Gói Thông Minh (`manualChunks`), `sideEffects: false` & Trực Quan Hóa Bundle
- **Day 195** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Hóa Định Dạng & Kiểm Tra Tĩnh Tốc Độ Mili-Giây Trên Toàn Kho Mã Với `Biome` Thay Thế Chuỗi Công Cụ Cũ
- **Day 196** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Tĩnh Nhận Biết Hệ Kiểu Sâu Với `ESLint 9 Flat Config` & `typescript-eslint` (Bắt Lỗi Quên `await` Promise)
### Unit: Bản đồ xuất `exports` đa điều kiện, Kiểm định gói với `attw`/`publint`, SourceMaps, `Changesets` & Xuất bản `npm` / `JSR` (5 ngày · chiến lược `component`)
- **Day 197** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Bản Đồ Xuất `package.json` `exports` Đa Điều Kiện Cho ESM, Trình Đóng Gói, Browser & Edge Runtime
- **Day 198** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Nạp Kép Trạng Thái (`Dual Package Hazard`) & Kiểm Định Gói Tự Động Với `attw` / `publint`
- **Day 199** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Thư Viện Sạch Kèm `SourceMap` Chính Xác Bằng `tsup` & Kiểm Chứng Thực Tế Gói Đóng Thử `.tgz`
- **Day 200** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Phiên Bản SemVer Bằng `Changesets` & Xuất Bản Có Chứng Thực Nguồn Dựng Lên `npm` / `JSR`
- **Day 201** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Monorepo `pnpm`/`Turborepo`, `Vite`/`Rolldown`, `Biome` & Đóng Gói Chuẩn `attw`

## Chương 15: Chương 15: Kỹ Nghệ QA & Kiểm Thử 7 Tầng (`Vitest`, `MSW`, `Pact`, `Playwright` + `axe-core`, `fast-check`, `Stryker`, `k6`, `RUM`) & Capstone (Day 202–222 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng lưới an toàn kiểm thử không chập chờn, khóa hợp đồng API, tự động kiểm tra tiếp cận, bắn tải chịu đựng và tự viết SDK giám sát thực địa.
### Unit: Chu trình TDD thực chiến, Kiểm thử đơn vị với Vitest, Giả lập tầng mạng MSW v2, Testing Library & Kiểm thử hợp đồng Pact/OpenAPI (6 ngày · chiến lược `component`)
- **Day 202** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Chu Trình `TDD` (Red–Green–Refactor) & Tổ Chức Bài Kiểm Thử Đơn Vị Rõ Nghĩa Trên `Vitest`
- **Day 203** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cô Lập Phụ Thuộc Trong `Vitest`: Phân Biệt Test Doubles (`Stub`/`Spy`) & Điều Khiển Thời Gian Bằng `useFakeTimers`
- **Day 204** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chặn & Mô Phỏng Tầng Mạng Chuẩn Fetch Với `MSW v2`: Kịch Bản Trễ Mạng, Lỗi Tạm Thời `503` & Dòng Sự Kiện `SSE`
- **Day 205** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tương Tác Giao Diện Theo Vai Trò Tiếp Cận Với `Testing Library` (`getByRole`) & `user-event`
- **Day 206** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Hợp Đồng Hướng Người Tiêu Dùng Với `Pact`: Ghi Nhận Kỳ Vọng Phía Khách & Xác Minh Tự Động Phía Máy Chủ
- **Day 207** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Chứng Khớp Đặc Tả `OpenAPI 3.1` Tự Động & Phát Hiện Thay Đổi Phá Vỡ Tương Thích Ngược Trên CI
### Unit: Playwright E2E đa trình duyệt, Kiểm thử tiếp cận `axe-core`, Hồi quy thị giác, Property-Based `fast-check`, Đột biến `Stryker` & Diệt Flaky (7 ngày · chiến lược `component`)
- **Day 208** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nền Tảng `Playwright` E2E: Bộ Định Vị Bền Vững (`Locators`), Cơ Chế Tự Động Chờ & Tổ Chức `Page Object Model`
- **Day 209** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nâng Cao `Playwright`: `Fixtures` Có Kiểu, Tái Sử Dụng Phiên Đăng Nhập Song Song & Gỡ Lỗi Bằng `Trace Viewer`
- **Day 210** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tiếp Cận Tự Động Trên Trình Duyệt Thật Với `@axe-core/playwright` (Chuẩn `WCAG 2.2` AA) & Duyệt Phím `Tab`
- **Day 211** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Hồi Quy Thị Giác Đa Khung Nhìn Với `toHaveScreenshot`: Che Vùng Dữ Liệu Động & Cố Định Phông Chữ Trên Docker
- **Day 212** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Theo Tính Chất Bất Biến Với `fast-check`: Sinh Dữ Liệu Ngẫu Nhiên Phức Hợp & Tự Thu Nhỏ Ca Lỗi (`Shrinking`)
- **Day 213** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Định Chất Lượng Của Chính Bộ Test Bằng Kiểm Thử Đột Biến Với `StrykerJS` (Săn Lùng Đột Biến Sống Sót)
- **Day 214** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phẫu Thuật Diệt Tận Gốc Bài Kiểm Thử Chập Chờn (`Flaky Tests`): Đua Thời Gian, Lệch Múi Giờ, Ô Nhiễm Dữ Liệu Chung & Cổng Mạng
### Unit: Kiểm thử chịu tải Grafana k6, Ngâm tải Soak Test, Kiểm thử tiêm lỗi Chaos, Tự viết RUM + SourceMap SDK & Đồ án Khóa 2 (8 ngày · chiến lược `component`)
- **Day 215** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Chịu Tải Bằng JS Với `Grafana k6` (Phần 1): Mô Hình Lưu Lượng Mở `constant-arrival-rate` & Cổng Ngưỡng `P95`/`P99`
- **Day 216** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Chịu Tải `Grafana k6` (Phần 2): Kịch Bản Dồn Tải Đột Biến (`Spike Test`) & Ngâm Tải Dài Giờ Săn Rò Rỉ Bộ Nhớ (`Soak Test`)
- **Day 217** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Chịu Lỗi Hỗn Loạn (`Fault Injection`): Chủ Động Tiêm Độ Trễ Cao, Đứt Kết Nối Ngang & Đầy Đĩa Để Xác Minh Khả Năng Tự Hồi Phục
- **Day 218** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo `RUM SDK` Siêu Nhẹ: `PerformanceObserver` Đo Chỉ Số Thực Địa, Chẩn Đoán Khung Trễ `LoAF` & Gửi Lô Tin Cậy Qua `sendBeacon`
- **Day 219** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo SDK Bắt Lỗi Toàn Cục, Dấu Chân Thao Tác (`Breadcrumbs`) & Bộ Giải Mã `SourceMap` (`VLQ`) Về Dòng TypeScript Gốc
- **Day 220** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Tháp Kiểm Thử 7 Tầng, Hợp Đồng `Pact`, Tiếp Cận `axe-core`, `k6` & `RUM SDK`
- **Day 221** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Phần 1): Kiến Trúc Monorepo `pnpm` + `Turborepo` Cho Nền Tảng Cờ Tính Năng Tất Định (`TypedFlagMonorepo`)
- **Day 222** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Phần 2): Ghép `RUM` + `SourceMap` SDK Đo Tác Động Cờ, Kiểm Thử Hợp Đồng/Tiếp Cận/Bất Biến & Vượt Cổng Chịu Tải `k6`

## Chương 16: Chương 16: Làm Chủ `React 19` Từ Tư Duy Thành Phần Đến Ruột `Fiber`, `React Compiler`, `Concurrent UI` & `Actions` (Day 223–240 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từng bước từ mô hình giao diện khai báo, quản lý biểu mẫu/trạng thái cơ bản tới kiến trúc hai cây Fiber, trình biên dịch tự ghi nhớ và Headless UI.
### Unit: Tư duy khai báo JSX, Bản chụp trạng thái & Khóa `key`, Nâng trạng thái, Ruột Fiber Lanes, Danh sách liên kết Hooks & Custom Hooks (8 ngày · chiến lược `component`)
- **Day 223** [concept · 60p · 🖼️ `diagram_mermaid`]: Tư Duy Giao Diện Khai Báo $UI = f(State)$, Biên Dịch `JSX` Sang Cây Phần Tử & Thiết Kế Hợp Đồng `Props` Rõ Nghĩa
- **Day 224** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Trạng Thái Như Bản Chụp Nhanh (`State Snapshot`), Gom Lô Cập Nhật Tự Động & Vai Trò Sống Còn Của Khóa `key` Ổn Định
- **Day 225** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển Ô Nhập Liệu, Nguồn Sự Thật Duy Nhất, Nâng Trạng Thái Lên Cha Chung & Tính Toán Trạng Thái Dẫn Xuất Lúc Render
- **Day 226** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Kiến Trúc Hai Cây Của `React Fiber` (`current` vs `workInProgress`), Mô Hình Ưu Tiên `Lanes` & Render vs Commit Phase
- **Day 227** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Mảng Liên Kết `memoizedState` Của Hooks & Nguyên Tắc Vàng 'Khi Nào Không Cần Tới `useEffect`'
- **Day 228** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hệ Thống `Custom Hooks` Cấp Thư Viện: Tương Thích Chạy Kép `StrictMode`, Hợp Nhất Tham Chiếu & Trả Về API Gọn
- **Day 229** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồng Bộ Kho Dữ Liệu Ngoài Chống Xé Hình Khung Vẽ Với `useSyncExternalStore` Cho Cả Trình Duyệt Lẫn SSR
- **Day 230** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Luồng Sự Kiện Phức Hợp Với `useReducer` & Tách Kênh Đọc/Ghi Trong `Context` Ngăn Vẽ Lại Toàn Cây
### Unit: React Compiler, Điểm mới React 19, Concurrent UI, Form Actions/Optimistic & Mẫu thiết kế Headless Primitives (10 ngày · chiến lược `component`)
- **Day 231** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Mã `React Compiler` (Tự Động Ghi Nhớ Lúc Biên Dịch) Kết Hợp Hạ Thấp Trạng Thái & Truyền Cây Qua Khe `children`
- **Day 232** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điểm Mới `React 19` (Phần 1): Truyền `ref` Như Prop Thường, Hàm Thu Hồi Trong `ref` Callback & Thẻ Siêu Dữ Liệu Bản Địa
- **Day 233** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điểm Mới `React 19` (Phần 2): Đẩy Lớp Giao Diện Nổi Bằng `createPortal` & Cô Lập Vùng Sập Giao Diện Với `ErrorBoundary`
- **Day 234** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Diện Đồng Thời Không Khựng Phím Với `useTransition` & Làm Trễ Có Kiểm Soát Vùng Nặng Bằng `useDeferredValue`
- **Day 235** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Ranh Giới Chờ Dữ Liệu Với `<Suspense>` Phân Cấp & Hàm Đọc Đa Năng `use()` Trong React 19
- **Day 236** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Biểu Mẫu Bất Đồng Bộ Mới Trong React 19: Thuộc Tính Form `action`, `useActionState` & Trạng Thái Nút Gửi `useFormStatus`
- **Day 237** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phản Hồi Tức Thì 0 Mili-Giây Với `useOptimistic`: Cập Nhật Giao Diện Trước Khi Mạng Trả Lời & Hoàn Tác Êm Khi Thất Bại
- **Day 238** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Thành Phần Cấp Thư Viện: `Compound Components` & Hợp Nhất Thuộc Tính/Sự Kiện Qua Mẫu `Slot` (`asChild`)
- **Day 239** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong React: `Stale Closure` Trong Bộ Hẹn Giờ, Lệch Cây `Hydration Mismatch` (`useId`) & Đua Mạng Khi Đổi Tab
- **Day 240** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `React Fiber`, `React Compiler`, `Concurrent UI`, `Actions` & `Headless Patterns`

## Chương 17: Chương 17: `Next.js` App Router Toàn Diện — `RSC`, Tuyến Nâng Cao, `PPR`, Safe Server Actions, `'use cache'` & Kỹ Nghệ `SEO` Kỹ Thuật (Day 241–254 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ mô hình kết hợp Máy chủ – Máy khách an toàn, kiểm soát bộ nhớ đệm theo thẻ và tối ưu SEO kỹ thuật đạt chuẩn cổng thương mại lớn.
### Unit: Giao thức Flight của RSC, Layouts & Ranh giới lỗi, Parallel/Intercepting Routes, Streaming & Partial Prerendering (PPR) (5 ngày · chiến lược `component`)
- **Day 241** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `React Server Components` (`RSC`), Định Dạng Dòng `Flight` & Bảo Vệ Khóa Bí Mật Bằng Gói `server-only`
- **Day 242** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cây Định Tuyến `App Router`: Khung Bền Vững `Nested Layouts`, Nhóm Tuyến Đường `(group)` & Ranh Giới Lỗi Từng Phân Khu
- **Day 243** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Định Tuyến Khe Song Song `Parallel Routes` (`@analytics`, `@team`): Tải Độc Lập, Bắt Lỗi Riêng & Hiển Thị Có Điều Kiện Theo Vai Trò
- **Day 244** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đánh Chặn Đường Dẫn Với `Intercepting Routes` `(.)`: Hộp Xem Nhanh Có URL Chia Sẻ Được & Giữ Ngữ Cảnh Trang Đứng Sau
- **Day 245** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xóa Thác Nước Truy Vấn (`Request Waterfall`), Đẩy Luồng HTML `<Suspense>` & Kiến Trúc `Partial Prerendering (PPR)`
### Unit: Safe Server Actions, Bộ nhớ đệm `'use cache'` / `cacheTag`, Edge Middleware, SEO kỹ thuật JSON-LD/Satori OG & Gỡ bẫy RSC (9 ngày · chiến lược `component`)
- **Day 246** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `Server Actions` Chuẩn Phòng Thủ: Kiểm Tra Phiên Tập Trung, Lược Đồ `Zod` & Tránh Bẫy Đóng Gói Biến Nhạy Cảm Trong Closure
- **Day 247** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Bộ Nhớ Đệm Tường Minh Mới Trong Next.js: Chỉ Thị `'use cache'`, Cấu Hình Vòng Đời `cacheLife` & Phân Biệt Đệm Chung vs Riêng
- **Day 248** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Mới Đúng Mảnh Dữ Liệu Vừa Đổi Theo Thẻ Với `cacheTag`, `revalidateTag` & Đối Chiếu Với `revalidatePath`
- **Day 249** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Edge Middleware` Thực Chiến: Định Tuyến Đa Ngôn Ngữ, Phân Nhánh Thử Nghiệm Không Nháy Trang & Kiểm Tra Nhẹ
- **Day 250** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Ảnh/Phông Chữ Không Giật Với `next/image` & `next/font` Kết Hợp Điểm Cuối Đẩy Luồng `Route Handlers`
- **Day 251** [concept · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `SEO Kỹ Thuật` (Phần 1): Siêu Dữ Liệu Động, Thẻ Chuẩn `canonical` & Dữ Liệu Cấu Trúc `JSON-LD`
- **Day 252** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `SEO Kỹ Thuật` (Phần 2): Vẽ Ảnh Thẻ Chia Sẻ Động Bằng `ImageResponse` (`Satori` Tiếng Việt) & Sitemap Phân Mảnh Triệu Đường Dẫn
- **Day 253** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đo Lường Sản Phẩm Tôn Trọng Quyền Riêng Tư & Gỡ Bẫy Thực Tế Trong `Next.js RSC` (Phình Tải Trọng Flight, Lộ Trường CSDL & Kẹt Đệm)
- **Day 254** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `RSC`, `PPR`, `Safe Server Actions`, `'use cache'` & `SEO Kỹ Thuật` Trong `Next.js`

## Chương 18: Chương 18: Quản Trị Trạng Thái Đa Tầng, `Headless UI` (`Radix`/`shadcn`), Form/Bảng Lớn, Kéo-Thả & Tài Liệu Hóa Với `Storybook 8` (Day 255–270 · Độ khó 2/5)
> **Mục tiêu:** Trang bị trọn bộ vũ khí xây dựng các ứng dụng quản trị doanh nghiệp giàu tương tác và quy trình phát triển thành phần cô lập.
### Unit: Đồng bộ máy chủ TanStack Query, URL có kiểu TanStack Router, Kho Zustand, Nguyên tử Jotai & Máy trạng thái XState v5 (6 ngày · chiến lược `component`)
- **Day 255** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `TanStack Query v5` (Phần 1): Nhà Máy Khóa Phân Cấp `queryOptions`, Vòng Đời `staleTime` vs `gcTime` & Nạp Trước Khi Rê Chuột
- **Day 256** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `TanStack Query v5` (Phần 2): Cuộn Vô Tận Hai Chiều `useInfiniteQuery` & Đột Biến Lạc Quan Đa Bảng Có Hoàn Tác Tự Động
- **Day 257** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biến Thanh Địa Chỉ Thành Kho Trạng Thái Có Kiểu Với `TanStack Router`: Kiểm Duyệt Lược Đồ `Search Params` & Tải Dữ Liệu Tuyến Song Song
- **Day 258** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Trạng Thái Giao Diện Toàn Cục Với `Zustand`: Mô Hình Cắt Lát `Slices`, Chọn Lọc Chống Vẽ Thừa `useShallow` & Lưu Bền Có Di Trú Phiên Bản
- **Day 259** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Trạng Thái Nguyên Tử Từ Dưới Lên Với `Jotai`: `atom`, Nguyên Tử Dẫn Xuất Bất Đồng Bộ & `atomFamily` Cho Bảng Công Thức
- **Day 260** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Nghiệp Vụ Phức Tạp Bằng `XState v5`: Máy Trạng Thái Phân Cấp/Song Song, Điều Kiện `Guards` & Hệ Sinh Thái `Actor`
### Unit: Kiến trúc Radix UI / shadcn, Form lớn, Lưới 100k dòng TanStack Table, Kéo-thả dnd-kit & Phát triển thành phần với Storybook 8 (10 ngày · chiến lược `component`)
- **Day 261** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Sở Hữu Mã Nguồn Kiểu `shadcn/ui` Trên Nền `Radix Primitives` / `React Aria`: Quản Lý Tiêu Điểm, Lớp Nổi & Chủ Đề Hóa
- **Day 262** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Mẫu Lớn Hiệu Năng Cao (Phần 1): `React Hook Form` Kết Hợp `Zod` Resolver, Mảng Trường Động `useFieldArray` & Cách Ly Render Ô Nhập
- **Day 263** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biểu Mẫu Lớn Hiệu Năng Cao (Phần 2): `TanStack Form` An Toàn Kiểu Sâu, Xác Thực Chéo Bất Đồng Bộ Có Hủy & Trình Hướng Dẫn Đa Bước Lưu Nháp
- **Day 264** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Bảng Quản Trị Với `TanStack Table`: Mô Hình Cột Có Kiểu, Sắp Xếp Đa Cột, Lọc Phân Diện, Ghim Cột Trái/Phải & Nhóm Hàng Mở Rộng
- **Day 265** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ảo Hóa Hai Chiều Hàng & Cột Với `TanStack Virtual`: Cuộn Mượt 100.000 Dòng Dữ Liệu Có Chiều Cao Động & Sửa Nhanh Trực Tiếp Tại Ô
- **Day 266** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Kéo-Thả Đa Danh Sách & Cây Phân Cấp Chuẩn Tiếp Cận Với `dnd-kit` (Hỗ Trợ Đồng Thời Chuột, Màn Hình Cảm Ứng & Phím Cách/Mũi Tên)
- **Day 267** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển & Kiểm Thử Thành Phần Cô Lập Với `Storybook 8`: Định Dạng `CSF 3.0`, Hàm Kịch Bản Tương Tác `play` & Kiểm Tra Tiếp Cận Tự Động
- **Day 268** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Bảng Điều Khiển Biểu Đồ Đáp Ứng & Thẻ Chỉ Số `KPI` Trong React Với `Recharts` / `Visx` Không Giật Khung Hình
- **Day 269** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế: Chép Dữ Liệu Máy Chủ Sang `useState`, Mất Tiêu Điểm Ô Nhập Khi Cuộn Ảo & Xung Đột Kéo-Thả Với Vuốt Cuộn Trên Điện Thoại
- **Day 270** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `TanStack Suite`, `Zustand`/`XState`, `Radix`/`shadcn`, `dnd-kit` & `Storybook 8`

## Chương 19: Chương 19: Làm Chủ Chuyên Sâu Hệ Sinh Thái `Vue 3.5+`, `Pinia`, `Vue Router`, `Vapor Mode` & Full-Stack `Nuxt` (`Nitro`) (Day 271–287 · Độ khó 2/5)
> **Mục tiêu:** Đi bài bản đầy đủ 16 ngày từ gốc phản ứng Proxy của Vue 3.5+ tới kiến trúc ứng dụng lớn với Pinia, Vapor Mode không VDOM và khung Full-Stack Nuxt.
### Unit: Cú pháp SFC & PatchFlags, Hệ phản ứng Proxy của Vue 3.5+, Watchers, Composables, Generic Components, Pinia, Vue Router & Vapor Mode (10 ngày · chiến lược `component`)
- **Day 271** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Single-File Component (`.vue`), Cờ Tối Ưu Tĩnh Của Trình Biên Dịch (`PatchFlags`) & Hệ Thống Directives Cốt Lõi
- **Day 272** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Thành Phần Trong Vue 3.5+: Giải Nén `Props` Giữ Nguyên Tính Phản Ứng, Sự Kiện Có Kiểu `defineEmits` & Ràng Buộc Hai Chiều Sạch Với `defineModel`
- **Day 273** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Hệ Phản Ứng Dựa Trên `Proxy`: Khác Biệt `ref` vs `reactive` & Tối Ưu Dữ Liệu Lớn Bằng `shallowRef`
- **Day 274** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thuộc Tính Dẫn Xuất Có Bộ Đệm `computed`, Phân Biệt `watch` vs `watchEffect` & Hủy Truy Vấn Cũ Với `onWatcherCleanup`
- **Day 275** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `Composables` Cấp Thư Viện (Chuẩn `VueUse`): Chuẩn Hóa Đầu Vào Bằng `toValue()` & Gom Thu Hồi Theo `effectScope`
- **Day 276** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thành Phần Tổng Quát `generic='T'` & Truyền Dữ Liệu Ngược Qua `Scoped Slots` Có Kiểu Mạnh Trong `Vue 3.5`
- **Day 277** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tiêm Phụ Thuộc Cây Giao Diện Với `Provide / Inject` (`InjectionKey`) & Giữ Trạng Thái Đa Màn Bằng `<KeepAlive>`
- **Day 278** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Trạng Thái Ứng Dụng Lớn Với `Pinia`: Tổ Chức `Setup Stores`, Tổ Hợp Chéo Giữa Các Kho & Viết Plugin Đồng Bộ/Hoàn Tác
- **Day 279** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Định Tuyến Có Kiểu Tự Sinh & Tải Dữ Liệu Tuyến Song Song Với `Vue Router` (`Data Loaders` & `Navigation Guards`)
- **Day 280** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Vue Vapor Mode` Không Virtual DOM: Cách Trình Biên Dịch Sinh Lệnh Gắn Kết Tín Hiệu Thẳng Vào Nút DOM Thực
### Unit: Full-Stack Nuxt Layers, Tải dữ liệu SSR không chớp, Máy chủ Nitro/h3, Dựng lai `routeRules`, Bảo mật phiên & Gỡ bẫy hệ sinh thái Vue (7 ngày · chiến lược `component`)
- **Day 281** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Mô-đun Hóa Dự Án Lớn Với `Nuxt Layers`, Quy Ước Tự Động Nạp Có Kiểu & Quản Lý Cấu Hình `runtimeConfig` An Toàn
- **Day 282** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tải Dữ Liệu Chuẩn SSR Trong Nuxt Với `useFetch` & `useAsyncData`: Chống Gọi Kép Máy Chủ–Trình Duyệt & Thu Gọn Tải Trọng Hydration
- **Day 283** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Máy Chủ `Nitro` & `h3` Bên Dưới Nuxt: Viết API Có Suy Diễn Kiểu Tự Động, Kho Đa Đích `unstorage` & Đóng Gói Chạy Mọi Cloud/Edge
- **Day 284** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chiến Lược Dựng Lai Từng Đường Dẫn Trong `Nuxt` Với `routeRules`: Kết Hợp Trang Tĩnh, `ISR`, `SWR` & Khu Vực SPA
- **Day 285** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Phiên Đăng Nhập Cookie `HttpOnly`, Route Middleware Bảo Vệ Tuyến & Phân Quyền An Toàn Trên `Nuxt`
- **Day 286** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ 8 Bẫy Thực Tế Trong `Vue` & `Nuxt`: Ô Nhiễm Trạng Thái Chéo Giữa Hai Người Dùng Trên SSR, Mất Phản Ứng Khi Giải Nén Sai & Bẫy `await`
- **Day 287** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng `Vue 3.5+` Composables, `Pinia`, `Vapor Mode` & Full-Stack `Nuxt` (`Nitro`)

## Chương 20: Chương 20: Làm Chủ Chuyên Sâu `Svelte 5` (`Runes`, `Snippets`, Universal Reactivity) & Full-Stack `SvelteKit` Chuẩn Web (Day 288–298 · Độ khó 2/5)
> **Mục tiêu:** Đi trọn vẹn 12 ngày từ triết lý biên dịch 0-runtime nặng nề của Svelte 5 tới kiến trúc ứng dụng Web bền bỉ, siêu nhẹ của SvelteKit.
### Unit: Mô hình phản ứng biên dịch Svelte 5 Runes, `$state.raw`, `$derived`, Mô-đun `.svelte.ts`, `Snippets` & Svelte Actions (5 ngày · chiến lược `component`)
- **Day 288** [concept · 60p · 🖼️ `diagram_mermaid`]: Triết Lý Trình Biên Dịch Của `Svelte 5` & Khai Báo Trạng Thái Phản Ứng Với `$state` (Proxy Sâu vs `$state.raw` Cho Dữ Liệu Lớn)
- **Day 289** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tính Toán Dẫn Xuất Tự Động Với `$derived` / `$derived.by` & Quy Tắc Sử Dụng Đúng Chỗ `$effect` Để Đồng Bộ DOM Ngoài
- **Day 290** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phản Ứng Phổ Quát Bên Ngoài Thành Phần Với Tệp `.svelte.ts`: Viết Lớp Và Kho Trạng Thái Dùng Chung Toàn Dự Án
- **Day 291** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tái Sử Dụng Khối Giao Diện Có Tham Số Với `{#snippet}` / `{@render}` & Hợp Đồng Đầu Vào Có Kiểu `$props()` / `$bindable()`
- **Day 292** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gắn Hành Vi Thẳng Vào Nút DOM Bằng `Svelte Actions` (`use:action`) & Chuyển Động Vật Lý Mượt Với `Spring` / `transition:`
### Unit: Định tuyến & hàm `load` song song của SvelteKit, Streaming, Form Actions nâng cấp dần, Hooks/Adapters & Gỡ bẫy Runes (6 ngày · chiến lược `component`)
- **Day 293** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Định Tuyến & Hàm Tải Song Song `load` Trong `SvelteKit` (`+page.ts` vs `+page.server.ts`) Không Cần Tuần Tự Hóa Dư Thừa
- **Day 294** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đẩy Luồng Dữ Liệu Chậm Qua Promise Lồng Nhau (`Streaming`) & Làm Mới Có Mục Tiêu Bằng Khóa Phụ Thuộc `depends` / `invalidate`
- **Day 295** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Mẫu Nâng Cấp Dần Chuẩn Web Với `SvelteKit Form Actions` & Tùy Biến Mượt Mà Qua Hành Vi `use:enhance`
- **Day 296** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuỗi Đánh Chặn Máy Chủ `handle` Hooks, Quản Lý Phiên An Toàn, Bảo Vệ Chống Giả Mạo Yêu Cầu & Đóng Gói Đa Đích Với `Adapters`
- **Day 297** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong `Svelte 5`: Lặp Vô Tận Trong `$effect`, Mất Theo Dõi Sau `await` & Kiểm Soát Bằng `untrack`
- **Day 298** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng `Svelte 5 Runes`, `Snippets`, `Actions` & Kiến Trúc Nâng Cấp Dần Của `SvelteKit`

## Chương 21: Chương 21: `Angular` Zoneless Signals, `SolidJS`, `Astro 5` Islands, `Qwik` Resumability, `Lit` Web Components & `Micro-Frontends` (Day 299–314 · Độ khó 2/5)
> **Mục tiêu:** Hoàn thiện tầm nhìn Kiến trúc sư Frontend đa trường phái với 16 ngày tách biệt rõ ràng từng hệ sinh thái lớn.
### Unit: Angular hiện đại không Zone.js: Standalone Components, `@defer`, Hệ Signals/Resource, Hierarchical DI & Typed Reactive Forms (7 ngày · chiến lược `component`)
- **Day 299** [concept · 60p · 🖼️ `diagram_mermaid`]: `Angular` Hiện Đại (Phần 1): Kiến Trúc `Standalone Components` Không NgModule & Đầu Vào/Đầu Ra Dựa Trên Tín Hiệu `input()`
- **Day 300** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Angular` Hiện Đại (Phần 2): Cú Pháp Luồng Điều Khiển Biên Dịch Mới (`@if`, `@for` Có Khóa `track` & Khối Rẽ Nhánh)
- **Day 301** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Angular` Hiện Đại (Phần 3): Tự Động Tách Gói & Nạp Trễ Khối Giao Diện Nặng Với `@defer`, `@placeholder` & Nạp Lúc Rảnh
- **Day 302** [concept · 60p · 🖼️ `diagram_mermaid`]: `Zoneless Angular` (Phần 1): Gỡ Bỏ Zone.js & Phản Ứng Hạt Mịn Với `signal()`, `computed()` Và `linkedSignal()`
- **Day 303** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Zoneless Angular` (Phần 2): Quản Lý Tải Dữ Liệu Bất Đồng Bộ Tích Hợp Tín Hiệu Qua `resource()` & Cầu Nối `rxResource()`
- **Day 304** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tiêm Phụ Thuộc Phân Cấp (`Hierarchical DI` Qua `inject()`) & Chuỗi Hàm Đánh Chặn Mạng `HttpInterceptorFn` Trong Angular
- **Day 305** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Biểu Mẫu Nghiệp Vụ Lớn Có Kiểu Chặt Chẽ Với `Typed Reactive Forms`, Nhóm Động `FormArray` & Xác Thực Chéo
### Unit: SolidJS & SolidStart, Astro 5 Islands & Content Layer, Qwik Resumability O(1), Lit Web Components & Micro-Frontends Module Federation 2.0 (9 ngày · chiến lược `component`)
- **Day 306** [concept · 60p · 🖼️ `diagram_mermaid`]: `SolidJS` Cốt Lõi: Cơ Chế Hàm Thành Phần Chỉ Chạy Đúng 1 Lần, Biên Dịch JSX Ra Nút DOM Thật & Quy Tắc Không Giải Nén Sớm `props`
- **Day 307** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cập Nhật Đường Dẫn Lồng Sâu Với `createStore` Trong Solid & Xây Dựng Ứng Dụng Full-Stack Siêu Nhẹ Với `SolidStart` Server Functions
- **Day 308** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Astro 5` Kiến Trúc Đảo (`Client Islands` & `Server Islands`): Mặc Định 0KB JS Phía Khách & Tải Tương Tác Đúng Lúc Cần
- **Day 309** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Kho Tri Thức Có Kiểm Duyệt Lược Đồ Với `Astro Content Layer API` (Nạp Từ Markdown/API) & Chuyển Trang Mượt MPA
- **Day 310** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Khởi Chạy Tức Thì $O(1)$ Của `Qwik` (`Resumability`): Tuần Tự Hóa Bộ Lắng Nghe & Trạng Thái Vào HTML Không Cần Bước Hydration
- **Day 311** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Thư Viện `Web Components` Chuẩn Công Nghiệp Với `Lit`: Reactive Properties, Cô Lập Kiểu Shadow DOM & Chạy Mượt Trong Cả React/Vue/Angular
- **Day 312** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Micro-Frontends` Với `Module Federation 2.0` (`Rspack`/`Vite`): Nạp Phân Khu Từ Xa Lúc Chạy & Đàm Phán Thư Viện Dùng Chung
- **Day 313** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cô Lập Lỗi/CSS/Định Tuyến Trong `Micro-Frontends` & Khung Ra Quyết Định Kiến Trúc Tránh Bẫy Tải Kép Runtime Làm Nặng Trình Duyệt
- **Day 314** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `Angular` Signals, `SolidJS`, `Astro 5`, `Qwik`, `Lit` & `Module Federation 2.0`

## Chương 22: Chương 22: Design System Doanh Nghiệp (`Tailwind v4`), Tiếp Cận `WCAG 2.2` / `WAI-ARIA`, Đa Ngôn Ngữ `i18n` & Chinh Phục `Core Web Vitals` (Day 315–324 · Độ khó 2/5)
> **Mục tiêu:** Đưa chất lượng giao diện lên chuẩn quốc tế: nhất quán đa thương hiệu, điều khiển trọn vẹn bằng bàn phím, đa ngôn ngữ hai chiều và phản hồi dưới 50ms.
### Unit: Design Tokens 3 tầng trên Tailwind v4, Biến thể CVA, WAI-ARIA Focus & Live Regions, Đa ngôn ngữ ICU/RTL & Tối ưu sâu LCP/CLS/INP (10 ngày · chiến lược `component`)
- **Day 315** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc 3 Tầng `Design Tokens` (Primitive → Semantic → Component) & Cấu Hình CSS-First Trên Nhân `Tailwind CSS v4` (`@theme`)
- **Day 316** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Biến Thể Thành Phần Có Kiểu Mạnh Với `CVA` (`Class Variance Authority`), Hợp Nhất Lớp `tailwind-merge` & Kiểm Tra Trạng Thái Tương Tác
- **Day 317** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WCAG 2.2` & Điều Hướng Bàn Phím `WAI-ARIA` (Phần 1): Bẫy Tiêu Điểm Hộp Thoại (`Focus Trap`), Khôi Phục Focus & `Roving TabIndex`
- **Day 318** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WAI-ARIA` (Phần 2): Vùng Thông Báo Động `aria-live`, Liên Kết Nhãn Lỗi Biểu Mẫu `aria-describedby` & Độ Tương Phản Chuẩn `APCA`
- **Day 319** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quốc Tế Hóa Ứng Dụng (Phần 1): Cú Pháp `ICU MessageFormat` (Số Nhiều, Ngày Giờ) & Nạp Gói Từ Điển Lười Biếng Theo Tuyến
- **Day 320** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quốc Tế Hóa Ứng Dụng (Phần 2): Bố Cục Hai Chiều `LTR` / `RTL` Bằng `CSS Logical Properties` & Kiểm Thử Tràn Chữ Đa Ngôn Ngữ
- **Day 321** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Tải Trang Thực Chiến (Phần 1): Đưa `LCP < 2.0s` Với Ảnh `AVIF` + `fetchpriority` & Triệt Tiêu Nhảy Bố Cục `CLS = 0.00`
- **Day 322** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Tải Trang Thực Chiến (Phần 2): Dựng Trước Chuyển Trang 0ms Với `Speculation Rules API` & Điều Tiết Băng Thông
- **Day 323** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chinh Phục Chỉ Số Phản Hồi Tương Tác `INP < 200ms`: Đọc Flamechart Tìm Tác Vụ Dài, Cắt Lát Bằng `scheduler.yield()` & `content-visibility`
- **Day 324** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 7: Kiểm Chứng `Design System`, Tiếp Cận `WAI-ARIA`, Đa Ngôn Ngữ `RTL` & Chuẩn `Core Web Vitals`

## Chương 23: Chương 23: Kỹ Nghệ Hoạt Ảnh 60–120fps (`View Transitions`, `Scroll-Driven`, `WAAPI`, Vật Lý `FLIP`/`Spring`, `GSAP`) & Đồ Họa Vector `SVG` (Day 325–333 · Độ khó 2/5)
> **Mục tiêu:** Tạo trải nghiệm chuyển động mượt như lụa chạy trên GPU Compositor và đồ họa vector tương tác sắc nét ở mọi độ phân giải.
### Unit: View Transitions API, Scroll-Driven Animations, WAAPI, Thuật toán FLIP, Động lực học lò xo/GSAP & Lập trình đồ họa SVG chuyên sâu (9 ngày · chiến lược `component`)
- **Day 325** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `View Transitions API` Toàn Diện: Chuyển Cảnh Chia Sẻ Phần Tử Giữa Danh Sách ↔ Chi Tiết & Tôn Trọng Cài Đặt `prefers-reduced-motion`
- **Day 326** [concept · 60p · 🖼️ `diagram_mermaid`]: Hoạt Ảnh Bám Theo Thanh Cuộn Ở 120fps Với `Scroll-Driven Animations` (`ScrollTimeline` & `ViewTimeline` Chạy Trên Luồng Compositor)
- **Day 327** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển Hoạt Ảnh Lập Trình Với `Web Animations API` (`element.animate`): Tạm Dừng, Đảo Chiều Mượt, Đổi Tốc Độ & Nối Chuỗi Promise `.finished`
- **Day 328** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cài Đặt Thuật Toán `FLIP` (First–Last–Invert–Play): Biến Sự Thay Đổi Bố Cục Lưới Đắt Đỏ Thành Phép Biến Đổi Ma Trận `transform` Rẻ Trên GPU
- **Day 329** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bộ Giải Phương Trình Vi Phân Lò Xo Bảo Toàn Vận Tốc (`Spring Physics`) & Phối Hợp Kịch Bản Phức Hợp Với `GSAP` Timeline
- **Day 330** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Đồ Họa `SVG` (Phần 1): Hệ Tọa Độ `viewBox`, Sinh Dây Nối Cong Mượt `Cubic Bézier` Tự Tránh Hộp & Hoạt Ảnh Vẽ Nét
- **Day 331** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Đồ Họa `SVG` (Phần 2): Biến Hình Đường Bao Mượt (`Path Morphing`) & Đồ Thị Bộ Lọc Điểm Ảnh `feColorMatrix` / `feDisplacementMap`
- **Day 332** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hiệu Năng Hoạt Ảnh: Vỡ Bộ Nhớ Đồ Họa Do Lạm Dụng `will-change`, Hộp Lọc SVG Quá Rộng & Nhòe Chữ Khi Thu Phóng Ma Trận
- **Day 333** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 8: Kiểm Chứng `View Transitions`, `ScrollTimeline`, Động Lực Học `FLIP`/Lò Xo & Đồ Họa `SVG`

## Chương 24: Chương 24: Ứng Dụng `PWA` Offline-First, Kiến Trúc `Local-First` (`CRDT Yjs` + `SQLite WASM` Trên `OPFS`) & Đồ Án Tổng Kết Khóa 3 (Day 334–346 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng thế hệ ứng dụng Web phản hồi 0ms, làm việc trọn vẹn khi mất mạng nhiều ngày và hợp nhất dữ liệu đa thiết bị không xung đột.
### Unit: Vòng đời Service Worker, Chiến lược Cache, Các API hệ thống PWA, Hợp nhất không xung đột CRDT Yjs & SQLite WASM trên OPFS (10 ngày · chiến lược `component`)
- **Day 334** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Vòng Đời `Service Worker`: Cài Đặt, Kích Hoạt & Luồng Thông Báo Nâng Cấp Phiên Bản Mới Không Làm Vỡ Phiên Đang Mở
- **Day 335** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Định Tuyến Bộ Đệm Trong `Cache Storage`: `Stale-While-Revalidate`, `Cache-First` Có Giới Hạn Tuổi & `Network-First` Kèm Timeout
- **Day 336** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồng Bộ Ngầm Khi Có Mạng Trở Lại Trên `PWA` Với `Background Sync API` & Hàng Đợi Thử Lại Bền Vững
- **Day 337** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Thông Báo Đẩy Chuẩn Web Với `Push API` & Khóa Mật Mã `VAPID` Không Phụ Thuộc SDK Độc Quyền
- **Day 338** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Hệ Điều Hành Cho `PWA`: Đọc/Ghi Thư Mục Thực Với `File System Access API`, Chia Sẻ Gốc & Giữ Sáng Màn Hình
- **Day 339** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `CRDT` Không Xung Đột Với `Yjs`: Kiểu Dữ Liệu Chia Sẻ, Tính Vector Chênh Lệch Nhị Phân & Hiển Thị Hiện Diện Đa Người Dùng `Awareness`
- **Day 340** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cơ Sở Dữ Liệu Quan Hệ Ngay Trong Trình Duyệt Với `SQLite WASM` Trên `OPFS` Worker & Tìm Kiếm Toàn Văn Tiếng Việt Bằng `FTS5`
- **Day 341** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Thức Đồng Bộ Hai Chiều Cho `Local-First`: Bảng `Mutation Outbox`, Đồng Hồ Logic Lai `HLC` & Kéo Dữ Liệu Gia Tăng Theo Con Trỏ
- **Day 342** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Kiến Trúc `Local-First`: Di Trú Lược Đồ Khi Máy Khách Cũ Lệch Nhiều Phiên Bản, Phình Lịch Sử `CRDT` & Xóa Kho Dữ Liệu Khi Đăng Xuất
- **Day 343** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 9: Kiểm Chứng `Service Worker`, Năng Lực `PWA`, `CRDT Yjs` & Đồng Bộ `SQLite WASM` Trên `OPFS`
### Unit: Đồ án Tổng kết Khóa 3: Xây dựng Nền tảng Quản lý Dự án & Tri thức Tốc độ 0ms Kiểu Linear (`FlowPulse PWA`) (3 ngày · chiến lược `component`)
- **Day 344** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Phần 1): Hạt Nhân Dữ Liệu `SQLite WASM` (`OPFS` + `FTS5`) + Đồng Bộ Cộng Tác `CRDT Yjs` + Định Tuyến Có Kiểu `TanStack Router`
- **Day 345** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Phần 2): Hệ Thành Phần `Tailwind v4` + `Radix`, Bảng Ảo `TanStack Table`, Kéo-Thả `dnd-kit` & Danh Mục Kiểm Thử `Storybook 8`
- **Day 346** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Phần 3): Hoạt Ảnh `FLIP` + `View Transitions`, Đóng Gói `PWA` Cài Đặt Độc Lập, Tối Ưu `INP < 40ms` & Kiểm Thử Đa Thiết Bị

## Chương 25: Chương 25: Kiến Trúc `Node.js 24` Nội Tại (`libuv`, Streams, `node:sqlite`, `AsyncLocalStorage`, `napi-rs`), `Bun 1.2+` & `Deno 2` (Day 347–361 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từng bước từ máy chủ HTTP gốc, vòng lặp I/O bất đồng bộ, quản lý bộ nhớ luồng của Node.js 24 tới mở rộng hiệu năng bằng Rust và đa runtime.
### Unit: Máy chủ HTTP gốc, Vòng lặp libuv, Bộ nhớ Buffer, Đường ống Streams, `node:sqlite`, Đa luồng & `AsyncLocalStorage` (8 ngày · chiến lược `component`)
- **Day 347** [concept · 60p · 🖼️ `diagram_mermaid`]: Dựng Máy Chủ HTTP Gốc Với `node:http`, Giải Mã Luồng Yêu Cầu & Quản Lý Biến Môi Trường Chuẩn Trên `Node.js 24`
- **Day 348** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu 6 Pha Của `libuv` Event Loop, `nextTick` vs `setImmediate` & Tinh Chỉnh Bể Luồng `UV_THREADPOOL_SIZE`
- **Day 349** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Bộ Nhớ Ngoài Heap V8 Với `Buffer`: Bể Cấp Phát 8KB, `alloc` vs `allocUnsafe` & Xử Lý Gói Byte Zero-Copy
- **Day 350** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `stream/promises` `pipeline()`, Đọc/Ghi Tệp Nhiều GB Theo Luồng & Kiểm Soát Áp Lực Ngược
- **Day 351** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Khai Thác Mô-đun Tích Hợp Mới Trong `Node.js 24`: Cơ Sở Dữ Liệu Nhúng `node:sqlite`, `fs.glob` & `URLPattern`
- **Day 352** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cô Lập Quyền Truy Cập Hệ Thống Trên `Node.js 24` Với `Permission Model` (`--permission`) & Chặn Tiến Trình Con Lạ
- **Day 353** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Đa Nhân Trên Node: Bể Luồng Tính Toán `worker_threads` Đối Chiếu Nhân Bản Tiến Trình `node:cluster`
- **Day 354** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truyền Ngữ Cảnh Xuyên Suốt Với `AsyncLocalStorage` (`AsyncContextFrame`) & Quy Trình Tắt Máy Êm Ái (`Graceful Shutdown`)
### Unit: Native Addon bằng Rust `napi-rs`, Thực chiến Bun 1.2+ & Deno 2 chuẩn WinterTC, và Chẩn đoán CPU Flamegraph trên máy chủ (7 ngày · chiến lược `component`)
- **Day 355** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Viết Native Addon Bằng `Rust` Với `napi-rs`: Chia Sẻ `TypedArray` Zero-Copy & Tự Động Sinh Tệp Kiểu `.d.ts`
- **Day 356** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Bun 1.2+` (Phần 1): Máy Chủ `Bun.serve` Thông Lượng Cao, WebSocket Tích Hợp & Trình Khách SQL Gốc `Bun.sql`
- **Day 357** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Bun 1.2+` (Phần 2): Đóng Gói Toàn Bộ Backend Thành 1 Tệp Thực Thi Độc Lập (`bun build --compile`) & Nhúng Tài Nguyên
- **Day 358** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Chiến Trên `Deno 2`: Tương Thích Gói `npm`, Bảo Mật Quyền Hạn Chi Tiết, Kho `Deno.kv` & Tác Vụ Định Kỳ `Deno.cron`
- **Day 359** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Liên Hiệp `WinterTC`: Thiết Kế Tầng HTTP Dựa Trên Chuẩn Web `Request`/`Response` Chạy Nguyên Bản Trên Cả 4 Runtime
- **Day 360** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Nút Thắt Máy Chủ Thực Tế: Đọc `CPU Flamegraph` (`--cpu-prof`), Bẫy `JSON.stringify` Lớn & Rò Rỉ Ngữ Cảnh
- **Day 361** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `libuv`, `Streams`, `AsyncLocalStorage`, `napi-rs` & Đa Runtime `Bun`/`Deno 2`

## Chương 26: Chương 26: Lập Trình Mạng Tầng Thấp (`TCP`/`UDP`, `TLS`/`mTLS`, `HTTP/2` & `HTTP/3 QUIC`), `Protobuf` & Tự Viết `API Gateway` (Day 362–371 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu giao tiếp mạng từ cấp gói tin socket nhị phân tới cổng cân bằng tải, ngắt mạch và bảo vệ chống quá tải hệ thống.
### Unit: Đóng khung luồng TCP, Gói tin UDP, Chứng chỉ hai chiều mTLS, HTTP/2-3, Protobuf & Cổng API Gateway tự phục hồi (10 ngày · chiến lược `component`)
- **Day 362** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Socket Thô Với `node:net` (`TCP`): Giải Quyết Dính/Mảnh Gói Tin Bằng Khung Độ Dài & Ghép Kênh Yêu Cầu
- **Day 363** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Thức Hướng Gói Với `node:dgram` (`UDP`): Độ Trễ Tối Thiểu, Đánh Số Thứ Tự Gói & Khám Phá Dịch Vụ Nội Bộ
- **Day 364** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật Kênh Truyền Với `TLS 1.3` & Xác Thực Chứng Chỉ Hai Chiều Liên Dịch Vụ `mTLS` Trên `node:tls`
- **Day 365** [concept · 60p · 🖼️ `diagram_mermaid`]: Đa Luồng Trên Một Kết Nối Với `node:http2` & Kiến Trúc `HTTP/3 QUIC` Xóa Bỏ Nghẽn Đầu Hàng Cấp Giao Vận
- **Day 366** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tuần Tự Hóa Nhị Phân Với `Protobuf` Đối Chiếu `MessagePack` & Quy Tắc Tiến Hóa Lược Đồ Tương Thích Ngược
- **Day 367** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo `Reverse Proxy` & Cân Bằng Tải: Kiểm Tra Sức Khỏe Chủ Động, Bể `Keep-Alive` & Chuyển Tiếp `WebSocket`
- **Day 368** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảo Vệ Hệ Thống Chống Sập Dây Chuyền (Phần 1): Máy Ngắt Mạch 3 Trạng Thái `Circuit Breaker` & Vách Ngăn Cô Lập `Bulkhead`
- **Day 369** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảo Vệ Hệ Thống (Phần 2): Thuật Toán Giới Hạn Tốc Độ `Token Bucket` / `Sliding Window` & Xả Tải Ưu Tiên `Load Shedding`
- **Day 370** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Mạng Sản Xuất: Cạn Kiệt Cổng Do Thiếu `Keep-Alive`, Quên Đặt 3 Tầng `Timeout` Trên `undici` & Nghẽn DNS
- **Day 371** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Giao Thức `TCP` Đóng Khung, `mTLS`, `Protobuf` & Cổng `API Gateway` Chịu Lỗi

## Chương 27: Chương 27: Web Frameworks (`Express 5`, `Fastify`, `Hono`, `NestJS` Chuyên Sâu) & Đa Giao Thức API (`REST OpenAPI`, `GraphQL`, `tRPC`, `gRPC`, `WebSocket`) (Day 372–390 · Độ khó 2/5)
> **Mục tiêu:** Thành thạo cả 4 khung máy chủ lớn nhất hệ sinh thái JS/TS và thiết kế hệ thống giao tiếp đa giao thức nhất quán, an toàn kiểu.
### Unit: Express 5 chuẩn hóa, Fastify Schema JIT, Hono đa môi trường Edge & Kiến trúc doanh nghiệp chuyên sâu với NestJS (9 ngày · chiến lược `component`)
- **Day 372** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Express 5` (Phần 1): Chuỗi Middleware Bất Đồng Bộ Tự Bắt Lỗi, Xác Thực Đầu Vào & Phân Tầng Sạch
- **Day 373** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Express 5` (Phần 2): Chuẩn Hóa Phản Hồi Lỗi `RFC 9457 Problem Details` & Xử Lý Tải Lên Luồng `multipart`
- **Day 374** [concept · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Thông Lượng Với `Fastify` (Phần 1): Đồ Thị Cô Lập Phạm Vi Plugin & Chuỗi Sự Kiện Vòng Đời Yêu Cầu
- **Day 375** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Thông Lượng Với `Fastify` (Phần 2): Tuần Tự Hóa JSON Tốc Độ Biên Dịch JIT & Tự Sinh Đặc Tả `OpenAPI 3.1`
- **Day 376** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Hono` Framework Siêu Nhẹ Chạy Mọi Nơi: Middleware Ngữ Cảnh Có Kiểu & Chia Sẻ Kiểu Trình Khách `Hono RPC`
- **Day 377** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `NestJS` Chuyên Sâu (Phần 1): Đồ Thị `Dynamic Modules`, Vòng Đời `IoC Container` & Phạm Vi Tiêm Phụ Thuộc
- **Day 378** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `NestJS` Chuyên Sâu (Phần 2): Chuỗi `Guards`, `Pipes`, `Exception Filters` & Custom Decorators Rõ Nghĩa
- **Day 379** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `NestJS` Chuyên Sâu (Phần 3): Biến Đổi Dòng Với `Interceptors`, Tích Hợp Sự Kiện & Kiểm Thử `TestingModule`
- **Day 380** [concept · 60p · 🖼️ `diagram_mermaid`]: Nghệ Thuật Thiết Kế `RESTful API` Cấp Nền Tảng: Tiến Hóa Phiên Bản, Lọc An Toàn & Chống Ghi Đè Mù Bằng `ETag`
### Unit: GraphQL Code-First + DataLoader + Federation, tRPC v11, ConnectRPC/gRPC & Cụm WebSocket/SSE quy mô lớn (10 ngày · chiến lược `component`)
- **Day 381** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `GraphQL` Code-First Với `Pothos`: Lược Đồ An Toàn Kiểu Sâu, Phân Trang Chuẩn `Relay` & Bảo Vệ Độ Phức Tạp Truy Vấn
- **Day 382** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Diệt Tận Gốc Bẫy Truy Vấn `N+1` Trong `GraphQL` Bằng Bộ Gom Lô Theo Nhịp Vòng Lặp `DataLoader` & Đệm Theo Yêu Cầu
- **Day 383** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Liên Hợp Đồ Thị Đa Đội Ngũ Với `GraphQL Federation`: Tách `Subgraphs` Độc Lập (`@key`) & Điều Phối Tại Router
- **Day 384** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `tRPC v11` Đồng Bộ Kiểu Đầu-Cuối 0-Codegen: Context Middleware, Streaming Queries & `SSE` Subscriptions
- **Day 385** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Liên Dịch Vụ Với `ConnectRPC` & `gRPC` (Phần 1): Hợp Đồng `.proto`, Sinh Mã Kiểu Mạnh & Luồng Hai Chiều
- **Day 386** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Liên Dịch Vụ (Phần 2): Lan Truyền Hạn Chót Thời Gian `Deadline` Xuyên Chuỗi Gọi & Đánh Chặn Thử Lại An Toàn
- **Day 387** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Máy Chủ `WebSocket` Mở Rộng Ngang: Quản Lý Phòng Trực Tuyến & Đồng Bộ Bản Tin Giữa Nhiều Nút Qua `Redis Pub/Sub`
- **Day 388** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đẩy Sự Kiện Một Chiều Tin Cậy Với `Server-Sent Events (SSE)` & Cơ Chế Phát Bù Khi Mất Sóng Qua `Last-Event-ID`
- **Day 389** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Tầng API & WebSocket: Kết Nối Ma (`Zombie Sockets`), Tràn RAM Do Khách Đọc Chậm & Lộ Trường CSDL Qua DTO
- **Day 390** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `Fastify`/`Hono`/`NestJS` & Hệ Giao Thức `OpenAPI`/`GraphQL`/`tRPC`/`ConnectRPC`

## Chương 28: Chương 28: Kỹ Nghệ Cơ Sở Dữ Liệu Đa Mô Hình (`PostgreSQL`, `Drizzle`/`Prisma`, `MySQL`, `MongoDB`, `Redis`, `ClickHouse`, `Meilisearch`, `S3` & `Supabase`) (Day 391–413 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ dàn trải toàn diện tầng lưu trữ: từ SQL quan hệ, ORM, tài liệu, bộ đệm nguyên tử tới kho phân tích cột, máy tìm kiếm và lưu trữ đám mây.
### Unit: Thiết kế lược đồ quan hệ, Truy vấn SQL nâng cao, PostgreSQL chuyên sâu (Chỉ mục, MVCC, Phân vùng), MySQL InnoDB & Drizzle/Prisma (11 ngày · chiến lược `component`)
- **Day 391** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Lược Đồ Quan Hệ Thực Chiến: Chuẩn Hóa `3NF`, Khóa `UUIDv7` Có Thứ Tự Thời Gian & Ràng Buộc Toàn Vẹn
- **Day 392** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truy Vấn SQL Phân Tích Cho Kỹ Sư Backend: Biểu Thức Bảng Chung `CTE` Đệ Quy & Hàm Cửa Sổ (`Window Functions`)
- **Day 393** [concept · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 1): Chiến Lược Chỉ Mục `B-Tree` Ghép, Chỉ Mục Một Phần (`Partial`) & Chỉ Mục Bao Phủ
- **Day 394** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 2): Đánh Chỉ Mục `GIN` Cho Dữ Liệu Bán Cấu Trúc `JSONB` & Đọc Phẫu Thuật `EXPLAIN ANALYZE`
- **Day 395** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 3): Phân Trang Con Trỏ Kép (`Keyset Pagination`) Giữ Tốc Độ 1.5ms Ở Trang Thứ 50.000
- **Day 396** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 4): Cơ Chế Đa Phiên Bản `MVCC`, Mức Cô Lập Giao Dịch & Khóa Hàng `SKIP LOCKED`
- **Day 397** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 5): Chia Phân Vùng Bảng Tỷ Dòng Theo Thời Gian (`Partitioning`) & Quản Lý Bể `PgBouncer`
- **Day 398** [concept · 60p · 🖼️ `diagram_mermaid`]: Thực Chiến `MySQL 8` (Phần 1): Kiến Trúc Lưu Trữ `InnoDB` `Clustered Index` Khác Gì Với Heap Của PostgreSQL
- **Day 399** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Chiến `MySQL 8` (Phần 2): Cơ Chế Khóa Khoảng `Gap Locks` Ở Mức `REPEATABLE READ` & Tối Ưu Bể Kết Nối `mysql2`
- **Day 400** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Drizzle ORM` (Truy Vấn Kiểu Mạnh Sát SQL, Prepared Statements) & Đối Chiếu Kiến Trúc Với `Prisma`
- **Day 401** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quy Trình Nâng Cấp Lược Đồ Không Gián Đoạn (`Expand–Contract Zero-Downtime Migration`) & Kiểm Tra Khóa Bảng
### Unit: MongoDB, Cấu trúc & Lua trong Redis, Kho phân tích ClickHouse/Timescale, Meilisearch tiếng Việt, S3 Multipart & Supabase (12 ngày · chiến lược `component`)
- **Day 402** [concept · 60p · 🖼️ `diagram_mermaid`]: `MongoDB` Thực Chiến (Phần 1): Mẫu Thiết Kế Lược Đồ (`Bucket`, `Outlier`), Kiểm Duyệt JSON Schema & Giao Dịch Đa Tài Liệu
- **Day 403** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `MongoDB` Thực Chiến (Phần 2): Đường Ống Tổng Hợp `Aggregation Pipeline` & Tối Ưu Chỉ Mục Ghép Theo Luật `ESR`
- **Day 404** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Redis` Nền Tảng Đến Thực Chiến: Bảng Xếp Hạng `Sorted Set`, Bộ Đếm `HyperLogLog` & Nhóm Tiêu Thụ `Redis Streams`
- **Day 405** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Redis` Chuyên Sâu: Kịch Bản `Lua` Nguyên Tử, Chống Giẫm Đạp Bộ Đệm (`Singleflight`) & Khóa Phân Tán `Fencing Token`
- **Day 406** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kho Phân Tích Dạng Cột `ClickHouse`: Bảng Nén `MergeTree`, Khung Tổng Hợp Sẵn `Materialized Views` & Truy Vấn Triệu Sự Kiện Dưới 50ms
- **Day 407** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cơ Sở Dữ Liệu Chuỗi Thời Gian Trên Nền Postgres Với `TimescaleDB`: Bảng Tự Phân Đoạn `Hypertables`, Nén Tự Động & Chính Sách Lưu Giữ
- **Day 408** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Tìm Kiếm Toàn Văn Chịu Lỗi Chính Tả Tiếng Việt Với `Meilisearch` (Phần 1): Chuẩn Hóa Từ Đồng Nghĩa & Độ Ưu Tiên Xếp Hạng
- **Day 409** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Tìm Kiếm Toàn Văn (Phần 2): Bộ Lọc Phân Diện Đa Chiều (`Faceted Search`), Đếm Số Lượng Nhóm & Đối Chiếu `Typesense`
- **Day 410** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lưu Trữ Đối Tượng Đám Mây `AWS S3` / `Cloudflare R2`: Tải Thẳng Đa Mảnh `Presigned Multipart` & Kiểm Tra Chữ Ký Byte Tệp
- **Day 411** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phát Triển Nhanh Với `Supabase`: Kết Hợp `PostgREST`, Chính Sách Bảo Mật Hàng `RLS` & Kênh Đồng Bộ `Realtime`
- **Day 412** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Sự Cố Cơ Sở Dữ Liệu Thực Tế: Cạn Bể Kết Nối Serverless, Giao Dịch Treo `idle in transaction` & Chẩn Đoán `Deadlock`
- **Day 413** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng `PostgreSQL`/`Drizzle`, `MongoDB`, `Redis`, `ClickHouse`, `Meilisearch` & `S3`

## Chương 29: Chương 29: Mật Mã Ứng Dụng `Web Crypto` (`E2EE`), Định Danh Hiện Đại (`Passkeys`, `OAuth 2.1`/`OIDC`, `Better Auth`) & Phòng Thủ `OWASP` (Day 414–426 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng lá chắn bảo mật chủ động từ băm mật khẩu, mật mã đầu-cuối tới xác thực không mật khẩu và phòng chống triệt để lỗ hổng JS/Node.
### Unit: Băm mật khẩu Argon2id, Mật mã đầu-cuối E2EE, Phiên đăng nhập an toàn, OAuth 2.1 PKCE, Passkeys WebAuthn & Better Auth (7 ngày · chiến lược `component`)
- **Day 414** [concept · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học Nền Tảng Cho Backend: Băm Mật Khẩu Chống GPU Với `Argon2id`, Muối Ngẫu Nhiên & Ký Xác Thực `HMAC`
- **Day 415** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mã Hóa Đầu-Cuối `E2EE` (Phần 1): Mã Hóa Đối Xứng Xác Thực `AES-256-GCM` & Mô Hình Bọc Khóa Hai Tầng `Envelope Encryption`
- **Day 416** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mã Hóa Đầu-Cuối `E2EE` (Phần 2): Trao Đổi Khóa Đường Cong Elliptic `ECDH` Để Chia Sẻ Tài Liệu Mật Giữa Nhiều Thành Viên
- **Day 417** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phiên Đăng Nhập `HttpOnly Session` vs `JWT` & Phát Hiện Đánh Cắp Qua Xoay Vòng Họ Phiên (`Refresh Token Rotation`)
- **Day 418** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Ủy Quyền `OAuth 2.1` Bắt Buộc `PKCE` & Xác Minh Danh Tính Liên Hợp `OpenID Connect` Qua Khóa Xoay Vòng `JWKS`
- **Day 419** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đăng Nhập Không Mật Khẩu Với `Passkeys` (`WebAuthn` / `FIDO2`): Thử Thách Mật Mã, Chữ Ký Khóa Công Khai & Khóa Tên Miền `rpId`
- **Day 420** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Định Danh Toàn Diện Với `Better Auth`: Xác Thực Hai Lớp `TOTP`, Mã Khôi Phục & Quản Lý Thành Viên Đa Tổ Chức
### Unit: Phòng thủ chủ động theo OWASP: Trusted Types CSP, Chống CSRF/CORS sai, SSRF, Prototype Pollution, ReDoS & An toàn chuỗi cung ứng npm (6 ngày · chiến lược `component`)
- **Day 421** [concept · 60p · 🖼️ `diagram_mermaid`]: Lá Chắn Chống Chèn Kịch Bản Trên Trình Duyệt: `Content-Security-Policy` Dùng `nonce` Động & Cưỡng Chế `Trusted Types`
- **Day 422** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phòng Chống Giả Mạo Yêu Cầu Chéo Trang `CSRF` (`Fetch Metadata` `Sec-Fetch-Site`) & Gỡ Lỗi Cấu Hình Sai `CORS`
- **Day 423** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ Đặc Thù Runtime JS/Node (Phần 1): Chặn `Prototype Pollution` Khi Trộn Đối Tượng & Ngăn Đơ Luồng Do `ReDoS`
- **Day 424** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ Đặc Thù Runtime JS/Node (Phần 2): Xây Dựng Tường Lửa Chống `SSRF` Kiểm Tra Địa Chỉ IP Sau Bước Phân Giải DNS
- **Day 425** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật Chuỗi Cung Ứng Gói `npm` & Quản Trị Bí Mật: Khóa `lockfile`, Chặn `postinstall` Lạ & Xoay Vòng Khóa Không Gián Đoạn
- **Day 426** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Két `E2EE`, `Passkeys`/`Better Auth` & Toàn Bộ Lá Chắn Phòng Thủ Chủ Động `OWASP`

## Chương 30: Chương 30: `Headless CMS` (`Payload`), Động Cơ Thương Mại Điện Tử (`E-Commerce`), Thông Báo Đa Kênh & Kỹ Nghệ `FinTech` / `VietQR` (Day 427–440 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ trọn vẹn các bài toán nghiệp vụ cốt lõi của doanh nghiệp: quản trị nội dung, giỏ hàng/tồn kho/khuyến mãi, email giao dịch và thanh toán sổ cái kép.
### Unit: Kiến trúc Headless CMS Payload 3 / Strapi 5, Động cơ E-Commerce (SKU, Tồn kho, Khuyến mãi, Đơn hàng) & Đường ống Email/Push (7 ngày · chiến lược `component`)
- **Day 427** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Headless CMS` Với `Payload CMS 3` (Phần 1): Khai Báo Lược Đồ Bằng TypeScript, Dựng Trang Theo Khối & Đa Ngôn Ngữ
- **Day 428** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Headless CMS` (Phần 2): Quy Trình Nháp – Duyệt Xuất Bản, Xem Thử Trực Tiếp & Phân Quyền Tới Từng Trường Dữ Liệu
- **Day 429** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Động Cơ `E-Commerce` (Phần 1): Mô Hình Sản Phẩm Đa Biến Thể `SKU`, Bảng Giá Đa Tiền Tệ & Hợp Nhất Giỏ Hàng Khách–Thành Viên
- **Day 430** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ `E-Commerce` (Phần 2): Giữ Chỗ Tồn Kho Có Thời Hạn Chống Bán Lố (`Overselling`) Trong Đợt Mở Bán Cao Điểm
- **Day 431** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ `E-Commerce` (Phần 3): Bộ Máy Tính Khuyến Mãi Chồng Tầng & Máy Trạng Thái Đơn Hàng / Đổi Trả Một Phần (Chuẩn TT200 Năm 2026)
- **Day 432** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đường Ống Thư Giao Dịch Tin Cậy: Thiết Kế Mẫu Bằng `React Email`, Chuẩn Xác Thực Tên Miền `SPF`/`DKIM`/`DMARC` & Xử Lý Thư Dội
- **Day 433** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trung Tâm Thông Báo Đa Kênh (In-App, Email, SMS, Push): Khử Trùng Sự Kiện, Gom Tóm Tắt & Chuyển Dự Phòng Nhà Cung Cấp
### Unit: Toán tiền tệ BigInt, Sổ cái kế toán kép bất biến, Idempotency Key, Tự viết bộ sinh EMVCo VietQR & Đối soát Stripe (7 ngày · chiến lược `component`)
- **Day 434** [concept · 60p · 🖼️ `diagram_mermaid`]: Biểu Diễn Tiền Tệ An Toàn Trong JS/TS: Đơn Vị Nhỏ Nhất `BigInt`, Làm Tròn Ngân Hàng & Chia Phần Dư Không Mất Xu Lẻ (Chuẩn TT200 Năm 2026)
- **Day 435** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Sổ Cái Kép Bất Biến (`Double-Entry Ledger` Chuẩn IFRS / TT200 Năm 2026), Chống Khóa Chéo & `Idempotency-Key`
- **Day 436** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Bộ Sinh Mã Thanh Toán `EMVCo` / `VietQR` Liên Ngân Hàng Năm 2026: Cấu Trúc `TLV` & Kiểm Tra Mã Dư Vòng `CRC-16`
- **Day 437** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Chu Kỳ Thuê Bao Với `Stripe`: Nâng/Hạ Gói Tính Tiền Tỷ Lệ Ngày & Xác Minh Chữ Ký Webhook Chống Giả Mạo
- **Day 438** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Đối Soát Sao Kê Thanh Toán Tự Động Cuối Ngày & Phát Hiện Chênh Lệch Ba Bên (Chuẩn Kế Toán TT200 Năm 2026)
- **Day 439** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong Thanh Toán: Lệch Giờ Chốt Sổ Cuối Ngày (`Cut-Off Time`), Hoàn Tiền Vượt Gốc & Đua Trạng Thái Webhook
- **Day 440** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `Headless CMS`, Động Cơ `E-Commerce`, Sổ Cái Kép `BigInt` & Thanh Toán `VietQR`/`Stripe`

## Chương 31: Chương 31: Kiến Trúc `Multi-Tenant SaaS` (`PostgreSQL RLS`, `ReBAC` Zanzibar, Audit Chain) & Điều Phối Quy Trình Bền Vững Với `Temporal.io` (Day 441–448 · Độ khó 2/5)
> **Mục tiêu:** Thiết kế nền tảng phần mềm B2B phục vụ hàng vạn tổ chức cô lập an toàn và thực thi các quy trình kéo dài nhiều tuần không bao giờ mất trạng thái.
### Unit: Cô lập đa thuê bao RLS, Phân quyền RBAC/ABAC/ReBAC, Nhật ký nối băm, Temporal.io TypeScript SDK chuyên sâu & Usage Metering (8 ngày · chiến lược `component`)
- **Day 441** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Đa Thuê Bao (`Multi-Tenancy`), Định Tuyến Tên Miền Phụ & Khóa Tự Động Bằng `PostgreSQL Row-Level Security`
- **Day 442** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Quyền Theo Thuộc Tính Nghiệp Vụ Với `CASL` (`ABAC`) Dùng Chung Một Bộ Quy Tắc Giữa Backend Và Giao Diện Frontend
- **Day 443** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Quyền Theo Quan Hệ Đồ Thị `ReBAC` (`Zanzibar` / `OpenFGA`) & Sổ Nhật Ký Kiểm Toán Nối Chuỗi Băm Chống Chỉnh Sửa
- **Day 444** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Quy Trình Bền Vững Với `Temporal.io` (Phần 1): Cơ Chế Phát Lại Lịch Sử Tất Định & Tách Biệt `Activities`
- **Day 445** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Quy Trình Bền Vững Với `Temporal.io` (Phần 2): Tín Hiệu `Signals`, Bộ Hẹn Giờ Nhiều Tháng & Chuỗi Hoàn Tác `Saga`
- **Day 446** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đo Đếm Cước Tiêu Thụ Thời Gian Thực (`Usage-Based Metering`): Gom Lô Triệu Sự Kiện & Khóa Hạn Mức Gói Cước Tức Thì
- **Day 447** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Vòng Đời Dữ Liệu Tổ Chức: Xuất Toàn Bộ Kho Thuê Bao Dạng Luồng Nén & Quy Trình Xóa Sạch Đa Tầng Hợp Chuẩn
- **Day 448** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 7: Kiểm Chứng Cô Lập `Multi-Tenant RLS`, Phân Quyền `ReBAC`, `Temporal.io` & Đo Cước `Usage Metering`

## Chương 32: Chương 32: Hệ Phân Tán (`BullMQ`, `Kafka`, `Outbox`/`Saga`), `OpenTelemetry`, Vận Hành `Linux`/`Nginx`/`Docker`/`K8s`, `Cloudflare Edge` & Hạ Tầng `IaC` (`SST v3`) (Day 449–470 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ vận hành sản xuất thực thụ: từ hàng đợi sự kiện, truy vết phân tán, máy chủ Linux/Nginx/K8s tới khai báo hạ tầng đám mây bằng chính TypeScript.
### Unit: Hàng đợi BullMQ, Luồng sự kiện Kafka, Mẫu Transactional Outbox / Saga & Quan sát toàn diện Pino + OpenTelemetry + SLO (7 ngày · chiến lược `component`)
- **Day 449** [concept · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Tác Vụ Nền Với `BullMQ` (Phần 1): Hàng Đợi Ưu Tiên, Điều Tiết Tốc Độ Gọi API Ngoài & Chiến Lược Thử Lại
- **Day 450** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Tác Vụ Nền Với `BullMQ` (Phần 2): Cây Phụ Thuộc Cha–Con `FlowProducer` & Bảng Khôi Phục Hàng Đợi Thư Chết `DLQ`
- **Day 451** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Dòng Sự Kiện Với `Apache Kafka`: Khóa Phân Vùng Giữ Đúng Thứ Tự, Nhóm Tiêu Thụ & Xử Lý Lũy Đẳng
- **Day 452** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mẫu `Transactional Outbox`: Triệt Tiêu Lỗi Ghi Kép Giữa CSDL Quan Hệ Và Hệ Thống Hàng Đợi Sự Kiện Phân Tán
- **Day 453** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Giao Dịch Phân Tán Xuyên Nhiều Vi Dịch Vụ Với Mẫu `Saga` & Thiết Kế Các Bút Toán Hoàn Tác Lũy Đẳng (Chuẩn TT200 Năm 2026)
- **Day 454** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nhật Ký Cấu Trúc Hiệu Năng Cao Với `Pino`: Chuẩn Hóa Trường JSON, Tự Động Che Dữ Liệu Nhạy Cảm `PII` & Gắn Mã Yêu Cầu
- **Day 455** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Truy Vết Phân Tán Với `OpenTelemetry` & Quản Trị Độ Tin Cậy Dịch Vụ Theo Chỉ Số `SLI` / Ngân Sách Lỗi `SLO`
### Unit: Vận hành Linux/PM2/Nginx, Docker Multi-Stage, Kubernetes Rolling Deploy, Cloudflare Durable Objects, Hạ tầng `SST v3` IaC & Gỡ bão sự cố (12 ngày · chiến lược `component`)
- **Day 456** [concept · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Máy Chủ `Linux` Cho Kỹ Sư JS: Quản Lý Dịch Vụ Tự Khởi Động Lại Với `systemd` / `PM2`, Giới Hạn `ulimit` & Xoay Nhật Ký
- **Day 457** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình `Nginx` Làm Cổng Đón Lưu Lượng Sản Xuất: Bể Kết Nối Upstream, Chuyển Tiếp `WebSocket` & Giới Hạn Tốc Độ Theo IP
- **Day 458** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Máy Chủ Web Hiện Đại Với `Caddy`: Tự Động Cấp/Gia Hạn Chứng Chỉ `HTTPS`, Nén `Brotli` & Bật Sẵn `HTTP/3`
- **Day 459** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói `Docker` Multi-Stage Tối Giản Dưới 120MB Cho Node/Bun: Chạy Quyền `Non-Root`, Tối Ưu Lớp Đệm & Xử Lý Tín Hiệu `PID 1`
- **Day 460** [concept · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Cụm `Kubernetes` Cho Dịch Vụ JS/TS: Phân Biệt `Readiness` vs `Liveness Probes`, Giới Hạn Tài Nguyên & Tự Co Giãn `HPA`
- **Day 461** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Đường Ống `GitHub Actions` CI/CD Toàn Diện: Kiểm Tra Song Song, Quét Bảo Mật, Đẩy Ảnh Container & Phát Hành `Canary`
- **Day 462** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điện Toán Biên Toàn Cầu Với `Cloudflare Workers`: Ràng Buộc Runtime V8 Isolates, CSDL Biên `D1`, Bộ Đệm `KV` & Hàng Đợi `Queues`
- **Day 463** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phối Hợp Trạng Thái Mạnh Tại Biên Mạng Với `Cloudflare Durable Objects` & WebSockets Ngủ Đông Tiết Kiệm Chi Phí
- **Day 464** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hạ Tầng Dưới Dạng Mã Bằng TypeScript (Phần 1): Khai Báo CSDL, Kho Tệp, Hàng Đợi & Liên Kết Kiểu Tự Động Với `SST v3`
- **Day 465** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hạ Tầng Dưới Dạng Mã (Phần 2): Dựng Môi Trường Xem Trước Cô Lập Theo Từng Nhánh PR & Quản Lý Trạng Thái An Toàn Với `Pulumi`
- **Day 466** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Thảm Họa Hệ Phân Tán: Bão Thử Lại Cộng Hưởng (`Retry Storm`), Bản Tin Độc (`Poison Pill`) & Lệch Đồng Hồ Máy Chủ
- **Day 467** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 8: Kiểm Chứng `BullMQ`/`Kafka`/`Outbox`, `OpenTelemetry`, `Nginx`/`K8s`, `Durable Objects` & `SST v3`
### Unit: Đồ án Tổng kết Khóa 4: Xây dựng Nền tảng Thương mại, Sổ cái Thanh toán & Quản trị Đa Tổ chức (`PayLedger & Commerce Cloud`) (3 ngày · chiến lược `component`)
- **Day 468** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Phần 1): Hạt Nhân Đa Tổ Chức `PostgreSQL RLS` + `Drizzle`, Định Danh `Passkeys`/`Better Auth`, Phân Quyền `ReBAC` & Két Khóa `E2EE`
- **Day 469** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Phần 2): Giữ Chỗ Tồn Kho Nguyên Tử `Redis Lua`, Sổ Cái Kép `BigInt` (Chuẩn IFRS/TT200 2026), Thanh Toán `VietQR`/`Stripe` & Quy Trình `Temporal.io`
- **Day 470** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Phần 3): Cổng `API Gateway` Ngắt Mạch, `Transactional Outbox` + `BullMQ` Thông Báo Đa Kênh, Truy Vết `OpenTelemetry` & Đóng Gói `Docker`/`SST`

## Chương 33: Chương 33: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể (Day 471–479 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng nền tảng vẽ 2D tốc độ cao từng bước vững chắc trên trình duyệt trước khi bước lên bảng trắng cộng tác, biểu đồ triệu điểm và dựng phim.
### Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` (9 ngày · chiến lược `component`)
- **Day 471** [concept · 60p · 🖼️ `diagram_mermaid`]: Khởi Tạo `CanvasRenderingContext2D` Sắc Nét Trên Màn Hình `devicePixelRatio` Cao & Hệ Tọa Độ Vật Lý vs CSS
- **Day 472** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hình Học Đường Dẫn Trên Canvas: Đối Tượng Tái Sử Dụng `Path2D`, Cung Tròn & Đường Cong Mượt `Cubic Bézier`
- **Day 473** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đo Đạc Chữ Đa Dòng Với `measureText`, Dải Chuyển Màu `Gradient`, Đổ Bóng & Xuất Ảnh Nén Tốc Độ Cao `toBlob`
- **Day 474** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ngăn Xếp Trạng Thái & Ma Trận Biến Đổi 2D (`setTransform`): Xây Dựng Camera Kéo–Thu Phóng (`Pan & Zoom`) Neo Theo Con Trỏ
- **Day 475** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chế Độ Hòa Trộn Lớp Ảnh `globalCompositeOperation`: Tạo Cọ Tẩy Xóa Mềm, Đèn Chiếu Điểm & Mặt Nạ Cắt Hình Học
- **Day 476** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thao Tác Trực Tiếp Mảng Điểm Ảnh `ImageData` (`Uint8ClampedArray`): Biểu Đồ Sáng Tối `Histogram`, Tẩy Nền & Bộ Lọc Chập
- **Day 477** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Tra Chạm Vật Thể 2D: So Sánh `isPointInPath`, Khung Bao Hình Học & Bảng Màu Ẩn (`Color Picking Buffer`)
- **Day 478** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tách Luồng Vẽ Nặng Sang Worker Với `OffscreenCanvas`, Đệm Tĩnh `ImageBitmap` & Gỡ Bẫy Tụt Khung Hình
- **Day 479** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tọa Độ `HiDPI`, Camera `Pan-Zoom`, `ImageData` & `OffscreenCanvas`

## Chương 34: Chương 34: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` (Day 480–489 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ dàn trải từng tầng của công nghệ gọi hình/thoại độ trễ mili-giây, truyền tệp ngang hàng nhiều gigabyte và hội nghị đa điểm.
### Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast (10 ngày · chiến lược `component`)
- **Day 480** [concept · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Thiết Bị Nghe Nhìn Với `MediaDevices` (Phần 1): Ràng Buộc Độ Phân Giải Camera, Lọc Tiếng Vang & Đo Mức Âm Lượng
- **Day 481** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Thiết Bị (Phần 2): Chia Sẻ Cửa Sổ Thuyết Trình `getDisplayMedia` & Đổi Nóng Nguồn Phát Qua `replaceTrack`
- **Day 482** [concept · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Báo Hiệu `SDP` (`Offer` / `Answer`) & Mẫu Thiết Kế `Perfect Negotiation` Chống Xung Đột Hai Đầu
- **Day 483** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xuyên Tường Lửa Mạng Thực Tế Với `ICE`: Thu Thập Ứng Viên `STUN`, Chuyển Tiếp Qua `TURN` TLS 443 & Tự Nối Lại `restartIce`
- **Day 484** [concept · 60p · 🖼️ `diagram_mermaid`]: Kênh Truyền Dữ Liệu Ngang Hàng `RTCDataChannel` (Phần 1): Chế Độ Tin Cậy Có Thứ Tự Đối Chiếu Chế Độ Không Chờ Phát Lại Độ Trễ Thấp
- **Day 485** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kênh Truyền `RTCDataChannel` (Phần 2): Bắn Tệp Nhiều GB Trực Tiếp Giữa Hai Trình Duyệt Có Điều Tiết Bộ Đệm `bufferedamountlow`
- **Day 486** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phòng Họp Đa Điểm Với Máy Chủ `SFU` (`mediasoup` / `LiveKit` Phần 1): Quản Lý Luồng Đăng Xuất/Theo Dõi Giữa 50 Người
- **Day 487** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phòng Họp Đa Điểm `SFU` (Phần 2): Phát Đa Tầng Chất Lượng `Simulcast`, Chỉ Báo Người Đang Nói & Tắt Hình Khung Khuất Màn Hình
- **Day 488** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Chất Lượng Đường Truyền Bằng `getStats()` & Gỡ Bẫy Quên Dừng Luồng Phần Cứng Làm Sáng Đèn Camera
- **Day 489** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Luồng Media, `Perfect Negotiation`, `TURN`, `DataChannel` & Phòng Họp `SFU`

## Chương 35: Chương 35: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` (Day 490–499 · Độ khó 2/5)
> **Mục tiêu:** Giải mã trọn vẹn công nghệ phía sau các nền tảng xem phim trực tuyến triệu người xem, giao diện TV phòng khách và trình biên tập video phần cứng.
### Unit: MediaSource Extensions, Phát thích ứng HLS/LL-HLS, Đo chỉ số QoE, Bản quyền số EME DRM & Điều hướng D-Pad trên Smart TV (4 ngày · chiến lược `component`)
- **Day 490** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `MediaSource Extensions (MSE)`: Quản Lý Vùng Đệm `SourceBuffer` & Thuật Toán Thích Ứng Băng Thông Với `HLS.js`
- **Day 491** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Truyền Phát Độ Trễ Thấp `LL-HLS`, Đồng Bộ Phụ Đề Đa Ngôn Ngữ `WebVTT` & Đo Chỉ Số Trải Nghiệm Thực Tế `QoE`
- **Day 492** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảo Vệ Bản Quyền Số Với `Encrypted Media Extensions (EME)`: Quy Trình Cấp Giấy Phép `Widevine` / `FairPlay` & Xoay Khóa
- **Day 493** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Ứng Dụng `Smart TV` (`Samsung Tizen` / `LG webOS`): Thuật Toán Điều Hướng 4 Chiều `Spatial LRUD` & Tối Ưu Bộ Nhớ TV
### Unit: Giải mã/Mã hóa phần cứng với WebCodecs API, Đóng gói MP4, Biên tập đa rãnh với FFmpeg.wasm & Gỡ bẫy rò rỉ VRAM (6 ngày · chiến lược `component`)
- **Day 494** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebCodecs API` (Phần 1): Giải Mã Khung Hình Phần Cứng Với `VideoDecoder` & Ghép Lớp Đồ Họa Trên Canvas
- **Day 495** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebCodecs API` (Phần 2): Mã Hóa Tăng Tốc Phần Cứng `VideoEncoder` & Đóng Gói Tệp `.mp4` Tốc Độ Gấp 5 Lần Thực Tế
- **Day 496** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyển Đổi Định Dạng & Trích Xuất Sóng Âm Cục Bộ Trong Worker Với `FFmpeg.wasm` Không Chặn Luồng Giao Diện
- **Day 497** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Giao Diện Dòng Thời Gian Đa Rãnh (`Multi-Track Video Timeline`): Kéo Cắt Mép Đoạn, Khóa Khung Hình & Xem Thử Mượt
- **Day 498** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Đa Phương Tiện Trên Web: Quên `VideoFrame.close()` Làm Treo GPU, Chính Sách Chặn `Autoplay` & Lệch Hình–Tiếng
- **Day 499** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Luồng Phát `OTT`/`EME`, Ứng Dụng `Smart TV` & Động Cơ Kết Xuất `WebCodecs`

## Chương 36: Chương 36: Kỹ Nghệ Âm Thanh Số Với `Web Audio API` — Đồ Thị Âm Thanh, Tổng Hợp Nhạc, Đồng Hồ Lập Lịch, `AudioWorklet` DSP & Phổ `FFT` (Day 500–505 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ xử lý tín hiệu âm thanh thời gian thực trên luồng ưu tiên cao của trình duyệt.
### Unit: Đồ thị định tuyến âm thanh, Tổng hợp sóng & Đường bao ADSR, Đồng hồ lập lịch không trôi nhịp, `AudioWorklet` DSP & Phổ FFT (6 ngày · chiến lược `component`)
- **Day 500** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Đồ Thị Định Tuyến `AudioContext`: Chuỗi Nút Nguồn – Bộ Lọc – Âm Lượng & Đặt Không Gian Hai Tai `StereoPanner`
- **Day 501** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổng Hợp Âm Thanh Nhạc Cụ Điện Tử: Bộ Dao Động `OscillatorNode`, Đường Bao Cường Độ `ADSR` & Tiếng Vang Phòng `Convolver`
- **Day 502** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Lập Lịch Nhịp Chính Xác Mili-Giây (`Lookahead Scheduler`) Kết Hợp Đồng Hồ Phần Cứng `currentTime`
- **Day 503** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết Bộ Xử Lý Tín Hiệu Riêng Trên Luồng Âm Thanh Ưu Tiên Với `AudioWorkletProcessor`: Cổng Chống Ồn & Giới Hạn Đỉnh
- **Day 504** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Quang Phổ Tần Số `AnalyserNode` (`FFT`) Ở 60fps & Gỡ Bẫy Rò Rỉ Nút Đồ Thị Âm Thanh Gây Rè Tiếng
- **Day 505** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Tổng Hợp Âm Nhạc, Đồng Hồ `Lookahead`, `AudioWorklet` & Quang Phổ `FFT`

## Chương 37: Chương 37: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` (Day 506–516 · Độ khó 2/5)
> **Mục tiêu:** Giải mã kiến trúc kỹ thuật của bộ phần mềm năng suất trực tuyến kiểu Notion, Figma, Google Sheets và công cụ đóng dấu chứng từ doanh nghiệp.
### Unit: Cây tài liệu có lược đồ ProseMirror/TipTap, Cộng tác đa con trỏ, Bảng trắng vô cực R-Tree & Động cơ bảng tính công thức DAG (6 ngày · chiến lược `component`)
- **Day 506** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Soạn Thảo Giàu Cấu Trúc (`ProseMirror` / `TipTap` Phần 1): Lược Đồ Nút Nghiêm Ngặt & Biến Đổi Bất Biến `Transaction`
- **Day 507** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Soạn Thảo Cộng Tác Đa Con Trỏ (`ProseMirror` + `Yjs` Phần 2): Con Trỏ Trực Tiếp, Bình Luận Neo Đoạn & Hoàn Tác Riêng Từng Người
- **Day 508** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảng Trắng Vô Cực (`Infinite Canvas` Phần 1): Chỉ Mục Không Gian `R-Tree` Cắt Lọc Khung Nhìn & Giữ Mượt 30.000 Vật Thể
- **Day 509** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảng Trắng Vô Cực (Phần 2): Đường Gióng Căn Chỉnh Thông Minh, Dây Nối Tự Bám Cạnh Hộp & Xuất Vùng Chọn Ra Vector
- **Day 510** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chế Tạo Động Cơ Bảng Tính (Phần 1): Bộ Phân Tích Công Thức Ô, Tham Chiếu Tương Đối/Tuyệt Đối (`A1` vs `$A$1`) & Vùng Chọn
- **Day 511** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chế Tạo Động Cơ Bảng Tính (Phần 2): Đồ Thị Phụ Thuộc Ô `DAG`, Tính Lại Tối Tiểu Theo Thứ Tự Topo & Bắt Lỗi Vòng `#CYCLE!`
### Unit: Hiển thị/Đóng dấu tọa độ chính xác trên PDF và Xuất báo cáo Excel (.xlsx) / Word (.docx) giàu định dạng bằng thuần JS/TS (5 ngày · chiến lược `component`)
- **Day 512** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hiển Thị Tài Liệu `PDF` Mượt Mà Với `PDF.js`: Kết Xuất Trang Theo Khung Nhìn, Lớp Quét Chọn Chữ & Tìm Kiếm Tô Sáng
- **Day 513** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Dấu & Ký Duyệt Chuẩn Xác Từng Mili-Mét Với `pdf-lib`: Quy Đổi Pixel Màn Hình Sang Điểm Vector `Points` & Xử Lý Trang Xoay
- **Day 514** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xuất Báo Cáo Quản Trị Ra `Excel` (`.xlsx`) Chuẩn TT200 Năm 2026: Đa Trang Tính, Gộp Ô, Định Dạng Tiền Tệ & Tiến Độ `Gantt`
- **Day 515** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Sinh Hợp Đồng `Word` (`.docx` Năm 2026) Có Bảng Động & Gỡ Bẫy Lỗi Phông Chữ / Tràn RAM Khi Xuất Tệp Lớn
- **Day 516** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Soạn Thảo `ProseMirror`, Bảng Trắng `R-Tree`, Bảng Tính `DAG` & Xuất `PDF`/`Excel`/`Word`

## Chương 38: Chương 38: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone (Day 517–532 · Độ khó 2/5)
> **Mục tiêu:** Biến trình duyệt thành trạm phân tích dữ liệu lớn OLAP triệu dòng và trung tâm bản đồ không gian 3D tăng tốc bằng GPU.
### Unit: Bộ nhớ dạng cột Apache Arrow, Động cơ SQL phân tích DuckDB-WASM trên Parquet & Trực quan hóa tương tác với D3.js và Apache ECharts (7 ngày · chiến lược `component`)
- **Day 517** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Bộ Nhớ Dạng Cột `Apache Arrow` Trong JS: Tiết Kiệm 80% RAM Và Truyền Dữ Liệu Zero-Copy Sang Worker
- **Day 518** [concept · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Phân Tích SQL Phía Khách Với `DuckDB-WASM` (Phần 1): Chạy Hàm Cửa Sổ, Bảng Xoay `PIVOT` & Nối Tập Dữ Liệu Lớn Trong Worker
- **Day 519** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Đám Mây Tiết Kiệm Băng Thông Với `DuckDB-WASM` (Phần 2): Đọc Chọn Lọc Cột Trên Tệp `Parquet` Từ Xa Qua `HTTP Range`
- **Day 520** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ngữ Pháp Đồ Họa Tùy Biến Với `D3.js` (Phần 1): Thang Đo `d3-scale`, Đường Cong Hình Học & Sơ Đồ Dòng Chảy `Sankey`
- **Day 521** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ngữ Pháp Đồ Họa `D3.js` (Phần 2): Mô Phỏng Đồ Thị Mạng Lưới Lực Đẩy–Hút `d3-force` Vẽ Trên Canvas Mượt 10.000 Nút
- **Day 522** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Trực Quan Hóa Chuỗi Thời Gian Lớn Với `Apache ECharts` (Phần 1): Thuật Toán Giảm Mẫu Giữ Đỉnh `LTTB` Cho 500.000 Điểm
- **Day 523** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảng Điều Khiển Tương Tác Với `Apache ECharts` (Phần 2): Quét Chọn Khung `Brush` & Lọc Chéo Đồng Bộ Giữa Nhiều Biểu Đồ
### Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 (9 ngày · chiến lược `component`)
- **Day 524** [concept · 60p · 🖼️ `diagram_mermaid`]: Nền Tảng Địa Không Gian Cho Kỹ Sư JS: Cấu Trúc `GeoJSON`, Hệ Tọa Độ `WGS84` Đối Chiếu Phép Chiếu `Web Mercator`
- **Day 525** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bản Đồ Vector Tự Chủ (Phần 1): Phục Vụ Tệp Lưu Trữ Tĩnh `PMTiles` Trên CDN & Tùy Biến Phong Cách Lớp Đường/Nền Với `MapLibre GL`
- **Day 526** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bản Đồ Vector Tự Chủ (Phần 2): Dựng Khối Tòa Nhà 3D, Địa Hình Đổ Bóng Đồi Núi & Gom Cụm Động Hàng Chục Nghìn Điểm Đánh Dấu
- **Day 527** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Hình Học Không Gian Với `Turf.js`: Khoảng Cách Trắc Địa, Vùng Đệm `Buffer` & Cảnh Báo Khoanh Vùng `Geofencing`
- **Day 528** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kết Xuất Địa Không Gian Triệu Điểm Trên GPU Với `Deck.gl`: Truyền Mảng Nhị Phân Thẳng Vào `HexagonLayer` & `TripsLayer`
- **Day 529** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong `Web GIS`: Đảo Ngược Kinh–Vĩ Độ, Sai Số Khoảng Cách Gần Cực & Rò Rỉ Bộ Nhớ Nguồn Dữ Liệu Bản Đồ
- **Day 530** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Đường Ống `Parquet` → `DuckDB-WASM` → `Apache Arrow` → `ECharts` & Bản Đồ `MapLibre`/`Deck.gl`
- **Day 531** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 5 (Phần 1): Bàn Điều Hành `GeoMedia Command` — Bản Đồ `MapLibre` + `Deck.gl`, Khoanh Vùng Lọc `DuckDB-WASM` & Liên Lạc Nhóm `WebRTC`
- **Day 532** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 5 (Phần 2): Bảng Trắng Tác Nghiệp Cộng Tác `Yjs`, Trích Xuất Đoạn Ghi Hình `WebCodecs` + `AudioWorklet` & Xuất Hồ Sơ `PDF` Đóng Dấu + `Excel`

## Chương 39: Chương 39: Nghệ Thuật Sinh Thủ Tục (`Creative Coding`) & Tự Chế Tạo `2D Game Engine` Từ Con Số 0 (`ECS`, Va Chạm `SAT`, Tìm Đường `A*`) (Day 533–546 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từ toán học vector 2D, nhiễu tự nhiên tới kiến trúc vòng lặp bước cố định, ECS hướng dữ liệu, vật lý va chạm và trí tuệ nhân tạo trong game.
### Unit: Toán vector 2D, Động lực học hạt Steering/Boids, Nhiễu Simplex & Voronoi sinh bản đồ, Vòng lặp Fixed-Timestep & Kiến trúc ECS (6 ngày · chiến lược `component`)
- **Day 533** [concept · 60p · 🖼️ `diagram_mermaid`]: Toán Học `Vector 2D` & Lượng Giác Cho Chuyển Động Tương Tác: Chuẩn Hóa, Tích Vô Hướng (`dot`) & Góc Hướng Nhìn `atan2`
- **Day 534** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Động Lực Học Tự Hành (`Steering Behaviors`) & Mô Phỏng Bầy Đàn Tự Tổ Chức `Boids` Với Lưới Phân Vùng Nhanh
- **Day 535** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Thế Giới Thủ Tục (Phần 1): Bộ Sinh Ngẫu Nhiên Có Hạt Giống `Mulberry32` & Trường Nhiễu Mượt `Simplex Noise` Đa Tầng (`fBm`)
- **Day 536** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Thế Giới Thủ Tục (Phần 2): Phân Vùng Đa Giác `Voronoi`, Cây `L-Systems` & Sinh Bản Đồ Hầm Ngục Luôn Có Đường Đi
- **Day 537** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Vòng Lặp Game Bước Cố Định (`Fixed-Timestep Accumulator`), Nội Suy Khung Hình & Chống `Spiral of Death`
- **Day 538** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Hướng Dữ Liệu `ECS` (`Entity–Component–System`) Lưu Trên Mảng Cột `TypedArray` (`Structure of Arrays`)
### Unit: Phát hiện & giải quyết va chạm AABB/Swept/SAT, Tìm đường A*/Flow Field, Cây hành vi AI & Gỡ bẫy giật khung hình GC (8 ngày · chiến lược `component`)
- **Day 539** [concept · 60p · 🖼️ `diagram_mermaid`]: Va Chạm 2D (Phần 1): Cắt Lọc Thô $O(n)$ Với Lưới Băm Không Gian `Spatial Hash Grid` & Kiểm Tra Giao Cắt Hộp `AABB`
- **Day 540** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Va Chạm 2D (Phần 2): Quét Liên Tục Chống Đạn Xuyên Tường (`Swept AABB`) & Chiếu Tia Tầm Nhìn `Raycast 2D`
- **Day 541** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Va Chạm 2D (Phần 3): Định Lý Trục Tách Rời `SAT` Cho Đa Giác Lồi Xoay & Giải Quyết Xung Lượng Đàn Hồi + Ma Sát
- **Day 542** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tìm Đường Tối Ưu Trong Game (Phần 1): Giải Thuật `A*` Có Trọng Số Địa Hình, Làm Mượt Đường Gấp Khúc & `Jump Point Search`
- **Day 543** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Dẫn Đường Đám Đông (Phần 2): Bản Đồ Trường Vector `Flow Field` Điều Hướng Mượt 5.000 Đơn Vị Cùng Tiến Về Đích
- **Day 544** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Trí Tuệ Nhân Tạo Trong Game Với Cây Hành Vi (`Behavior Trees`) & Bảng Trạng Thái Dùng Chung (`Blackboard`)
- **Day 545** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Giật Khung Hình (`Micro-Stutter`) Trong Game JS: Cấp Phát Vector Tạm Mỗi Nhịp, Lệch `deltaTime` & Kẹt Góc Tường
- **Day 546** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Sinh Bản Đồ Thủ Tục, `ECS` Bước Cố Định, Va Chạm `SAT` & `Behavior Trees`

## Chương 40: Chương 40: Sản Xuất Game 2D Thương Mại Với `PixiJS v8` (WebGL2/WebGPU Batcher), Hoạt Ảnh Xương `Spine` & `Phaser 3` (Day 547–555 · Độ khó 2/5)
> **Mục tiêu:** Đưa trò chơi 2D lên chất lượng phát hành thương mại với kết xuất GPU cực tốc, cảm giác điều khiển nhạy bén và kiến trúc màn chơi chuyên nghiệp.
### Unit: Gộp lệnh vẽ GPU trong PixiJS v8, Hoạt ảnh xương 2D & Shader Filters, Bản đồ Tiled trong Phaser 3, Game Feel & Hệ thống âm thanh/lưu trữ (9 ngày · chiến lược `component`)
- **Day 547** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `PixiJS v8` (Phần 1): Cây Cảnh Phân Cấp, Đóng Gói `Spritesheet Atlas` Giảm Lệnh Vẽ GPU & Hạt `ParticleContainer`
- **Day 548** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `PixiJS v8` (Phần 2): Hoạt Ảnh Xương 2D Với `Spine`, Pha Trộn Chuyển Động & Gắn Vũ Khí Động Theo Khớp
- **Day 549** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `PixiJS v8` (Phần 3): Mặt Nạ Cắt `Masking`, Bộ Lọc Đổ Bóng Tùy Chỉnh & Đổ Bóng Ánh Sáng Đuốc 2D Động
- **Day 550** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Trò Chơi Đa Màn Với `Phaser 3` (Phần 1): Chuỗi Vòng Đời `Scene` (Boot → Preload → Play → HUD) & Quản Lý Bộ Đệm Tài Nguyên
- **Day 551** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Phaser 3` (Phần 2): Bản Đồ Nhiều Lớp `Tiled`, Lưới Va Chạm Địa Hình & Camera Có Vùng Trễ Bám Mượt
- **Day 552** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tinh Chỉnh Cảm Giác Điều Khiển (`Game Feel`): Khoan Dung Mép Vực `Coyote Time`, Đệm Phím Nhảy `Jump Buffering` & Rung Chấn
- **Day 553** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Bể Tái Sử Dụng Đạn `Object Pool` 0-GC & Hệ Thống Âm Thanh Trò Chơi Biến Thiên Cao Độ Chống Mỏi Tai
- **Day 554** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hệ Thống Lưu Tiến Độ Trò Chơi (`Save System`): Di Trú Lược Đồ Qua Các Bản Cập Nhật & Kiểm Tra Toàn Vẹn Tệp Lưu
- **Day 555** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Tối Ưu `PixiJS v8`, Kiến Trúc `Phaser 3`, `Game Feel` & Lưu Trữ Tiến Độ

## Chương 41: Chương 41: Toán Không Gian 3D (`Ma Trận 4x4`, `Quaternion`), Đường Ống `WebGL2` Cấp Thấp & Lập Trình Đổ Bóng `GLSL` Shaders (Day 556–566 · Độ khó 2/5)
> **Mục tiêu:** Hiểu tường tận từ gốc cách tam giác 3D đi qua đường ống đồ họa lên màn hình và tự tay viết các chương trình đổ bóng toán học trên GPU.
### Unit: Chuỗi ma trận MVP, Nội suy góc quay Quaternion, Chọn tia Raycasting, Bộ đệm VAO/FBO trong WebGL2 & Nghệ thuật GLSL Shaders (11 ngày · chiến lược `component`)
- **Day 556** [concept · 60p · 🖼️ `diagram_mermaid`]: Toán Học 3D Thực Chiến (Phần 1): Hệ Tọa Độ Tay Phải, Chuỗi Ma Trận `Model–View–Projection` & Camera Quỹ Đạo
- **Day 557** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Toán Học 3D Thực Chiến (Phần 2): Biểu Diễn Góc Quay Không Khóa Trục Bằng `Quaternion` & Nội Suy Cầu Mượt `SLERP`
- **Day 558** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Toán Học 3D Thực Chiến (Phần 3): Chiếu Ngược Tọa Độ Chuột Thành Tia 3D (`Raycasting`), Giao Cắt Khối & Tay Cầm Kéo `Gizmo`
- **Day 559** [concept · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `WebGL2` Cấp Thấp (Phần 1): Biên Dịch Chương Trình Đổ Bóng, Bố Cục Đỉnh Xen Kẽ & Đối Tượng `VAO`
- **Day 560** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `WebGL2` (Phần 2): Chia Sẻ Khối Ma Trận Qua `Uniform Buffer`, Kiểm Tra Chiều Sâu & Loại Bỏ Mặt Khuất
- **Day 561** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `WebGL2` (Phần 3): Vẽ Lặp Hàng Vạn Khối `Instanced Drawing` & Dựng Cảnh Đa Lượt Qua `Framebuffer (FBO)`
- **Day 562** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `GLSL` Shaders (Phần 1): Mô Hình Chiếu Sáng Cổ Điển `Blinn-Phong`, Ánh Sáng Viền `Fresnel` & Bản Đồ Pháp Tuyến
- **Day 563** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `GLSL` Shaders (Phần 2): Đổ Bóng Hoạt Hình Bậc Thang `Cel-Shading` & Mặt Biển Động Bằng Sóng `Gerstner`
- **Day 564** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `GLSL` Shaders (Phần 3): Dựng Hình Học 3D Ẩn Bằng Hàm Khoảng Cách Có Dấu `SDF Raymarching` & Hòa Quyện Mềm
- **Day 565** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hiệu Năng & Độ Chính Xác Đồ Họa 3D: Phân Kỳ Luồng Rẽ Nhánh Trên GPU, Sai Số `float` Xa Gốc Tọa Độ & `Z-Fighting`
- **Day 566** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Toán `MVP`/`Quaternion`, Đường Ống `WebGL2 FBO` & Chất Liệu `GLSL`

## Chương 42: Chương 42: Đồ Họa 3D Chuyên Nghiệp Với `Three.js` (`PBR`, `glTF`/`KTX2`, `InstancedMesh`, `TSL`), `React Three Fiber` & `Babylon.js` (Day 567–577 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng không gian 3D thương mại chân thực, tối ưu bộ nhớ VRAM chặt chẽ và tích hợp mượt mà vào giao diện ứng dụng hiện đại.
### Unit: Cây cảnh & Vật liệu PBR trong Three.js, Đường ống nén glTF/KTX2, Cảnh lớn Instancing/LOD/TSL, React Three Fiber, Babylon.js & Quản trị VRAM (11 ngày · chiến lược `component`)
- **Day 567** [concept · 60p · 🖼️ `diagram_mermaid`]: Nền Tảng `Three.js`: Đồ Thị Cây Cảnh Phân Cấp, Hệ Thống Camera Phối Cảnh/Trực Giao & Các Nguồn Sáng Không Gian
- **Day 568** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Vật Liệu Chân Thực Quang Học Trong `Three.js`: Chuẩn Vật Lý `PBR`, Ánh Sáng Môi Trường `HDRI` & Tối Ưu Bóng Đổ Mềm
- **Day 569** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đường Ống Nén Tài Nguyên 3D: Giải Mã Hình Học `Draco`/`Meshopt` & Giữ Nguyên Định Dạng Vân Nén `KTX2` Trên Bộ Nhớ GPU
- **Day 570** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Hoạt Ảnh Nhân Vật 3D: Cây Xương `SkinnedMesh`, Pha Trộn Chuyển Cảnh Mượt Bằng `AnimationMixer` & Bám Mục Tiêu
- **Day 571** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Cảnh Lớn Trong `Three.js`: `InstancedMesh`, Đa Mức Chi Tiết `LOD` & Tăng Tốc Chọn Tia Bằng Cây `BVH`
- **Day 572** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ngôn Ngữ Đổ Bóng Thế Hệ Mới `Three Shading Language (TSL)`: Viết Đồ Thị Nút Bằng TypeScript Biên Dịch Ra Cả `GLSL` & `WGSL`
- **Day 573** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc 3D Khai Báo Với `React Three Fiber` (Phần 1): Quản Lý Tài Nguyên Tự Động & Kỷ Luật Không Gọi `setState` Trong `useFrame`
- **Day 574** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `React Three Fiber` (Phần 2): Hệ Tiện Ích `drei`, Hiệu Ứng Ống Kính Hậu Kỳ (`Bloom`, `SSAO`) & Chuyển Góc Máy Điện Ảnh
- **Day 575** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hệ Sinh Thái `Babylon.js`: Dựng Bản Sao Số Dây Chuyền Công Nghiệp (`Digital Twin`), Giao Diện Nhúng Trong Không Gian 3D & Thanh Kiểm Tra
- **Day 576** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán & Phòng Chống Rò Rỉ Bộ Nhớ Đồ Họa `VRAM`: Giải Phóng Toàn Cây `Geometry`/`Texture` & Phục Hồi Khi Mất Ngữ Cảnh GPU
- **Day 577** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Nén `glTF`/`KTX2`, `TSL`, `React Three Fiber`, `Babylon.js` & Quản Trị `VRAM`

## Chương 43: Chương 43: Đồ Họa & Tính Toán Song Song Trên GPU Với `WebGPU` + `WGSL`, Vật Lý 3D `Rapier.js` & Thực Tế Ảo/Tăng Cường `WebXR` (Day 578–586 · Độ khó 2/5)
> **Mục tiêu:** Chạm tới hiệu năng tính toán sát phần cứng hiện đại bằng Compute Shaders, động cơ vật lý WASM tất định và không gian nhập vai VR/AR.
### Unit: Đường ống kết xuất WebGPU, Tính toán song song WGSL Compute Shaders, Động cơ vật lý Rapier3D & WebXR VR/AR kèm bộ mô phỏng (9 ngày · chiến lược `component`)
- **Day 578** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebGPU` (Phần 1): Khởi Tạo `GPUDevice`, Cấu Hình Khung Vẽ & Thiết Kế Bố Cục Tài Nguyên `BindGroup`
- **Day 579** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebGPU` (Phần 2): Ngôn Ngữ Đổ Bóng `WGSL`, Quy Tắc Căn Biên Bộ Nhớ 16-Byte & Ghi Lệnh `CommandEncoder`
- **Day 580** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebGPU` (Phần 3): Lập Trình Tính Toán Song Song `Compute Shaders` & Bộ Nhớ Chia Sẻ Tốc Độ Cao `var<workgroup>`
- **Day 581** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebGPU` (Phần 4): Mô Phỏng Tương Tác 300.000 Hạt Trên Compute Shader Vẽ Thẳng Sang Render Pipeline 0 Sao Chép
- **Day 582** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Vật Lý 3D Tất Định Với `Rapier3D` (Phần 1): Vật Rắn, Nhóm Lọc Va Chạm, Khớp Bản Lề & Giữ Nhân Vật Không Lún Dốc
- **Day 583** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Vật Lý `Rapier3D` (Phần 2): Hệ Thống Giảm Xóc Lò Xo Xe 4 Bánh (`RaycastVehicle`), Độ Bám Lốp & Phá Hủy Vật Thể
- **Day 584** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thực Tế Ảo Nhập Vai Với `WebXR` (Phần 1): Phiên Dựng Hai Mắt Tốc Độ Cao, Theo Dõi Tay Cầm `6DoF` & Di Chuyển Chống Chóng Mặt
- **Day 585** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Tế Tăng Cường Trên Web Với `WebXR` (Phần 2): Dò Mặt Sàn Thực Tế `AR Hit-Test`, Neo Vật Thể & Ước Lượng Ánh Sáng Phòng
- **Day 586** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng `WebGPU` Render/Compute, Bộ Nhớ `Workgroup`, `Rapier3D` & `WebXR`

## Chương 44: Chương 44: Lập Trình Mạng Game Nhiều Người Chơi (`Authoritative Server`, `Client Prediction`, `Lag Compensation`) & Đồ Án Tổng Kết Khóa 6 (Day 587–595 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ kiến trúc đồng bộ trạng thái thời gian thực chống gian lận và giữ cảm giác điều khiển tức thì dưới mạng Internet thực tế.
### Unit: Máy chủ thẩm quyền quyết định Colyseus, Nén bit Delta, Tiên đoán & Đối chiếu phía khách, Nội suy thực thể, Bù trễ & Đồ án Khóa 6 (9 ngày · chiến lược `component`)
- **Day 587** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Authoritative Game Server` Với `Colyseus` / Socket Nhị Phân: Vòng Lặp Mô Phỏng Máy Chủ & Chống Gian Lận Tốc Độ
- **Day 588** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Băng Thông Mạng Trò Chơi: Lọc Vùng Quan Tâm (`Interest Management`), Lượng Tử Hóa Số Thực & Nén Chênh Lệch `Delta`
- **Day 589** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bù Trễ Phía Khách (Phần 1): Tiên Đoán Tức Thì `Client-Side Prediction` & Phát Lại Sửa Sai `Server Reconciliation`
- **Day 590** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bù Trễ Phía Khách (Phần 2): Đệm Nội Suy Chuyển Động Đối Thủ `Entity Interpolation` Chống Rung Trễ Mạng (`Jitter`)
- **Day 591** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tua Ngược Lịch Sử Hộp Va Chạm Phía Máy Chủ (`Lag Compensation`): Phán Xử Công Bằng Theo Đúng Khung Hình Người Chơi Nhìn Thấy
- **Day 592** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Lệch Trạng Thái Mạng (`Desync`): Khác Biệt Số Thực Dấu Phẩy Động, Sai Thứ Tự Sự Kiện & Rò Rỉ Phòng Trống Trên Máy Chủ
- **Day 593** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `Authoritative Server`, Nén `Delta`, `Prediction` & `Lag Compensation`
- **Day 594** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 6 (Phần 1): Xây Dựng Game Đấu Trường Xe Chiến Đấu 3D (`NovaArena 3D`) — Kết Xuất `Three.js`/`TSL`, Vật Lý `Rapier3D` & Hạt Nổ GPU
- **Day 595** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 6 (Phần 2): Máy Chủ Đấu Trường Ủy Quyền 8 Người Chơi, Đồng Bộ `Prediction`/`Lag Compensation`, AI Bot `Behavior Tree` & Phát Lại `Replay`

## Chương 45: Chương 45: Phát Triển Ứng Dụng Mobile `iOS` & `Android` Từ Nền Tảng Tới `React Native New Architecture` (`Hermes`, `JSI`, `Fabric`, `TurboModules` & `Expo`) (Day 596–609 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từ hệ bố cục gốc trên di động tới kiến trúc C++ đồng bộ thế hệ mới giúp ứng dụng React Native mượt ngang ngửa mã bản địa.
### Unit: Thành phần gốc & bố cục di động, Tạo kiểu đa chủ đề, Máy ảo Hermes, Giao tiếp C++ JSI, Fabric, TurboModules & Expo Modules (8 ngày · chiến lược `component`)
- **Day 596** [concept · 60p · 🖼️ `diagram_mermaid`]: Thành Phần Gốc Di Động (`View`, `Text`, `Pressable`) & Hệ Bố Cục `Yoga Flexbox` Theo Điểm Độc Lập Mật Độ
- **Day 597** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Tạo Kiểu Hiệu Năng Cao Trên Mobile Với `StyleSheet` / `NativeWind` & Chủ Đề Sáng/Tối Tôn Trọng Cỡ Chữ Trợ Năng
- **Day 598** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Máy Ảo `Hermes`: Biên Dịch Trước Ra `Bytecode` Lúc Đóng Gói, Ánh Xạ `mmap` & Tối Ưu Thời Gian Mở App (`TTI`)
- **Day 599** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp C++ Đồng Bộ Với `JSI` (`HostObject`): Đọc/Ghi Trực Tiếp Vùng Nhớ Không Tốn Tuần Tự Hóa JSON Qua Cầu Nối Cũ
- **Day 600** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đường Ống Dựng Giao Diện Mới `Fabric`: Cây Bóng Bất Biến C++ & Đo Bố Cục Đồng Bộ Không Chớp Nháy Khung Hình
- **Day 601** [concept · 60p · 🖼️ `diagram_mermaid`]: Đặc Tả Cầu Nối Bản Địa An Toàn Kiểu Với `React Native Codegen`: Ánh Xạ Kiểu TypeScript Sang C++, Objective-C & Kotlin
- **Day 602** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng `TurboModules` Nạp Trễ Theo Nhu Cầu: Quản Lý Vòng Đời Bộ Nhớ & Phát Sự Kiện Có Kiểu Lên Tầng Giao Diện
- **Day 603** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Cầu Nối Bản Địa Gọn Sạch Bằng `Expo Modules API` Cho Cả `Swift` (iOS) Lẫn `Kotlin` (Android)
### Unit: Điều hướng chuẩn gốc Expo Router, Universal/App Links sâu, Bàn phím ảo mượt, Màn hình gập/Tablet & Gỡ bẫy nghẽn luồng (6 ngày · chiến lược `component`)
- **Day 604** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Điều Hướng Theo Tệp Với `Expo Router`: Lồng Ghép `Native Stack`, `Bottom Tabs` & Cổng Canh Phiên Đăng Nhập
- **Day 605** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Liên Kết Sâu Toàn Cầu (`Universal Links` & `Android App Links`), Xác Thực Máy Chủ & Mở Đúng Màn Hình Từ Mã QR
- **Day 606** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Vùng Khuyết `SafeArea` & Hoạt Ảnh Đẩy Ô Nhập Đồng Bộ Từng Khung Hình Bàn Phím Ảo Với `KeyboardController`
- **Day 607** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Bố Cục Thích Ứng Màn Hình Lớn Cho `iPad`, Máy Tính Bảng Android & Điện Thoại Màn Hình Gập Hai Cột
- **Day 608** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hiệu Năng Mobile: Nghẽn Luồng JS Do Giải Mã JSON Lớn, Vẽ Thừa Khi Đổi Tab & Rò Rỉ Sự Kiện Hệ Thống
- **Day 609** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Hermes`/`JSI`/`Fabric`, `Expo Modules` & Điều Hướng `Expo Router` Đa Thiết Bị

## Chương 46: Chương 46: Hoạt Ảnh Cử Chỉ 120fps (`Reanimated`, `Skia`), Danh Sách `FlashList`, Lưu Trữ Ngoại Tuyến, Sinh Trắc Học & Phát Hành `EAS OTA` (Day 610–622 · Độ khó 2/5)
> **Mục tiêu:** Chinh phục màn hình ProMotion 120Hz, két khóa phần cứng, quét mã camera tốc độ cao và vận hành phát hành chuyên nghiệp lên cửa hàng ứng dụng.
### Unit: Worklets trên UI Thread, Cử chỉ đa chạm Gesture Handler, Đồ họa 2D/Shader với React Native Skia & Danh sách tái chế FlashList (5 ngày · chiến lược `component`)
- **Day 610** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `React Native Reanimated`: Hàm `'worklet'` Trên UI Thread, `SharedValue` & Nội Suy Vật Lý Lò Xo 120fps
- **Day 611** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phối Hợp Đa Cử Chỉ Với `Gesture Handler` (Phần 1): Vuốt Kéo Song Song, Thu Phóng Hai Ngón Tay & Nhường Quyền Cử Chỉ Mượt
- **Day 612** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phối Hợp Đa Cử Chỉ (Phần 2): Xây Dựng Tờ Trượt Đa Điểm Neo (`Bottom Sheet`) Chuyển Giao Mượt Sang Cuộn Danh Sách Bên Trong
- **Day 613** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồ Họa 2D Tăng Tốc Phần Cứng Với `React Native Skia`: Vẽ Biểu Đồ Tài Chính Vuốt Ngón Tay & Đổ Bóng Mờ Kính
- **Day 614** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Danh Sách Dài & Bộ Nhớ Ảnh: Tái Chế Ô Nhớ Với `FlashList` & Quản Lý Đệm Đĩa Qua `expo-image`
### Unit: MMKV & Expo SQLite ngoại tuyến, Két khóa sinh trắc học, VisionCamera, Thông báo đẩy, Kiểm thử Maestro & Phát hành EAS OTA (8 ngày · chiến lược `component`)
- **Day 615** [concept · 60p · 🖼️ `diagram_mermaid`]: Lưu Trữ Khóa–Giá Trị Tức Thì Dưới 1 Mili-Giây Trên Mobile Với `MMKV` Có Mã Hóa & Cầu Nối Kho Trạng Thái
- **Day 616** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cơ Sở Dữ Liệu Quan Hệ Ngoại Tuyến Với `Expo SQLite` & Hàng Đợi Đồng Bộ Nền Chịu Đứt Mạng Nhiều Ngày
- **Day 617** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật Di Động Thực Chiến: Cất Khóa Phiên Trong Phần Cứng `Keychain` / `Keystore` & Mở Khóa Bằng `FaceID` / Vân Tay
- **Day 618** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Luồng Máy Ảnh Tốc Độ Cao Với `VisionCamera`: Quét Mã QR/Căn Cước Tức Thì & Chụp Tài Liệu Tự Cắt Viền
- **Day 619** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Thông Báo Đẩy Đa Nền Tảng (`APNs` & `FCM`): Đăng Ký Mã Thiết Bị, Nhóm Kênh Ưu Tiên & Mở Đúng Màn Hình Đích
- **Day 620** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Hành Trình Người Dùng Tự Động Trên Trình Giả Lập iOS/Android Bằng Kịch Bản Khai Báo `Maestro`
- **Day 621** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Phát Hành Lên Cửa Hàng & Cập Nhật Nóng An Toàn Bằng `EAS Update (OTA)` Khóa Dấu Vân Tay `@expo/fingerprint`
- **Day 622** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cử Chỉ 120fps/`Skia`, `FlashList`, Két Ngoại Tuyến & Đường Ống `EAS OTA`

## Chương 47: Chương 47: Phát Triển `Super-App Mini-Apps` Thực Chiến — `Zalo Mini App` (Hệ Sinh Thái Việt Nam) & `Telegram Mini Apps` (`TMA`) (Day 623–631 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng ứng dụng mở tức thì bên trong Zalo và Telegram tiếp cận hàng chục triệu người dùng không cần cài đặt.
### Unit: Kiến trúc Zalo Mini App, Giao diện ZaUI, zmp-sdk, Đổi mã quyền phía máy chủ, Zalo Checkout SDK & Thông báo ZNS (3 ngày · chiến lược `component`)
- **Day 623** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Zalo Mini App` (Phần 1): Tối Ưu Gói Nhỏ Mở Tức Thì Trên 4G, Bộ Thành Phần `ZaUI` & Chuẩn Thanh Tiêu Đề Xét Duyệt
- **Day 624** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Zalo Mini App` (Phần 2): Xin Quyền Đúng Ngữ Cảnh Qua `zmp-sdk` & Đổi Token Lấy Số Điện Thoại Tại Máy Chủ Bảo Mật
- **Day 625** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Zalo Mini App` (Phần 3): Tích Hợp Thanh Toán `Zalo Checkout SDK`, Xác Thực MAC Webhook & Gửi Tin `ZNS`
### Unit: Telegram Mini Apps (WebApp Bridge, Native Buttons, Haptics, initData HMAC-SHA256, Telegram Stars) & Lớp trừu tượng đa siêu ứng dụng (6 ngày · chiến lược `component`)
- **Day 626** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Telegram Mini Apps` (Phần 1): Cầu Nối `WebApp`, Nút Bản Địa `MainButton`, Xúc Giác & Bảng Màu Động
- **Day 627** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật `Telegram Mini Apps`: Xác Minh Chữ Ký `initData` Bằng `HMAC-SHA256` & Chống Phát Lại Hạn Thời Gian Trên Máy Chủ
- **Day 628** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thanh Toán Sản Phẩm Số Trên `Telegram Mini Apps` Với `Telegram Stars`: Tạo Hóa Đơn, Xử Lý `pre_checkout` & Cấp Quyền Lũy Đẳng
- **Day 629** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Đa Siêu Ứng Dụng: Thiết Kế Tầng Trừu Tượng `HostBridgeAdapter` Dùng Chung 90% Mã Nguồn Cho Zalo, Telegram & Web
- **Day 630** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong `Super-App WebView`: Kẹt Vuốt Cạnh Quay Lui, Mất Phiên Cookie Bên Thứ Ba & Xung Đột Bàn Phím Ảo
- **Day 631** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Bảo Mật Chữ Ký & Trải Nghiệm Bản Địa Trên `Zalo` + `Telegram Mini Apps`

## Chương 48: Chương 48: Phát Triển Ứng Dụng Desktop Đa Hệ Điều Hành (`Windows`/`macOS`/`Linux`) Với `Electron` Chuẩn Cô Lập Bảo Mật (Day 632–639 · Độ khó 2/5)
> **Mục tiêu:** Học cách xây dựng phần mềm máy tính chuyên nghiệp đẳng cấp VS Code: mạnh mẽ, tích hợp sâu hệ điều hành nhưng khóa chặt hoàn toàn bề mặt tấn công.
### Unit: Kiến trúc đa tiến trình, Cô lập Preload Sandbox, Hợp đồng IPC kiểu mạnh, Tiến trình phụ `utilityProcess`, Tích hợp OS & Tự cập nhật (8 ngày · chiến lược `component`)
- **Day 632** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Đa Tiến Trình & Hộp Cát Bảo Mật Trong `Electron`: `contextIsolation`, Cầu Nối Hẹp `contextBridge` & Chặn Trang Lạ
- **Day 633** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hợp Đồng `IPC` Hai Chiều Có Kiểu Mạnh Trên `Electron`: Kiểm Tra Nguồn Gọi `senderFrame` & Kiểm Duyệt Lược Đồ
- **Day 634** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tách Việc Nặng Khỏi Tiến Trình Chính Với `utilityProcess` & Luồng Truyền Thẳng `MessagePort` Không Qua Cầu Trung Gian
- **Day 635** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Hệ Điều Hành Trên `Electron` (Phần 1): Khay `System Tray`, Menu Gốc, Giao Thức Đường Dẫn Riêng & Phím Tắt Toàn Cục
- **Day 636** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Hệ Điều Hành `Electron` (Phần 2): Két Khóa Phần Cứng `safeStorage` (DPAPI/Keychain) & CSDL Cục Bộ Bền Vững
- **Day 637** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói & Ký Chứng Thực Phần Mềm Desktop (`Code Signing` Windows & `Notarization` macOS) Không Bị Cảnh Báo Chặn Cài Đặt
- **Day 638** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Cập Nhật Bản Vá Chênh Lệch (`Auto-Updater`) & Gỡ Bẫy Phình RAM Khi Mở Nhiều Cửa Sổ Phụ Trong `Electron`
- **Day 639** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Danh Mục An Toàn, Truyền Tin `utilityProcess` & Đóng Gói `Electron`

## Chương 49: Chương 49: Ứng Dụng Desktop/Mobile Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL) & Công Cụ Dòng Lệnh Giàu Tương Tác (`CLI` / `Ink TUI`) (Day 640–646 · Độ khó 2/5)
> **Mục tiêu:** Chế tạo phần mềm máy trạm dung lượng dưới 10MB và các công cụ dòng lệnh trực quan chuẩn kỹ sư hệ thống.
### Unit: Kiến trúc WebView hệ điều hành của Tauri v2, Phân quyền Capabilities/Scopes, Channels/Sidecar & Thiết kế CLI chuẩn Unix + Ink TUI (7 ngày · chiến lược `component`)
- **Day 640** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `Tauri v2`: Tận Dụng WebView Gốc Hệ Điều Hành (`WebView2`/`WKWebView`), Lệnh `invoke` Có Kiểu & Sự Kiện Hai Chiều
- **Day 641** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Quyền Hạt Mịn Trong `Tauri v2` (Phần 1): Khai Báo Quyền Theo Cửa Sổ `Capabilities` & Phạm Vi Thư Mục `Scopes`
- **Day 642** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hiệu Năng Cao Trong `Tauri v2` (Phần 2): Đẩy Luồng Nhị Phân Qua `Channel` & Đóng Gói Công Cụ Đi Kèm `Sidecar`
- **Day 643** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Công Cụ Dòng Lệnh (`CLI` Phần 1): Phân Tích Tham Số Có Kiểu, Tương Thích Ống Dẫn `stdin`/`stdout` & Chuẩn `--json`
- **Day 644** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `CLI` (Phần 2): Xây Dựng Bảng Điều Khiển Đa Khung Giàu Tương Tác Ngay Trên Cửa Sổ Dòng Lệnh Với `Ink`
- **Day 645** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Công Cụ Dòng Lệnh Đa Hệ Điều Hành (`Windows` ↔ `POSIX`): Dấu Phân Cách Đường Dẫn, Bảng Mã `UTF-8` & Diệt Cây Tiến Trình Con
- **Day 646** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Phân Quyền `Tauri v2` & Trải Nghiệm Công Cụ Dòng Lệnh `CLI`/`Ink TUI`

## Chương 50: Chương 50: Lập Trình Phần Cứng Ngoại Vi & `IoT` Bằng JavaScript (`WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI`, `ESP32` & `MQTT`) + Capstone Khóa 7 (Day 647–657 · Độ khó 2/5)
> **Mục tiêu:** Kết nối trực tiếp phần mềm JavaScript với thế giới vật lý: cảm biến, vi điều khiển điện áp thấp an toàn, nhạc cụ và mạng lưới trạm thông minh.
### Unit: WebSerial giao tiếp ESP32/Arduino, WebBluetooth BLE GATT, WebHID/WebMIDI, Giao thức MQTT & Bản sao trạng thái Device Shadow (9 ngày · chiến lược `component`)
- **Day 647** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Cổng USB Nối Tiếp Với `WebSerial API`: Ghép Khung Bản Tin Có Kiểm Tra `CRC` Với `ESP32` (Kèm Thiết Bị Ảo Mô Phỏng)
- **Day 648** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kết Nối Cảm Biến Không Dây Năng Lượng Thấp Với `WebBluetooth API`: Quét Bộ Lọc, Đặc Tính `GATT` & Giải Mã Byte (Kèm Mô Phỏng)
- **Day 649** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Ngoại Vi Độc Quyền Với `WebHID API`: Đọc/Ghi Báo Cáo Cấu Hình Bàn Phím Macro & Tay Cầm Điều Khiển
- **Day 650** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Nhạc Cụ & Bàn Điều Khiển Âm Thanh Độ Trễ Thấp Với `WebMIDI API` (Bản Tin Nốt Nhạc, Cần Gạt `CC` & Đồng Bộ Nhịp)
- **Day 651** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Thức Nhắn Tin `IoT` Với `MQTT`: Ba Mức Đảm Bảo `QoS`, Bản Tin Giữ Lại & Di Chúc Mất Kết Nối (`Last Will`)
- **Day 652** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Bản Sao Trạng Thái `Device Shadow`: Đồng Bộ Trạng Thái Mong Muốn & Thực Tế Khi Thiết Bị Hiện Trường Mất Sóng
- **Day 653** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Kịch Bản JavaScript Trên Vi Điều Khiển Điện Áp Thấp (`Espruino` / Trạm Ảo Mô Phỏng): Ngắt Phần Cứng, `PWM` & `I2C`
- **Day 654** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Lập Trình Phần Cứng & `IoT`: Khử Nhiễu Cảm Biến, Lệch Thứ Tự Byte `Endianness` & Chống Bão Kết Nối Lại Sau Cúp Điện
- **Day 655** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `WebSerial`, `WebBluetooth`, `WebHID`/`WebMIDI` & Nền Tảng `MQTT Device Shadow`
### Unit: Đồ án Tổng kết Khóa 7: Xây dựng Hệ Sinh Thái Giám Sát & Điều Khiển Trạm Thông Minh Đa Thiết Bị (`OmniSense Edge`) (2 ngày · chiến lược `component`)
- **Day 656** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 7 (Phần 1): Trạm Biên Desktop (`Tauri v2`) + Bảng Lệnh `Ink TUI` Thu Nhận `WebSerial`/Mô Phỏng, Đệm `SQLite` & Đồng Bộ `MQTT Device Shadow`
- **Day 657** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 7 (Phần 2): Ứng Dụng Di Động `React Native` (Biểu Đồ `Skia` 120fps, Khóa Sinh Trắc Học) & Cổng Cảnh Báo Nhanh Trên `Zalo` / `Telegram Mini App`

## Chương 51: Chương 51: Kiến Trúc `Chrome / Edge Extension Manifest V3` Chuyên Sâu — Service Worker, Ranh Giới Thế Giới Script, `Shadow DOM`, `TrustedHTML` & Đa `iframe` (Day 658–669 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từng mảng kỹ thuật giúp tiện ích mở rộng trình duyệt sống bền hàng trăm giờ qua chu kỳ ngủ đông, tương thích CSP nghiêm ngặt và tự động hóa cổng phức tạp.
### Unit: Cấu trúc Manifest V3, Vòng đời Service Worker không trạng thái bền, Port IPC chia mảnh, Cô lập ISOLATED/MAIN world & Shadow DOM CSP (6 ngày · chiến lược `component`)
- **Day 658** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc `Manifest V3` Nền Tảng: Phân Tách Popup, Content Script, Quyền Hạn Tối Thiểu & Lưu Trữ Đồng Bộ `chrome.storage`
- **Day 659** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Vòng Đời Ngủ Đông Của `Service Worker` Trong `MV3`: Đăng Ký Sự Kiện Đỉnh Tệp, `chrome.alarms` & Khóa Chống Đua Ghi Đa Tab
- **Day 660** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Truyền Dữ Liệu Lớn Trong `MV3` Qua Kênh `chrome.runtime` `Port` Tự Kết Nối Lại & Chia Mảnh Tải Trọng Nhiều Megabyte
- **Day 661** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Mã Hóa Hai Chiều `UTF-8` ↔ `Base64` Bằng `TextEncoder`/`TextDecoder` Chống Phình Gấp Đôi Dữ Liệu Tiếng Việt Trong Tiện Ích
- **Day 662** [concept · 60p · 🖼️ `diagram_mermaid`]: Ranh Giới Thế Giới Kịch Bản Trong `MV3` (`ISOLATED` vs `MAIN` World) & Giao Tiếp Cầu Nối Có Kiểm Duyệt Chống Lộ Quyền
- **Day 663** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cô Lập Giao Diện Tiện Ích Bằng `Shadow DOM` & Tương Thích Tuyệt Đối Chính Sách Bảo Mật Nghiêm Ngặt `TrustedHTML` CSP
### Unit: Offscreen Document, Side Panel API, Quy tắc mạng declarativeNetRequest, Tự động hóa đa iframe & Xét duyệt Web Store (6 ngày · chiến lược `component`)
- **Day 664** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Năng Lực Bổ Trợ `MV3` (Phần 1): Xử Lý Âm Thanh/Clipboard Qua `Offscreen Document` & Thanh Trợ Lý Bền Vững `Side Panel`
- **Day 665** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Năng Lực Bổ Trợ `MV3` (Phần 2): Quản Lý Quy Tắc Lọc & Chuyển Hướng Mạng Tốc Độ Cao Với `declarativeNetRequest`
- **Day 666** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Trình Gỡ Lỗi Với Bảng `DevTools` Tùy Chỉnh: Quan Sát Kênh Mạng & Trạng Thái Ứng Diện Theo Thời Gian Thực
- **Day 667** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Tự Động Hóa Cổng Doanh Nghiệp Đa Tầng `iframe` Lồng Nhau & Mô Phỏng Chuỗi Sự Kiện Nhập Liệu Chuẩn Xác
- **Day 668** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Quyền Tối Thiểu `activeTab`, Chống Lỗi `Extension context invalidated` Khi Cập Nhật & Chuẩn Xét Duyệt Store
- **Day 669** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `Service Worker`, `Shadow DOM`, `TrustedHTML`, `Side Panel` & Đa Khung Trong `MV3`

## Chương 52: Chương 52: Mở Rộng `VS Code` / `Antigravity IDE` & Xây Dựng Máy Chủ Ngôn Ngữ `LSP` (`Language Server Protocol`) + `Tree-sitter` (Day 670–679 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ kỹ nghệ chế tạo công cụ ngay bên trong trình soạn thảo mã nguồn: từ giao diện cây, bóng đèn sửa nhanh tới trí tuệ ngôn ngữ thời gian thực.
### Unit: Kiến trúc Extension Host, TreeView/QuickPick, CodeAction/CodeLens/Webview, Giao thức LSP đầy đủ & Phân tích gia tăng Tree-sitter (10 ngày · chiến lược `component`)
- **Day 670** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Extension Host` Của `VS Code`: Kích Hoạt Lười Biếng, Đăng Ký Lệnh, Phím Tắt & Cây Điều Hướng `TreeDataProvider`
- **Day 671** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Trực Tiếp Trên Trình Soạn Thảo (Phần 1): Bóng Đèn Sửa Nhanh `CodeActionProvider` & Tái Cấu Trúc Đoạn Đang Chọn
- **Day 672** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Trình Soạn Thảo (Phần 2): Hiển Thị Chỉ Số Trực Tiếp Bằng `CodeLens` & Tô Nền Cảnh Báo Qua `TextEditorDecorationType`
- **Day 673** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Bảng Giao Diện Tùy Biến Trong IDE Với `WebviewPanel`: Cầu Nối Tin Nhắn Có Kiểu, Lưu Trạng Thái & Khóa `Nonce CSP`
- **Day 674** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Máy Chủ `Language Server Protocol (LSP)` (Phần 1): Giao Tiếp `JSON-RPC` & Đồng Bộ Thay Đổi Văn Bản Gia Tăng
- **Day 675** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Máy Chủ `LSP` (Phần 2): Gợi Ý Ngữ Cảnh `Completion`, Chú Thích Nổi `Hover` & Gạch Chân Chẩn Đoán Lỗi Thời Gian Thực
- **Day 676** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Máy Chủ `LSP` (Phần 3): Nhảy Tới Định Nghĩa (`Go to Definition`), Tìm Tham Chiếu & Đổi Tên Ký Hiệu Xuyên Nhiều Tệp
- **Day 677** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Cú Pháp Gia Tăng Chịu Lỗi Gõ Dở Dưới 1ms Với `Tree-sitter` WASM & Truy Vấn Hình Mẫu `S-Expression`
- **Day 678** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Tiện Ích `.vsix` Độc Lập & Gỡ Bẫy Mất Định Danh Nhà Phát Hành, Nghẽn `Extension Host` Hoặc Đụng Phím Tắt
- **Day 679** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Tiện Ích `VS Code`, Giao Diện `Webview`, Máy Chủ `LSP` & Bộ Phân Tích `Tree-sitter`

## Chương 53: Chương 53: Tự Chế Tạo Trình Biên Dịch (`Lexer` → `Pratt Parser` → `Type Checker` → `Bytecode VM`), Plugin `ESLint`/`Vite`/`Babel` & `Codemods` (Day 680–691 · Độ khó 2/5)
> **Mục tiêu:** Nắm trọn lý thuyết và thực hành chế tạo ngôn ngữ kịch bản an toàn, công cụ kiểm tra quy chuẩn riêng và di trú tự động hàng nghìn tệp mã nguồn.
### Unit: Tự viết Lexer, Pratt Parser sinh AST, Bảng ký hiệu & Type Checker tĩnh, Biên dịch Bytecode, Stack VM có ngân sách Gas & SourceMap (5 ngày · chiến lược `component`)
- **Day 680** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 1): Bộ Quét Từ Tố Lưu Tọa Độ Dòng/Cột (`Lexer`) & Khung Báo Lỗi Cú Pháp Trực Quan
- **Day 681** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 2): Bộ Phân Tích Độ Ưu Tiên Toán Tử `Pratt Parser` Sinh Cây `AST` & Tự Định Dạng Mã
- **Day 682** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 3): Bảng Ký Hiệu Phân Cấp Phạm Vi & Trình Kiểm Tra Kiểu Tĩnh (`Static Type Checker`)
- **Day 683** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 4): Thiết Kế Tập Lệnh `Bytecode` & Máy Ảo Ngăn Xếp Có Ngân Sách Bước Chạy Chống Lặp Vô Tận
- **Day 684** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo Trình Biên Dịch (Phần 5): Dịch Mã Ngôn Ngữ Riêng Sang JavaScript Sạch & Sinh Bản Đồ Ánh Xạ `SourceMap` Chính Xác
### Unit: Viết luật ESLint có RuleFixer, Plugin Vite/Rollup, Babel AST Macro & Nâng cấp mã hàng loạt với jscodeshift / ts-morph (7 ngày · chiến lược `component`)
- **Day 685** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Quy Tắc Kiểm Tra Tĩnh Trên `ESLint` Kèm Bộ Tự Động Sửa Lỗi Mã Nguồn (`RuleFixer`) Cho Quy Chuẩn Kiến Trúc Đội Ngũ
- **Day 686** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Viết Plugin Biến Đổi Cây Cú Pháp Lúc Biên Dịch Với `Babel` (`Visitor` Pattern): Tự Chèn Nhãn Gỡ Lỗi & Tối Ưu Biểu Thức Hằng
- **Day 687** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Plugin Cho `Vite` & `Rollup`: Quy Ước Mô-đun Ảo `\0virtual:`, Biến Đổi Tài Nguyên Lúc Đóng Gói & Nạp Nóng `HMR`
- **Day 688** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nâng Cấp Mã Nguồn Hàng Loạt Với `jscodeshift`: Tìm Kiếm – Thay Thế Theo Cấu Trúc Cây Cú Pháp Giữ Nguyên Định Dạng Gốc
- **Day 689** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đại Phẫu Tái Cấu Trúc Nhận Biết Hệ Kiểu Xuyên Toàn Kho Mã Với `ts-morph` (Phân Biệt Trùng Tên Phương Thức Khác Lớp)
- **Day 690** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Khi Biến Đổi `AST` & Viết `Codemod`: Mất Chú Thích Đầu Tệp, Đụng Độ Tên Biến Mới Sinh & Lặp Vô Tận Visitor
- **Day 691** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Chuỗi `Pratt Parser` → `Type Checker` → `Bytecode VM` & Hệ Plugin/Codemod `AST`

## Chương 54: Chương 54: Đường Ống Xuất Bản Tri Thức Cấu Trúc Với Hệ Sinh Thái `Unified` — `Remark` (`mdast`), `Rehype` (`hast`), `Shiki` & `MDX v3` (Day 692–697 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ kiến trúc biên dịch tài liệu đứng sau các cổng hướng dẫn kỹ thuật, sách tương tác và nền tảng học tập hiện đại.
### Unit: Biến đổi cây cú pháp văn bản mdast/hast, Lọc sạch HTML, Tô màu mã nguồn Shiki hai chủ đề & Biên dịch tài liệu sống MDX v3 (6 ngày · chiến lược `component`)
- **Day 692** [concept · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `Unified` (Phần 1): Duyệt Cây Văn Bản `mdast` Với `Remark`, Tự Viết Plugin Khối Ghi Chú & Trích Xuất Mục Lục Tiếng Việt
- **Day 693** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `Unified` (Phần 2): Chuyển Đổi Sang Cây HTML `Rehype`, Dựng Toán `KaTeX` & Khóa An Toàn Với `rehype-sanitize`
- **Day 694** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tô Sáng Mã Nguồn Chuẩn IDE Bằng `Shiki`: Hỗ Trợ Kép Chủ Đề Sáng/Tối Qua Biến CSS, Đánh Dấu Dòng Thay Đổi & Nút Sao Chép
- **Day 695** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biên Dịch Tài Liệu Kỹ Thuật Sống Với `MDX v3`: Nhúng Thành Phần Thực Hành Trực Tiếp & Bộ Đệm Băm Tệp Tăng Tốc Dựng Trang
- **Day 696** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Chỉ Mục Tìm Kiếm Ngoại Tuyến Tới Từng Đề Mục Con `###` (Hỗ Trợ Cả Có Dấu Lẫn Không Dấu Tiếng Việt)
- **Day 697** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Plugin `Remark`/`Rehype`, `Shiki` & Trình Dựng `MDX v3` Có Bộ Đệm Băm Tệp

## Chương 55: Chương 55: Tự Động Hóa Văn Phòng & Thiết Kế Bằng TypeScript — `Google Apps Script`, `Microsoft Office Add-ins` (`Office.js`) & `Figma Plugin API` (Day 698–705 · Độ khó 2/5)
> **Mục tiêu:** Nhúng trực tiếp các quy trình tự động hóa thông minh vào bảng tính, trình soạn thảo văn bản và công cụ thiết kế giao diện hàng ngày.
### Unit: Google Apps Script với clasp TypeScript, Excel/Word Add-ins với Office.js và Figma Plugin/Widget API sinh mã Design System (8 ngày · chiến lược `component`)
- **Day 698** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát Triển `Google Apps Script` Chuyên Nghiệp Bằng TypeScript Với `clasp`: Quản Lý Mã Nguồn Git, Kiểm Thử Cục Bộ & Đẩy Phiên Bản
- **Day 699** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Hóa `Google Sheets` Nhanh Gấp 100 Lần Bằng Đọc/Ghi Lô Mảng 2 Chiều & Xây Dựng Thanh Bên Giao Diện Tương Tác
- **Day 700** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa `Google Workspace`: Trộn Mẫu Hợp Đồng Xuất `PDF` (Năm 2026) & Cổng Webhook Có Khóa Độc Quyền `LockService`
- **Day 701** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Tiện Ích `Microsoft Excel` Với `Office.js` (Phần 1): Chuỗi Đồng Bộ Lô `context.sync()`, Bảng Động & Biểu Đồ Quản Trị
- **Day 702** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Tiện Ích `Excel` (Phần 2): Đăng Ký Hàm Bảng Tính Tùy Chỉnh `=CUSTOM()` Tự Động Cập Nhật Luồng Dữ Liệu Trực Tiếp
- **Day 703** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Tiện Ích `Microsoft Word` Với `Office.js`: Quản Lý Thẻ Điều Khoản `Content Controls` & Kiểm Duyệt Mẫu Hợp Đồng (Năm 2026)
- **Day 704** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng `Figma Plugin API`: Kiến Trúc Hai Luồng Hộp Cát, Duyệt `Auto-Layout` & Tự Sinh Mã Thành Phần Chuẩn Biến Thiết Kế
- **Day 705** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Tự Động Hóa Trên `Google Workspace`, `Microsoft Office.js` & `Figma Plugin`

## Chương 56: Chương 56: Tự Động Hóa Trình Duyệt Chuyên Sâu (`Playwright`/`CDP`), Thu Thập Tri Thức Lịch Sự (`Crawlee`/`Readability`) & Đồ Án Tổng Kết Khóa 8 (Day 706–714 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng các đường ống thu thập và chuẩn hóa tài liệu công khai tôn trọng máy chủ đích, bền bỉ dài ngày không đơ trình duyệt.
### Unit: Điều khiển chuyên sâu qua Chrome DevTools Protocol, Hàng đợi Crawlee lịch sự, Bóc Markdown sạch, Khử trùng SimHash & Đồ án Khóa 8 (9 ngày · chiến lược `component`)
- **Day 706** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Thức `Chrome DevTools Protocol (CDP)` Cấp Thấp: Đánh Chặn Mạng Tốc Độ Cao, Giả Lập Mạng Yếu & Chụp Hồ Sơ Bộ Nhớ
- **Day 707** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Trang Động Phức Tạp Với `Playwright`: Xử Lý Cuộn Ảo Hóa Tải Dần & Tự Động Chụp Hồ Sơ `Trace` Khi Gặp Lỗi
- **Day 708** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Thu Thập Tài Liệu Lịch Sự Với `Crawlee`: Hàng Đợi Bền Đĩa, Tôn Trọng `robots.txt` & Tự Giảm Tốc Khi Đích Chậm
- **Day 709** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bóc Tách Văn Bản Kỹ Thuật Sạch Với `Readability` & `Turndown`: Giữ Trọn Vẹn Khối Mã Nguồn, Bảng Biểu Và Công Thức
- **Day 710** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Hiện & Khử Trùng Tài Liệu Gần Giống Nhau Ở Quy Mô Lớn Bằng Dấu Vân Tay `SimHash` & Khoảng Cách Bit `Hamming`
- **Day 711** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Vận Hành Trình Duyệt Dài Ngày: Tiến Trình Mồ Côi (`Zombie Chromium`), Đầy Thư Mục Tạm & Tái Chế Ngữ Cảnh Định Kỳ
- **Day 712** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Điều Khiển `CDP`, Hàng Đợi `Crawlee`, Bóc Tách `Markdown` & Quản Lý Bể Trình Duyệt
- **Day 713** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 8 (Phần 1): Hệ Sinh Thái Công Cụ Kỹ Sư `DevCraft Suite` — Tiện Ích `Chrome MV3` Side Panel Thu Thập Tài Liệu Sạch + Biên Dịch `Unified`/`MDX`/`Shiki`
- **Day 714** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 8 (Phần 2): Tiện Ích `VS Code` + `LSP` Tra Cứu Kho Tri Thức & Tự Sửa Quy Chuẩn Bằng `AST`, Kèm Xuất Báo Cáo Chất Lượng Lên `Sheets` / `Excel`

## Chương 57: Chương 57: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` (Day 715–726 · Độ khó 2/5)
> **Mục tiêu:** Biến thiết bị của người dùng thành trạm suy luận AI riêng tư, hoạt động ngoại tuyến hoàn toàn với 0 đồng chi phí máy chủ đám mây.
### Unit: Quản lý bộ nhớ Tensor, Tăng tốc ONNX Runtime Web, Lưu đệm trọng số OPFS, Nhúng ngữ nghĩa & Gỡ băng giọng nói Whisper bằng Transformers.js v3 (6 ngày · chiến lược `component`)
- **Day 715** [concept · 60p · 🖼️ `diagram_mermaid`]: Nền Tảng Học Máy Trên Trình Duyệt Với `TensorFlow.js`: Toán Học Tensor, Backend Tăng Tốc & Quản Lý Bộ Nhớ Bằng `tf.tidy()`
- **Day 716** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Suy Luận Lượng Tử Hóa Tốc Độ Cao Trên Trình Duyệt Với `ONNX Runtime Web` (`WASM SIMD` & Tăng Tốc Đồ Họa `WebGPU`)
- **Day 717** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tải Phân Mảnh & Lưu Đệm Trọng Số Mô Hình Hàng Trăm MB Vào `OPFS` Có Kiểm Tra Toàn Vẹn Mã Băm
- **Day 718** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Transformers.js v3` (Phần 1): Sinh Vector Nhúng Đa Ngôn Ngữ & Xây Dựng Tìm Kiếm Ngữ Nghĩa Tiếng Việt Ngoại Tuyến
- **Day 719** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Transformers.js v3` (Phần 2): Gỡ Băng Giọng Nói Tiếng Việt Thời Gian Thực Với `Whisper WebGPU` & Bộ Cắt Khoảng Lặng `VAD`
- **Day 720** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Transformers.js v3` (Phần 3): Thị Giác Máy Tính Cục Bộ — Tách Nền Ảnh Sắc Nét, Mô Tả Ảnh Tự Động & Nhận Diện Tài Liệu
### Unit: Chạy LLM cục bộ với WebLLM (MLC WebGPU), Đầu ra JSON có cấu trúc, Thị giác 60fps với MediaPipe & Gỡ bẫy mất ngữ cảnh GPU (6 ngày · chiến lược `component`)
- **Day 721** [concept · 60p · 🖼️ `diagram_mermaid`]: Chạy Mô Hình Ngôn Ngữ Lớn Cục Bộ Với `WebLLM` (Phần 1): Khám Phá Hạn Mức `WebGPU`, Chọn Bản Lượng Tử Hóa & Giữ `KV-Cache`
- **Day 722** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chạy `WebLLM` Cục Bộ (Phần 2): Ép Đầu Ra JSON Tuân Thủ Lược Đồ Nghiêm Ngặt & Gọi Công Cụ Trình Duyệt Ngoại Tuyến
- **Day 723** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thị Giác Máy Tính 60fps Với `MediaPipe` (Phần 1): Nhận Diện Khớp Bàn Tay 3D & Lưới Khuôn Mặt Thời Gian Thực Trên GPU
- **Day 724** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thị Giác Máy Tính `MediaPipe` (Phần 2): Phân Vùng Tách Người Khỏi Nền Webcam & Hòa Trộn Phông Ảo Mượt Trên Shader
- **Day 725** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Khi Chạy AI Phía Trình Duyệt: Sập `GPU Device Lost`, Nóng Máy Di Động & Chiến Lược Hạ Cấp Mượt
- **Day 726** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `ONNX`, `Transformers.js v3`, `WebLLM` & `MediaPipe` Trên Trình Duyệt

## Chương 58: Chương 58: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn (Day 727–741 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng hệ thống AI doanh nghiệp bằng TypeScript theo chuẩn kỹ nghệ nghiêm ngặt: có kiểu dữ liệu chặt, dẫn chứng nguồn gốc rõ ràng, đo kiểm định lượng và tuân thủ chuẩn mở MCP.
### Unit: Vercel AI SDK, Đầu ra có lược đồ Zod & Generative UI, Định tuyến dự phòng đa nhà cung cấp & Hệ thống Hybrid RRF RAG có trích dẫn (7 ngày · chiến lược `component`)
- **Day 727** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Vercel AI SDK` (Phần 1): Đẩy Luồng Văn Bản, Đối Tượng Khóa Lược Đồ `Zod` Từng Phần & Gọi Hàm Có Kiểm Tra Kiểu
- **Day 728** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Vercel AI SDK` (Phần 2): Dựng Giao Diện Tương Tác Động (`Generative UI`) Từ Kết Quả Công Cụ Máy Chủ
- **Day 729** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Full-Stack AI` (Phần 3): Xoay Vòng Khóa & Chuyển Nhà Cung Cấp Dự Phòng Khi Quá Tải `429`/`503` Kèm Ngân Sách Token
- **Day 730** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `Hybrid RAG` (Phần 1): Cắt Nhỏ Tài Liệu Theo Cấu Trúc Đề Mục/AST & Tối Ưu Chỉ Mục Tìm Kiếm `pgvector HNSW`
- **Day 731** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `Hybrid RAG` (Phần 2): Hợp Nhất Xếp Hạng `Reciprocal Rank Fusion (RRF)` Giữa Tìm Kiếm Vector Ngữ Nghĩa Và Từ Khóa `BM25`
- **Day 732** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `Hybrid RAG` (Phần 3): Xếp Hạng Lại Độ Liên Quan Bằng `Cross-Encoder` & Bắt Buộc Gắn Trích Dẫn Đoạn Gốc Kiểm Chứng
- **Day 733** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `Hybrid RAG` (Phần 4): Bộ Nhớ Đệm Ngữ Nghĩa (`Semantic Cache`) Giảm 50% Chi Phí & Phân Quyền Đoạn Trích Theo Người Dùng
### Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh (8 ngày · chiến lược `component`)
- **Day 734** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hệ Đa Tác Tử Với `LangGraph.js` (Phần 1): Đồ Thị Máy Trạng Thái Có Chu Trình Lập Kế Hoạch – Thực Thi – Tự Kiểm Tra Sửa Lỗi
- **Day 735** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Đa Tác Tử `LangGraph.js` (Phần 2): Lưu Bền Trạng Thái `Checkpointer` & Đóng Băng Chờ Con Người Phê Duyệt (`Human-in-the-Loop`)
- **Day 736** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `Model Context Protocol` (Phần 1): Xây Dựng `MCP Server` Cục Bộ Qua `stdio` Cung Cấp Công Cụ, Tài Nguyên & Khung Lời Nhắc
- **Day 737** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `MCP` (Phần 2): Triển Khai Máy Chủ `MCP` Từ Xa Qua `Streamable HTTP`, Xác Thực Phiên Tổ Chức & Phân Trang Tài Nguyên
- **Day 738** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `MCP` (Phần 3): Tự Viết `MCP Client` Khám Phá Năng Lực Đa Máy Chủ, Quản Lý Thời Gian Chờ & Thu Hồi Tiến Trình Con Sạch
- **Day 739** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đo Lường Định Lượng Chất Lượng Hệ Thống AI Với `AI Evals`: Bộ Đề Chuẩn Vàng, Chấm Điểm Tất Định & So Sánh Phiên Bản Trên CI
- **Day 740** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Lá Chắn An Toàn Cho Ứng Dụng AI: Lọc Dữ Liệu Nhạy Cảm `PII`, Phòng Chống `Indirect Prompt Injection` & Truy Vết `OpenTelemetry GenAI`
- **Day 741** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `Vercel AI SDK`, `Hybrid RRF RAG`, `LangGraph.js`, Cặp `MCP` Server–Client & `AI Evals`

## Chương 59: Chương 59: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` (Day 742–749 · Độ khó 2/5)
> **Mục tiêu:** Kết hợp sự linh hoạt của giao diện TypeScript với tốc độ tính toán số học sát phần cứng của mã biên dịch Rust và C/C++.
### Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới (8 ngày · chiến lược `component`)
- **Day 742** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Máy Ảo `WebAssembly`: Định Dạng Văn Bản `.wat`, Nạp Luồng `instantiateStreaming` & Chia Sẻ Bộ Nhớ Tuyến Tính Zero-Copy
- **Day 743** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết Nhân Tính Toán Số Học Bằng Cú Pháp Gần TypeScript Với `AssemblyScript`: Cấp Phát Tĩnh & Xử Lý Ảnh/Âm Thanh Thời Gian Thực
- **Day 744** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biên Dịch `Rust` Sang `WebAssembly` (Phần 1): Quản Lý Quyền Sở Hữu Bộ Nhớ, Truyền Cấu Trúc & Xử Lý Lỗi `Result` Qua `wasm-bindgen`
- **Day 745** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biên Dịch `Rust` Sang `WebAssembly` (Phần 2): Đóng Gói Đa Đích Với `wasm-pack` & Xuất Bản Thư Viện Kèm Chữ Ký `.d.ts`
- **Day 746** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đưa Thư Viện `C/C++` Hiệu Năng Cao Lên Web Với `Emscripten`: Quản Lý Đống Bộ Nhớ, Xuất Hàm & Đóng Gói Mô-đun ES
- **Day 747** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tăng Tốc Tính Toán Vector Bằng Tập Lệnh `WASM SIMD 128-Bit` Đa Luồng & Chuẩn Giao Diện Hệ Thống `WASI`
- **Day 748** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hiệu Năng `JS ↔ WASM`: Thảm Họa Gọi Qua Ranh Giới Triệu Lần Lắt Nhắt, Quên Giải Phóng Con Trỏ Rust & Lệch Vùng Nhớ Khi Mở Rộng
- **Day 749** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Ranh Giới Zero-Copy `JS ↔ WASM`, Đóng Gói `Rust` & Tăng Tốc `WASM SIMD`

## Chương 60: Chương 60: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ (Day 750–759 · Độ khó 2/5)
> **Mục tiêu:** Thấu hiểu nền tảng toán học của chữ ký số, cây Merkle, kiểm toán phòng thủ hợp đồng thông minh trên nút mô phỏng cục bộ miễn phí và mật mã Zero-Knowledge.
### Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK (10 ngày · chiến lược `component`)
- **Day 750** [concept · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học Ứng Dụng (Phần 1): Tự Cài Đặt Cây Băm `Merkle Tree` & Bằng Chứng Bao Hàm $O(\log n)$ Xác Minh Dữ Liệu Lớn
- **Day 751** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học Ứng Dụng (Phần 2): Chữ Ký Số Đường Cong Elliptic (`secp256k1` & `Ed25519`) Và Khôi Phục Khóa Công Khai
- **Day 752** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Trên Mạng `EVM` Cục Bộ (`Anvil`): Đọc Trạng Thái, Mô Phỏng Giao Dịch Trước Khi Ký & Lắng Nghe Sự Kiện Với `viem`
- **Day 753** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kết Nối Giao Diện Với `wagmi` & Xác Minh Chữ Ký Dữ Liệu Có Cấu Trúc Rõ Nghĩa Theo Chuẩn `EIP-712` Trên Mạng Cục Bộ
- **Day 754** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Phòng Thủ Hợp Đồng Thông Minh Trên Nút Cục Bộ: Chống Gọi Lại Đệ Quy (`Reentrancy`), Kiểm Tra Quyền & Kiểm Thử Mờ
- **Day 755** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Tài Khoản Thực Thi Song Song Trên Bộ Mô Phỏng `Solana` Cục Bộ & Địa Chỉ Dẫn Xuất Chương Trình (`PDA`)
- **Day 756** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lưu Trữ Định Danh Theo Nội Dung Bất Biến Với `IPFS CID` & Đồ Thị Có Hướng Không Chu Trình `Merkle DAG`
- **Day 757** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học Bằng Chứng Không Tiết Lộ `ZK-SNARK` (Phần 1): Thiết Kế Mạch Ràng Buộc Đại Số Với `Circom`
- **Day 758** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học `ZK-SNARK` (Phần 2): Sinh Bằng Chứng Trên Trình Duyệt Bằng `SnarkJS` & Gỡ Bẫy Tái Phát Bằng Chứng Với `Nullifier`
- **Day 759** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Cây `Merkle`, Giao Tiếp Có Kiểu `viem`, Định Danh `CID` & Bằng Chứng Riêng Tư `ZK-SNARK`

## Chương 61: Chương 61: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) (Day 760–784 · Độ khó 2/5)
> **Mục tiêu:** Đỉnh cao thực chiến kết hợp toàn bộ kiến thức HTML/CSS, JS/TS 7, Multi-Framework/Local-First, Backend/FinTech/Temporal, Media/3D/WebGPU, Mobile/Desktop/MiniApp, Extension/LSP và AI/MCP/WASM vào một siêu sản phẩm duy nhất.
### Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc Monorepo TS 7, Lõi Miền Hexagonal, CSDL Đa Thuê Bao PostgreSQL RLS, Passkeys/E2EE & Thanh Toán VietQR (5 ngày · chiến lược `component`)
- **Day 760** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 1/25: Thiết Kế Kiến Trúc Tổng Thể `OmniStudio JS` & Khởi Tạo Monorepo 8 Gói Với `pnpm` + `Turborepo` + `TypeScript 7 (tsgo)` + `Biome`
- **Day 761** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 2/25: Cài Đặt Tầng Nghiệp Vụ Lõi `@omni/domain` Theo `Hexagonal Architecture`, `DDD Aggregates` & Đường Ray Lỗi Có Kiểu `Result<T, E>`
- **Day 762** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 3/25: Lược Đồ `PostgreSQL` + `Drizzle ORM`, Cô Lập Đa Tổ Chức `Row-Level Security` & Động Cơ Phân Quyền Quan Hệ `ReBAC` Kèm Nhật Ký Nối Băm
- **Day 763** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 4/25: Đăng Nhập Không Mật Khẩu `Passkeys` (`WebAuthn`), Luân Chuyển Họ Phiên & Két Tài Liệu Riêng Tư Mã Hóa Đầu-Cuối `Web Crypto AES-256-GCM`
- **Day 764** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 5/25: Phân Hệ Gói Cước & Hạch Toán Doanh Nghiệp — Sổ Cái Kép `BigInt` (Chuẩn IFRS / TT200 Năm 2026), `Idempotency` & Thanh Toán `Stripe` + `VietQR`
### Unit: Giai đoạn 2 (Ngày 6–10): Giao diện Web React 19 + Storybook, Động cơ Local-First (SQLite WASM + CRDT Yjs), Soạn thảo ProseMirror, Bảng trắng Canvas 2D & Rust WASM SIMD (5 ngày · chiến lược `component`)
- **Day 765** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 6/25: Giao Diện Web `@omni/web` (`Next.js`/`React 19`), Design System `Tailwind v4` + `Storybook 8`, Bảng Lệnh `WAI-ARIA` & Chuẩn Tiếng Việt `Intl`
- **Day 766** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 7/25: Trái Tim `Local-First` Kết Hợp Cơ Sở Dữ Liệu `SQLite WASM` Trên `OPFS` Cùng Đồng Bộ Cộng Tác Đa Thiết Bị Không Xung Đột `CRDT Yjs`
- **Day 767** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 8/25: Trình Biên Tập Tri Thức Đa Con Trỏ (`ProseMirror`/`TipTap`) Kết Hợp Đường Ống `Unified`/`Remark`/`Shiki`, Toán `KaTeX` & So Sánh Lịch Sử `Myers Diff`
- **Day 768** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 9/25: Khung Vẽ Kiến Trúc Vô Cực (`Canvas 2D` + Chỉ Mục `R-Tree` + Hoạt Ảnh `FLIP`) & Khối Bảng Tính Công Thức `DAG` Nhúng Giữa Trang Tài Liệu
- **Day 769** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 10/25: Gói Tăng Tốc `@omni/wasm-accel` Biên Dịch Từ `Rust` Sang `WASM SIMD` Cho Tìm Kiếm Tương Đồng Vector Ngoại Tuyến, Nén Nhanh & Băm Khối
### Unit: Giai đoạn 3 (Ngày 11–15): Phòng họp WebRTC, Ghi hình phần cứng WebCodecs + AudioWorklet, Đồ thị 3D WebGPU, Phân tích DuckDB-WASM/GIS & Xuất PDF/Merkle (5 ngày · chiến lược `component`)
- **Day 770** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 11/25: Kênh Đàm Thoại Nhóm & Chia Sẻ Màn Hình Tức Thì (`WebRTC` `SFU`/`P2P`) Kèm Truyền Tệp Thiết Kế Dung Lượng Lớn Qua `RTCDataChannel`
- **Day 771** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 12/25: Quay Bản Tin Video Giải Thích Màn Hình Kết Hợp Khử Ồn Thời Gian Thực `AudioWorklet` & Đóng Gói `.mp4` Tốc Độ Phần Cứng Bằng `WebCodecs`
- **Day 772** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 13/25: Chế Độ Khám Phá Đồ Thị Tri Thức 3D & Duyệt Mô Hình Kỹ Thuật `.glb` Tăng Tốc Bằng `Three.js` / `WebGPU Compute Shader` + Vật Lý `Rapier3D`
- **Day 773** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 14/25: Khối Phân Tích Tệp `Parquet`/CSV Triệu Dòng Với `DuckDB-WASM` + `Apache Arrow`, Biểu Đồ `ECharts` & Bản Đồ Không Gian `MapLibre` + `Deck.gl`
- **Day 774** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 15/25: Kết Xuất Bộ Hồ Sơ Dự Án Ra `PDF` (Đóng Dấu Tọa Độ Chuẩn Xác), `Excel` (`.xlsx` Năm 2026), `Word` (`.docx`) Kèm Bằng Chứng Cây `Merkle`
### Unit: Giai đoạn 4 (Ngày 16–20): Bộ não AI Lai (WebLLM Offline + Hybrid RAG/LangGraph + MCP), Desktop Tauri, Mobile/MiniApp, Extension MV3/LSP & Cầu nối IoT/Sheets (5 ngày · chiến lược `component`)
- **Day 775** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 16/25: Kiến Trúc AI Lai — Chạy `WebLLM` (`WebGPU`) Ngoại Tuyến Cho Két Riêng Tư + `Hybrid RRF RAG` Có Trích Dẫn, `LangGraph.js` & Cặp `MCP` Server/Client
- **Day 776** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 17/25: Đóng Gói Ứng Dụng Máy Trạm `@omni/desktop` Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL, Khay Hệ Thống, Phím Tắt Toàn Cục) & Bảng Điều Khiển `Ink TUI`
- **Day 777** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 18/25: Ứng Dụng Đồng Hành `@omni/mobile` (`React Native` 120fps, Ghi Âm `Whisper` Ngoại Tuyến, Khóa Sinh Trắc Học) & Thẻ Duyệt Nhanh `Zalo`/`Telegram Mini App`
- **Day 778** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 19/25: Cặp Tiện Ích Mở Rộng — `Chrome MV3 Clipper` Lưu Trang Web Sạch Vào Dự Án & `VS Code Extension + LSP` Hiển Thị Đặc Tả Ngay Khi Lập Trình
- **Day 779** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 20/25: Cầu Nối Thu Nhận Dữ Liệu Trạm Thực Địa Qua `WebSerial`/`MQTT` (Kèm Mô Phỏng) & Đồng Bộ Hai Chiều Với `Google Sheets` / `Excel Office.js`
### Unit: Giai đoạn 5 (Ngày 21–25): Hạ tầng Phân tán Temporal/Outbox, Quan sát Đầu-Cuối OpenTelemetry/RUM, Kiểm toán Bảo mật OWASP, Kiểm thử Tổng lực & Phát hành v1.0 (5 ngày · chiến lược `component`)
- **Day 780** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 21/25: Cổng `API Gateway` Ngắt Mạch, Điều Phối Quy Trình Dài Ngày `Temporal.io` + `Transactional Outbox`/`BullMQ` & Đồng Bộ Cụm `WebSocket` Qua `Redis`
- **Day 781** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 22/25: Hệ Quan Sát Xuyên Suốt — Nối Mã Truy Vết Từ `RUM SDK` (`INP`/`LoAF` + Giải Mã `SourceMap` VLQ) Xuống `OpenTelemetry` Traces, Metrics & Nhật Ký `Pino`
- **Day 782** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 23/25: Kiểm Toán & Gia Cố Phòng Thủ Chủ Động Toàn Hệ Sinh Thái — `Trusted Types` CSP, Chống `CSRF`/`SSRF`/`Prototype Pollution`, Cô Lập IPC Desktop & Rào Chắn AI
- **Day 783** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 24/25: Chiến Dịch Kiểm Thử Tổng Lực — Cộng Tác Đa Trình Duyệt Với `Playwright` + `axe-core`, Hợp Đồng `Pact`, Bất Biến `fast-check` & Chịu Tải `Grafana k6`
- **Day 784** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 25/25: Đóng Gói `Docker` Multi-Stage, Hạ Tầng `SST v3` IaC, Đường Ống `CI/CD` Phát Hành Đa Nền Tảng Có Ký Chứng Thực, Hồ Sơ `ADR` & Lễ Tốt Nghiệp
