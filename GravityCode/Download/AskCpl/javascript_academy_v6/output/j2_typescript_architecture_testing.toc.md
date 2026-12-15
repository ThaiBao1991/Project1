# Giáo trình: Khóa 2: TypeScript Toàn Diện (TS 5 → TS 7 tsgo), Lập Trình Dòng Phản Ứng RxJS, Kiến Trúc Phần Mềm, Monorepo/Bundler, QA/Testing, k6 & RUM SDK

- **Lĩnh vực:** TypeScript Type-Level Programming, RxJS Reactive Streams, Clean Architecture, Monorepo Tooling, QA Testing & Observability SDKs
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 6 Chương · 83 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Thiết kế hệ kiểu chặt chẽ từ cơ bản tới Type-Level Programming, kết hợp xác thực biên lúc chạy qua Zod/Valibot/Standard Schema và trình biên dịch `tsgo`.
- Điều phối mượt mà các luồng sự kiện bất đồng bộ phức tạp bằng `RxJS` không rò rỉ bộ nhớ và kiểm thử chính xác bằng sơ đồ Marble.
- Áp dụng thực dụng kiến trúc `Hexagonal`, `DDD`, `CQRS`, mô hình `Result<T, E>` và quản trị Monorepo đa gói phát hành chuẩn `attw`.
- Vận hành tháp kiểm thử không chập chờn từ Unit, Hợp đồng `Pact`, Tiếp cận `axe-core`, Property-Based `fast-check`, Mutation `Stryker` tới `k6` và `RUM SDK`.

## Chương 1: Chương 1: Hệ Thống Kiểu TypeScript Từ Cơ Bản Tới Chặt Chẽ — Cấu Hình Nghiêm Ngặt, Thu Hẹp Kiểu, `satisfies` & Khai Báo `.d.ts` (Day 1–14 · Độ khó 2/5)
> **Mục tiêu:** Đi từng bước vững chắc từ cú pháp chú thích kiểu cơ bản tới tư duy kiểu cấu trúc (Structural Typing) và mô hình hóa nghiệp vụ không kẽ hở.
### Unit: Cú pháp kiểu nền tảng, Mô hình xóa kiểu lúc chạy, Cấu hình `tsconfig` chuẩn sản xuất & Tập hợp kiểu (7 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Chú Thích Kiểu Nền Tảng, Suy Diễn Kiểu Tự Động (`Type Inference`), Mảng, Tham Số Hàm & Giá Trị Trả Về
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bản Chất `Structural Typing`, Xóa Kiểu Lúc Chạy & Chạy Thẳng Tệp `.ts` Trên Node.js 24 (`erasableSyntaxOnly`)
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Mã Nhóm Cờ Kiểm Tra Nghiêm Ngặt Trong `tsconfig.json`: `strict`, `noUncheckedIndexedAccess` & `exactOptionalPropertyTypes`
- **Day 4** [concept · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Phân Giải Mô-đun Trong TypeScript: `moduleResolution: 'NodeNext'` vs `'Bundler'` & Cờ `verbatimModuleSyntax`
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lý Thuyết Tập Hợp Kiểu: Kiểu Vũ Trụ `unknown` (Thay Thế `any`), Kiểu Rỗng `never` & Kiểm Tra Vét Cạn (`assertNever`)
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Đối Chiếu Chuyên Sâu `interface` Với `type` Alias, Chữ Ký Chỉ Mục (`Index Signatures`) & Kế Thừa Giao Diện
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bất Biến Cấp Kiểu Với `readonly` Sâu, Bộ Giá Trị Có Nhãn (`Labeled Tuples`) & Khẳng Định Hằng `as const` Thay Cho `enum`
### Unit: Kiểu đại số Discriminated Unions, Thu hẹp kiểu nâng cao, Toán tử `satisfies`, Overloads & Tệp `.d.ts` (7 ngày · chiến lược `component`)
- **Day 8** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Hóa Nghiệp Vụ Bằng `Discriminated Unions` (Kiểu Đại Số) — Khiến Trạng Thái Vô Lý Không Thể Biểu Diễn
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Dòng Điều Khiển (`CFA`), Hàm Bảo Vệ Kiểu `x is T` Tự Suy Diễn & Hàm Khẳng Định `asserts x is T`
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Toán Tử `satisfies`: Vừa Khóa Chặt Lược Đồ Khung Vừa Giữ Trọn Kiểu Cụ Thể Của Từng Khóa Con
- **Day 11** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chữ Ký Hàm Đa Hình (`Function Overloads`), Tham Số Ảo `this` & Thiết Kế Lớp Trừu Tượng `abstract` Trong TS
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết Tệp Khai Báo `.d.ts` Cho Gói JS Thuần, `Declaration Merging` & Mở Rộng Mô-đun `Module Augmentation`
- **Day 13** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ 8 Lỗ Hổng Ép Kiểu Nguy Hiểm Trong TS: Lạm Dụng `as T`, Hậu Tố `!` & Ghi Đè Mảng Hiệp Biến
- **Day 14** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Cấu Hình Nghiêm Ngặt, `Discriminated Unions`, `Narrowing` & `satisfies`

## Chương 2: Chương 2: Lập Trình Cấp Kiểu (`Type-Level Programming`) — Generics, Variance, `infer`, Mapped & Template Literal Types, `Zod`/`Valibot` & `TS 7 tsgo` (Day 15–29 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ khả năng tính toán kiểu lúc biên dịch, đồng bộ liền mạch với kiểm duyệt dữ liệu lúc chạy và trình biên dịch gốc tốc độ cao `tsgo`.
### Unit: Generics ràng buộc sâu, Utility Types, Phương sai `in`/`out`, Conditional Types, `infer`, Mapped Types & Template Literal Types (8 ngày · chiến lược `component`)
- **Day 15** [concept · 60p · 🖼️ `diagram_mermaid`]: Nhập Môn `Generics` Trong TypeScript: Tham Số Kiểu, Giá Trị Mặc Định & Ràng Buộc Hợp Đồng Qua `extends`
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Generics Nâng Cao: Ràng Buộc Chéo `keyof`, Truy Cập Kiểu Theo Chỉ Mục `T[K]` & Tham Số Kiểu Hằng `<const T>`
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Lại Hệ `Utility Types` Chuẩn & Chế Tạo Biến Thể Khắt Khe (`StrictOmit`, `DeepReadonly`)
- **Day 18** [concept · 60p · 🖼️ `diagram_mermaid`]: Phương Sai Kiểu Thực Chiến: Hiệp Biến (`out`), Phản Biến (`in`), Bất Biến & Cờ `strictFunctionTypes`
- **Day 19** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểu Điều Kiện `Conditional Types`, Luật Phân Phối Trên Kiểu Hợp & Lọc Thành Phần Bằng `[T] extends [U]`
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trích Xuất Kiểu Nội Tại Với Từ Khóa `infer` & Kỹ Thuật Đệ Quy Kiểu Có Đuôi (`Tail-Recursive Types`)
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biến Đổi Cấu Trúc Đối Tượng Bằng `Mapped Types`: Đổi Tên Khóa Qua `as` & Gỡ Bỏ Bổ Từ `-readonly` / `-?`
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Cú Pháp Chuỗi Lúc Biên Dịch Với `Template Literal Types`: Tách Tham Số Đường Dẫn & Đổi Kiểu Chữ
### Unit: Branded Types & NoInfer, Xác thực biên Zod / Valibot / Standard Schema, TypeScript Compiler API & Tối ưu tốc độ với `TS 7 tsgo` (7 ngày · chiến lược `component`)
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giả Lập Kiểu Định Danh Với `Branded Types` & Tiện Ích Chặn Suy Diễn Sai Chỗ `NoInfer<T>`
- **Day 24** [concept · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Dữ Liệu Biên Với `Zod` (Phần 1): Đối Tượng, Hợp Phân Biệt, Suy Diễn `z.infer` & Kiểm Duyệt Biến Môi Trường
- **Day 25** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Dữ Liệu Biên Với `Zod` (Phần 2): Đường Ống Chuyển Đổi `pipe`/`transform` & Kiểm Tra Chéo `superRefine`
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Dung Lượng Gói Phía Khách Với `Valibot` (< 1.5KB) & Giao Ước Chung Đa Thư Viện `Standard Schema v1`
- **Day 27** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Khai Thác `TypeScript Compiler API` (`ts.createProgram` & `TypeChecker`): Đọc Chữ Ký Kiểu Để Tự Sinh Tài Liệu Và Bộ Kiểm Tra
- **Day 28** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Hiệu Năng Kiểu (`--generateTrace`), Cờ `isolatedDeclarations` & Trình Biên Dịch Gốc Đa Nhân `TypeScript 7` (`tsgo`)
- **Day 29** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Lập Trình Cấp Kiểu, `Branded Types`, `Standard Schema` & Tối Ưu `tsgo`

## Chương 3: Chương 3: Lập Trình Phản Ứng Dòng Sự Kiện Với `RxJS` — Observables, Subjects, Toán Tử Làm Phẳng, Áp Lực Ngược & Kiểm Thử `Marble` (Day 30–38 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ tư duy xử lý luồng sự kiện bất đồng bộ phức tạp theo thời gian — nền tảng cốt lõi trong Angular, NestJS, WebSocket và bảng giao dịch trực tuyến.
### Unit: Observable đẩy đa giá trị, Subjects & Multicasting, 4 toán tử làm phẳng, Điều tiết thời gian, Tự viết toán tử riêng & Kiểm thử Marble (9 ngày · chiến lược `component`)
- **Day 30** [concept · 60p · 🖼️ `diagram_mermaid`]: Bản Chất `Observable`, Vòng Đời Hủy Dọn `Subscription` & Phân Biệt Dòng Lạnh (`Cold`) Với Dòng Nóng (`Hot`)
- **Day 31** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Các Toán Tử Khởi Tạo Dòng Sự Kiện (`fromEvent`, `interval`, `defer`) & Tổ Hợp Đường Ống `pipe()` Có Kiểu Mạnh
- **Day 32** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Đa Người Nghe Với `Subject`, `BehaviorSubject`, `ReplaySubject` & Chia Sẻ Luồng Qua `shareReplay`
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Biệt & Thực Chiến 4 Toán Tử Làm Phẳng: `switchMap`, `mergeMap`, `concatMap` & `exhaustMap`
- **Day 34** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ghép Trộn Nhiều Luồng Đồng Bộ Trạng Thái Với `combineLatest`, `withLatestFrom` & `forkJoin` Trong `RxJS`
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Soát Áp Lực Sự Kiện Dày Đặc Theo Thời Gian Với `debounceTime`, `auditTime` & Gom Lô `bufferTime`
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chiến Lược Hồi Phục Lỗi Không Đứt Dòng Chính (`catchError`, `retry` Có Trễ Tăng Dần) & Tự Viết `Pipeable Operator` Có Kiểu Mạnh
- **Day 37** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Dòng Thời Gian Bằng `TestScheduler` (`Marble Diagrams`) & Săn Lùng Bẫy Rò Rỉ `Subscription` (`takeUntil`)
- **Day 38** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `Observable`, `Subjects`, Toán Tử Làm Phẳng, Hồi Phục Lỗi & Kiểm Thử `Marble`

## Chương 4: Chương 4: Kiến Trúc Phần Mềm (`SOLID`, `Hexagonal`, `DDD`, `CQRS`), Lập Trình Hàm (`Option`/`Result`/`Effect`) & Design Patterns Trong TS (Day 39–50 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng phần mềm có cấu trúc trong sáng, dễ kiểm thử cô lập và giữ tốc độ phát triển tính năng bền vững nhiều năm.
### Unit: Nguyên lý SOLID thực dụng, Đường ray `Option`/`Result`, Hệ thống `Effect`, IoC/DI nhẹ & Các mẫu thiết kế GoF hiện đại hóa (6 ngày · chiến lược `component`)
- **Day 39** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Áp Dụng Thực Dụng 5 Nguyên Lý `SOLID` & Ưu Tiên Tổ Hợp Giao Diện Nhỏ Hơn Cây Kế Thừa Sâu Trong TypeScript
- **Day 40** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Định Hướng Đường Ray: Tự Xây Dựng `Option<T>` & `Result<T, E>` Thay Thế Giá Trị Rỗng Và Lệnh `throw` Ngầm
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Tác Dụng Phụ Có Kiểu (`Effect-TS` Pattern): Quản Lý Phụ Thuộc Theo Ngữ Cảnh, Hợp Kiểu Lỗi & Đồng Thời Có Cấu Trúc
- **Day 42** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Design Patterns Khởi Tạo Trong TS: `Step-Builder` Khóa Thứ Tự Gọi Bằng Hệ Kiểu & Nhà Máy Đa Hình `Factory`
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Design Patterns Cấu Trúc Trong TS: `Adapter` Chuẩn Hóa Nhà Cung Cấp Ngoài, Hàm `Decorator` & Lớp Vỏ `Facade`
- **Day 44** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Design Patterns Hành Vi Trong TS: `Strategy` Hàm, `Command` Hoàn Tác `Undo/Redo` & Máy Trạng Thái Có Kiểu
### Unit: Kiến trúc Hexagonal (Ports & Adapters), DDD Chiến thuật, CQRS + Event Sourcing nền tảng & Cưỡng chế ranh giới tự động (6 ngày · chiến lược `component`)
- **Day 45** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Hexagonal (Ports & Adapters)` & `Clean Architecture`: Đảo Ngược Phụ Thuộc Giữa Miền Nghiệp Vụ Và Hạ Tầng
- **Day 46** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Domain-Driven Design (DDD)` Chiến Thuật: `Value Objects` Tự Xác Thực, `Aggregate Root` Bảo Vệ Bất Biến & `Domain Events`
- **Day 47** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tách Biệt Mô Hình Đọc/Ghi `CQRS` & Nguyên Lý Lưu Trữ Theo Chuỗi Sự Kiện (`Event Sourcing` + Chiếu Bản Đọc `Projections`)
- **Day 48** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổ Chức `Modular Monolith` Theo Lát Cắt Dọc (`Vertical Slices`) & Cưỡng Chế Ranh Giới Mô-đun Tự Động Với `dependency-cruiser`
- **Day 49** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Lỗi Kiến Trúc Thực Tế: Mô Hình Miền Thiếu Máu (`Anemic Domain`), Rò Rỉ ORM Ra Giao Diện & Trừu Tượng Hóa Quá Sớm
- **Day 50** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Đường Ray `Result`, Kiến Trúc `Hexagonal`, `DDD`/`CQRS` & Rào Chắn Phụ Thuộc

## Chương 5: Chương 5: Quản Trị Monorepo (`pnpm`/`Turborepo`), Bundlers Hiện Đại (`esbuild`, `Vite 6`, `Rolldown`), `Biome`/`ESLint 9` & Xuất Bản `npm`/`JSR` (Day 51–62 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ toàn bộ hạ tầng xây dựng, biên dịch tăng dần, kiểm tra mã tĩnh nhận biết kiểu và đóng gói thư viện chuẩn công nghiệp.
### Unit: Kho lưu trữ pnpm, Biên dịch tăng dần TS Project References, Đồ thị Turborepo, Vite 6, Rolldown & Biome + ESLint 9 (7 ngày · chiến lược `component`)
- **Day 51** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Kho Lưu Trữ `pnpm`, Cô Lập Symlink Chống Phụ Thuộc Ma, `Workspaces` & Đồng Bộ Phiên Bản Với `catalog:`
- **Day 52** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biên Dịch Tăng Dần Với `TypeScript Project References` (`composite: true`) & Điều Phối Đồ Thị Tác Vụ Đệm Thông Minh Bằng `Turborepo`
- **Day 53** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Tốc Độ Của `esbuild`: Tiền Đóng Gói Phụ Thuộc, Chuyển Đổi Cú Pháp `.ts`/`.tsx` & Ranh Giới Kiểm Tra Kiểu
- **Day 54** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Vite 6`: Phục Vụ Native ESM Tức Thì, `Environment API` Đa Đích & Giao Thức Cập Nhật Nóng `HMR` Giữ Trạng Thái
- **Day 55** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trình Đóng Gói Tốc Độ Rust `Rolldown`, Chia Nhỏ Gói Thông Minh (`manualChunks`), `sideEffects: false` & Trực Quan Hóa Bundle
- **Day 56** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Hóa Định Dạng & Kiểm Tra Tĩnh Tốc Độ Mili-Giây Trên Toàn Kho Mã Với `Biome` Thay Thế Chuỗi Công Cụ Cũ
- **Day 57** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Tĩnh Nhận Biết Hệ Kiểu Sâu Với `ESLint 9 Flat Config` & `typescript-eslint` (Bắt Lỗi Quên `await` Promise)
### Unit: Bản đồ xuất `exports` đa điều kiện, Kiểm định gói với `attw`/`publint`, SourceMaps, `Changesets` & Xuất bản `npm` / `JSR` (5 ngày · chiến lược `component`)
- **Day 58** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Bản Đồ Xuất `package.json` `exports` Đa Điều Kiện Cho ESM, Trình Đóng Gói, Browser & Edge Runtime
- **Day 59** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Nạp Kép Trạng Thái (`Dual Package Hazard`) & Kiểm Định Gói Tự Động Với `attw` / `publint`
- **Day 60** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Thư Viện Sạch Kèm `SourceMap` Chính Xác Bằng `tsup` & Kiểm Chứng Thực Tế Gói Đóng Thử `.tgz`
- **Day 61** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Phiên Bản SemVer Bằng `Changesets` & Xuất Bản Có Chứng Thực Nguồn Dựng Lên `npm` / `JSR`
- **Day 62** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Monorepo `pnpm`/`Turborepo`, `Vite`/`Rolldown`, `Biome` & Đóng Gói Chuẩn `attw`

## Chương 6: Chương 6: Kỹ Nghệ QA & Kiểm Thử 7 Tầng (`Vitest`, `MSW`, `Pact`, `Playwright` + `axe-core`, `fast-check`, `Stryker`, `k6`, `RUM`) & Capstone (Day 63–83 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng lưới an toàn kiểm thử không chập chờn, khóa hợp đồng API, tự động kiểm tra tiếp cận, bắn tải chịu đựng và tự viết SDK giám sát thực địa.
### Unit: Chu trình TDD thực chiến, Kiểm thử đơn vị với Vitest, Giả lập tầng mạng MSW v2, Testing Library & Kiểm thử hợp đồng Pact/OpenAPI (6 ngày · chiến lược `component`)
- **Day 63** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Chu Trình `TDD` (Red–Green–Refactor) & Tổ Chức Bài Kiểm Thử Đơn Vị Rõ Nghĩa Trên `Vitest`
- **Day 64** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cô Lập Phụ Thuộc Trong `Vitest`: Phân Biệt Test Doubles (`Stub`/`Spy`) & Điều Khiển Thời Gian Bằng `useFakeTimers`
- **Day 65** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chặn & Mô Phỏng Tầng Mạng Chuẩn Fetch Với `MSW v2`: Kịch Bản Trễ Mạng, Lỗi Tạm Thời `503` & Dòng Sự Kiện `SSE`
- **Day 66** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tương Tác Giao Diện Theo Vai Trò Tiếp Cận Với `Testing Library` (`getByRole`) & `user-event`
- **Day 67** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Hợp Đồng Hướng Người Tiêu Dùng Với `Pact`: Ghi Nhận Kỳ Vọng Phía Khách & Xác Minh Tự Động Phía Máy Chủ
- **Day 68** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Chứng Khớp Đặc Tả `OpenAPI 3.1` Tự Động & Phát Hiện Thay Đổi Phá Vỡ Tương Thích Ngược Trên CI
### Unit: Playwright E2E đa trình duyệt, Kiểm thử tiếp cận `axe-core`, Hồi quy thị giác, Property-Based `fast-check`, Đột biến `Stryker` & Diệt Flaky (7 ngày · chiến lược `component`)
- **Day 69** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nền Tảng `Playwright` E2E: Bộ Định Vị Bền Vững (`Locators`), Cơ Chế Tự Động Chờ & Tổ Chức `Page Object Model`
- **Day 70** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nâng Cao `Playwright`: `Fixtures` Có Kiểu, Tái Sử Dụng Phiên Đăng Nhập Song Song & Gỡ Lỗi Bằng `Trace Viewer`
- **Day 71** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tiếp Cận Tự Động Trên Trình Duyệt Thật Với `@axe-core/playwright` (Chuẩn `WCAG 2.2` AA) & Duyệt Phím `Tab`
- **Day 72** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Hồi Quy Thị Giác Đa Khung Nhìn Với `toHaveScreenshot`: Che Vùng Dữ Liệu Động & Cố Định Phông Chữ Trên Docker
- **Day 73** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Theo Tính Chất Bất Biến Với `fast-check`: Sinh Dữ Liệu Ngẫu Nhiên Phức Hợp & Tự Thu Nhỏ Ca Lỗi (`Shrinking`)
- **Day 74** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Định Chất Lượng Của Chính Bộ Test Bằng Kiểm Thử Đột Biến Với `StrykerJS` (Săn Lùng Đột Biến Sống Sót)
- **Day 75** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phẫu Thuật Diệt Tận Gốc Bài Kiểm Thử Chập Chờn (`Flaky Tests`): Đua Thời Gian, Lệch Múi Giờ, Ô Nhiễm Dữ Liệu Chung & Cổng Mạng
### Unit: Kiểm thử chịu tải Grafana k6, Ngâm tải Soak Test, Kiểm thử tiêm lỗi Chaos, Tự viết RUM + SourceMap SDK & Đồ án Khóa 2 (8 ngày · chiến lược `component`)
- **Day 76** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Chịu Tải Bằng JS Với `Grafana k6` (Phần 1): Mô Hình Lưu Lượng Mở `constant-arrival-rate` & Cổng Ngưỡng `P95`/`P99`
- **Day 77** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Chịu Tải `Grafana k6` (Phần 2): Kịch Bản Dồn Tải Đột Biến (`Spike Test`) & Ngâm Tải Dài Giờ Săn Rò Rỉ Bộ Nhớ (`Soak Test`)
- **Day 78** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Chịu Lỗi Hỗn Loạn (`Fault Injection`): Chủ Động Tiêm Độ Trễ Cao, Đứt Kết Nối Ngang & Đầy Đĩa Để Xác Minh Khả Năng Tự Hồi Phục
- **Day 79** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo `RUM SDK` Siêu Nhẹ: `PerformanceObserver` Đo Chỉ Số Thực Địa, Chẩn Đoán Khung Trễ `LoAF` & Gửi Lô Tin Cậy Qua `sendBeacon`
- **Day 80** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo SDK Bắt Lỗi Toàn Cục, Dấu Chân Thao Tác (`Breadcrumbs`) & Bộ Giải Mã `SourceMap` (`VLQ`) Về Dòng TypeScript Gốc
- **Day 81** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Tháp Kiểm Thử 7 Tầng, Hợp Đồng `Pact`, Tiếp Cận `axe-core`, `k6` & `RUM SDK`
- **Day 82** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Phần 1): Kiến Trúc Monorepo `pnpm` + `Turborepo` Cho Nền Tảng Cờ Tính Năng Tất Định (`TypedFlagMonorepo`)
- **Day 83** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Phần 2): Ghép `RUM` + `SourceMap` SDK Đo Tác Động Cờ, Kiểm Thử Hợp Đồng/Tiếp Cận/Bất Biến & Vượt Cổng Chịu Tải `k6`
