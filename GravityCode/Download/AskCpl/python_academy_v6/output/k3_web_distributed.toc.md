# Giáo trình: Khóa 3: Web Full-Stack, API Hiện Đại, Database, Hệ Thống Phân Tán & DevOps

- **Lĩnh vực:** Python Web Development, Databases, Distributed Systems & DevOps
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 5 Chương · 74 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Tự dựng giao diện web sạch bằng HTML/CSS/JS tối thiểu, Jinja2+HTMX hoặc framework thuần Python (NiceGUI/Reflex/Streamlit)
- Thiết kế CSDL tối ưu (PostgreSQL, SQLAlchemy 2.0 Async, Alembic, Redis, MongoDB) không dính lỗi N+1 và race condition
- Xây dựng API chuẩn sản xuất với FastAPI/Litestar và Django/DRF hỗ trợ JWT/OAuth2, WebSocket, SSE, GraphQL và gRPC
- Vận hành hệ thống phân tán với Celery/Kafka/Outbox, Docker/Kubernetes, CI/CD, OpenTelemetry và Load Testing

## Chương 1: Chương 1: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python (Day 1–12 · Độ khó 2/5)
> **Mục tiêu:** Nắm giao diện web tối thiểu phía trình duyệt và xây web tương tác hiện đại hoàn toàn bằng Python.
### Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại (12 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: HTML5 Ngữ Nghĩa, Form, Accessibility & Cấu Trúc DOM Cho Python Dev
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: CSS3 Hiện Đại: Box Model, Flexbox, CSS Grid, Biến CSS & Responsive Mobile
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: JavaScript Tối Thiểu — Phần 1/2: DOM Events, Delegation, LocalStorage & Chống XSS `textContent`
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: JavaScript Tối Thiểu — Phần 2/2: `fetch()` Async JSON, `EventSource` (SSE) & `WebSocket` Client
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gọi API Từ Python Chuẩn Sản Xuất Với `httpx` (Async, HTTP/2, Retry & Connection Pool)
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Template Động Phía Server Với `Jinja2`: Kế Thừa Layout, Macros, Filters & Auto-Escaping
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Web Mượt Không Cần SPA Nặng Với `HTMX` (`hx-get`/`hx-post`, Swap, Polling & Boost)
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Micro-Framework `Flask`: Application Factory, Blueprints, Sessions & WSGI
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Web App Tương Tác Thuần Python: `NiceGUI` & `FastHTML`
- **Day 10** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Giao Diện Demo Dữ Liệu & AI Trong 15 Phút Với `Streamlit` & `Gradio` (`Session State`, Caching)
- **Day 11** [concept · 60p · 🖼️ `diagram_mermaid`]: Full-Stack Reactive Thuần Python Biên Dịch Sang React Với `Reflex` (State, Event Handlers & Routing)
- **Day 12** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: So Sánh 5 Kiến Trúc Giao Diện Web Bằng Python

## Chương 2: Chương 2: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) (Day 13–27 · Độ khó 2/5)
> **Mục tiêu:** Thiết kế lược đồ dữ liệu chuẩn hóa, tối ưu truy vấn SQL, chạy migration an toàn và kết hợp bộ đệm phân tán.
### Unit: SQL Nâng Cao & PostgreSQL Thực Chiến (6 ngày · chiến lược `component`)
- **Day 13** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Cơ Sở Dữ Liệu Quan Hệ: Chuẩn Hóa 3NF, Khóa Ngoại, Ràng Buộc & Chống Dị Thường
- **Day 14** [worked_example · 60p · 🖼️ `diagram_mermaid`]: SQL Phân Tích Nâng Cao: `JOIN`, `CTE` Đệ Quy & Window Functions (`ROW_NUMBER`, `RANK`, LAG)
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chỉ Mục B-Tree, Composite Index, `EXPLAIN ANALYZE` & Tối Ưu Truy Vấn Chậm
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Dịch `ACID`, Mức Cô Lập (Isolation Levels) & Chống Race Condition (`SELECT FOR UPDATE`)
- **Day 17** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tính Năng Vượt Trội Của `PostgreSQL` — Phần 1/2: `JSONB` GIN Index & Full-Text Search Tiếng Việt (`pg_trgm`)
- **Day 18** [concept · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` — Phần 2/2: `pgvector` (HNSW Index), Table Partitioning & `Connection Pooling` (`PgBouncer`)
### Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB (9 ngày · chiến lược `component`)
- **Day 19** [concept · 60p · 🖼️ `diagram_mermaid`]: `SQLAlchemy 2.0` Hiện Đại — Phần 1/2: `Mapped[T]`, `mapped_column`, Quan Hệ 1-N / N-N & Async Session
- **Day 20** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `SQLAlchemy 2.0` — Phần 2/2: Repository Pattern, Unit of Work & Bulk Upsert Tốc Độ Cao
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Triệt Tiêu Lỗi `N+1 Queries`: `selectinload`, `joinedload`, `subqueryload` & Profiling SQL
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tiến Hóa Schema An Toàn Với `Alembic` & Zero-Downtime Migration (Expand-Contract)
- **Day 23** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `Redis` — Phần 1/2: Cache-Aside, Write-Through, Chống Cache Stampede (Singleflight) & TTL Jitter
- **Day 24** [concept · 60p · 🖼️ `diagram_mermaid`]: `Redis` — Phần 2/2: Sliding Window Rate Limiter (`Lua` Script), Distributed Lock & `Redis Streams`
- **Day 25** [worked_example · 60p · 🖼️ `diagram_mermaid`]: NoSQL Document Store Với `MongoDB` (`PyMongo Async` / `Beanie ODM`): Aggregation Pipeline
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sao Lưu, Phục Hồi Tại Thời Điểm (`PITR`) & Diễn Tập Thảm Họa CSDL
- **Day 27** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiến Trúc Lưu Trữ Đa Tầng (Postgres + Redis + Vector)

## Chương 3: Chương 3: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) (Day 28–43 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng backend bất đồng bộ hiệu năng cao, bảo mật chuẩn OAuth2/JWT, hỗ trợ WebSocket/SSE và đa giao thức API.
### Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất (12 ngày · chiến lược `component`)
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế REST API Chuẩn Công Nghiệp: Tài Nguyên, Idempotency, Cursor Pagination & RFC 9457 Error
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `FastAPI` & `Pydantic v2`: Xác Thực Dữ Liệu Tốc Độ Rust, Custom Validators & `pydantic-settings`
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `FastAPI` Chuẩn Kiến Trúc: Router Phân Tách, `Depends` Injection & `lifespan` Quản Lý Pool
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xác Thực & Phân Quyền An Toàn: `Argon2` Password Hashing, Access/Refresh JWT & RBAC
- **Day 32** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: OAuth2 / OIDC (Đăng Nhập Google/GitHub), API Key & Nhập Môn Passkeys (WebAuthn)
- **Day 33** [concept · 60p · 🖼️ `diagram_mermaid`]: Middleware, CORS An Toàn, Request-ID Correlation, Nén GZip & Giới Hạn Tốc Độ
- **Day 34** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Upload/Download Tệp Lớn Dạng Luồng (`StreamingResponse`) & Lưu Trữ Đối Tượng `S3`/`MinIO` Presigned URL
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đẩy Dữ Liệu Một Chiều Thời Gian Thực Với `Server-Sent Events (SSE)` & Tích Hợp Luồng AI Token
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Hai Chiều Thời Gian Thực Với `WebSocket` & Pub/Sub Đa Worker
- **Day 37** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Multi-Tenant SaaS` (Row-Level Security, Tenant Context & Quota Theo Tổ Chức)
- **Day 38** [concept · 60p · 🖼️ `diagram_mermaid`]: So Sánh `FastAPI` vs `Litestar` & Tầng Máy Chủ `ASGI` (`Uvicorn`, Granian Rust)
- **Day 39** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Toàn Diện API Với `pytest-asyncio`, `httpx.ASGITransport` & Override Dependencies
### Unit: GraphQL (`Strawberry`) & gRPC (`Protobuf`) Cho Microservices (4 ngày · chiến lược `component`)
- **Day 40** [concept · 60p · 🖼️ `diagram_mermaid`]: API `GraphQL` Chuẩn Type Hints Với `Strawberry` + DataLoader Chống N+1
- **Day 41** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `gRPC` & Protocol Buffers (`protobuf`): Định Nghĩa `.proto`, Unary & Bidirectional Streaming
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hệ Thống `Webhooks` Tin Cậy: Chữ Ký `HMAC-SHA256`, Chống Replay & Retry Hàng Đợi
- **Day 43** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiến Trúc API Đa Giao Thức (REST + WS + GraphQL + gRPC)

## Chương 4: Chương 4: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp (Day 44–53 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ framework 'đầy đủ pin' mạnh nhất Python cho quản trị nội bộ, cổng thương mại và hệ thống nghiệp vụ phức tạp.
### Unit: Django ORM, Admin Tùy Biến, Auth & Views (5 ngày · chiến lược `component`)
- **Day 44** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Django` MTV, Tổ Chức Multi-App & Cấu Hình Đa Môi Trường (Dev/Prod)
- **Day 45** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Django ORM Chuyên Sâu: `Q`/`F` Objects, `annotate`, `Subquery`, select_related & prefetch_related
- **Day 46** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tùy Biến `AbstractUser` (Đăng Nhập Email), Permissions, Groups & Bảo Mật CSRF/XSS
- **Day 47** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biến `Django Admin` Thành Hệ Quản Trị Doanh Nghiệp: Inlines, Actions, Filters & Tối Ưu Query
- **Day 48** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Django Forms, `ModelForm`, Formsets, Class-Based Views (CBV) & Signals An Toàn
### Unit: Django REST Framework (DRF), Channels & Kiểm Thử Django (5 ngày · chiến lược `component`)
- **Day 49** [concept · 60p · 🖼️ `diagram_mermaid`]: DRF `Serializer`, `ModelSerializer`, Nested Validation & `ViewSet`/`Router`
- **Day 50** [worked_example · 60p · 🖼️ `diagram_mermaid`]: DRF Bảo Mật: SimpleJWT, Object-Level Permissions, Throttling & Tài Liệu `drf-spectacular`
- **Day 51** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Django Channels` (ASGI WebSocket) & Chiến Lược Cache Tầng View/Template/Low-Level
- **Day 52** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Django Với `pytest-django` + `factory_boy` & Checklist Triển Khai Production
- **Day 53** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Khi Nào Chọn Django + DRF vs FastAPI

## Chương 5: Chương 5: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 (Day 54–74 · Độ khó 2/5)
> **Mục tiêu:** Đưa ứng dụng web Python lên quy mô chịu tải thực tế với tác vụ nền, container, giám sát toàn diện và dự án tổng kết.
### Unit: Tác vụ nền & Kiến trúc Hướng Sự Kiện (Celery, Kafka, Event-Driven) (5 ngày · chiến lược `component`)
- **Day 54** [concept · 60p · 🖼️ `diagram_mermaid`]: Hàng Đợi Tác Vụ Nền Với `Celery` / `TaskIQ` — Phần 1/2: Broker, Retry Backoff, Idempotency & Result Backend
- **Day 55** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hàng Đợi Nâng Cao — Phần 2/2: Chuỗi Công Việc (`Chain`/`Chord`), Lịch `Beat`, Hàng Đợi Ưu Tiên & Giám Sát `Flower`
- **Day 56** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Luồng Sự Kiện Với `Apache Kafka` & `FastStream` (Producer, Consumer Groups, Partition & DLQ)
- **Day 57** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Hướng Sự Kiện: Transactional Outbox, Idempotent Consumer & Saga Pattern
- **Day 58** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Phân Tán Chịu Lỗi: `Circuit Breaker`, `Bulkhead`, `Retry Budget` & `Graceful Shutdown`
### Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing (8 ngày · chiến lược `component`)
- **Day 59** [concept · 60p · 🖼️ `diagram_mermaid`]: `Docker` Tối Ưu Cho Python: Multi-Stage Build Với `uv`, Non-Root User & Giảm Size Image 5×
- **Day 60** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Docker Compose` Đa Dịch Vụ & `Nginx`/`Caddy` Reverse Proxy + HTTPS Tự Động
- **Day 61** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Kubernetes` Thực Dụng — Phần 1/2: Pod, `Deployment`, `Service`, `ConfigMap`, Secret & Liveness/Readiness Probes
- **Day 62** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Kubernetes` — Phần 2/2: `Ingress`, Tự Mở Rộng `HPA`, `Helm Chart` & Chiến Lược Blue-Green/Canary
- **Day 63** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: CI/CD Tự Động Với `GitHub Actions`: Lint → Test → Build Container → Deploy An Toàn
- **Day 64** [concept · 60p · 🖼️ `diagram_mermaid`]: Quan Sát Hệ Thống — Phần 1/2: Nhật Ký Cấu Trúc `structlog` JSON & Chỉ Số `Prometheus` (RED Method)
- **Day 65** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quan Sát Hệ Thống — Phần 2/2: Truy Vết Phân Tán `OpenTelemetry` Xuyên Suốt API → DB → Worker
- **Day 66** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Chịu Tải Với `Locust` & Phân Tích Độ Trễ P95/P99
### Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ (8 ngày · chiến lược `component`)
- **Day 67** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 1/8: Thiết Kế Kiến Trúc, Sơ Đồ ER & Đặc Tả API OpenAPI
- **Day 68** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 2/8: Tầng Lưu Trữ SQLAlchemy 2.0 + Alembic + Hệ Thống Auth JWT/RBAC
- **Day 69** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 3/8: Nghiệp Vụ Đơn Hàng Chống Overselling & Cursor Pagination
- **Day 70** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 4/8: Tích Hợp Redis Cache, Rate Limit & WebSocket Thông Báo Realtime
- **Day 71** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 5/8: Worker Nền (Celery/FastStream) + Outbox Xuất Hóa Đơn & Email
- **Day 72** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 6/8: Giao Diện Người Dùng (`Jinja2`+`HTMX`) & Bảng Điều Khiển Quản Trị
- **Day 73** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 7/8: Đóng Gói `Docker Compose` + Prometheus/Structlog + CI Workflow
- **Day 74** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 8/8: Kiểm Thử Tích Hợp, Chịu Tải `Locust` & Tổng Kết Khóa 3
