# Giáo trình: Khóa 8: Kỹ Thuật Dữ Liệu Lớn & Lakehouse (`Polars`/`DuckDB`/`Iceberg`/`PySpark`), Tài Chính Định Lượng, GIS, Khoa Học/Lượng Tử & Siêu Đồ Án Toàn Học Viện

- **Lĩnh vực:** Python Data Engineering Lakehouse Quant Finance GIS Scientific Computing Quantum Capstone
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 4 Chương · 57 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Xây dựng được kho dữ liệu Lakehouse hiện đại dùng Polars, DuckDB, Apache Iceberg (ACID/Time-Travel), PySpark, Dagster và dbt.
- Thiết kế, backtest chống thiên lệch và quản trị rủi ro (Sharpe, CVaR, Kelly, Monte Carlo, Black-Scholes) trên dữ liệu tài chính giả lập.
- Ứng dụng thành thạo Python vào GIS bản đồ vệ tinh, giải phương trình khoa học SciPy/SymPy, Tin sinh học và mạch lượng tử Qiskit.
- Hoàn thành Siêu Đồ Án 25 ngày `OmniPy Platform` kết nối đồng bộ tinh hoa của cả 8 khóa học vào một sản phẩm chuẩn công nghiệp.

## Chương 1: Chương 1: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) (Day 1–13 · Độ khó 2/5)
> **Mục tiêu:** Xử lý dữ liệu hàng chục đến hàng trăm triệu dòng siêu tốc trên cả máy cá nhân lẫn cụm phân tán theo kiến trúc Lakehouse hiện đại 2025–2026.
### Unit: Phân Tích & Xử Lý Dữ Liệu Tốc Độ Cao (`Pandas 2.x`, `Polars` & `DuckDB`) (5 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: `Pandas 2.x` Apache Arrow Backend: Giảm 70% RAM, Kiểu `Categorical` & Tránh Lỗi `SettingWithCopy`
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Trực Quan Hóa Dữ Liệu Tương Tác Với `Plotly` & Ngữ Pháp Đồ Thị `Altair` (Xuất HTML Offline)
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Polars` (Nhân Rust) — Phần 1/2: Biểu Thức Cột (`Expr`), `LazyFrame` & Bộ Tối Ưu Truy Vấn (`Predicate Pushdown`)
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Polars` — Phần 2/2: Xử Lý Dữ Liệu Lớn Hơn RAM (`Streaming Engine`), `Window Functions` & Tích Hợp `Arrow` Zero-Copy
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `DuckDB` — Động Cơ OLAP Nhúng Siêu Tốc: Truy Vấn SQL Trực Tiếp Trên Thư Mục `Parquet`/`JSON` Nhiều GB
### Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` (8 ngày · chiến lược `component`)
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Lakehouse` 2025–2026 Với `Apache Iceberg` — Phần 1/2: Metadata Tree, Giao Dịch ACID & Ghi Dữ Liệu (`PyIceberg`)
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Apache Iceberg` — Phần 2/2: `Schema Evolution`, `Hidden Partitioning`, `Time-Travel` & Nén Tệp Nhỏ Compaction
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `PySpark` Xử Lý Phân Tán — Phần 1/2: Kiến Trúc Driver/Executor, `Catalyst Optimizer` & Biến Đổi DataFrame
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `PySpark` — Phần 2/2: Tối Ưu `Shuffle`, `Broadcast Join`, `AQE` & Kỹ Thuật Salting Chống Data Skew
- **Day 10** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Luồng Dữ Liệu Hiện Đại Với `Dagster` (So Sánh `Airflow`): `Software-Defined Assets`, Backfill & Tự Thử Lại
- **Day 11** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Hóa Kho Dữ Liệu (`Star Schema` / `Medallion`) Với `dbt-duckdb` & Kiểm Định Chất Lượng `Pandera`
- **Day 12** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Dữ Liệu Thời Gian Thực (`Streaming ETL` & `CDC` — Change Data Capture) Đẩy Thẳng Vào `DuckDB`/`Iceberg`
- **Day 13** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Chọn Đúng Kiến Trúc Dữ Liệu (`Polars`/`DuckDB` vs `Iceberg` vs `PySpark`)

## Chương 2: Chương 2: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) (Day 14–22 · Độ khó 2/5)
> **Mục tiêu:** Áp dụng thống kê, tối ưu hóa và mô phỏng chặt chẽ vào dữ liệu thị trường tài chính — nhấn mạnh khoa học quản trị rủi ro và kiểm chứng không thiên lệch.
### Unit: Dữ Liệu Thị Trường, Phân Tích Chuỗi Thời Gian & Kiểm Thử Ngược (`Backtest`) Chống Thiên Lệch (4 ngày · chiến lược `component`)
- **Day 14** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Dữ Liệu Thị Trường (`yfinance/CCXT`), Chuẩn Hóa OHLCV & Phát Hiện 3 Cạm Bẫy: `Look-Ahead`, `Survivorship` & Overfitting
- **Day 15** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thống Kê Chuỗi Thời Gian Tài Chính: Lợi Suất Log, Biến Động (`Volatility`), Kiểm Định Dừng (`ADF`) & Đồng Liên Kết (`Cointegration`)
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Chiến Lược Vector Hóa Bằng `Polars/NumPy`: Bám Xu Hướng, Đảo Chiều (`Mean-Reversion`) & `Pairs Trading`
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Backtest Theo Sự Kiện Chính Xác (`Backtrader` / Engine Tự Viết): Phí Giao Dịch, Trượt Giá (`Slippage`) & `Walk-Forward Validation`
### Unit: Quản Trị Rủi Ro Danh Mục, Định Giá Phái Sinh (`QuantLib`) & Giả Lập `Paper-Trading` (5 ngày · chiến lược `component`)
- **Day 18** [concept · 60p · 🖼️ `diagram_mermaid`]: Đo Lường Hiệu Quả & Tối Ưu Danh Mục: `Sharpe/Sortino`, `Max Drawdown`, `Markowitz Efficient Frontier` & `Risk Parity`
- **Day 19** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Rủi Ro Nâng Cao: `VaR` / `CVaR`, Công Thức `Kelly` Phân Đoạn & Mô Phỏng `Monte Carlo` Chịu Áp Lực
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Định Giá Quyền Chọn & Phái Sinh: Mô Hình `Black-Scholes`, Các Hệ Số Hy Lạp (`Delta/Gamma/Vega`) & `QuantLib-Python`
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống `Paper-Trading` Giả Lập 100%: Máy Trạng Thái Lệnh, Cầu Dao Cắt Lỗ (`Circuit Breaker`) & Kiểm Toán Nhật Ký
- **Day 22** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Khoa Học Tài Chính Định Lượng & 12 Sai Lầm Gây Mất Vốn Trong Mô Hình Hóa

## Chương 3: Chương 3: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) (Day 23–32 · Độ khó 2/5)
> **Mục tiêu:** Khám phá sức mạnh vượt biên giới của Python trong không gian địa lý, toán học kỹ thuật, sinh học phân tử và lập trình mạch lượng tử.
### Unit: Hệ Thống Thông Tin Địa Lý (`GIS`) & Tính Toán Khoa Học/Đồ Thị (5 ngày · chiến lược `component`)
- **Day 23** [concept · 60p · 🖼️ `diagram_mermaid`]: Bản Đồ Vector Với `GeoPandas` & `Shapely`: Hệ Quy Chiếu `CRS` (WGS84 vs UTM), Buffer & `Spatial Join`
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ảnh Vệ Tinh `Rasterio` (Tính Chỉ Số Thực Vật `NDVI` / Độ Cao `DEM`) & Bản Đồ Web Tương Tác `Folium`
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tính Toán Khoa Học Với `SciPy`: Tối Ưu Hóa Phi Tuyến, Giải Hệ Phương Trình Vi Phân (`ODE`) & Biến Đổi Tín Hiệu
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đại Số Ký Hiệu Với `SymPy`: Đạo Hàm, Tích Phân Giải Tích, Đại Số Tuyến Tính & Tự Sinh Mã `NumPy`/`C` (`lambdify`)
- **Day 27** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Khoa Học Mạng Lưới Với `NetworkX`: `PageRank`, Phát Hiện Cộng Đồng (`Louvain`) & Tối Ưu Định Tuyến Vận Tải
### Unit: Tin Sinh Học (`Biopython`) & Lập Trình Máy Tính Lượng Tử (`Qiskit` / `PennyLane`) (5 ngày · chiến lược `component`)
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: Tin Sinh Học Với `Biopython`: Xử Lý Chuỗi `DNA/RNA/Protein` (FASTA), Phiên Mã Dịch Mã & So Khớp Trình Tự (`Alignment`)
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Lượng Tử (`Qiskit`) — Phần 1/3: `Qubit`, Chồng Chập `Hadamard`, Vướng Víu `CNOT`/Bell & Mô Phỏng Aer
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Lượng Tử (`Qiskit`) — Phần 2/3: Thuật Toán Tìm Kiếm `Grover` $O(\sqrt{N})$ & Khuếch Đại Biên Độ
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Lượng Tử (`Qiskit` / `PennyLane`) — Phần 3/3: Biến Đổi Fourier Lượng Tử (`QFT`) & Mạch Biến Phân `VQE`/QML
- **Day 32** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Hệ Sinh Thái Python Khoa Học (GIS — SciPy/SymPy — Bio — Quantum)

## Chương 4: Chương 4: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học (Day 33–57 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng một hệ thống phần mềm hoàn chỉnh tầm cỡ kỹ sư trưởng kết hợp: Thư viện Rust/PyO3 (K1) + Mini-LLM & RAG/MCP (K2) + FastAPI/Docker/Redis (K3) + Desktop Media & Streaming (K4) + Mini-Game Ôn Tập (K5) + Xác Thực Mật Mã & Merkle Proof (K6) + Tự Động Hóa DSL & Phòng Thủ OWASP (K7) + Lakehouse DuckDB/Iceberg & Phân Tích (K8).
### Unit: Tuần 1 (Ngày 1–6): Kiến Trúc Monorepo, Thư Viện Lõi Tốc Độ Cao (`PyO3` Rust) & Kho `Lakehouse` (`DuckDB + Iceberg`) (6 ngày · chiến lược `component`)
- **Day 33** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 1/25: Bản Thiết Kế Kiến Trúc Toàn Hệ Thống `OmniPy`, Sơ Đồ Dịch Vụ & Khởi Tạo `uv` Monorepo
- **Day 34** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 2/25: Thư Viện Lõi `omnipy_fastidx` Bằng Rust (`PyO3` + `maturin`) Tìm Kiếm Toàn Văn & BM25 (Khóa 1)
- **Day 35** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 3/25: Tầng Dữ Liệu `Lakehouse` (`Polars` + `DuckDB` + `Apache Iceberg`) Lưu Nhật Ký Học & Media (Khóa 8)
- **Day 36** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 4/25: Xác Thực Toàn Vẹn Gói Tri Thức Bằng Chữ Ký `Ed25519` & Cây `Merkle Proof` (Khóa 6)
- **Day 37** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 5/25: Tự Động Hóa Chuẩn Hóa Dữ Liệu Với `Dagster` Assets & Kiểm Định `Pandera` (Khóa 8)
- **Day 38** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 6/25: Kiểm Thử Tích Hợp Tầng Lõi (Tuần 1) & Tối Ưu Bộ Nhớ
### Unit: Tuần 2 (Ngày 7–13): Trợ Lý AI Cục Bộ (`Mini-LLM` GGUF + Hybrid RAG + `MCP`), Phụ Đề `Whisper` & Máy Chủ Streaming (7 ngày · chiến lược `component`)
- **Day 39** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 7/25: Tích Hợp Mô Hình Ngôn Ngữ Lượng Tử Hóa (`GGUF`/`llama.cpp` Hoặc `vLLM`) Phục Vụ Streaming (Khóa 2)
- **Day 40** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 8/25: Động Cơ `Hybrid RAG` Kết Hợp `omnipy_fastidx` (BM25 Rust) + Vector Embedding + Reranker (Khóa 2)
- **Day 41** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 9/25: Máy Chủ Công Cụ `MCP` (Model Context Protocol) Cho Trợ Lý AI Tra Cứu Kho & Điều Khiển App (Khóa 2)
- **Day 42** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 10/25: Trích Xuất Âm Thanh `FFmpeg` + Tạo Phụ Đề Tự Động `faster-whisper` & Đánh Chỉ Mục Tìm Kiếm Phim (Khóa 4)
- **Day 43** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 11/25: Máy Chủ Phát Phim/Nhạc Thích Ứng `HLS ABR` + Hỗ Trợ `HTTP 206 Range` Tua Tức Thì (Khóa 4)
- **Day 44** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 12/25: Đồng Bộ Xem Chung (`Watch-Party`) Qua WebSocket & Gọi Thoại Nhóm `WebRTC` (`aiortc`) (Khóa 3+4)
- **Day 45** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 13/25: Kiểm Thử Tích Hợp AI + Media (Tuần 2) & Đánh Giá Trả Lời RAG + Chất Lượng Phát
### Unit: Tuần 3 (Ngày 14–19): Backend Phân Tán (`FastAPI`+`Redis`+`Docker`), App Desktop `PySide6`, Mini-Game Ôn Tập & Tự Động Hóa (6 ngày · chiến lược `component`)
- **Day 46** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 14/25: Cổng API `FastAPI` Hoàn Chỉnh: Xác Thực `JWT`/`Argon2id` + Tùy Chọn Đăng Nhập Ví `SIWE` (Khóa 3+6)
- **Day 47** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 15/25: Hàng Đợi Tác Vụ Nền (`Celery`/Redis Hoặc `Dramatiq`) Chuyển Mã Video & Đánh Chỉ Mục Tự Động (Khóa 3)
- **Day 48** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 16/25: Ứng Dụng Desktop `PySide6` (Qt6): Phát Nhạc/Phim `libmpv` + Bảng Hỏi Đáp AI + Biểu Đồ Học (Khóa 4)
- **Day 49** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 17/25: Mini-Game Ôn Tập Kiến Thức 2D (`Pygame-CE`) Sinh Câu Hỏi Tự Động Từ Kho Tri Thức (Khóa 5)
- **Day 50** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 18/25: Tích Hợp Kịch Bản Tự Động Hóa (`AutoFlowLang` / `Playwright`) & Báo Cáo Excel/PDF Định Kỳ (Khóa 7)
- **Day 51** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 19/25: Bảng Phân Tích Chuyên Sâu Bằng `marimo` + Biểu Đồ `Plotly`/Bản Đồ `Folium` Từ Kho `DuckDB` (Khóa 7+8)
### Unit: Tuần 4 (Ngày 20–25): Kiểm Toán Bảo Mật Phòng Thủ, Tối Ưu Hiệu Năng, Đóng Gói `Docker`/Executable & Phát Hành Portfolio (6 ngày · chiến lược `component`)
- **Day 52** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 20/25: Quan Sát Toàn Hệ Thống (`OpenTelemetry`, Log Cấu Trúc JSON & Bảng Đo Chỉ Số `Prometheus`)
- **Day 53** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 21/25: Kiểm Toán Bảo Mật Phòng Thủ Toàn Diện (`OWASP`, `bandit`, `pip-audit`, Chống SSRF/Path Traversal)
- **Day 54** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 22/25: Kiểm Thử Chịu Tải (`Locust`) & Diễn Tập Lỗi (`Chaos`: Ngắt Redis/Worker Đột Ngột)
- **Day 55** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 23/25: Đóng Gói Đa Tầng `Docker Compose` Cho Backend & `PyInstaller`/`Nuitka` Cho App Desktop
- **Day 56** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 24/25: Kiểm Thử Toàn Luồng E2E Tự Động (`Playwright` + `pytest`) Trên Môi Trường Sạch
- **Day 57** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 25/25: Tổng Kết Kiến Trúc, Viết Hồ Sơ Portfolio Kỹ Sư Toàn Năng & Định Hướng Chuyên Sâu Tiếp Theo
