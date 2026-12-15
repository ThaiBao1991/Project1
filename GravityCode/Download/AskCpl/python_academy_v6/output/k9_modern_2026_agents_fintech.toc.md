# Giáo trình: Khóa 9: Agentic Frameworks (`PydanticAI`/`DSPy`/`FastMCP`), Hệ Thống Bền Vững `Temporal.io`, Python Web Dashboards & Kỹ Thuật Sổ Cái FinTech

- **Lĩnh vực:** Python 2026 Agentic AI PydanticAI DSPy FastMCP Temporal Durable Execution Web UI FinTech Double-Entry Ledger
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 4 Chương · 76 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Xây dựng tác tử AI chuẩn sản xuất với PydanticAI, tối ưu hóa prompt bằng DSPy MIPROv2, vận hành FastMCP Server/Host Client và giám sát chi phí theo chuẩn OpenTelemetry GenAI.
- Thiết kế quy trình phân tán bền vững bằng Temporal.io Python SDK với Deterministic Workflows, Signals/Updates, Saga, Continue-As-New, PayloadCodec mã hóa và kiểm thử Time-Skipping Replay.
- Phát triển thành thạo ứng dụng Web & AI/Data Dashboard thuần Python chuẩn sản xuất với Streamlit Fragments/AppTest, Gradio 5 Queue, NiceGUI AsyncIO Telemetry, Reflex Substates và FastHTML+HTMX.
- Triển khai sổ cái kế toán kép bất biến (TT200/IFRS 2025–2026), giải mã VietQR EMVCo CRC16, đối soát thanh toán 3 chiều và xuất báo cáo Excel lớn + PDF vector ký số PAdES bằng pyHanko.

## Chương 1: Chương 1: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 (Day 1–20 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ kỹ nghệ xây dựng tác tử AI chuẩn sản xuất 2026: kiểm tra kiểu tĩnh với PydanticAI, biên dịch prompt tự động bằng DSPy, triển khai máy chủ/trình khách FastMCP đa kênh và giám sát chi phí/độ trễ theo chuẩn OpenTelemetry GenAI.
### Unit: Tác Tử Kiểu Tĩnh Chuẩn Sản Xuất Với `PydanticAI` (5 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: `PydanticAI` Cốt Lõi: `Agent[DepsT, OutputT]`, `RunContext` & Dependency Injection Kiểu Tĩnh
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `PydanticAI` Streaming Structured Outputs, Partial Validation & Cơ Chế Tự Sửa `ModelRetry`
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Công Cụ Động Trong `PydanticAI`: Dynamic System Prompts, `prepare` Tool Hooks & Phê Duyệt Hành Động
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đồ Thị Trạng Thái Kiểu Tĩnh Với `pydantic-graph`: `BaseNode`, Liên Kết Cạnh & Lưu Vết Phiên
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tác Tử Tất Định Với `TestModel`, `FunctionModel` & Bộ Đánh Giá `pydantic-evals`
### Unit: Biên Dịch & Tối Ưu Hóa Prompt Toán Học Với `DSPy` (5 ngày · chiến lược `component`)
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Khai Báo `DSPy`: `Signature`, `InputField`/`OutputField`, Predict & ChainOfThought
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ràng Buộc Đầu Ra Trong `DSPy`: `TypedPredictor` & Cơ Chế Tự Quay Lui Kiểm Tra Điều Kiện
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trình Biên Dịch `BootstrapFewShot` & Tìm Kiếm Ngẫu Nhiên Tự Chọn Bộ Ví Dụ Mẫu Tối Ưu
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Hóa Đa Tầng Với `MIPROv2`: Kết Hợp Đề Xuất Chỉ Thị & Lựa Chọn Ví Dụ Bằng Bayesian Optimization
- **Day 10** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Giữa Chương: Đối Chiếu `PydanticAI` Type-Safe Agents & Biên Dịch `DSPy`
### Unit: Giao Thức `MCP` Chuẩn Công Nghiệp Với Python `mcp` SDK (`FastMCP` 2026) (5 ngày · chiến lược `component`)
- **Day 11** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `FastMCP` Lifespan, Typed Context & Giao Vận `stdio` JSON-RPC 2.0 Chuẩn Xác
- **Day 12** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Vận `Streamable HTTP` Trong Python `mcp` SDK, Phục Hồi Phiên & Xác Thực Bearer/OAuth 2.1
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Hai Chiều Trong MCP: `Sampling`, Workspace `Roots`, `Elicitation` & Báo Tiến Độ
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng `MCP Host Client` Đa Máy Chủ Với `AsyncExitStack`, Phân Vùng Tên Công Cụ & Chính Sách Quyền
- **Day 15** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ Giao Thức MCP: Chống Giả Mạo Mô Tả Công Cụ (`Tool Poisoning`), Ràng Buộc Schema & Fuzz Test
### Unit: Chuẩn Giám Sát `OpenTelemetry GenAI` & Kiểm Soát Chi Phí / Độ Trễ Thực Chiến (5 ngày · chiến lược `component`)
- **Day 16** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `OpenTelemetry GenAI` Semantic Conventions (`gen_ai.*` Attributes, Spans & Metrics)
- **Day 17** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ẩn Danh Hóa Thông Tin Nhạy Cảm (`PII Redaction` SpanProcessor) & Xuất Luồng OTLP
- **Day 18** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bộ Điều Tiết Ngân Sách AI Thời Gian Thực: Sổ Cái Token Theo Tổ Chức, Hạn Ngạch Cứng & Cầu Dao Ngắt
- **Day 19** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Độ Trễ Chuẩn SLA: Timeout Theo Từng Pha, `Hedged Requests` & Hạ Bậc Mô Hình Tự Động
- **Day 20** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiến Trúc Tác Tử Doanh Nghiệp (`PydanticAI` + `DSPy` + `FastMCP` + `OTel`)

## Chương 2: Chương 2: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK (Day 21–39 · Độ khó 2/5)
> **Mục tiêu:** Xóa bỏ hoàn toàn nỗi ám ảnh mất trạng thái giữa chừng khi mạng đứt hoặc tiến trình sập bằng mô hình thực thi bền vững (Durable Execution) của Temporal.io trên Python.
### Unit: Mô Hình Thực Thi Bền Vững, Luật Tất Định Workflow & Thiết Kế Activity An Toàn (5 ngày · chiến lược `component`)
- **Day 21** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Temporal.io`: Event History, Task Queues & Cơ Chế Worker Long-Polling
- **Day 22** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Luật Tất Định Trong `@workflow.defn`: Sandbox Cô Lập, `workflow.now()`, `workflow.uuid4()` & Import An Toàn
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `@activity.defn` (Async/Thread/Multiprocess), Khóa Bất Biến & `Pydantic` DataConverter
- **Day 24** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ma Trận 4 Loại Timeout (`StartToClose`, `ScheduleToClose`, `ScheduleToStart`, `Heartbeat`) & RetryPolicy
- **Day 25** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tác Vụ Nặng Dài Hạn Với `activity.heartbeat()` & Tiếp Tục Từ Điểm Dừng (`heartbeat_details`)
### Unit: Tương Tác Trạng Thái Sống (`Signals`, `Queries`, `Updates`) & Giao Dịch Bù Trừ `Saga` (5 ngày · chiến lược `component`)
- **Day 26** [concept · 60p · 🖼️ `diagram_mermaid`]: Nhận Sự Kiện Ngoài Với `@workflow.signal` & Chờ Có Hạn Giờ `workflow.wait_condition`
- **Day 27** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đọc Trạng Thái `@workflow.query` & Cập Nhật Đồng Bộ Có Kiểm Tra `@workflow.update` (`validator`)
- **Day 28** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Giao Dịch Phân Tán `Saga` Bằng Temporal: Ngăn Xếp Hoàn Tác Ngược Thứ Tự Chịu Lỗi
- **Day 29** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quy Trình Phê Duyệt Đa Cấp & Leo Thang Tự Động Bằng `Durable Timers` (`workflow.sleep`)
- **Day 30** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Giữa Chương: Luật Tất Định, Timeout 4 Tầng, `Update` & Mẫu Bù Trừ `Saga`
### Unit: Mở Rộng Quy Mô Lớn: `Child Workflows`, `Continue-As-New`, Lịch Chạy & Mã Hóa Đầu-Cuối (4 ngày · chiến lược `component`)
- **Day 31** [concept · 60p · 🖼️ `diagram_mermaid`]: Phân Rã Quy Trình Lớn Với `execute_child_workflow`, `ParentClosePolicy` & Chia Nhánh Song Song
- **Day 32** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Thực Thể Sống Dài Hạn & Tránh Tràn Lịch Sử Với `workflow.continue_as_new`
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Lịch Doanh Nghiệp Với `Temporal Schedules` (Overlap Policy, Backfill) & `Search Attributes`
- **Day 34** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mã Hóa Đầu-Cuối Dữ Liệu Workflow Với Custom `PayloadCodec` (`AES-256-GCM` & Xoay Khóa)
### Unit: Tiến Hóa Phiên Bản Không Gián Đoạn, Kiểm Thử Tua Thời Gian & Vận Hành Sản Xuất (5 ngày · chiến lược `component`)
- **Day 35** [concept · 60p · 🖼️ `diagram_mermaid`]: Nâng Cấp Quy Trình Đang Chạy: `workflow.patched`, `deprecate_patch` & Worker Versioning
- **Day 36** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tự Động Với `WorkflowEnvironment.start_time_skipping()` & `Replayer` Lịch Sử JSON
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tinh Chỉnh Worker Chuẩn Sản Xuất: `Sticky Execution`, Giới Hạn Khe Thực Thi, `OpenTelemetry` & Deadlock
- **Day 38** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Liên Kết Quy Trình Xuyên Ranh Giới Hệ Thống Với `Temporal Nexus` & Hợp Đồng Dịch Vụ Bền Vững
- **Day 39** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiến Trúc & Vận Hành Hệ Thống `Temporal.io` Chịu Lỗi Toàn Diện

## Chương 3: Chương 3: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới (Day 40–57 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng các hệ thống giao diện quản trị dữ liệu, bàn làm việc AI đa phương thức và ứng dụng nội bộ tốc độ cao viết hoàn toàn bằng Python với kiến trúc trạng thái chuẩn sản xuất.
### Unit: Kiến Trúc `Streamlit` Chuẩn Sản Xuất: Fragment Cô Lập, Đa Trang RBAC & Kiểm Thử `AppTest` (4 ngày · chiến lược `component`)
- **Day 40** [concept · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Thực Thi Của `Streamlit` & Cô Lập Vùng Cập Nhật Tức Thì Với `@st.fragment(run_every=...)`
- **Day 41** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Đa Trang `st.navigation` / `st.Page`, Phân Quyền Vai Trò & Custom `st.connection`
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bàn Làm Việc Dữ Liệu Với `st.data_editor` (Kiểm Định Thay Đổi), `st.write_stream` & PyArrow
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Giao Diện Không Cần Trình Duyệt Với `streamlit.testing.v1.AppTest` Trong `pytest`
### Unit: Ứng Dụng AI Đa Phương Thức & Điều Tiết Hàng Đợi Chịu Tải Với `Gradio` (4 ngày · chiến lược `component`)
- **Day 44** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `gr.Blocks` Chuyên Sâu: Đồ Thị Sự Kiện Đa Nhánh, `gr.State` Cô Lập Phiên & `@gr.render`
- **Day 45** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Streaming Đa Phương Thức Trong `Gradio`: Generator Văn Bản/Âm Thanh Tức Thì & Hủy Tác Vụ `cancels`
- **Day 46** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Tiết Hàng Đợi `app.queue(default_concurrency_limit=...)`, Nhúng `mount_gradio_app` & `gradio_client`
- **Day 47** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Giữa Chương: Kiến Trúc `Streamlit` Fragments & Hàng Đợi Đa Luồng `Gradio`
### Unit: Điều Khiển Thời Gian Thực & Telemetry Phần Cứng / IoT Với `NiceGUI` AsyncIO (4 ngày · chiến lược `component`)
- **Day 48** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `NiceGUI` Chuyên Sâu: Phân Tầng `app.storage`, `@ui.refreshable` & Cô Lập Phiên Theo Client
- **Day 49** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảng Tốc Độ Cao `ui.aggrid` & Biểu Đồ `ui.echart` Đẩy Dữ Liệu Trực Tiếp Qua `asyncio` Không Giật
- **Day 50** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Buồng Lái Giám Sát Thiết Bị & IoT Thời Gian Thực Với `NiceGUI` (Mô Phỏng An Toàn Điện Áp Thấp 3.3V)
- **Day 51** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chạy Tác Vụ Nặng Với `run.cpu_bound`/`io_bound`, Chế Độ Cửa Sổ Native & Kiểm Thử `nicegui.testing.User`
### Unit: Quản Trị State Phức Tạp Trong `Reflex` & Kiến Trúc Hypermedia `FastHTML` + `HTMX` (6 ngày · chiến lược `component`)
- **Day 52** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc State Lớn Trong `Reflex`: Chia Nhỏ `Substate`, `@rx.var(cache=True)` & `@rx.event(background=True)`
- **Day 53** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bọc Component React Chuyên Dụng Trong `Reflex` (`rx.Component`) & Bảo Vệ Tuyến Đường Phía Backend
- **Day 54** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Hypermedia Chuẩn Sản Xuất Với `FastHTML`: Cây Thẻ `FT`, Đa Vùng `hx-swap-oob` & Luồng `SSE`
- **Day 55** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mẫu UX Bền Vững Với `FastHTML` + `HTMX`: Đồng Bộ URL (`hx-push-url`), Kiểm Tra Form Tại Chỗ & Chống CSRF
- **Day 56** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đo Đạc RAM/Độ Trễ & Ma Trận Kiến Trúc 5 Framework Web UI Thuần Python Cho Doanh Nghiệp
- **Day 57** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Làm Chủ Toàn Diện Giao Diện Dữ Liệu, AI & Quản Trị Thuần Python

## Chương 4: Chương 4: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn (Day 58–76 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng lõi tài chính kế toán chính xác từng xu không bao giờ lệch số dư, giải mã chuẩn thanh toán VietQR EMVCo, đối soát tự động 3 chiều, xuất báo cáo Excel/PDF ký số mật mã và hoàn thành Capstone FinOps tự hành.
### Unit: Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry Ledger`) Chuẩn TT200 / IFRS 2025–2026 (4 ngày · chiến lược `component`)
- **Day 58** [concept · 60p · 🖼️ `diagram_mermaid`]: Số Học Tiền Tệ Đa Ngoại Tệ (`ISO 4217`): Làm Tròn `ROUND_HALF_EVEN` & Chia Xu Lẻ Không Mất Tổng
- **Day 59** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Sổ Cái Kế Toán Kép Bất Biến (`Append-Only Ledger`): Bút Toán Nợ/Có & Đảo Bút Toán `Reversal`
- **Day 60** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tạm Giữ Số Dư (`Pending Hold -> Capture/Void`) & Chống Nghẽn Khóa Tài Khoản Nóng (`Sub-Ledger`)
- **Day 61** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuỗi Băm Kiểm Toán Sổ Cái (`Ledger Hash-Chain`), Khóa Sổ Kỳ Kế Toán & Kiểm Thử Bất Biến `Hypothesis`
### Unit: Chuẩn Mã `VietQR` EMVCo, Cổng Webhook Thanh Toán Bất Biến & Đối Soát 3 Chiều (5 ngày · chiến lược `component`)
- **Day 62** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Mã & Tạo Chuỗi `VietQR` (`EMVCo` TLV): Định Danh `NAPAS 247` & Kiểm Định `CRC-16/CCITT-FALSE`
- **Day 63** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cổng Nhận Webhook Thanh Toán Chịu Lỗi: Khóa `Idempotency`, Máy Trạng Thái Đơn & Sự Kiện Đến Ngược Thứ Tự
- **Day 64** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Đối Soát Tự Động 3 Chiều (`Đơn Hàng ↔ Cổng Thanh Toán ↔ Sao Kê Ngân Hàng`) & Xử Lý Lệch T+1
- **Day 65** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Tính Biểu Phí Bậc Thang, Thuế GTGT & Sinh Dữ Liệu Hóa Đơn Điện Tử XML (Nghị Định 70/2025/NĐ-CP)
- **Day 66** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Giữa Chương: Sổ Cái Kép TT200/IFRS 2025–2026, `VietQR` EMVCo & Đối Soát 3 Chiều
### Unit: Xuất Sổ Tài Chính Excel Lớn, Dàn Trang PDF Vector Sắc Nét & Chữ Ký Số Mật Mã `pyHanko` (5 ngày · chiến lược `component`)
- **Day 67** [concept · 60p · 🖼️ `diagram_mermaid`]: Xuất Báo Cáo Tài Chính & Sổ Cái Lớn Ra Excel Với `XlsxWriter` (`constant_memory`), Named Styles & Khóa Ô
- **Day 68** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biểu Đồ Cầu Thang Dòng Tiền (`Waterfall`), Bảng Chéo & Kiểm Toán Sai Khác Công Thức Sổ Excel (`OpenPyXL`)
- **Day 69** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Dàn Trang Sao Kê & Báo Cáo Quản Trị Chuẩn In Ấn Với `WeasyPrint` (CSS `@page`, Ngắt Bảng & Vector SVG)
- **Day 70** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Hàng Loạt Chứng Từ Tốc Độ Cao Với `ReportLab Platypus` (`Flowables`, Bảng Đa Trang & Lưu Trữ `PDF/A`)
- **Day 71** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Ký Số Mật Mã Tài Liệu PDF Chuẩn `PAdES` Với `pyHanko`: Chứng Thư `X.509`, Dấu Thời Gian & Đa Chữ Ký
### Unit: Capstone Khóa 9 (5 Ngày): Nền Tảng Sổ Cái, Đối Soát Bền Vững & Trợ Lý Kiểm Toán Tự Hành `AegisFinOps` (5 ngày · chiến lược `component`)
- **Day 72** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 1/5: Nhân Sổ Cái Kép Bất Biến `AegisFinOps`, Tạo Mã `VietQR` & Cổng Webhook Bất Biến
- **Day 73** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 2/5: Điều Phối Đối Soát Cuối Ngày T+1 & Quy Trình Hoàn Tiền `Saga` Bằng `Temporal.io`
- **Day 74** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 3/5: Trợ Lý Kiểm Toán `PydanticAI` + Prompt Biên Dịch `DSPy` Qua `FastMCP` & `OTel GenAI`
- **Day 75** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 4/5: Buồng Lái Điều Hành (`NiceGUI` / `FastHTML`) + Xuất Sổ Excel & Sao Kê PDF Ký Số `pyHanko`
- **Day 76** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 5/5: Kiểm Thử Fuzzing Bất Biến Tài Chính, Replay Lịch Sử `Temporal` & Đóng Gói `AegisFinOps`
