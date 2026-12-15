# Giáo trình: Khóa 3: Đại Toàn Thư Frontend (React 19, Next, Vue 3.5/Nuxt, Svelte 5, Angular, Solid, Astro, Qwik), UI System/Storybook 8, SEO, Motion & Local-First

- **Lĩnh vực:** Multi-Framework Frontend Engineering, RSC/SSR/SEO, Headless UI & Storybook, Web Motion/SVG, PWA & Local-First CRDT/SQLite
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 9 Chương · 124 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Làm chủ chuyên sâu cả React 19/Next.js, Vue 3.5/Nuxt, Svelte 5/SvelteKit, Angular Signals, SolidJS, Astro 5, Qwik, Lit và Micro-Frontends.
- Xây dựng hệ thống thành phần doanh nghiệp với Radix/shadcn, biểu mẫu lớn, bảng ảo 100.000 dòng, kéo-thả tiếp cận `dnd-kit` và kiểm thử tương tác trên `Storybook 8`.
- Tối ưu hóa SEO kỹ thuật (`JSON-LD`, Sitemap lớn, OG động), khả năng tiếp cận `WCAG 2.2`, đa ngôn ngữ hai chiều và chỉ số `INP`/`LCP`/`CLS`.
- Kiến trúc ứng dụng `PWA` và `Local-First` tốc độ 0ms hoạt động ngoại tuyến hoàn hảo bằng `CRDT Yjs` và `SQLite WASM` trên `OPFS`.

## Chương 1: Chương 1: Làm Chủ `React 19` Từ Tư Duy Thành Phần Đến Ruột `Fiber`, `React Compiler`, `Concurrent UI` & `Actions` (Day 1–18 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từng bước từ mô hình giao diện khai báo, quản lý biểu mẫu/trạng thái cơ bản tới kiến trúc hai cây Fiber, trình biên dịch tự ghi nhớ và Headless UI.
### Unit: Tư duy khai báo JSX, Bản chụp trạng thái & Khóa `key`, Nâng trạng thái, Ruột Fiber Lanes, Danh sách liên kết Hooks & Custom Hooks (8 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Tư Duy Giao Diện Khai Báo $UI = f(State)$, Biên Dịch `JSX` Sang Cây Phần Tử & Thiết Kế Hợp Đồng `Props` Rõ Nghĩa
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Trạng Thái Như Bản Chụp Nhanh (`State Snapshot`), Gom Lô Cập Nhật Tự Động & Vai Trò Sống Còn Của Khóa `key` Ổn Định
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển Ô Nhập Liệu, Nguồn Sự Thật Duy Nhất, Nâng Trạng Thái Lên Cha Chung & Tính Toán Trạng Thái Dẫn Xuất Lúc Render
- **Day 4** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Kiến Trúc Hai Cây Của `React Fiber` (`current` vs `workInProgress`), Mô Hình Ưu Tiên `Lanes` & Render vs Commit Phase
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Mảng Liên Kết `memoizedState` Của Hooks & Nguyên Tắc Vàng 'Khi Nào Không Cần Tới `useEffect`'
- **Day 6** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hệ Thống `Custom Hooks` Cấp Thư Viện: Tương Thích Chạy Kép `StrictMode`, Hợp Nhất Tham Chiếu & Trả Về API Gọn
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồng Bộ Kho Dữ Liệu Ngoài Chống Xé Hình Khung Vẽ Với `useSyncExternalStore` Cho Cả Trình Duyệt Lẫn SSR
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Luồng Sự Kiện Phức Hợp Với `useReducer` & Tách Kênh Đọc/Ghi Trong `Context` Ngăn Vẽ Lại Toàn Cây
### Unit: React Compiler, Điểm mới React 19, Concurrent UI, Form Actions/Optimistic & Mẫu thiết kế Headless Primitives (10 ngày · chiến lược `component`)
- **Day 9** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Mã `React Compiler` (Tự Động Ghi Nhớ Lúc Biên Dịch) Kết Hợp Hạ Thấp Trạng Thái & Truyền Cây Qua Khe `children`
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điểm Mới `React 19` (Phần 1): Truyền `ref` Như Prop Thường, Hàm Thu Hồi Trong `ref` Callback & Thẻ Siêu Dữ Liệu Bản Địa
- **Day 11** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điểm Mới `React 19` (Phần 2): Đẩy Lớp Giao Diện Nổi Bằng `createPortal` & Cô Lập Vùng Sập Giao Diện Với `ErrorBoundary`
- **Day 12** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Diện Đồng Thời Không Khựng Phím Với `useTransition` & Làm Trễ Có Kiểm Soát Vùng Nặng Bằng `useDeferredValue`
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Ranh Giới Chờ Dữ Liệu Với `<Suspense>` Phân Cấp & Hàm Đọc Đa Năng `use()` Trong React 19
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Biểu Mẫu Bất Đồng Bộ Mới Trong React 19: Thuộc Tính Form `action`, `useActionState` & Trạng Thái Nút Gửi `useFormStatus`
- **Day 15** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phản Hồi Tức Thì 0 Mili-Giây Với `useOptimistic`: Cập Nhật Giao Diện Trước Khi Mạng Trả Lời & Hoàn Tác Êm Khi Thất Bại
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Thành Phần Cấp Thư Viện: `Compound Components` & Hợp Nhất Thuộc Tính/Sự Kiện Qua Mẫu `Slot` (`asChild`)
- **Day 17** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong React: `Stale Closure` Trong Bộ Hẹn Giờ, Lệch Cây `Hydration Mismatch` (`useId`) & Đua Mạng Khi Đổi Tab
- **Day 18** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `React Fiber`, `React Compiler`, `Concurrent UI`, `Actions` & `Headless Patterns`

## Chương 2: Chương 2: `Next.js` App Router Toàn Diện — `RSC`, Tuyến Nâng Cao, `PPR`, Safe Server Actions, `'use cache'` & Kỹ Nghệ `SEO` Kỹ Thuật (Day 19–32 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ mô hình kết hợp Máy chủ – Máy khách an toàn, kiểm soát bộ nhớ đệm theo thẻ và tối ưu SEO kỹ thuật đạt chuẩn cổng thương mại lớn.
### Unit: Giao thức Flight của RSC, Layouts & Ranh giới lỗi, Parallel/Intercepting Routes, Streaming & Partial Prerendering (PPR) (5 ngày · chiến lược `component`)
- **Day 19** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `React Server Components` (`RSC`), Định Dạng Dòng `Flight` & Bảo Vệ Khóa Bí Mật Bằng Gói `server-only`
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cây Định Tuyến `App Router`: Khung Bền Vững `Nested Layouts`, Nhóm Tuyến Đường `(group)` & Ranh Giới Lỗi Từng Phân Khu
- **Day 21** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Định Tuyến Khe Song Song `Parallel Routes` (`@analytics`, `@team`): Tải Độc Lập, Bắt Lỗi Riêng & Hiển Thị Có Điều Kiện Theo Vai Trò
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đánh Chặn Đường Dẫn Với `Intercepting Routes` `(.)`: Hộp Xem Nhanh Có URL Chia Sẻ Được & Giữ Ngữ Cảnh Trang Đứng Sau
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xóa Thác Nước Truy Vấn (`Request Waterfall`), Đẩy Luồng HTML `<Suspense>` & Kiến Trúc `Partial Prerendering (PPR)`
### Unit: Safe Server Actions, Bộ nhớ đệm `'use cache'` / `cacheTag`, Edge Middleware, SEO kỹ thuật JSON-LD/Satori OG & Gỡ bẫy RSC (9 ngày · chiến lược `component`)
- **Day 24** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `Server Actions` Chuẩn Phòng Thủ: Kiểm Tra Phiên Tập Trung, Lược Đồ `Zod` & Tránh Bẫy Đóng Gói Biến Nhạy Cảm Trong Closure
- **Day 25** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Bộ Nhớ Đệm Tường Minh Mới Trong Next.js: Chỉ Thị `'use cache'`, Cấu Hình Vòng Đời `cacheLife` & Phân Biệt Đệm Chung vs Riêng
- **Day 26** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Mới Đúng Mảnh Dữ Liệu Vừa Đổi Theo Thẻ Với `cacheTag`, `revalidateTag` & Đối Chiếu Với `revalidatePath`
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Edge Middleware` Thực Chiến: Định Tuyến Đa Ngôn Ngữ, Phân Nhánh Thử Nghiệm Không Nháy Trang & Kiểm Tra Nhẹ
- **Day 28** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Ảnh/Phông Chữ Không Giật Với `next/image` & `next/font` Kết Hợp Điểm Cuối Đẩy Luồng `Route Handlers`
- **Day 29** [concept · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `SEO Kỹ Thuật` (Phần 1): Siêu Dữ Liệu Động, Thẻ Chuẩn `canonical` & Dữ Liệu Cấu Trúc `JSON-LD`
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `SEO Kỹ Thuật` (Phần 2): Vẽ Ảnh Thẻ Chia Sẻ Động Bằng `ImageResponse` (`Satori` Tiếng Việt) & Sitemap Phân Mảnh Triệu Đường Dẫn
- **Day 31** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đo Lường Sản Phẩm Tôn Trọng Quyền Riêng Tư & Gỡ Bẫy Thực Tế Trong `Next.js RSC` (Phình Tải Trọng Flight, Lộ Trường CSDL & Kẹt Đệm)
- **Day 32** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `RSC`, `PPR`, `Safe Server Actions`, `'use cache'` & `SEO Kỹ Thuật` Trong `Next.js`

## Chương 3: Chương 3: Quản Trị Trạng Thái Đa Tầng, `Headless UI` (`Radix`/`shadcn`), Form/Bảng Lớn, Kéo-Thả & Tài Liệu Hóa Với `Storybook 8` (Day 33–48 · Độ khó 2/5)
> **Mục tiêu:** Trang bị trọn bộ vũ khí xây dựng các ứng dụng quản trị doanh nghiệp giàu tương tác và quy trình phát triển thành phần cô lập.
### Unit: Đồng bộ máy chủ TanStack Query, URL có kiểu TanStack Router, Kho Zustand, Nguyên tử Jotai & Máy trạng thái XState v5 (6 ngày · chiến lược `component`)
- **Day 33** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `TanStack Query v5` (Phần 1): Nhà Máy Khóa Phân Cấp `queryOptions`, Vòng Đời `staleTime` vs `gcTime` & Nạp Trước Khi Rê Chuột
- **Day 34** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `TanStack Query v5` (Phần 2): Cuộn Vô Tận Hai Chiều `useInfiniteQuery` & Đột Biến Lạc Quan Đa Bảng Có Hoàn Tác Tự Động
- **Day 35** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biến Thanh Địa Chỉ Thành Kho Trạng Thái Có Kiểu Với `TanStack Router`: Kiểm Duyệt Lược Đồ `Search Params` & Tải Dữ Liệu Tuyến Song Song
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Trạng Thái Giao Diện Toàn Cục Với `Zustand`: Mô Hình Cắt Lát `Slices`, Chọn Lọc Chống Vẽ Thừa `useShallow` & Lưu Bền Có Di Trú Phiên Bản
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Trạng Thái Nguyên Tử Từ Dưới Lên Với `Jotai`: `atom`, Nguyên Tử Dẫn Xuất Bất Đồng Bộ & `atomFamily` Cho Bảng Công Thức
- **Day 38** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Nghiệp Vụ Phức Tạp Bằng `XState v5`: Máy Trạng Thái Phân Cấp/Song Song, Điều Kiện `Guards` & Hệ Sinh Thái `Actor`
### Unit: Kiến trúc Radix UI / shadcn, Form lớn, Lưới 100k dòng TanStack Table, Kéo-thả dnd-kit & Phát triển thành phần với Storybook 8 (10 ngày · chiến lược `component`)
- **Day 39** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Sở Hữu Mã Nguồn Kiểu `shadcn/ui` Trên Nền `Radix Primitives` / `React Aria`: Quản Lý Tiêu Điểm, Lớp Nổi & Chủ Đề Hóa
- **Day 40** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Mẫu Lớn Hiệu Năng Cao (Phần 1): `React Hook Form` Kết Hợp `Zod` Resolver, Mảng Trường Động `useFieldArray` & Cách Ly Render Ô Nhập
- **Day 41** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biểu Mẫu Lớn Hiệu Năng Cao (Phần 2): `TanStack Form` An Toàn Kiểu Sâu, Xác Thực Chéo Bất Đồng Bộ Có Hủy & Trình Hướng Dẫn Đa Bước Lưu Nháp
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Bảng Quản Trị Với `TanStack Table`: Mô Hình Cột Có Kiểu, Sắp Xếp Đa Cột, Lọc Phân Diện, Ghim Cột Trái/Phải & Nhóm Hàng Mở Rộng
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ảo Hóa Hai Chiều Hàng & Cột Với `TanStack Virtual`: Cuộn Mượt 100.000 Dòng Dữ Liệu Có Chiều Cao Động & Sửa Nhanh Trực Tiếp Tại Ô
- **Day 44** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Kéo-Thả Đa Danh Sách & Cây Phân Cấp Chuẩn Tiếp Cận Với `dnd-kit` (Hỗ Trợ Đồng Thời Chuột, Màn Hình Cảm Ứng & Phím Cách/Mũi Tên)
- **Day 45** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Triển & Kiểm Thử Thành Phần Cô Lập Với `Storybook 8`: Định Dạng `CSF 3.0`, Hàm Kịch Bản Tương Tác `play` & Kiểm Tra Tiếp Cận Tự Động
- **Day 46** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Bảng Điều Khiển Biểu Đồ Đáp Ứng & Thẻ Chỉ Số `KPI` Trong React Với `Recharts` / `Visx` Không Giật Khung Hình
- **Day 47** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế: Chép Dữ Liệu Máy Chủ Sang `useState`, Mất Tiêu Điểm Ô Nhập Khi Cuộn Ảo & Xung Đột Kéo-Thả Với Vuốt Cuộn Trên Điện Thoại
- **Day 48** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `TanStack Suite`, `Zustand`/`XState`, `Radix`/`shadcn`, `dnd-kit` & `Storybook 8`

## Chương 4: Chương 4: Làm Chủ Chuyên Sâu Hệ Sinh Thái `Vue 3.5+`, `Pinia`, `Vue Router`, `Vapor Mode` & Full-Stack `Nuxt` (`Nitro`) (Day 49–65 · Độ khó 2/5)
> **Mục tiêu:** Đi bài bản đầy đủ 16 ngày từ gốc phản ứng Proxy của Vue 3.5+ tới kiến trúc ứng dụng lớn với Pinia, Vapor Mode không VDOM và khung Full-Stack Nuxt.
### Unit: Cú pháp SFC & PatchFlags, Hệ phản ứng Proxy của Vue 3.5+, Watchers, Composables, Generic Components, Pinia, Vue Router & Vapor Mode (10 ngày · chiến lược `component`)
- **Day 49** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Single-File Component (`.vue`), Cờ Tối Ưu Tĩnh Của Trình Biên Dịch (`PatchFlags`) & Hệ Thống Directives Cốt Lõi
- **Day 50** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Thành Phần Trong Vue 3.5+: Giải Nén `Props` Giữ Nguyên Tính Phản Ứng, Sự Kiện Có Kiểu `defineEmits` & Ràng Buộc Hai Chiều Sạch Với `defineModel`
- **Day 51** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Hệ Phản Ứng Dựa Trên `Proxy`: Khác Biệt `ref` vs `reactive` & Tối Ưu Dữ Liệu Lớn Bằng `shallowRef`
- **Day 52** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thuộc Tính Dẫn Xuất Có Bộ Đệm `computed`, Phân Biệt `watch` vs `watchEffect` & Hủy Truy Vấn Cũ Với `onWatcherCleanup`
- **Day 53** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `Composables` Cấp Thư Viện (Chuẩn `VueUse`): Chuẩn Hóa Đầu Vào Bằng `toValue()` & Gom Thu Hồi Theo `effectScope`
- **Day 54** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thành Phần Tổng Quát `generic='T'` & Truyền Dữ Liệu Ngược Qua `Scoped Slots` Có Kiểu Mạnh Trong `Vue 3.5`
- **Day 55** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tiêm Phụ Thuộc Cây Giao Diện Với `Provide / Inject` (`InjectionKey`) & Giữ Trạng Thái Đa Màn Bằng `<KeepAlive>`
- **Day 56** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Trạng Thái Ứng Dụng Lớn Với `Pinia`: Tổ Chức `Setup Stores`, Tổ Hợp Chéo Giữa Các Kho & Viết Plugin Đồng Bộ/Hoàn Tác
- **Day 57** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Định Tuyến Có Kiểu Tự Sinh & Tải Dữ Liệu Tuyến Song Song Với `Vue Router` (`Data Loaders` & `Navigation Guards`)
- **Day 58** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Vue Vapor Mode` Không Virtual DOM: Cách Trình Biên Dịch Sinh Lệnh Gắn Kết Tín Hiệu Thẳng Vào Nút DOM Thực
### Unit: Full-Stack Nuxt Layers, Tải dữ liệu SSR không chớp, Máy chủ Nitro/h3, Dựng lai `routeRules`, Bảo mật phiên & Gỡ bẫy hệ sinh thái Vue (7 ngày · chiến lược `component`)
- **Day 59** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Mô-đun Hóa Dự Án Lớn Với `Nuxt Layers`, Quy Ước Tự Động Nạp Có Kiểu & Quản Lý Cấu Hình `runtimeConfig` An Toàn
- **Day 60** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tải Dữ Liệu Chuẩn SSR Trong Nuxt Với `useFetch` & `useAsyncData`: Chống Gọi Kép Máy Chủ–Trình Duyệt & Thu Gọn Tải Trọng Hydration
- **Day 61** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Máy Chủ `Nitro` & `h3` Bên Dưới Nuxt: Viết API Có Suy Diễn Kiểu Tự Động, Kho Đa Đích `unstorage` & Đóng Gói Chạy Mọi Cloud/Edge
- **Day 62** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chiến Lược Dựng Lai Từng Đường Dẫn Trong `Nuxt` Với `routeRules`: Kết Hợp Trang Tĩnh, `ISR`, `SWR` & Khu Vực SPA
- **Day 63** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Phiên Đăng Nhập Cookie `HttpOnly`, Route Middleware Bảo Vệ Tuyến & Phân Quyền An Toàn Trên `Nuxt`
- **Day 64** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ 8 Bẫy Thực Tế Trong `Vue` & `Nuxt`: Ô Nhiễm Trạng Thái Chéo Giữa Hai Người Dùng Trên SSR, Mất Phản Ứng Khi Giải Nén Sai & Bẫy `await`
- **Day 65** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng `Vue 3.5+` Composables, `Pinia`, `Vapor Mode` & Full-Stack `Nuxt` (`Nitro`)

## Chương 5: Chương 5: Làm Chủ Chuyên Sâu `Svelte 5` (`Runes`, `Snippets`, Universal Reactivity) & Full-Stack `SvelteKit` Chuẩn Web (Day 66–76 · Độ khó 2/5)
> **Mục tiêu:** Đi trọn vẹn 12 ngày từ triết lý biên dịch 0-runtime nặng nề của Svelte 5 tới kiến trúc ứng dụng Web bền bỉ, siêu nhẹ của SvelteKit.
### Unit: Mô hình phản ứng biên dịch Svelte 5 Runes, `$state.raw`, `$derived`, Mô-đun `.svelte.ts`, `Snippets` & Svelte Actions (5 ngày · chiến lược `component`)
- **Day 66** [concept · 60p · 🖼️ `diagram_mermaid`]: Triết Lý Trình Biên Dịch Của `Svelte 5` & Khai Báo Trạng Thái Phản Ứng Với `$state` (Proxy Sâu vs `$state.raw` Cho Dữ Liệu Lớn)
- **Day 67** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tính Toán Dẫn Xuất Tự Động Với `$derived` / `$derived.by` & Quy Tắc Sử Dụng Đúng Chỗ `$effect` Để Đồng Bộ DOM Ngoài
- **Day 68** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phản Ứng Phổ Quát Bên Ngoài Thành Phần Với Tệp `.svelte.ts`: Viết Lớp Và Kho Trạng Thái Dùng Chung Toàn Dự Án
- **Day 69** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tái Sử Dụng Khối Giao Diện Có Tham Số Với `{#snippet}` / `{@render}` & Hợp Đồng Đầu Vào Có Kiểu `$props()` / `$bindable()`
- **Day 70** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gắn Hành Vi Thẳng Vào Nút DOM Bằng `Svelte Actions` (`use:action`) & Chuyển Động Vật Lý Mượt Với `Spring` / `transition:`
### Unit: Định tuyến & hàm `load` song song của SvelteKit, Streaming, Form Actions nâng cấp dần, Hooks/Adapters & Gỡ bẫy Runes (6 ngày · chiến lược `component`)
- **Day 71** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Định Tuyến & Hàm Tải Song Song `load` Trong `SvelteKit` (`+page.ts` vs `+page.server.ts`) Không Cần Tuần Tự Hóa Dư Thừa
- **Day 72** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đẩy Luồng Dữ Liệu Chậm Qua Promise Lồng Nhau (`Streaming`) & Làm Mới Có Mục Tiêu Bằng Khóa Phụ Thuộc `depends` / `invalidate`
- **Day 73** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Mẫu Nâng Cấp Dần Chuẩn Web Với `SvelteKit Form Actions` & Tùy Biến Mượt Mà Qua Hành Vi `use:enhance`
- **Day 74** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuỗi Đánh Chặn Máy Chủ `handle` Hooks, Quản Lý Phiên An Toàn, Bảo Vệ Chống Giả Mạo Yêu Cầu & Đóng Gói Đa Đích Với `Adapters`
- **Day 75** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong `Svelte 5`: Lặp Vô Tận Trong `$effect`, Mất Theo Dõi Sau `await` & Kiểm Soát Bằng `untrack`
- **Day 76** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng `Svelte 5 Runes`, `Snippets`, `Actions` & Kiến Trúc Nâng Cấp Dần Của `SvelteKit`

## Chương 6: Chương 6: `Angular` Zoneless Signals, `SolidJS`, `Astro 5` Islands, `Qwik` Resumability, `Lit` Web Components & `Micro-Frontends` (Day 77–92 · Độ khó 2/5)
> **Mục tiêu:** Hoàn thiện tầm nhìn Kiến trúc sư Frontend đa trường phái với 16 ngày tách biệt rõ ràng từng hệ sinh thái lớn.
### Unit: Angular hiện đại không Zone.js: Standalone Components, `@defer`, Hệ Signals/Resource, Hierarchical DI & Typed Reactive Forms (7 ngày · chiến lược `component`)
- **Day 77** [concept · 60p · 🖼️ `diagram_mermaid`]: `Angular` Hiện Đại (Phần 1): Kiến Trúc `Standalone Components` Không NgModule & Đầu Vào/Đầu Ra Dựa Trên Tín Hiệu `input()`
- **Day 78** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Angular` Hiện Đại (Phần 2): Cú Pháp Luồng Điều Khiển Biên Dịch Mới (`@if`, `@for` Có Khóa `track` & Khối Rẽ Nhánh)
- **Day 79** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Angular` Hiện Đại (Phần 3): Tự Động Tách Gói & Nạp Trễ Khối Giao Diện Nặng Với `@defer`, `@placeholder` & Nạp Lúc Rảnh
- **Day 80** [concept · 60p · 🖼️ `diagram_mermaid`]: `Zoneless Angular` (Phần 1): Gỡ Bỏ Zone.js & Phản Ứng Hạt Mịn Với `signal()`, `computed()` Và `linkedSignal()`
- **Day 81** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Zoneless Angular` (Phần 2): Quản Lý Tải Dữ Liệu Bất Đồng Bộ Tích Hợp Tín Hiệu Qua `resource()` & Cầu Nối `rxResource()`
- **Day 82** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tiêm Phụ Thuộc Phân Cấp (`Hierarchical DI` Qua `inject()`) & Chuỗi Hàm Đánh Chặn Mạng `HttpInterceptorFn` Trong Angular
- **Day 83** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Biểu Mẫu Nghiệp Vụ Lớn Có Kiểu Chặt Chẽ Với `Typed Reactive Forms`, Nhóm Động `FormArray` & Xác Thực Chéo
### Unit: SolidJS & SolidStart, Astro 5 Islands & Content Layer, Qwik Resumability O(1), Lit Web Components & Micro-Frontends Module Federation 2.0 (9 ngày · chiến lược `component`)
- **Day 84** [concept · 60p · 🖼️ `diagram_mermaid`]: `SolidJS` Cốt Lõi: Cơ Chế Hàm Thành Phần Chỉ Chạy Đúng 1 Lần, Biên Dịch JSX Ra Nút DOM Thật & Quy Tắc Không Giải Nén Sớm `props`
- **Day 85** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cập Nhật Đường Dẫn Lồng Sâu Với `createStore` Trong Solid & Xây Dựng Ứng Dụng Full-Stack Siêu Nhẹ Với `SolidStart` Server Functions
- **Day 86** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Astro 5` Kiến Trúc Đảo (`Client Islands` & `Server Islands`): Mặc Định 0KB JS Phía Khách & Tải Tương Tác Đúng Lúc Cần
- **Day 87** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Kho Tri Thức Có Kiểm Duyệt Lược Đồ Với `Astro Content Layer API` (Nạp Từ Markdown/API) & Chuyển Trang Mượt MPA
- **Day 88** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Khởi Chạy Tức Thì $O(1)$ Của `Qwik` (`Resumability`): Tuần Tự Hóa Bộ Lắng Nghe & Trạng Thái Vào HTML Không Cần Bước Hydration
- **Day 89** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Thư Viện `Web Components` Chuẩn Công Nghiệp Với `Lit`: Reactive Properties, Cô Lập Kiểu Shadow DOM & Chạy Mượt Trong Cả React/Vue/Angular
- **Day 90** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Micro-Frontends` Với `Module Federation 2.0` (`Rspack`/`Vite`): Nạp Phân Khu Từ Xa Lúc Chạy & Đàm Phán Thư Viện Dùng Chung
- **Day 91** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cô Lập Lỗi/CSS/Định Tuyến Trong `Micro-Frontends` & Khung Ra Quyết Định Kiến Trúc Tránh Bẫy Tải Kép Runtime Làm Nặng Trình Duyệt
- **Day 92** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `Angular` Signals, `SolidJS`, `Astro 5`, `Qwik`, `Lit` & `Module Federation 2.0`

## Chương 7: Chương 7: Design System Doanh Nghiệp (`Tailwind v4`), Tiếp Cận `WCAG 2.2` / `WAI-ARIA`, Đa Ngôn Ngữ `i18n` & Chinh Phục `Core Web Vitals` (Day 93–102 · Độ khó 2/5)
> **Mục tiêu:** Đưa chất lượng giao diện lên chuẩn quốc tế: nhất quán đa thương hiệu, điều khiển trọn vẹn bằng bàn phím, đa ngôn ngữ hai chiều và phản hồi dưới 50ms.
### Unit: Design Tokens 3 tầng trên Tailwind v4, Biến thể CVA, WAI-ARIA Focus & Live Regions, Đa ngôn ngữ ICU/RTL & Tối ưu sâu LCP/CLS/INP (10 ngày · chiến lược `component`)
- **Day 93** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc 3 Tầng `Design Tokens` (Primitive → Semantic → Component) & Cấu Hình CSS-First Trên Nhân `Tailwind CSS v4` (`@theme`)
- **Day 94** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Biến Thể Thành Phần Có Kiểu Mạnh Với `CVA` (`Class Variance Authority`), Hợp Nhất Lớp `tailwind-merge` & Kiểm Tra Trạng Thái Tương Tác
- **Day 95** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WCAG 2.2` & Điều Hướng Bàn Phím `WAI-ARIA` (Phần 1): Bẫy Tiêu Điểm Hộp Thoại (`Focus Trap`), Khôi Phục Focus & `Roving TabIndex`
- **Day 96** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WAI-ARIA` (Phần 2): Vùng Thông Báo Động `aria-live`, Liên Kết Nhãn Lỗi Biểu Mẫu `aria-describedby` & Độ Tương Phản Chuẩn `APCA`
- **Day 97** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quốc Tế Hóa Ứng Dụng (Phần 1): Cú Pháp `ICU MessageFormat` (Số Nhiều, Ngày Giờ) & Nạp Gói Từ Điển Lười Biếng Theo Tuyến
- **Day 98** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quốc Tế Hóa Ứng Dụng (Phần 2): Bố Cục Hai Chiều `LTR` / `RTL` Bằng `CSS Logical Properties` & Kiểm Thử Tràn Chữ Đa Ngôn Ngữ
- **Day 99** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Tải Trang Thực Chiến (Phần 1): Đưa `LCP < 2.0s` Với Ảnh `AVIF` + `fetchpriority` & Triệt Tiêu Nhảy Bố Cục `CLS = 0.00`
- **Day 100** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Tải Trang Thực Chiến (Phần 2): Dựng Trước Chuyển Trang 0ms Với `Speculation Rules API` & Điều Tiết Băng Thông
- **Day 101** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chinh Phục Chỉ Số Phản Hồi Tương Tác `INP < 200ms`: Đọc Flamechart Tìm Tác Vụ Dài, Cắt Lát Bằng `scheduler.yield()` & `content-visibility`
- **Day 102** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 7: Kiểm Chứng `Design System`, Tiếp Cận `WAI-ARIA`, Đa Ngôn Ngữ `RTL` & Chuẩn `Core Web Vitals`

## Chương 8: Chương 8: Kỹ Nghệ Hoạt Ảnh 60–120fps (`View Transitions`, `Scroll-Driven`, `WAAPI`, Vật Lý `FLIP`/`Spring`, `GSAP`) & Đồ Họa Vector `SVG` (Day 103–111 · Độ khó 2/5)
> **Mục tiêu:** Tạo trải nghiệm chuyển động mượt như lụa chạy trên GPU Compositor và đồ họa vector tương tác sắc nét ở mọi độ phân giải.
### Unit: View Transitions API, Scroll-Driven Animations, WAAPI, Thuật toán FLIP, Động lực học lò xo/GSAP & Lập trình đồ họa SVG chuyên sâu (9 ngày · chiến lược `component`)
- **Day 103** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `View Transitions API` Toàn Diện: Chuyển Cảnh Chia Sẻ Phần Tử Giữa Danh Sách ↔ Chi Tiết & Tôn Trọng Cài Đặt `prefers-reduced-motion`
- **Day 104** [concept · 60p · 🖼️ `diagram_mermaid`]: Hoạt Ảnh Bám Theo Thanh Cuộn Ở 120fps Với `Scroll-Driven Animations` (`ScrollTimeline` & `ViewTimeline` Chạy Trên Luồng Compositor)
- **Day 105** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển Hoạt Ảnh Lập Trình Với `Web Animations API` (`element.animate`): Tạm Dừng, Đảo Chiều Mượt, Đổi Tốc Độ & Nối Chuỗi Promise `.finished`
- **Day 106** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cài Đặt Thuật Toán `FLIP` (First–Last–Invert–Play): Biến Sự Thay Đổi Bố Cục Lưới Đắt Đỏ Thành Phép Biến Đổi Ma Trận `transform` Rẻ Trên GPU
- **Day 107** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bộ Giải Phương Trình Vi Phân Lò Xo Bảo Toàn Vận Tốc (`Spring Physics`) & Phối Hợp Kịch Bản Phức Hợp Với `GSAP` Timeline
- **Day 108** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Đồ Họa `SVG` (Phần 1): Hệ Tọa Độ `viewBox`, Sinh Dây Nối Cong Mượt `Cubic Bézier` Tự Tránh Hộp & Hoạt Ảnh Vẽ Nét
- **Day 109** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Đồ Họa `SVG` (Phần 2): Biến Hình Đường Bao Mượt (`Path Morphing`) & Đồ Thị Bộ Lọc Điểm Ảnh `feColorMatrix` / `feDisplacementMap`
- **Day 110** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hiệu Năng Hoạt Ảnh: Vỡ Bộ Nhớ Đồ Họa Do Lạm Dụng `will-change`, Hộp Lọc SVG Quá Rộng & Nhòe Chữ Khi Thu Phóng Ma Trận
- **Day 111** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 8: Kiểm Chứng `View Transitions`, `ScrollTimeline`, Động Lực Học `FLIP`/Lò Xo & Đồ Họa `SVG`

## Chương 9: Chương 9: Ứng Dụng `PWA` Offline-First, Kiến Trúc `Local-First` (`CRDT Yjs` + `SQLite WASM` Trên `OPFS`) & Đồ Án Tổng Kết Khóa 3 (Day 112–124 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng thế hệ ứng dụng Web phản hồi 0ms, làm việc trọn vẹn khi mất mạng nhiều ngày và hợp nhất dữ liệu đa thiết bị không xung đột.
### Unit: Vòng đời Service Worker, Chiến lược Cache, Các API hệ thống PWA, Hợp nhất không xung đột CRDT Yjs & SQLite WASM trên OPFS (10 ngày · chiến lược `component`)
- **Day 112** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Vòng Đời `Service Worker`: Cài Đặt, Kích Hoạt & Luồng Thông Báo Nâng Cấp Phiên Bản Mới Không Làm Vỡ Phiên Đang Mở
- **Day 113** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Định Tuyến Bộ Đệm Trong `Cache Storage`: `Stale-While-Revalidate`, `Cache-First` Có Giới Hạn Tuổi & `Network-First` Kèm Timeout
- **Day 114** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồng Bộ Ngầm Khi Có Mạng Trở Lại Trên `PWA` Với `Background Sync API` & Hàng Đợi Thử Lại Bền Vững
- **Day 115** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Thông Báo Đẩy Chuẩn Web Với `Push API` & Khóa Mật Mã `VAPID` Không Phụ Thuộc SDK Độc Quyền
- **Day 116** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Hệ Điều Hành Cho `PWA`: Đọc/Ghi Thư Mục Thực Với `File System Access API`, Chia Sẻ Gốc & Giữ Sáng Màn Hình
- **Day 117** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `CRDT` Không Xung Đột Với `Yjs`: Kiểu Dữ Liệu Chia Sẻ, Tính Vector Chênh Lệch Nhị Phân & Hiển Thị Hiện Diện Đa Người Dùng `Awareness`
- **Day 118** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cơ Sở Dữ Liệu Quan Hệ Ngay Trong Trình Duyệt Với `SQLite WASM` Trên `OPFS` Worker & Tìm Kiếm Toàn Văn Tiếng Việt Bằng `FTS5`
- **Day 119** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Thức Đồng Bộ Hai Chiều Cho `Local-First`: Bảng `Mutation Outbox`, Đồng Hồ Logic Lai `HLC` & Kéo Dữ Liệu Gia Tăng Theo Con Trỏ
- **Day 120** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Kiến Trúc `Local-First`: Di Trú Lược Đồ Khi Máy Khách Cũ Lệch Nhiều Phiên Bản, Phình Lịch Sử `CRDT` & Xóa Kho Dữ Liệu Khi Đăng Xuất
- **Day 121** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 9: Kiểm Chứng `Service Worker`, Năng Lực `PWA`, `CRDT Yjs` & Đồng Bộ `SQLite WASM` Trên `OPFS`
### Unit: Đồ án Tổng kết Khóa 3: Xây dựng Nền tảng Quản lý Dự án & Tri thức Tốc độ 0ms Kiểu Linear (`FlowPulse PWA`) (3 ngày · chiến lược `component`)
- **Day 122** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Phần 1): Hạt Nhân Dữ Liệu `SQLite WASM` (`OPFS` + `FTS5`) + Đồng Bộ Cộng Tác `CRDT Yjs` + Định Tuyến Có Kiểu `TanStack Router`
- **Day 123** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Phần 2): Hệ Thành Phần `Tailwind v4` + `Radix`, Bảng Ảo `TanStack Table`, Kéo-Thả `dnd-kit` & Danh Mục Kiểm Thử `Storybook 8`
- **Day 124** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Phần 3): Hoạt Ảnh `FLIP` + `View Transitions`, Đóng Gói `PWA` Cài Đặt Độc Lập, Tối Ưu `INP < 40ms` & Kiểm Thử Đa Thiết Bị
