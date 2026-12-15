# Giáo trình: Khóa 4: Backend Đa Runtime (Node 24/Bun/Deno 2), CSDL Đa Mô Hình, Bảo Mật OWASP/E2EE, CMS/E-Commerce, FinTech/VietQR, Temporal & Cloud IaC

- **Lĩnh vực:** Multi-Runtime JS Backends, Polyglot Databases, OWASP/E2EE Security, Headless CMS & E-Commerce, FinTech/VietQR, Temporal Workflows & Cloud IaC
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 8 Chương · 124 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Xây dựng dịch vụ hiệu năng cao chạy đa runtime (`Node 24`, `Bun`, `Deno 2`, `Cloudflare Workers`) cùng giao thức mạng tầng thấp và cổng điều phối chịu lỗi.
- Thiết kế và vận hành tầng dữ liệu đa mô hình (`PostgreSQL`, `MySQL`, `MongoDB`, `Redis`, `ClickHouse`, `Meilisearch`, `S3`) không gián đoạn khi nâng cấp lược đồ.
- Triển khai bảo mật chủ động (`E2EE`, `Passkeys`, `OWASP`), hệ quản trị nội dung `Headless CMS`, động cơ `E-Commerce` chống bán lố và lõi thanh toán `FinTech` `VietQR`/`Stripe`.
- Điều phối quy trình dài ngày bằng `Temporal.io`, sự kiện phân tán `Kafka`/`Outbox`, quan sát `OpenTelemetry` và triển khai tự động qua `Nginx`, `Docker`, `K8s` và `SST v3 IaC`.

## Chương 1: Chương 1: Kiến Trúc `Node.js 24` Nội Tại (`libuv`, Streams, `node:sqlite`, `AsyncLocalStorage`, `napi-rs`), `Bun 1.2+` & `Deno 2` (Day 1–15 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từng bước từ máy chủ HTTP gốc, vòng lặp I/O bất đồng bộ, quản lý bộ nhớ luồng của Node.js 24 tới mở rộng hiệu năng bằng Rust và đa runtime.
### Unit: Máy chủ HTTP gốc, Vòng lặp libuv, Bộ nhớ Buffer, Đường ống Streams, `node:sqlite`, Đa luồng & `AsyncLocalStorage` (8 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Dựng Máy Chủ HTTP Gốc Với `node:http`, Giải Mã Luồng Yêu Cầu & Quản Lý Biến Môi Trường Chuẩn Trên `Node.js 24`
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu 6 Pha Của `libuv` Event Loop, `nextTick` vs `setImmediate` & Tinh Chỉnh Bể Luồng `UV_THREADPOOL_SIZE`
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Bộ Nhớ Ngoài Heap V8 Với `Buffer`: Bể Cấp Phát 8KB, `alloc` vs `allocUnsafe` & Xử Lý Gói Byte Zero-Copy
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `stream/promises` `pipeline()`, Đọc/Ghi Tệp Nhiều GB Theo Luồng & Kiểm Soát Áp Lực Ngược
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Khai Thác Mô-đun Tích Hợp Mới Trong `Node.js 24`: Cơ Sở Dữ Liệu Nhúng `node:sqlite`, `fs.glob` & `URLPattern`
- **Day 6** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cô Lập Quyền Truy Cập Hệ Thống Trên `Node.js 24` Với `Permission Model` (`--permission`) & Chặn Tiến Trình Con Lạ
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Đa Nhân Trên Node: Bể Luồng Tính Toán `worker_threads` Đối Chiếu Nhân Bản Tiến Trình `node:cluster`
- **Day 8** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truyền Ngữ Cảnh Xuyên Suốt Với `AsyncLocalStorage` (`AsyncContextFrame`) & Quy Trình Tắt Máy Êm Ái (`Graceful Shutdown`)
### Unit: Native Addon bằng Rust `napi-rs`, Thực chiến Bun 1.2+ & Deno 2 chuẩn WinterTC, và Chẩn đoán CPU Flamegraph trên máy chủ (7 ngày · chiến lược `component`)
- **Day 9** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Viết Native Addon Bằng `Rust` Với `napi-rs`: Chia Sẻ `TypedArray` Zero-Copy & Tự Động Sinh Tệp Kiểu `.d.ts`
- **Day 10** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Bun 1.2+` (Phần 1): Máy Chủ `Bun.serve` Thông Lượng Cao, WebSocket Tích Hợp & Trình Khách SQL Gốc `Bun.sql`
- **Day 11** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Bun 1.2+` (Phần 2): Đóng Gói Toàn Bộ Backend Thành 1 Tệp Thực Thi Độc Lập (`bun build --compile`) & Nhúng Tài Nguyên
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Chiến Trên `Deno 2`: Tương Thích Gói `npm`, Bảo Mật Quyền Hạn Chi Tiết, Kho `Deno.kv` & Tác Vụ Định Kỳ `Deno.cron`
- **Day 13** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Liên Hiệp `WinterTC`: Thiết Kế Tầng HTTP Dựa Trên Chuẩn Web `Request`/`Response` Chạy Nguyên Bản Trên Cả 4 Runtime
- **Day 14** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Nút Thắt Máy Chủ Thực Tế: Đọc `CPU Flamegraph` (`--cpu-prof`), Bẫy `JSON.stringify` Lớn & Rò Rỉ Ngữ Cảnh
- **Day 15** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `libuv`, `Streams`, `AsyncLocalStorage`, `napi-rs` & Đa Runtime `Bun`/`Deno 2`

## Chương 2: Chương 2: Lập Trình Mạng Tầng Thấp (`TCP`/`UDP`, `TLS`/`mTLS`, `HTTP/2` & `HTTP/3 QUIC`), `Protobuf` & Tự Viết `API Gateway` (Day 16–25 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu giao tiếp mạng từ cấp gói tin socket nhị phân tới cổng cân bằng tải, ngắt mạch và bảo vệ chống quá tải hệ thống.
### Unit: Đóng khung luồng TCP, Gói tin UDP, Chứng chỉ hai chiều mTLS, HTTP/2-3, Protobuf & Cổng API Gateway tự phục hồi (10 ngày · chiến lược `component`)
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Socket Thô Với `node:net` (`TCP`): Giải Quyết Dính/Mảnh Gói Tin Bằng Khung Độ Dài & Ghép Kênh Yêu Cầu
- **Day 17** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Thức Hướng Gói Với `node:dgram` (`UDP`): Độ Trễ Tối Thiểu, Đánh Số Thứ Tự Gói & Khám Phá Dịch Vụ Nội Bộ
- **Day 18** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật Kênh Truyền Với `TLS 1.3` & Xác Thực Chứng Chỉ Hai Chiều Liên Dịch Vụ `mTLS` Trên `node:tls`
- **Day 19** [concept · 60p · 🖼️ `diagram_mermaid`]: Đa Luồng Trên Một Kết Nối Với `node:http2` & Kiến Trúc `HTTP/3 QUIC` Xóa Bỏ Nghẽn Đầu Hàng Cấp Giao Vận
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tuần Tự Hóa Nhị Phân Với `Protobuf` Đối Chiếu `MessagePack` & Quy Tắc Tiến Hóa Lược Đồ Tương Thích Ngược
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Chế Tạo `Reverse Proxy` & Cân Bằng Tải: Kiểm Tra Sức Khỏe Chủ Động, Bể `Keep-Alive` & Chuyển Tiếp `WebSocket`
- **Day 22** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảo Vệ Hệ Thống Chống Sập Dây Chuyền (Phần 1): Máy Ngắt Mạch 3 Trạng Thái `Circuit Breaker` & Vách Ngăn Cô Lập `Bulkhead`
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảo Vệ Hệ Thống (Phần 2): Thuật Toán Giới Hạn Tốc Độ `Token Bucket` / `Sliding Window` & Xả Tải Ưu Tiên `Load Shedding`
- **Day 24** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Mạng Sản Xuất: Cạn Kiệt Cổng Do Thiếu `Keep-Alive`, Quên Đặt 3 Tầng `Timeout` Trên `undici` & Nghẽn DNS
- **Day 25** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Giao Thức `TCP` Đóng Khung, `mTLS`, `Protobuf` & Cổng `API Gateway` Chịu Lỗi

## Chương 3: Chương 3: Web Frameworks (`Express 5`, `Fastify`, `Hono`, `NestJS` Chuyên Sâu) & Đa Giao Thức API (`REST OpenAPI`, `GraphQL`, `tRPC`, `gRPC`, `WebSocket`) (Day 26–44 · Độ khó 2/5)
> **Mục tiêu:** Thành thạo cả 4 khung máy chủ lớn nhất hệ sinh thái JS/TS và thiết kế hệ thống giao tiếp đa giao thức nhất quán, an toàn kiểu.
### Unit: Express 5 chuẩn hóa, Fastify Schema JIT, Hono đa môi trường Edge & Kiến trúc doanh nghiệp chuyên sâu với NestJS (9 ngày · chiến lược `component`)
- **Day 26** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Express 5` (Phần 1): Chuỗi Middleware Bất Đồng Bộ Tự Bắt Lỗi, Xác Thực Đầu Vào & Phân Tầng Sạch
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Express 5` (Phần 2): Chuẩn Hóa Phản Hồi Lỗi `RFC 9457 Problem Details` & Xử Lý Tải Lên Luồng `multipart`
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Thông Lượng Với `Fastify` (Phần 1): Đồ Thị Cô Lập Phạm Vi Plugin & Chuỗi Sự Kiện Vòng Đời Yêu Cầu
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Thông Lượng Với `Fastify` (Phần 2): Tuần Tự Hóa JSON Tốc Độ Biên Dịch JIT & Tự Sinh Đặc Tả `OpenAPI 3.1`
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Hono` Framework Siêu Nhẹ Chạy Mọi Nơi: Middleware Ngữ Cảnh Có Kiểu & Chia Sẻ Kiểu Trình Khách `Hono RPC`
- **Day 31** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `NestJS` Chuyên Sâu (Phần 1): Đồ Thị `Dynamic Modules`, Vòng Đời `IoC Container` & Phạm Vi Tiêm Phụ Thuộc
- **Day 32** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `NestJS` Chuyên Sâu (Phần 2): Chuỗi `Guards`, `Pipes`, `Exception Filters` & Custom Decorators Rõ Nghĩa
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `NestJS` Chuyên Sâu (Phần 3): Biến Đổi Dòng Với `Interceptors`, Tích Hợp Sự Kiện & Kiểm Thử `TestingModule`
- **Day 34** [concept · 60p · 🖼️ `diagram_mermaid`]: Nghệ Thuật Thiết Kế `RESTful API` Cấp Nền Tảng: Tiến Hóa Phiên Bản, Lọc An Toàn & Chống Ghi Đè Mù Bằng `ETag`
### Unit: GraphQL Code-First + DataLoader + Federation, tRPC v11, ConnectRPC/gRPC & Cụm WebSocket/SSE quy mô lớn (10 ngày · chiến lược `component`)
- **Day 35** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `GraphQL` Code-First Với `Pothos`: Lược Đồ An Toàn Kiểu Sâu, Phân Trang Chuẩn `Relay` & Bảo Vệ Độ Phức Tạp Truy Vấn
- **Day 36** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Diệt Tận Gốc Bẫy Truy Vấn `N+1` Trong `GraphQL` Bằng Bộ Gom Lô Theo Nhịp Vòng Lặp `DataLoader` & Đệm Theo Yêu Cầu
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Liên Hợp Đồ Thị Đa Đội Ngũ Với `GraphQL Federation`: Tách `Subgraphs` Độc Lập (`@key`) & Điều Phối Tại Router
- **Day 38** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `tRPC v11` Đồng Bộ Kiểu Đầu-Cuối 0-Codegen: Context Middleware, Streaming Queries & `SSE` Subscriptions
- **Day 39** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Liên Dịch Vụ Với `ConnectRPC` & `gRPC` (Phần 1): Hợp Đồng `.proto`, Sinh Mã Kiểu Mạnh & Luồng Hai Chiều
- **Day 40** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Liên Dịch Vụ (Phần 2): Lan Truyền Hạn Chót Thời Gian `Deadline` Xuyên Chuỗi Gọi & Đánh Chặn Thử Lại An Toàn
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Máy Chủ `WebSocket` Mở Rộng Ngang: Quản Lý Phòng Trực Tuyến & Đồng Bộ Bản Tin Giữa Nhiều Nút Qua `Redis Pub/Sub`
- **Day 42** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đẩy Sự Kiện Một Chiều Tin Cậy Với `Server-Sent Events (SSE)` & Cơ Chế Phát Bù Khi Mất Sóng Qua `Last-Event-ID`
- **Day 43** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Tầng API & WebSocket: Kết Nối Ma (`Zombie Sockets`), Tràn RAM Do Khách Đọc Chậm & Lộ Trường CSDL Qua DTO
- **Day 44** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `Fastify`/`Hono`/`NestJS` & Hệ Giao Thức `OpenAPI`/`GraphQL`/`tRPC`/`ConnectRPC`

## Chương 4: Chương 4: Kỹ Nghệ Cơ Sở Dữ Liệu Đa Mô Hình (`PostgreSQL`, `Drizzle`/`Prisma`, `MySQL`, `MongoDB`, `Redis`, `ClickHouse`, `Meilisearch`, `S3` & `Supabase`) (Day 45–67 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ dàn trải toàn diện tầng lưu trữ: từ SQL quan hệ, ORM, tài liệu, bộ đệm nguyên tử tới kho phân tích cột, máy tìm kiếm và lưu trữ đám mây.
### Unit: Thiết kế lược đồ quan hệ, Truy vấn SQL nâng cao, PostgreSQL chuyên sâu (Chỉ mục, MVCC, Phân vùng), MySQL InnoDB & Drizzle/Prisma (11 ngày · chiến lược `component`)
- **Day 45** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Lược Đồ Quan Hệ Thực Chiến: Chuẩn Hóa `3NF`, Khóa `UUIDv7` Có Thứ Tự Thời Gian & Ràng Buộc Toàn Vẹn
- **Day 46** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truy Vấn SQL Phân Tích Cho Kỹ Sư Backend: Biểu Thức Bảng Chung `CTE` Đệ Quy & Hàm Cửa Sổ (`Window Functions`)
- **Day 47** [concept · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 1): Chiến Lược Chỉ Mục `B-Tree` Ghép, Chỉ Mục Một Phần (`Partial`) & Chỉ Mục Bao Phủ
- **Day 48** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 2): Đánh Chỉ Mục `GIN` Cho Dữ Liệu Bán Cấu Trúc `JSONB` & Đọc Phẫu Thuật `EXPLAIN ANALYZE`
- **Day 49** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 3): Phân Trang Con Trỏ Kép (`Keyset Pagination`) Giữ Tốc Độ 1.5ms Ở Trang Thứ 50.000
- **Day 50** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 4): Cơ Chế Đa Phiên Bản `MVCC`, Mức Cô Lập Giao Dịch & Khóa Hàng `SKIP LOCKED`
- **Day 51** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` Chuyên Sâu (Phần 5): Chia Phân Vùng Bảng Tỷ Dòng Theo Thời Gian (`Partitioning`) & Quản Lý Bể `PgBouncer`
- **Day 52** [concept · 60p · 🖼️ `diagram_mermaid`]: Thực Chiến `MySQL 8` (Phần 1): Kiến Trúc Lưu Trữ `InnoDB` `Clustered Index` Khác Gì Với Heap Của PostgreSQL
- **Day 53** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Chiến `MySQL 8` (Phần 2): Cơ Chế Khóa Khoảng `Gap Locks` Ở Mức `REPEATABLE READ` & Tối Ưu Bể Kết Nối `mysql2`
- **Day 54** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Drizzle ORM` (Truy Vấn Kiểu Mạnh Sát SQL, Prepared Statements) & Đối Chiếu Kiến Trúc Với `Prisma`
- **Day 55** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quy Trình Nâng Cấp Lược Đồ Không Gián Đoạn (`Expand–Contract Zero-Downtime Migration`) & Kiểm Tra Khóa Bảng
### Unit: MongoDB, Cấu trúc & Lua trong Redis, Kho phân tích ClickHouse/Timescale, Meilisearch tiếng Việt, S3 Multipart & Supabase (12 ngày · chiến lược `component`)
- **Day 56** [concept · 60p · 🖼️ `diagram_mermaid`]: `MongoDB` Thực Chiến (Phần 1): Mẫu Thiết Kế Lược Đồ (`Bucket`, `Outlier`), Kiểm Duyệt JSON Schema & Giao Dịch Đa Tài Liệu
- **Day 57** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `MongoDB` Thực Chiến (Phần 2): Đường Ống Tổng Hợp `Aggregation Pipeline` & Tối Ưu Chỉ Mục Ghép Theo Luật `ESR`
- **Day 58** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Redis` Nền Tảng Đến Thực Chiến: Bảng Xếp Hạng `Sorted Set`, Bộ Đếm `HyperLogLog` & Nhóm Tiêu Thụ `Redis Streams`
- **Day 59** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Redis` Chuyên Sâu: Kịch Bản `Lua` Nguyên Tử, Chống Giẫm Đạp Bộ Đệm (`Singleflight`) & Khóa Phân Tán `Fencing Token`
- **Day 60** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kho Phân Tích Dạng Cột `ClickHouse`: Bảng Nén `MergeTree`, Khung Tổng Hợp Sẵn `Materialized Views` & Truy Vấn Triệu Sự Kiện Dưới 50ms
- **Day 61** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cơ Sở Dữ Liệu Chuỗi Thời Gian Trên Nền Postgres Với `TimescaleDB`: Bảng Tự Phân Đoạn `Hypertables`, Nén Tự Động & Chính Sách Lưu Giữ
- **Day 62** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Tìm Kiếm Toàn Văn Chịu Lỗi Chính Tả Tiếng Việt Với `Meilisearch` (Phần 1): Chuẩn Hóa Từ Đồng Nghĩa & Độ Ưu Tiên Xếp Hạng
- **Day 63** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Tìm Kiếm Toàn Văn (Phần 2): Bộ Lọc Phân Diện Đa Chiều (`Faceted Search`), Đếm Số Lượng Nhóm & Đối Chiếu `Typesense`
- **Day 64** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lưu Trữ Đối Tượng Đám Mây `AWS S3` / `Cloudflare R2`: Tải Thẳng Đa Mảnh `Presigned Multipart` & Kiểm Tra Chữ Ký Byte Tệp
- **Day 65** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phát Triển Nhanh Với `Supabase`: Kết Hợp `PostgREST`, Chính Sách Bảo Mật Hàng `RLS` & Kênh Đồng Bộ `Realtime`
- **Day 66** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Sự Cố Cơ Sở Dữ Liệu Thực Tế: Cạn Bể Kết Nối Serverless, Giao Dịch Treo `idle in transaction` & Chẩn Đoán `Deadlock`
- **Day 67** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng `PostgreSQL`/`Drizzle`, `MongoDB`, `Redis`, `ClickHouse`, `Meilisearch` & `S3`

## Chương 5: Chương 5: Mật Mã Ứng Dụng `Web Crypto` (`E2EE`), Định Danh Hiện Đại (`Passkeys`, `OAuth 2.1`/`OIDC`, `Better Auth`) & Phòng Thủ `OWASP` (Day 68–80 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng lá chắn bảo mật chủ động từ băm mật khẩu, mật mã đầu-cuối tới xác thực không mật khẩu và phòng chống triệt để lỗ hổng JS/Node.
### Unit: Băm mật khẩu Argon2id, Mật mã đầu-cuối E2EE, Phiên đăng nhập an toàn, OAuth 2.1 PKCE, Passkeys WebAuthn & Better Auth (7 ngày · chiến lược `component`)
- **Day 68** [concept · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học Nền Tảng Cho Backend: Băm Mật Khẩu Chống GPU Với `Argon2id`, Muối Ngẫu Nhiên & Ký Xác Thực `HMAC`
- **Day 69** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mã Hóa Đầu-Cuối `E2EE` (Phần 1): Mã Hóa Đối Xứng Xác Thực `AES-256-GCM` & Mô Hình Bọc Khóa Hai Tầng `Envelope Encryption`
- **Day 70** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mã Hóa Đầu-Cuối `E2EE` (Phần 2): Trao Đổi Khóa Đường Cong Elliptic `ECDH` Để Chia Sẻ Tài Liệu Mật Giữa Nhiều Thành Viên
- **Day 71** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phiên Đăng Nhập `HttpOnly Session` vs `JWT` & Phát Hiện Đánh Cắp Qua Xoay Vòng Họ Phiên (`Refresh Token Rotation`)
- **Day 72** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Ủy Quyền `OAuth 2.1` Bắt Buộc `PKCE` & Xác Minh Danh Tính Liên Hợp `OpenID Connect` Qua Khóa Xoay Vòng `JWKS`
- **Day 73** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đăng Nhập Không Mật Khẩu Với `Passkeys` (`WebAuthn` / `FIDO2`): Thử Thách Mật Mã, Chữ Ký Khóa Công Khai & Khóa Tên Miền `rpId`
- **Day 74** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Định Danh Toàn Diện Với `Better Auth`: Xác Thực Hai Lớp `TOTP`, Mã Khôi Phục & Quản Lý Thành Viên Đa Tổ Chức
### Unit: Phòng thủ chủ động theo OWASP: Trusted Types CSP, Chống CSRF/CORS sai, SSRF, Prototype Pollution, ReDoS & An toàn chuỗi cung ứng npm (6 ngày · chiến lược `component`)
- **Day 75** [concept · 60p · 🖼️ `diagram_mermaid`]: Lá Chắn Chống Chèn Kịch Bản Trên Trình Duyệt: `Content-Security-Policy` Dùng `nonce` Động & Cưỡng Chế `Trusted Types`
- **Day 76** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phòng Chống Giả Mạo Yêu Cầu Chéo Trang `CSRF` (`Fetch Metadata` `Sec-Fetch-Site`) & Gỡ Lỗi Cấu Hình Sai `CORS`
- **Day 77** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ Đặc Thù Runtime JS/Node (Phần 1): Chặn `Prototype Pollution` Khi Trộn Đối Tượng & Ngăn Đơ Luồng Do `ReDoS`
- **Day 78** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ Đặc Thù Runtime JS/Node (Phần 2): Xây Dựng Tường Lửa Chống `SSRF` Kiểm Tra Địa Chỉ IP Sau Bước Phân Giải DNS
- **Day 79** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật Chuỗi Cung Ứng Gói `npm` & Quản Trị Bí Mật: Khóa `lockfile`, Chặn `postinstall` Lạ & Xoay Vòng Khóa Không Gián Đoạn
- **Day 80** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Két `E2EE`, `Passkeys`/`Better Auth` & Toàn Bộ Lá Chắn Phòng Thủ Chủ Động `OWASP`

## Chương 6: Chương 6: `Headless CMS` (`Payload`), Động Cơ Thương Mại Điện Tử (`E-Commerce`), Thông Báo Đa Kênh & Kỹ Nghệ `FinTech` / `VietQR` (Day 81–94 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ trọn vẹn các bài toán nghiệp vụ cốt lõi của doanh nghiệp: quản trị nội dung, giỏ hàng/tồn kho/khuyến mãi, email giao dịch và thanh toán sổ cái kép.
### Unit: Kiến trúc Headless CMS Payload 3 / Strapi 5, Động cơ E-Commerce (SKU, Tồn kho, Khuyến mãi, Đơn hàng) & Đường ống Email/Push (7 ngày · chiến lược `component`)
- **Day 81** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Headless CMS` Với `Payload CMS 3` (Phần 1): Khai Báo Lược Đồ Bằng TypeScript, Dựng Trang Theo Khối & Đa Ngôn Ngữ
- **Day 82** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Headless CMS` (Phần 2): Quy Trình Nháp – Duyệt Xuất Bản, Xem Thử Trực Tiếp & Phân Quyền Tới Từng Trường Dữ Liệu
- **Day 83** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Động Cơ `E-Commerce` (Phần 1): Mô Hình Sản Phẩm Đa Biến Thể `SKU`, Bảng Giá Đa Tiền Tệ & Hợp Nhất Giỏ Hàng Khách–Thành Viên
- **Day 84** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ `E-Commerce` (Phần 2): Giữ Chỗ Tồn Kho Có Thời Hạn Chống Bán Lố (`Overselling`) Trong Đợt Mở Bán Cao Điểm
- **Day 85** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ `E-Commerce` (Phần 3): Bộ Máy Tính Khuyến Mãi Chồng Tầng & Máy Trạng Thái Đơn Hàng / Đổi Trả Một Phần (Chuẩn TT200 Năm 2026)
- **Day 86** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đường Ống Thư Giao Dịch Tin Cậy: Thiết Kế Mẫu Bằng `React Email`, Chuẩn Xác Thực Tên Miền `SPF`/`DKIM`/`DMARC` & Xử Lý Thư Dội
- **Day 87** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trung Tâm Thông Báo Đa Kênh (In-App, Email, SMS, Push): Khử Trùng Sự Kiện, Gom Tóm Tắt & Chuyển Dự Phòng Nhà Cung Cấp
### Unit: Toán tiền tệ BigInt, Sổ cái kế toán kép bất biến, Idempotency Key, Tự viết bộ sinh EMVCo VietQR & Đối soát Stripe (7 ngày · chiến lược `component`)
- **Day 88** [concept · 60p · 🖼️ `diagram_mermaid`]: Biểu Diễn Tiền Tệ An Toàn Trong JS/TS: Đơn Vị Nhỏ Nhất `BigInt`, Làm Tròn Ngân Hàng & Chia Phần Dư Không Mất Xu Lẻ (Chuẩn TT200 Năm 2026)
- **Day 89** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Sổ Cái Kép Bất Biến (`Double-Entry Ledger` Chuẩn IFRS / TT200 Năm 2026), Chống Khóa Chéo & `Idempotency-Key`
- **Day 90** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Bộ Sinh Mã Thanh Toán `EMVCo` / `VietQR` Liên Ngân Hàng Năm 2026: Cấu Trúc `TLV` & Kiểm Tra Mã Dư Vòng `CRC-16`
- **Day 91** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Chu Kỳ Thuê Bao Với `Stripe`: Nâng/Hạ Gói Tính Tiền Tỷ Lệ Ngày & Xác Minh Chữ Ký Webhook Chống Giả Mạo
- **Day 92** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Đối Soát Sao Kê Thanh Toán Tự Động Cuối Ngày & Phát Hiện Chênh Lệch Ba Bên (Chuẩn Kế Toán TT200 Năm 2026)
- **Day 93** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong Thanh Toán: Lệch Giờ Chốt Sổ Cuối Ngày (`Cut-Off Time`), Hoàn Tiền Vượt Gốc & Đua Trạng Thái Webhook
- **Day 94** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `Headless CMS`, Động Cơ `E-Commerce`, Sổ Cái Kép `BigInt` & Thanh Toán `VietQR`/`Stripe`

## Chương 7: Chương 7: Kiến Trúc `Multi-Tenant SaaS` (`PostgreSQL RLS`, `ReBAC` Zanzibar, Audit Chain) & Điều Phối Quy Trình Bền Vững Với `Temporal.io` (Day 95–102 · Độ khó 2/5)
> **Mục tiêu:** Thiết kế nền tảng phần mềm B2B phục vụ hàng vạn tổ chức cô lập an toàn và thực thi các quy trình kéo dài nhiều tuần không bao giờ mất trạng thái.
### Unit: Cô lập đa thuê bao RLS, Phân quyền RBAC/ABAC/ReBAC, Nhật ký nối băm, Temporal.io TypeScript SDK chuyên sâu & Usage Metering (8 ngày · chiến lược `component`)
- **Day 95** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Đa Thuê Bao (`Multi-Tenancy`), Định Tuyến Tên Miền Phụ & Khóa Tự Động Bằng `PostgreSQL Row-Level Security`
- **Day 96** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Quyền Theo Thuộc Tính Nghiệp Vụ Với `CASL` (`ABAC`) Dùng Chung Một Bộ Quy Tắc Giữa Backend Và Giao Diện Frontend
- **Day 97** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Quyền Theo Quan Hệ Đồ Thị `ReBAC` (`Zanzibar` / `OpenFGA`) & Sổ Nhật Ký Kiểm Toán Nối Chuỗi Băm Chống Chỉnh Sửa
- **Day 98** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Quy Trình Bền Vững Với `Temporal.io` (Phần 1): Cơ Chế Phát Lại Lịch Sử Tất Định & Tách Biệt `Activities`
- **Day 99** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Quy Trình Bền Vững Với `Temporal.io` (Phần 2): Tín Hiệu `Signals`, Bộ Hẹn Giờ Nhiều Tháng & Chuỗi Hoàn Tác `Saga`
- **Day 100** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đo Đếm Cước Tiêu Thụ Thời Gian Thực (`Usage-Based Metering`): Gom Lô Triệu Sự Kiện & Khóa Hạn Mức Gói Cước Tức Thì
- **Day 101** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Vòng Đời Dữ Liệu Tổ Chức: Xuất Toàn Bộ Kho Thuê Bao Dạng Luồng Nén & Quy Trình Xóa Sạch Đa Tầng Hợp Chuẩn
- **Day 102** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 7: Kiểm Chứng Cô Lập `Multi-Tenant RLS`, Phân Quyền `ReBAC`, `Temporal.io` & Đo Cước `Usage Metering`

## Chương 8: Chương 8: Hệ Phân Tán (`BullMQ`, `Kafka`, `Outbox`/`Saga`), `OpenTelemetry`, Vận Hành `Linux`/`Nginx`/`Docker`/`K8s`, `Cloudflare Edge` & Hạ Tầng `IaC` (`SST v3`) (Day 103–124 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ vận hành sản xuất thực thụ: từ hàng đợi sự kiện, truy vết phân tán, máy chủ Linux/Nginx/K8s tới khai báo hạ tầng đám mây bằng chính TypeScript.
### Unit: Hàng đợi BullMQ, Luồng sự kiện Kafka, Mẫu Transactional Outbox / Saga & Quan sát toàn diện Pino + OpenTelemetry + SLO (7 ngày · chiến lược `component`)
- **Day 103** [concept · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Tác Vụ Nền Với `BullMQ` (Phần 1): Hàng Đợi Ưu Tiên, Điều Tiết Tốc Độ Gọi API Ngoài & Chiến Lược Thử Lại
- **Day 104** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Tác Vụ Nền Với `BullMQ` (Phần 2): Cây Phụ Thuộc Cha–Con `FlowProducer` & Bảng Khôi Phục Hàng Đợi Thư Chết `DLQ`
- **Day 105** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Dòng Sự Kiện Với `Apache Kafka`: Khóa Phân Vùng Giữ Đúng Thứ Tự, Nhóm Tiêu Thụ & Xử Lý Lũy Đẳng
- **Day 106** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mẫu `Transactional Outbox`: Triệt Tiêu Lỗi Ghi Kép Giữa CSDL Quan Hệ Và Hệ Thống Hàng Đợi Sự Kiện Phân Tán
- **Day 107** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Giao Dịch Phân Tán Xuyên Nhiều Vi Dịch Vụ Với Mẫu `Saga` & Thiết Kế Các Bút Toán Hoàn Tác Lũy Đẳng (Chuẩn TT200 Năm 2026)
- **Day 108** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nhật Ký Cấu Trúc Hiệu Năng Cao Với `Pino`: Chuẩn Hóa Trường JSON, Tự Động Che Dữ Liệu Nhạy Cảm `PII` & Gắn Mã Yêu Cầu
- **Day 109** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Truy Vết Phân Tán Với `OpenTelemetry` & Quản Trị Độ Tin Cậy Dịch Vụ Theo Chỉ Số `SLI` / Ngân Sách Lỗi `SLO`
### Unit: Vận hành Linux/PM2/Nginx, Docker Multi-Stage, Kubernetes Rolling Deploy, Cloudflare Durable Objects, Hạ tầng `SST v3` IaC & Gỡ bão sự cố (12 ngày · chiến lược `component`)
- **Day 110** [concept · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Máy Chủ `Linux` Cho Kỹ Sư JS: Quản Lý Dịch Vụ Tự Khởi Động Lại Với `systemd` / `PM2`, Giới Hạn `ulimit` & Xoay Nhật Ký
- **Day 111** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình `Nginx` Làm Cổng Đón Lưu Lượng Sản Xuất: Bể Kết Nối Upstream, Chuyển Tiếp `WebSocket` & Giới Hạn Tốc Độ Theo IP
- **Day 112** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Máy Chủ Web Hiện Đại Với `Caddy`: Tự Động Cấp/Gia Hạn Chứng Chỉ `HTTPS`, Nén `Brotli` & Bật Sẵn `HTTP/3`
- **Day 113** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói `Docker` Multi-Stage Tối Giản Dưới 120MB Cho Node/Bun: Chạy Quyền `Non-Root`, Tối Ưu Lớp Đệm & Xử Lý Tín Hiệu `PID 1`
- **Day 114** [concept · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Cụm `Kubernetes` Cho Dịch Vụ JS/TS: Phân Biệt `Readiness` vs `Liveness Probes`, Giới Hạn Tài Nguyên & Tự Co Giãn `HPA`
- **Day 115** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Đường Ống `GitHub Actions` CI/CD Toàn Diện: Kiểm Tra Song Song, Quét Bảo Mật, Đẩy Ảnh Container & Phát Hành `Canary`
- **Day 116** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điện Toán Biên Toàn Cầu Với `Cloudflare Workers`: Ràng Buộc Runtime V8 Isolates, CSDL Biên `D1`, Bộ Đệm `KV` & Hàng Đợi `Queues`
- **Day 117** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phối Hợp Trạng Thái Mạnh Tại Biên Mạng Với `Cloudflare Durable Objects` & WebSockets Ngủ Đông Tiết Kiệm Chi Phí
- **Day 118** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hạ Tầng Dưới Dạng Mã Bằng TypeScript (Phần 1): Khai Báo CSDL, Kho Tệp, Hàng Đợi & Liên Kết Kiểu Tự Động Với `SST v3`
- **Day 119** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hạ Tầng Dưới Dạng Mã (Phần 2): Dựng Môi Trường Xem Trước Cô Lập Theo Từng Nhánh PR & Quản Lý Trạng Thái An Toàn Với `Pulumi`
- **Day 120** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Thảm Họa Hệ Phân Tán: Bão Thử Lại Cộng Hưởng (`Retry Storm`), Bản Tin Độc (`Poison Pill`) & Lệch Đồng Hồ Máy Chủ
- **Day 121** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 8: Kiểm Chứng `BullMQ`/`Kafka`/`Outbox`, `OpenTelemetry`, `Nginx`/`K8s`, `Durable Objects` & `SST v3`
### Unit: Đồ án Tổng kết Khóa 4: Xây dựng Nền tảng Thương mại, Sổ cái Thanh toán & Quản trị Đa Tổ chức (`PayLedger & Commerce Cloud`) (3 ngày · chiến lược `component`)
- **Day 122** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Phần 1): Hạt Nhân Đa Tổ Chức `PostgreSQL RLS` + `Drizzle`, Định Danh `Passkeys`/`Better Auth`, Phân Quyền `ReBAC` & Két Khóa `E2EE`
- **Day 123** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Phần 2): Giữ Chỗ Tồn Kho Nguyên Tử `Redis Lua`, Sổ Cái Kép `BigInt` (Chuẩn IFRS/TT200 2026), Thanh Toán `VietQR`/`Stripe` & Quy Trình `Temporal.io`
- **Day 124** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 (Phần 3): Cổng `API Gateway` Ngắt Mạch, `Transactional Outbox` + `BullMQ` Thông Báo Đa Kênh, Truy Vết `OpenTelemetry` & Đóng Gói `Docker`/`SST`
