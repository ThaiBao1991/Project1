# Giáo trình: Học Viện Python Toàn Diện 2026 — Từ Con Số 0 Đến Mọi Lĩnh Vực & Tự Xây AI/LLM

- **Lĩnh vực:** Python Toàn Diện 2026 — CS0, Core/C/Rust, AI/LLM, Web, App/Media, Game, Blockchain, IoT/Compiler, Big Data/Quant/Quantum, Agents/MCP/DSPy, Temporal.io, Python Web UI, FinTech/Ledger
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 50 Chương · 755 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Hiểu bản chất máy tính, UTF-8, Terminal, Git, mạng TCP/HTTP và viết Python 3.14/3.15 chuẩn mực
- Làm chủ cấu trúc dữ liệu, giải thuật, OOP, kiểm tra kiểu tĩnh mypy/pyright và kiểm thử pytest/Hypothesis
- Hiểu CPython bytecode, bộ nhớ, Free-Threaded No-GIL, Subinterpreters và Structured Concurrency AsyncIO
- Tự thiết kế, tăng tốc bằng C/C++/Rust (PyO3) và đóng gói phát hành thư viện Python chuẩn PyPI
- Hiểu sâu và tự code Toán AI (Linear Algebra, Gradient/AdamW, Entropy/KL) và Classical ML/XGBoost
- Tự viết Autograd Engine (micrograd), BPE Tokenizer tiếng Việt và kiến trúc LLM 2026 (RoPE, GQA, SwiGLU, MLA, Fine-Grained MoE, MTP, Mamba SSM)
- Thành thạo Pretraining, Scaling Laws, Debug NaN, FlashAttention/Triton, FP8, Distributed DDP/FSDP và Post-Training (LoRA/Unsloth/DPO/GRPO/Distillation)
- Biết mổ xẻ mô hình (Logit Lens/SAE), mở rộng Multimodal (Flow Matching/VLM), nén GGUF/INT4, chạy vLLM/SGLang và xây RAG + MCP/A2A Agents
- Tự dựng giao diện web sạch bằng HTML/CSS/JS tối thiểu, Jinja2+HTMX hoặc framework thuần Python (NiceGUI/Reflex/Streamlit)
- Thiết kế CSDL tối ưu (PostgreSQL, SQLAlchemy 2.0 Async, Alembic, Redis, MongoDB) không dính lỗi N+1 và race condition
- Xây dựng API chuẩn sản xuất với FastAPI/Litestar và Django/DRF hỗ trợ JWT/OAuth2, WebSocket, SSE, GraphQL và gRPC
- Vận hành hệ thống phân tán với Celery/Kafka/Outbox, Docker/Kubernetes, CI/CD, OpenTelemetry và Load Testing
- Xây ứng dụng TUI (Textual), Desktop 60fps (CustomTkinter, PySide6/QML) và đa nền tảng Mobile/Web (Flet/Kivy) rồi đóng gói .exe/.apk
- Làm chủ FFmpeg/PyAV, đồng bộ A/V, Audio DSP (FFT Visualizer, Equalizer 10 băng, librosa, MIDI/Synth)
- Tự hoàn thiện App Nghe Nhạc (LRC, Crossfade, EQ) và App Xem Phim (libmpv/VLC, phụ đề song ngữ, AI auto-sub Whisper)
- Xây dựng Streaming Server (HTTP Range 206, HLS ABR, WebRTC aiortc) và tự động hóa đồ họa/video bằng MoviePy, Manim, Blender bpy

## Chương 1: Chương 1: CS0 — Nền Tảng Máy Tính, Hệ Điều Hành, Mạng & Công Cụ Cho Người Số 0 (Day 1–12 · Độ khó 2/5)
> **Mục tiêu:** Xây gốc kiến thức máy tính, terminal, UTF-8, Git và mạng cơ bản trước khi lập trình sâu.
### Unit: Kiến trúc máy tính & Biểu diễn dữ liệu (4 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: CPU, RAM, Ổ Cứng & Chu Trình Thực Thi Lệnh
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hệ Nhị Phân, Thập Lục Phân (Hex) & Kích Thước Byte
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảng Mã ASCII, Unicode & Mã Hóa UTF-8 Tiếng Việt
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Điều Hành, Cây Thư Mục, Đường Dẫn & Tiến Trình
### Unit: Terminal, Môi trường Python hiện đại, Git & Mạng cơ bản (8 ngày · chiến lược `component`)
- **Day 5** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Terminal: PowerShell & Bash Căn Bản
- **Day 6** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cài Đặt Python 3.14+, `uv` & Cấu Hình VS Code Chuẩn
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Git Căn Bản: Init, Commit, Diff, Log & `.gitignore`
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Git Branch, Merge, Conflict & Đẩy Code Lên GitHub
- **Day 9** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mạng Máy Tính Căn Bản: IP, Port, DNS, TCP & UDP
- **Day 10** [concept · 60p · 🖼️ `diagram_mermaid`]: HTTP/HTTPS, Chứng Chỉ TLS & Lệnh Linux Thiết Yếu Cho Dev
- **Day 11** [concept · 60p · 🖼️ `diagram_mermaid`]: Tư Duy Phân Rã Bài Toán & Viết Mã Giả (Pseudocode)
- **Day 12** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Nền Tảng CS0

## Chương 2: Chương 2: Python 3.14/3.15 Nền Tảng Cốt Lõi (Day 13–37 · Độ khó 2/5)
> **Mục tiêu:** Thành thạo cú pháp, kiểu dữ liệu, cấu trúc điều khiển, hàm, bộ sưu tập và xử lý tệp hiện đại.
### Unit: Biến, Kiểu dữ liệu & Biểu thức (5 ngày · chiến lược `component`)
- **Day 13** [concept · 60p · 🖼️ `diagram_mermaid`]: Biến Là Nhãn Tham Chiếu, `int`, `float`, `bool` & `None`
- **Day 14** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Số Học, Toán Tử Bitwise & Xử Lý Tiền Tệ Với `Decimal`
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuỗi `str`: Indexing, Slicing, Immutability & Phương Thức Xử Lý
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Định Dạng Chuỗi `f-string` & Template Strings `t-strings` (Python 3.14 PEP 750)
- **Day 17** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Nhập/Xuất Dữ Liệu CLI, Ép Kiểu An Toàn & `repr` vs `str`
### Unit: Điều khiển luồng, Pattern Matching & Hàm (7 ngày · chiến lược `component`)
- **Day 18** [concept · 60p · 🖼️ `diagram_mermaid`]: Rẽ Nhánh `if/elif/else`, Truthiness & Biểu Thức Điều Kiện
- **Day 19** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Structural Pattern Matching (`match`/`case`) Với Guard & Sequence
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vòng Lặp `for/while`, `range`, `enumerate`, `zip` & for...else
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: List/Dict/Set Comprehension, Unpacking (PEP 798) & Walrus (`:=`)
- **Day 22** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hàm `def`: Positional-Only (`/`), Keyword-Only (`*`), Default Mutable Trap
- **Day 23** [concept · 60p · 🖼️ `diagram_mermaid`]: Hàm Nâng Cao: `*args`, `**kwargs`, Closure, `lambda` & `functools.partial`
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quy Tắc Phạm Vi Biến LEGB, `global`, `nonlocal` & Tránh Trạng Thái Ẩn
### Unit: Cấu trúc dữ liệu tích hợp & Chuyên sâu `collections` (5 ngày · chiến lược `component`)
- **Day 25** [concept · 60p · 🖼️ `diagram_mermaid`]: List: Cơ Chế Dynamic Array, Slicing, Shallow Copy vs Deep Copy
- **Day 26** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tuple Bất Biến, Packing/Unpacking Mở Rộng & `NamedTuple`
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Dictionary (Hash Table), Merge `|` & `frozendict` Bất Biến (PEP 814)
- **Day 28** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Set & `frozenset`: Toán Tập Hợp, Lọc Trùng & Tối Ưu Tra Cứu $O(1)$
- **Day 29** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Thư Viện `collections`: `deque`, `Counter`, `defaultdict` & ChainMap
### Unit: Ngoại lệ, File I/O, Định dạng dữ liệu & Thư viện chuẩn (8 ngày · chiến lược `component`)
- **Day 30** [concept · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Ngoại Lệ: `try/except/else/finally`, Custom Exception & `ExceptionGroup`
- **Day 31** [worked_example · 60p · 🖼️ `diagram_mermaid`]: File I/O Hiện Đại Với `pathlib.Path` & Ghi Tệp An Toàn (Atomic Write)
- **Day 32** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đọc/Ghi Dữ Liệu Cấu Trúc: `json`, `csv`, `tomllib` & YAML
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Thức Chính Quy (`re`): Nhóm Bắt, Lookahead & Tránh ReDoS
- **Day 34** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Ngày Giờ & Múi Giờ Chuẩn Với `datetime` & `zoneinfo` (ISO-8601)
- **Day 35** [concept · 60p · 🖼️ `diagram_mermaid`]: Thư Viện Chuẩn Nâng Cao: `itertools`, `bisect`, `shutil` & `logging`
- **Day 36** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tổ Chức Module/Package, `__all__` & Explicit `lazy import` (PEP 810)
- **Day 37** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Mini-App Quản Lý Chi Tiêu CLI

## Chương 3: Chương 3: Cấu Trúc Dữ Liệu & Giải Thuật Thực Chiến Bằng Python (Day 38–60 · Độ khó 2/5)
> **Mục tiêu:** Tự cài đặt cấu trúc dữ liệu và thuật toán cốt lõi để phân tích độ phức tạp và tối ưu hóa thực tế.
### Unit: Độ phức tạp Big-O & Cấu trúc tuyến tính (6 ngày · chiến lược `component`)
- **Day 38** [concept · 60p · 🖼️ `diagram_mermaid`]: Độ Phức Tạp Thời Gian & Bộ Nhớ (Big-O) Qua Đo Thực Nghiệm
- **Day 39** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Hai Con Trỏ (Two Pointers) & Cửa Sổ Trượt (Sliding Window)
- **Day 40** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Singly & Doubly Linked List + LRU Cache Căn Bản
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Stack & Monotonic Stack Trong Kiểm Tra Cú Pháp & Biểu Thức
- **Day 42** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Queue, Priority Queue & Tự Cài Đặt Binary Heap (`heapq`)
- **Day 43** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Code Hash Table Từ Con Số 0: Hàm Băm, Xử Lý Đụng Độ & Resizing
### Unit: Đệ quy, Chia để trị, Sắp xếp & Tìm kiếm (4 ngày · chiến lược `component`)
- **Day 44** [concept · 60p · 🖼️ `diagram_mermaid`]: Đệ Quy, Call Stack & Quay Lui (Backtracking) Giải Bài Toán Tổ Hợp
- **Day 45** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tìm Kiếm Nhị Phân Trên Mảng & Tìm Kiếm Trên Không Gian Đáp Án
- **Day 46** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Merge Sort, Quick Sort & Bản Chất Thuật Toán Timsort Của Python
- **Day 47** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thao Tác Bit (Bitmask) Cho Cờ Quyền Hạn & Tập Con Nhỏ
### Unit: Cây, Đồ thị, Trie & Quy hoạch động (13 ngày · chiến lược `component`)
- **Day 48** [concept · 60p · 🖼️ `diagram_mermaid`]: Cây Nhị Phân, Duyệt DFS/BFS & Binary Search Tree (BST)
- **Day 49** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cây Tiền Tố (Trie) Xây Bộ Gợi Ý Tìm Kiếm Từ Khóa Tức Thì
- **Day 50** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Diễn Đồ Thị (Adjacency List), BFS Tìm Đường Ngắn Nhất & Thành Phần Liên Thông
- **Day 51** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sắp Xếp Topo (Kahn's Algorithm) & Giải Quyết Phụ Thuộc DAG
- **Day 52** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đường Đi Ngắn Nhất Có Trọng Số: Thuật Toán Dijkstra & Heuristic A*
- **Day 53** [concept · 60p · 🖼️ `diagram_mermaid`]: Disjoint Set Union (Union-Find) & Cây Khung Nhỏ Nhất Kruskal
- **Day 54** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quy Hoạch Động (DP) Phần 1/3: Top-Down Memoization vs Bottom-Up Tabulation
- **Day 55** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quy Hoạch Động (DP) Phần 2/3: Bài Toán Cái Túi (0/1 Knapsack) & Chuỗi Con Chung (LCS/Diff)
- **Day 56** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quy Hoạch Động (DP) Phần 3/3: Khoảng Cách Chỉnh Sửa (Levenshtein) & Gợi Ý Sửa Chính Tả
- **Day 57** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Thuật Toán Tham Lam (Greedy) & Hợp Nhất Khoảng Thời Gian (Intervals)
- **Day 58** [concept · 60p · 🖼️ `diagram_mermaid`]: Tìm Kiếm Chuỗi Nhanh: KMP & Rolling Hash (Rabin-Karp)
- **Day 59** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lựa Chọn Cấu Trúc Dữ Liệu Thực Chiến Cho Bài Toán Hệ Thống
- **Day 60** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Thư Viện Thuật Toán Cá Nhân `my_algo_kit`

## Chương 4: Chương 4: OOP Chuẩn Mực, Hệ Thống Kiểu Tĩnh, Testing & Clean Code (Day 61–81 · Độ khó 2/5)
> **Mục tiêu:** Thiết kế phần mềm hướng đối tượng hiện đại, kiểm tra kiểu bằng mypy/pyright và viết test tự động chuẩn công nghiệp.
### Unit: OOP Hiện Đại & Giao Thức Dữ Liệu (8 ngày · chiến lược `component`)
- **Day 61** [concept · 60p · 🖼️ `diagram_mermaid`]: Class, Instance, Đóng Gói Dữ Liệu & `@property` Validation
- **Day 62** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hợp Thành (Composition) vs Kế Thừa, `super()` & Thứ Tự MRO C3
- **Day 63** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Python Data Model: Dunder Methods (`__repr__`, `__eq__`, `__hash__`, `__len__`, __add__)
- **Day 64** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Dataclasses (`frozen`, `slots`, `field`, `__post_init__`) & Enum
- **Day 65** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: ABC (Abstract Base Class) vs `typing.Protocol` (Structural Subtyping)
- **Day 66** [concept · 60p · 🖼️ `diagram_mermaid`]: 5 Nguyên Lý SOLID Trong Python (Cách Viết Đơn Giản Không Over-Engineering)
- **Day 67** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Design Patterns Thực Dụng Trong Python: Strategy, Factory, Observer & State
- **Day 68** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Repository Pattern, Unit of Work & Kiến Trúc Phân Tầng Sạch
### Unit: Hệ thống Kiểu Tĩnh & Công cụ Chất lượng Mã 2026 (4 ngày · chiến lược `component`)
- **Day 69** [concept · 60p · 🖼️ `diagram_mermaid`]: Type Hints Hiện Đại: `Generic[T]` (PEP 695), `Union |`, `Literal`, `TypedDict`
- **Day 70** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Deferred Evaluation of Annotations (PEP 649/749, Python 3.14) & `annotationlib`
- **Day 71** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Tra Kiểu Tĩnh Nghiêm Ngặt Với `mypy --strict` & `pyright`
- **Day 72** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Linting, Formatting & Kiểm Soát Chất Lượng Tự Động Với `ruff` & `pre-commit`
### Unit: Kiểm thử tự động toàn diện với `pytest` & Property-Based Testing (9 ngày · chiến lược `component`)
- **Day 73** [concept · 60p · 🖼️ `diagram_mermaid`]: `pytest` Cốt Lõi: Assertions, `parametrize`, `raises` & Tổ Chức Thư Mục Test
- **Day 74** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Fixtures, `conftest.py`, `tmp_path`, `monkeypatch` & Vòng Đời Tài Nguyên
- **Day 75** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Test Doubles: Fake, Stub, Spy & `unittest.mock` (`patch`, `spec=True`)
- **Day 76** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Property-Based Testing Với `Hypothesis` Tìm Bug Ẩn Tự Động
- **Day 77** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Quy Trình TDD (Red-Green-Refactor) & Đo Độ Phủ Nhánh (`pytest-cov`)
- **Day 78** [concept · 60p · 🖼️ `diagram_mermaid`]: Gỡ Lỗi Chuyên Sâu: `breakpoint()`, `pdb`, `traceback` & Structured Logging
- **Day 79** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xác Thực & Chuyển Đổi Dữ Liệu Tốc Độ Rust Với `Pydantic v2`
- **Day 80** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cơ Sở Dữ Liệu Nhúng `sqlite3` Chuẩn Python: Transaction, WAL & Prepared Statements
- **Day 81** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Đánh Giá Thiết Kế & Kiểm Thử Phần Mềm

## Chương 5: Chương 5: Python Chuyên Sâu, CPython Internals, No-GIL 3.14 & Đồng Thời (Day 82–100 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu máy ảo CPython, bộ nhớ, metaprogramming, lập trình đồng thời đa luồng không GIL và AsyncIO.
### Unit: Decorator, Generator, Context Manager, Descriptor & Metaclass (6 ngày · chiến lược `component`)
- **Day 82** [concept · 60p · 🖼️ `diagram_mermaid`]: Decorator Có Tham Số, Class Decorator & Bảo Toàn Metadata Với `functools.wraps`
- **Day 83** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Iterator Protocol, Generator (`yield`, `yield from`) & Xử Lý Luồng Dữ Liệu Lớn
- **Day 84** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Context Manager (`__enter__`/`__exit__`, `contextlib.ExitStack`)
- **Day 85** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Descriptor Protocol (`__get__`, `__set__`, `__set_name__`) — Cơ Chế Của `@property` & ORM
- **Day 86** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `__init_subclass__`, Class Decorators & Metaclass (`type`, `__new__`)
- **Day 87** [concept · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Mã Nguồn Với Module `ast` & `inspect`
### Unit: CPython Internals, Bộ nhớ, JIT & Profiling 2026 (4 ngày · chiến lược `component`)
- **Day 88** [concept · 60p · 🖼️ `diagram_mermaid`]: CPython Bytecode, Module `dis`, Frame Object & Vòng Lặp Đánh Giá PVM
- **Day 89** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Bộ Nhớ: Reference Counting, Cyclic GC, `weakref` & `tracemalloc`
- **Day 90** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Experimental JIT (Python 3.14) & Statistical Profiling (`cProfile`, `py-spy`, Tachyon)
- **Day 91** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Nhị Phân Zero-Copy Với `memoryview`, `bytearray`, `struct` & `mmap`
### Unit: Đồng thời hiện đại: Threading, No-GIL 3.14, Subinterpreters, Multiprocessing & AsyncIO (9 ngày · chiến lược `component`)
- **Day 92** [concept · 60p · 🖼️ `diagram_mermaid`]: Bản Chất GIL & Free-Threaded Python Không GIL (PEP 703 / PEP 779 — Python 3.14t)
- **Day 93** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Threading An Toàn: `Lock`, `RLock`, `Event`, `Condition` & Queue Chống Deadlock
- **Day 94** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Subinterpreters Chuẩn Thư Viện (`concurrent.interpreters` — PEP 734, Python 3.14)
- **Day 95** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Multiprocessing, `ProcessPoolExecutor` & Bộ Nhớ Chia Sẻ (`SharedMemory`)
- **Day 96** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: AsyncIO Cốt Lõi: Event Loop, `async`/`await`, Coroutine, `Task` & `asyncio.run`
- **Day 97** [concept · 60p · 🖼️ `diagram_mermaid`]: Structured Concurrency Với `asyncio.TaskGroup`, `Timeout`, `Semaphore` & `Queue`
- **Day 98** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Async Generators (`async for`), Async Context Managers & `asyncio.to_thread`
- **Day 99** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mẫu Thiết Kế Đồng Thời Thực Chiến: Backpressure, Circuit Breaker & Graceful Shutdown
- **Day 100** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Ma Trận Chọn Mô Hình Đồng Thời & Internals

## Chương 6: Chương 6: Tự Thiết Kế Thư Viện Python, Đóng Gói PyPI & Mở Rộng Tốc Độ C/Rust (Day 101–120 · Độ khó 2/5)
> **Mục tiêu:** Tự viết thư viện chuẩn công nghiệp, tăng tốc 10–100× bằng Cython/C/Rust (PyO3), xuất bản PyPI và hoàn thành Capstone Khóa 1.
### Unit: Thiết kế Public API, Đóng gói `pyproject.toml`, Docs & PyPI (5 ngày · chiến lược `component`)
- **Day 101** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Public API Sạch: Bề Mặt Nhỏ, Ngoại Lệ Riêng, Semantic Versioning & Deprecation
- **Day 102** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Đóng Gói Hiện Đại: `pyproject.toml` (PEP 621), `uv build`, Wheel vs sdist & Entry Points
- **Day 103** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tài Liệu Thư Viện Tự Động Với `MkDocs Material` + `mkdocstrings` & Doctest
- **Day 104** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Đa Phiên Bản (`nox`/`tox`), CI Matrix & Xuất Bản An Toàn Lên TestPyPI/PyPI
- **Day 105** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Plugin Mở Rộng Bằng `importlib.metadata.entry_points`
### Unit: Tăng tốc 10–100×: Cython, `ctypes`/`cffi`, `pybind11`, Numba & Rust PyO3 (`maturin`) (8 ngày · chiến lược `component`)
- **Day 106** [concept · 60p · 🖼️ `diagram_mermaid`]: Tăng Tốc Vòng Lặp Số Học Tức Thì Với `Numba` (`@njit`, `prange`, Vectorize)
- **Day 107** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biên Dịch Python Sang C Với `Cython`: `cdef`, Typed Memoryviews & `nogil`
- **Day 108** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gọi Thư Viện Động `.dll`/`.so` Bằng `ctypes` & `cffi`
- **Day 109** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Mã C++ Hiện Đại Vào Python Với `pybind11` / `nanobind`
- **Day 110** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Extension Rust Cho Python Với `PyO3` & `maturin` — Phần 1/3: Khởi Tạo & Hàm Cơ Bản
- **Day 111** [concept · 60p · 🖼️ `diagram_mermaid`]: Extension Rust `PyO3` — Phần 2/3: Class `#[pyclass]`, Giải Phóng GIL & Đa Nhân `rayon`
- **Day 112** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Extension Rust `PyO3` — Phần 3/3: Xử Lý Lỗi `PyResult`, Type Stub `.pyi` & `cibuildwheel`
- **Day 113** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Thiết Kế Mini-Framework Khai Báo Bằng Decorator + AST + Type Hints
### Unit: Capstone Khóa 1 (7 Ngày): Tự Xây & Đóng Gói Thư Viện `PyVaultSearch` Chuẩn PyPI (7 ngày · chiến lược `component`)
- **Day 114** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 — Ngày 1/7: Thiết Kế Kiến Trúc, Public API & Hợp Đồng Giao Thức `PyVaultSearch`
- **Day 115** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 — Ngày 2/7: Cài Đặt Chỉ Mục Inverted Index + Trie + Lưu Trữ SQLite WAL
- **Day 116** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 — Ngày 3/7: Bộ Quét Thư Mục Bất Đồng Bộ & Hashing Kiểm Tra Thay Đổi
- **Day 117** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 — Ngày 4/7: Tối Ưu Tốc Độ Chấm Điểm Với Cython / Rust PyO3 & Benchmark
- **Day 118** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 — Ngày 5/7: Hệ Thống Plugin Reader (Markdown/JSON/CSV) & CLI Entry Point
- **Day 119** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 — Ngày 6/7: Kiểm Thử Toàn Diện (`pytest`, `Hypothesis`, `mypy --strict`, `ruff`)
- **Day 120** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 — Ngày 7/7: Viết Tài Liệu MkDocs, Build Wheel & Checklist Phát Hành PyPI

## Chương 7: Chương 7: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) (Day 121–142 · Độ khó 2/5)
> **Mục tiêu:** Xây trực giác hình học & code thực thi cho Đại số tuyến tính, Giải tích Gradient và Xác suất/Thông tin.
### Unit: NumPy & Đại Số Tuyến Tính Thực Chiến Cho Mạng Nơ-ron (7 ngày · chiến lược `component`)
- **Day 121** [concept · 60p · 🖼️ `diagram_mermaid`]: NumPy `ndarray`: Shape, Stride, Dtype (`fp32`/`fp16`/`bf16`) & Bộ Nhớ Liên Tục
- **Day 122** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Broadcasting, Vectorization & Ký Hiệu `np.einsum` (Xóa Bỏ Vòng Lặp Chậm)
- **Day 123** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vector, Chuẩn L1/L2, Tích Vô Hướng (Dot Product) & Độ Tương Đồng Cosine
- **Day 124** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nhân Ma Trận Là Biến Đổi Không Gian & Tầng Tuyến Tính `y = xW^T + b`
- **Day 125** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hạng Ma Trận (Rank), Ma Trận Nghịch Đảo, Hệ Phương Trình & Lý Do Ra Đời LoRA
- **Day 126** [concept · 60p · 🖼️ `diagram_mermaid`]: Trị Riêng (Eigenvalues), Phân Rã Giá Trị Kỳ Dị (SVD) & PCA Từ Con Số 0
- **Day 127** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Hóa Vector (L2 Norm, LayerNorm, RMSNorm) & Softmax Ổn Định Số Học
### Unit: Giải tích Vi phân, Gradient & Tối ưu hóa (6 ngày · chiến lược `component`)
- **Day 128** [concept · 60p · 🖼️ `diagram_mermaid`]: Đạo Hàm Số Học, Ý Nghĩa Độ Dốc & Kiểm Tra Gradient (Gradient Checking)
- **Day 129** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đạo Hàm Riêng, Vector Gradient & Ma Trận Jacobian Trên Hàm Nhiều Biến
- **Day 130** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quy Tắc Dây Chuyền (Chain Rule) & Đồ Thị Tính Toán (Computational Graph)
- **Day 131** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gradient Descent, Learning Rate, SGD & Momentum Từ Con Số 0
- **Day 132** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: RMSProp, Adam & AdamW (Decoupled Weight Decay) — Bộ Tối Ưu Chuẩn Của LLM
- **Day 133** [concept · 60p · 🖼️ `diagram_mermaid`]: Lịch Trình Learning Rate: Warmup Tuyến Tính, Cosine Decay & Gradient Clipping
### Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy (9 ngày · chiến lược `component`)
- **Day 134** [concept · 60p · 🖼️ `diagram_mermaid`]: Xác Suất Có Điều Kiện, Định Lý Bayes & Phân Loại Naive Bayes Từ 0
- **Day 135** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Phối Chuẩn (Gaussian), Categorical, Bernoulli & Khởi Tạo Trọng Số Xavier/Kaiming
- **Day 136** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ước Lượng Hợp Lý Cực Đại (MLE) & Negative Log-Likelihood (NLL)
- **Day 137** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Shannon Entropy, Cross-Entropy Loss & Perplexity Trong Đánh Giá LLM
- **Day 138** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: KL-Divergence & Ứng Dụng Trong VAE, Distillation & RLHF/GRPO
- **Day 139** [concept · 60p · 🖼️ `diagram_mermaid`]: Lấy Mẫu Xác Suất: Temperature, Top-k, Top-p (Nucleus) & Monte Carlo
- **Day 140** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Định Giả Thuyết, Khoảng Tin Cậy Bootstrap & Đánh Giá Mô Hình Khách Quan
- **Day 141** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trực Quan Hóa Toán AI: Đường Cong Loss, Histogram Gradient & Bản Đồ Nhiệt Attention
- **Day 142** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Nền Tảng Toán Học AI Bằng Code

## Chương 8: Chương 8: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng (Day 143–159 · Độ khó 2/5)
> **Mục tiêu:** Nắm tư duy học máy, chống overfitting, tiền xử lý đặc trưng và các thuật toán mạnh nhất cho dữ liệu bảng.
### Unit: Quy trình Học máy & Thuật toán Tuyến tính / Cây quyết định (6 ngày · chiến lược `component`)
- **Day 143** [concept · 60p · 🖼️ `diagram_mermaid`]: Bản Chất Học Máy: Train/Val/Test, Bias-Variance & Chống Data Leakage
- **Day 144** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hồi Quy Tuyến Tính, Ridge (L2) & Lasso (L1) Từ Số 0 Và Với `scikit-learn`
- **Day 145** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Loại Logistic, Precision/Recall, F1, ROC-AUC & Dữ Liệu Mất Cân Bằng
- **Day 146** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `scikit-learn` `Pipeline`, `ColumnTransformer` & Cross-Validation Phân Tầng
- **Day 147** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cây Quyết Định (Gini/Entropy) & Rừng Ngẫu Nhiên (Random Forest)
- **Day 148** [concept · 60p · 🖼️ `diagram_mermaid`]: KNN, Cây KD-Tree & Support Vector Machine (Margin & Kernel Trick)
### Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna (11 ngày · chiến lược `component`)
- **Day 149** [concept · 60p · 🖼️ `diagram_mermaid`]: Nguyên Lý Gradient Boosting: Học Nối Tiếp Phần Dư (Residual Fitting)
- **Day 150** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thực Chiến `XGBoost`, `LightGBM` & `CatBoost` Với Early Stopping
- **Day 151** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Đặc Trưng (Feature Engineering): Biến Thời Gian, Tương Tác & Target Encoding
- **Day 152** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Cụm Không Giám Sát: Tự Code K-Means++, DBSCAN & Hierarchical Clustering
- **Day 153** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Giảm Chiều Phi Tuyến (`t-SNE`/`UMAP`) & Phát Hiện Bất Thường (`Isolation Forest`)
- **Day 154** [concept · 60p · 🖼️ `diagram_mermaid`]: Dự Báo Chuỗi Thời Gian: Chia Tập Theo Thời Gian, Lag Features & `statsmodels`/SARIMA
- **Day 155** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Siêu Tham Số Tự Động Với `Optuna` & Ghi Nhật Ký Thí Nghiệm `MLflow`
- **Day 156** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hiệu Chỉnh Xác Suất (Calibration) & Xếp Chồng Mô Hình (Stacking Ensemble)
- **Day 157** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Gợi Ý (Recommender): Lọc Cộng Tác SVD & Hai Tháp (Two-Tower)
- **Day 158** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Dự Án Nhỏ Chương 2: Hệ Thống Dự Báo & Giải Thích Rủi Ro Hoàn Chỉnh
- **Day 159** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Bản Đồ Thuật Toán Học Máy Cổ Điển

## Chương 9: Chương 9: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX (Day 160–176 · Độ khó 2/5)
> **Mục tiêu:** Tự tay viết động cơ vi phân tự động bằng Python thuần để hiểu 100% phép màu bên dưới PyTorch, rồi thành thạo PyTorch & JAX.
### Unit: Tự Code Động Cơ Autograd & Mạng Nơ-ron Bằng Python Thuần (`micrograd`) (4 ngày · chiến lược `component`)
- **Day 160** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Code `micrograd` — Phần 1/4: Lớp `Value`, Đồ Thị Tính Toán & Phép Cộng/Nhân/Lũy Thừa
- **Day 161** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code `micrograd` — Phần 2/4: Sắp Xếp Topo & Phương Thức `.backward()` Tổng Quát
- **Day 162** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code `micrograd` — Phần 3/4: Xây `Neuron`, `Layer`, `MLP` & Vòng Lặp Huấn Luyện
- **Day 163** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code `micrograd` — Phần 4/4: Nâng Cấp Lên `TinyTensor` Autograd Trên Mảng NumPy
### Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU (13 ngày · chiến lược `component`)
- **Day 164** [concept · 60p · 🖼️ `diagram_mermaid`]: PyTorch `Tensor`, Device CPU/CUDA/MPS, `autograd` & Tránh Lỗi Rò Đồ Thị (`.detach()`)
- **Day 165** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `nn.Module`, `nn.Parameter`, `register_buffer`, Hooks & Quản Lý `state_dict`
- **Day 166** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Dataset`, `IterableDataset`, `DataLoader`, `collate_fn` & pin_memory
- **Day 167** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vòng Lặp Huấn Luyện Chuẩn Công Nghiệp: Checkpoint, Resume, Grad Accumulation & Early Stopping
- **Day 168** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hàm Kích Hoạt (`ReLU`/`GELU`/`SiLU`/`SwiGLU`), Dropout, BatchNorm vs LayerNorm vs RMSNorm
- **Day 169** [concept · 60p · 🖼️ `diagram_mermaid`]: Mixed Precision Training (`torch.amp`: FP16/BF16, `GradScaler`) & Định Dạng Số Thực AI
- **Day 170** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `torch.compile` (TorchDynamo + Inductor) & `torch.profiler` Tìm Điểm Nghẽn
- **Day 171** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết `torch.autograd.Function` Tùy Chỉnh & Gradient Checkpointing (Tiết Kiệm VRAM)
- **Day 172** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hàm Mất Mát: Focal Loss, Label Smoothing, Contrastive (InfoNCE) & Triplet Loss
- **Day 173** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Học Biểu Diễn (Embedding Space), Hard Negative Mining & Đánh Giá Không Gian Vector
- **Day 174** [concept · 60p · 🖼️ `diagram_mermaid`]: Nhập Môn `JAX` & `Flax` (Lập Trình Hàm Thuần Khiết, `jit`, `vmap`, grad)
- **Day 175** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phần Cứng GPU Cho Kỹ Sư AI: SM, Warp, SRAM vs HBM & Arithmetic Intensity
- **Day 176** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Nối `micrograd` Với Kiến Trúc PyTorch 2.x & Phần Cứng

## Chương 10: Chương 10: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi (Day 177–196 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ xử lý ảnh/video AI, nhận dạng & tổng hợp giọng nói, và tiến hóa kiến trúc xử lý chuỗi trước Transformer.
### Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM (10 ngày · chiến lược `component`)
- **Day 177** [concept · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Ảnh Số Với `OpenCV` & `Albumentations`: Không Gian Màu, Bộ Lọc & Augmentation
- **Day 178** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tầng Tích Chập 2D (`Conv2d`), Pooling & Kiến Trúc Residual (`ResNet`)
- **Day 179** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vision Transformer (`ViT`): Cắt Ảnh Thành Patch Tokens & Positional Embedding 2D
- **Day 180** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Học Tự Giám Sát Thị Giác (`DINOv2` / `MAE` — Masked Autoencoders): Học Đặc Trưng Không Cần Nhãn
- **Day 181** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phát Hiện Vật Thể Thời Gian Thực Với `YOLO` (Ultralytics), IoU & Non-Max Suppression
- **Day 182** [concept · 60p · 🖼️ `diagram_mermaid`]: Theo Dõi Đa Vật Thể Trong Video (`ByteTrack` + Bộ Lọc `Kalman`) & Nhận Diện Hành Động
- **Day 183** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Đoạn Ảnh Tương Tác Với `SAM 2` (Segment Anything Ảnh & Video) & Semantic Segmentation
- **Day 184** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: OCR & Trích Xuất Tài Liệu Tiếng Việt (`PaddleOCR` / `EasyOCR` + Layout Parsing)
- **Day 185** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Học Đa Phương Thức `CLIP` & `SigLIP`: Ghép Không Gian Ảnh–Văn Bản Để Tìm Ảnh Bằng Chữ
- **Day 186** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mạng Nơ-ron Đồ Thị (`GNN`: GCN, GraphSAGE & GAT Với `PyTorch Geometric`) Cho Mạng Xã Hội & Phân Tử
### Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) (10 ngày · chiến lược `component`)
- **Day 187** [concept · 60p · 🖼️ `diagram_mermaid`]: Âm Thanh Số Cho AI: Sóng Âm, STFT, Mel-Spectrogram & `torchaudio`/`librosa`
- **Day 188** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nhận Dạng Giọng Nói Tiếng Việt Với `Whisper` / `faster-whisper` & VAD (`Silero VAD`)
- **Day 189** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổng Hợp Giọng Nói Hiện Đại (Neural TTS, Codec Audio & Vocoder)
- **Day 190** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: NLP Truyền Thống & Word Embeddings: TF-IDF, Skip-Gram Word2Vec Từ Con Số 0
- **Day 191** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Chuỗi `RNN`, `LSTM` & `GRU`: Trạng Thái Ẩn & Vấn Đề Nút Cổ Chai Ngữ Cảnh
- **Day 192** [concept · 60p · 🖼️ `diagram_mermaid`]: Seq2Seq & Sự Ra Đời Của Cơ Chế Chú Ý (Bahdanau / Luong Attention)
- **Day 193** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nhập Môn Học Tăng Cường (`RL`) — Phần 1/3: `MDP`, Hàm Giá Trị, `Q-Learning` & `DQN`
- **Day 194** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Học Tăng Cường (`RL`) — Phần 2/3: `Policy Gradient (REINFORCE)`, Baseline & `Actor-Critic (A2C)`
- **Day 195** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Học Tăng Cường (`RL`) — Phần 3/3: Thiết Kế Hàm Thưởng (`Reward Shaping`) & Tránh Lách Luật Thưởng
- **Day 196** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Liên Kết Vision, Speech, Sequence & RL

## Chương 11: Chương 11: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 (Day 197–208 · Độ khó 2/5)
> **Mục tiêu:** Đi đúng lộ trình Andrej Karpathy: xây mô hình ngôn ngữ từng viên gạch và tự viết bộ tách từ BPE hoàn chỉnh.
### Unit: Xây Mô Hình Ngôn Ngữ Từ Số 0 (`makemore` 5 Giai Đoạn) (6 ngày · chiến lược `component`)
- **Day 197** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Ngôn Ngữ Bigram (Bảng Đếm Xác Suất) & Đo NLL Trên Tên Tiếng Việt
- **Day 198** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biến Bảng Đếm Thành Mạng Nơ-ron 1 Tầng (One-Hot + Softmax + Cross-Entropy)
- **Day 199** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Ngôn Ngữ MLP (Kiến Trúc Bengio 2003): Bảng Embedding & Cửa Sổ Ngữ Cảnh
- **Day 200** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Bệnh Lý Huấn Luyện: Dead Neurons, Bão Hòa `tanh` & Tự Code `BatchNorm1d`
- **Day 201** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Backprop Ninja: Tự Viết Đạo Hàm Ngược Thủ Công Qua Cross-Entropy, Linear & BatchNorm
- **Day 202** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phân Cấp Kiểu WaveNet: Mở Rộng Cửa Sổ Ngữ Cảnh Bằng Tích Chập Giãn Nở
### Unit: Tự Code Bộ Tách Từ BPE Tokenizer Chuẩn GPT-4 / Tiếng Việt UTF-8 (6 ngày · chiến lược `component`)
- **Day 203** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 1/5: Mã Hóa Byte-Level UTF-8 & Đếm Cặp Byte Phổ Biến
- **Day 204** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 2/5: Thuật Toán Huấn Luyện `BasicBPE` (Encode & Decode)
- **Day 205** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 3/5: Pre-Tokenization Bằng Regex Kiểu GPT-4 & Xử Lý Dấu Tiếng Việt
- **Day 206** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 4/5: Special Tokens (`<|bos|>`, `<|eos|>`, ChatML) & Lưu Tải Tệp
- **Day 207** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 5/5: Đối Chiếu `tiktoken`, `SentencePiece` & HuggingFace `tokenizers` (Rust)
- **Day 208** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Trình Phân Tích Tokenizer & Mô Hình Ngôn Ngữ Sơ Khai

## Chương 12: Chương 12: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) (Day 209–229 · Độ khó 2/5)
> **Mục tiêu:** Tự viết bằng PyTorch thuần mọi khối kiến trúc từ GPT cổ điển đến LLaMA-3, DeepSeek-V3 (MLA + Fine-Grained MoE + MTP) và Mamba SSM.
### Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) (8 ngày · chiến lược `component`)
- **Day 209** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 1/6: Token Embedding, Weight Tying & `RMSNorm`
- **Day 210** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 2/6: Scaled Dot-Product Attention 1-Head & Mặt Nạ Nhân Quả (Causal Mask)
- **Day 211** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 3A/7: Toán Học Phép Xoay Vị Trí `RoPE` (Complex Rotation & Extrapolation)
- **Day 212** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 3B/7: Grouped-Query Attention (`GQA`) & Tối Ưu Dung Lượng KV-Cache
- **Day 213** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 4/7: `SwiGLU` Feed-Forward, Residual Stream & Ghép Transformer Block
- **Day 214** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 5/7: Lắp Ráp Mô Hình `MiniLLaMA` Hoàn Chỉnh, Đếm Tham Số & Tính FLOPs
- **Day 215** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 6/7: Cài Đặt `KV-Cache` & Vòng Sinh Văn Bản Tăng Tốc 10×
- **Day 216** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 7/7: Giải Mã Nâng Cao — `Beam Search`, `Min-P`, `Repetition Penalty` & Dừng Chuỗi (`Stop Sequences`)
### Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM (13 ngày · chiến lược `component`)
- **Day 217** [concept · 60p · 🖼️ `diagram_mermaid`]: Multi-Head Latent Attention (`MLA`) — Phần 1/2: Nén `KV` Hạng Thấp & Phép Hấp Thụ Ma Trận (`Matrix Absorption`)
- **Day 218** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Multi-Head Latent Attention (`MLA`) — Phần 2/2: Cài Đặt Hoàn Chỉnh `MLA` Kèm `Decoupled RoPE`
- **Day 219** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mixture-of-Experts (`MoE`) — Phần 1/3: Router Top-k, Chuyên Gia Thưa & Chi Phí Active Params
- **Day 220** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mixture-of-Experts (`MoE`) — Phần 2/3: Fine-Grained Experts, Shared Experts & Cân Bằng Tải Không Phụ Trợ
- **Day 221** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mixture-of-Experts (`MoE`) — Phần 3/3: Capacity Factor, Token Dropping & Phân Tích Chuyên Môn Hóa
- **Day 222** [concept · 60p · 🖼️ `diagram_mermaid`]: Multi-Token Prediction (`MTP`): Dự Đoán Nhiều Token Cùng Lúc Khi Pretrain
- **Day 223** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Ngữ Cảnh Siêu Dài (Long-Context): YaRN, NTK-RoPE Scaling & Sliding Window Attention
- **Day 224** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Ngoài Transformer — Phần 1/3: State Space Models (`SSM`) & Định Luật Tuyến Tính $O(N)$
- **Day 225** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Ngoài Transformer — Phần 2/3: Selective Scan (`Mamba`) Phụ Thuộc Đầu Vào
- **Day 226** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Ngoài Transformer — Phần 3/3: Mô Hình Lai Hybrid (Mamba + Attention Kiểu Jamba/Nemotron)
- **Day 227** [concept · 60p · 🖼️ `diagram_mermaid`]: Ánh Xạ & Nạp Trọng Số Thực Từ Mô Hình Mã Nguồn Mở (GPT-2 / Qwen / LLaMA Safetensors)
- **Day 228** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tăng Tốc Sinh Văn Bản Không Giảm Chất Lượng: Speculative Decoding Từ Số 0
- **Day 229** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Bảng So Sánh Toàn Cảnh Kiến Trúc LLM 2019–2026

## Chương 13: Chương 13: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) (Day 230–251 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ toàn bộ hạ tầng huấn luyện LLM thực thụ: từ lọc dữ liệu quy mô lớn, định luật Scaling Laws, kernel GPU đến train nhiều GPU.
### Unit: Kỹ Nghệ Dữ Liệu Pretraining (Data Engineering At Scale) (5 ngày · chiến lược `component`)
- **Day 230** [concept · 60p · 🖼️ `diagram_mermaid`]: Thu Thập, Làm Sạch Văn Bản Web & Bộ Lọc Chất Lượng Heuristic (Kiểu FineWeb)
- **Day 231** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Khử Trùng Lặp Quy Mô Lớn Bằng Exact Hash & `MinHash LSH` (Near-Deduplication)
- **Day 232** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Pha Trộn Nguồn Dữ Liệu (Code/Wiki/Sách/VN), Token Sharding & Sequence Packing
- **Day 233** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bộ Lọc Chất Lượng Bằng Mô Hình Nhỏ (`FastText` / `DeBERTa` Classifier Kiểu `FineWeb-Edu`)
- **Day 234** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đọc Luồng Dữ Liệu Tốc Độ Cao (`WebDataset` / `StreamingDataset`) & Kiểm Tra Nhiễm Tập Test (Decontamination)
### Unit: Pretraining Thực Chiến, Scaling Laws & Gỡ Lỗi Huấn Luyện (7 ngày · chiến lược `component`)
- **Day 235** [concept · 60p · 🖼️ `diagram_mermaid`]: Định Luật Quy Mô (`Scaling Laws` — Chinchilla & Overtraining Kiểu `LLaMA-3`/`Qwen`)
- **Day 236** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kích Thước Batch Tới Hạn (`Critical Batch Size`), `Gradient Noise Scale` & Mở Rộng Batch An Toàn
- **Day 237** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vòng Lặp Pretraining Hoàn Chỉnh Cho Mini-LLM Tiếng Việt/Anh (10M–30M Tham Số)
- **Day 238** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gỡ Lỗi Thực Tế Khi Tự Train LLM: `NaN Loss`, Loss Spike, Gradient Explosion & `z-loss`
- **Day 239** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chuyển Giao Siêu Tham Số Từ Mô Hình Nhỏ Sang Lớn Với `muP` (Maximal Update Parametrization)
- **Day 240** [concept · 60p · 🖼️ `diagram_mermaid`]: Lịch Trình Dữ Liệu (Data Curriculum) & Pha Anneal/Mid-Training (Kéo Dài Ngữ Cảnh & Dữ Liệu Chất Lượng Cao)
- **Day 241** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Pha Huấn Luyện Mở Rộng Ngữ Cảnh Dài (`Continued Pretraining` 4K → 32K/128K + `Ring Attention`)
### Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) (10 ngày · chiến lược `component`)
- **Day 242** [concept · 60p · 🖼️ `diagram_mermaid`]: Lập Trình GPU Bằng Python Với `Triton` — Phần 1/3: Vector Add & Fused Softmax Kernel
- **Day 243** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình GPU Với `Triton` — Phần 2/3: Fused `RMSNorm` + `Cross-Entropy` Tiết Kiệm Hàng GB VRAM
- **Day 244** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: FlashAttention (v2 & v3) — Phần 3/3: Online Softmax & Tiling Trong SRAM
- **Day 245** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Huấn Luyện `FP8` (E4M3/E5M2) & FlashAttention-3 Bất Đồng Bộ Trên Phần Cứng Mới
- **Day 246** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Tập Thể Đa GPU (`NCCL`/`Gloo`): All-Reduce, Reduce-Scatter, All-Gather & Ring Topology
- **Day 247** [concept · 60p · 🖼️ `diagram_mermaid`]: Data Parallelism (`DDP`): Đồng Bộ Gradient, `DistributedSampler` & Chồng Lấp Giao Tiếp
- **Day 248** [worked_example · 60p · 🖼️ `diagram_mermaid`]: ZeRO (Stage 1/2/3), PyTorch `FSDP2` & `DeepSpeed`: Chia Nhỏ Trạng Thái Optimizer & Trọng Số
- **Day 249** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: 3D/4D Parallelism: Tensor Parallel (Megatron), Pipeline Parallel (1F1B) & Expert Parallel (`EP` Cho MoE)
- **Day 250** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Cụm Huấn Luyện Dài Ngày: `Async Checkpointing`, Tự Phục Hồi Khi Chết Nút & Giám Sát `MFU`
- **Day 251** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 7: Thiết Kế Bản Vẽ Hạ Tầng Pretraining Từ A→Z

## Chương 14: Chương 14: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất (Day 252–267 · Độ khó 2/5)
> **Mục tiêu:** Biến Base LLM chỉ biết nối chữ thành Trợ lý AI thông minh, biết tuân lệnh, biết tự suy luận từng bước và gọn nhẹ.
### Unit: SFT, LoRA/QLoRA & Tăng Tốc Fine-Tuning Với `Unsloth` (6 ngày · chiến lược `component`)
- **Day 252** [concept · 60p · 🖼️ `diagram_mermaid`]: Supervised Fine-Tuning (`SFT`): Định Dạng Hội Thoại ChatML, Mask Loss Phần Prompt
- **Day 253** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code `LoRA` Từ Con Số 0 Bằng PyTorch: Tầng Nhánh Hạng Thấp $A, B$ & Hợp Nhất Trọng Số
- **Day 254** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `QLoRA` (4-bit NormalFloat NF4 + Double Quantization) & `bitsandbytes`
- **Day 255** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tăng Tốc Fine-Tune Gấp 2× & Giảm 60% VRAM Với `Unsloth`
- **Day 256** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tạo Dữ Liệu Tổng Hợp Chất Lượng Cao (Synthetic Data) & Lọc Tiến Hóa (Evol-Instruct / Rejection Sampling)
- **Day 257** [concept · 60p · 🖼️ `diagram_mermaid`]: Chưng Cất Tri Thức (Knowledge Distillation): Logit KD & Sequence Distillation Kiểu DeepSeek-R1-Distill
### Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) (10 ngày · chiến lược `component`)
- **Day 258** [concept · 60p · 🖼️ `diagram_mermaid`]: Dữ Liệu Sở Thích (Chosen vs Rejected) & Mô Hình Phần Thưởng (Bradley-Terry Reward Model)
- **Day 259** [worked_example · 60p · 🖼️ `diagram_mermaid`]: RLHF Với `PPO`: Policy, Reference, Critic, GAE & Phạt KL Chống Reward Hacking
- **Day 260** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code `DPO` (Direct Preference Optimization) & Biến Thể `SimPO` / `ORPO`
- **Day 261** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Huấn Luyện Mô Hình Biết Suy Luận — Phần 1/2: Thuật Toán `GRPO` & Nhóm Advantage Không Cần Critic
- **Day 262** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Huấn Luyện Mô Hình Biết Suy Luận — Phần 2/2: Thiết Kế Môi Trường Phần Thưởng Kiểm Chứng (`RLVR` Toán/Code/Format)
- **Day 263** [concept · 60p · 🖼️ `diagram_mermaid`]: Phần Thưởng Theo Bước (`Process Reward Model — PRM`) & Dữ Liệu Suy Luận Có Kiểm Chứng Từng Dòng
- **Day 264** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Suy Luận Tại Thời Điểm Chạy (`Test-Time Compute`): Best-of-N, Self-Consistency & Tree Search
- **Day 265** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hợp Nhất Trọng Số Mô Hình Không Cần Train Lại (`Model Merging`: SLERP, TIES, DARE & `mergekit`)
- **Day 266** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đánh Giá LLM Khách Quan: `lm-eval-harness`, `pass@k` Cho Code & LLM-as-a-Judge Chống Thiên Lệch
- **Day 267** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 8: Chọn Chiến Lược SFT vs LoRA vs DPO vs GRPO vs Distillation

## Chương 15: Chương 15: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu (Day 268–285 · Độ khó 2/5)
> **Mục tiêu:** Mổ xẻ bên trong não bộ AI, bảo vệ mô hình, mở rộng sang ảnh/âm thanh/video và nén chạy siêu nhanh trên phần cứng thật.
### Unit: Mechanistic Interpretability & An Toàn AI Thực Chiến (4 ngày · chiến lược `component`)
- **Day 268** [concept · 60p · 🖼️ `diagram_mermaid`]: Mechanistic Interpretability — Phần 1/3: Residual Stream, `Logit Lens` & `TransformerLens`
- **Day 269** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mechanistic Interpretability — Phần 2/4: `Activation Patching` & Định Vị Mạch Nhân Quả (`Induction Heads`)
- **Day 270** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mechanistic Interpretability — Phần 3/4: `Sparse Autoencoders (SAE)` & Lái Đặc Trưng (`Feature Steering`)
- **Day 271** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: An Toàn AI & Phòng Thủ — Phần 4/4: Chống Prompt Injection, Kiểm Định Trích Dẫn & Red-Teaming Phòng Thủ
### Unit: AI Sinh Đa Phương Thức 2025–2026: Flow Matching, DiT & Vision-Language Models (VLM) (6 ngày · chiến lược `component`)
- **Day 272** [concept · 60p · 🖼️ `diagram_mermaid`]: Autoencoder & Variational Autoencoder (`VAE`): Nén Ảnh Vào Không Gian Ẩn + Reparameterization Trick
- **Day 273** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Khuếch Tán (`DDPM`/`DDIM`): Thêm Nhiễu Thuận, Dự Đoán Nhiễu Ngược & `Classifier-Free Guidance (CFG)`
- **Day 274** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Flow Matching (Rectified Flow) & Diffusion Transformer (`DiT`) — Chuẩn Sinh Ảnh/Video 2026
- **Day 275** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Vision-Language Model (`VLM` Kiểu LLaVA/Qwen-VL): `SigLIP` Encoder & `Dynamic Resolution`
- **Day 276** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Native Multimodal / Omni AI: Token Hóa Âm Thanh (`RVQ`) & Video Chung 1 Transformer
- **Day 277** [concept · 60p · 🖼️ `diagram_mermaid`]: Tinh Chỉnh Mô Hình Sinh Ảnh Bằng `LoRA` (`Diffusers`) & Đánh Giá Chất Lượng (`FID`/`CLIPScore`)
### Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) (8 ngày · chiến lược `component`)
- **Day 278** [concept · 60p · 🖼️ `diagram_mermaid`]: Lượng Tử Hóa Trọng Số — Phần 1/2: Symmetric/Asymmetric `INT8` & Group-Wise `INT4` Từ Con Số 0
- **Day 279** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lượng Tử Hóa Nâng Cao — Phần 2/2: `AWQ` (Bảo Vệ Kênh Nhạy Cảm), `GPTQ`, `FP8` & Lượng Tử Hóa `KV-Cache`
- **Day 280** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Định Dạng `GGUF` & Chạy LLM Cục Bộ Bằng `llama.cpp` / `Ollama` (CPU + Hybrid GPU Offload)
- **Day 281** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `vLLM` & PagedAttention + Continuous Batching: Phục Vụ Hàng Chục Người Dùng Đồng Thời
- **Day 282** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `SGLang` & RadixAttention + Constrained Decoding (JSON Schema / FSM)
- **Day 283** [concept · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Phục Vụ Production: `TTFT` vs `TPOT`, `Prefill-Decode Disaggregation` & Kiểm Thử Tải LLM
- **Day 284** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xuất Mô Hình Sang `ONNX Runtime` & Tối Ưu Graph Cho Edge / Desktop Offline
- **Day 285** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 9: Interpretability, Multimodal & Tối Ưu Serving

## Chương 16: Chương 16: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt (Day 286–306 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng hệ tìm kiếm lai, Agent theo chuẩn MCP & A2A 2026 và hoàn tất dự án Capstone tự xây + train + triển khai AI của riêng bạn.
### Unit: Search Engine Từ 0, Hybrid RAG, MCP & A2A Multi-Agent (7 ngày · chiến lược `component`)
- **Day 286** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Code Search Engine: `BM25` + Vector Dense Search + Reciprocal Rank Fusion (`RRF`) + Reranker
- **Day 287** [worked_example · 60p · 🖼️ `diagram_mermaid`]: RAG Chuẩn Sản Xuất: Semantic Chunking, Trích Dẫn Nguồn Bắt Buộc & Đánh Giá Faithfulness
- **Day 288** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Model Context Protocol (`MCP` — 'USB-C Cho AI'): Tự Viết MCP Server & Client Bằng Python SDK
- **Day 289** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Bộ Nhớ Dài Hạn & Kỹ Nghệ Ngữ Cảnh Cho Agent (`Context Compaction`, Episodic & Semantic Memory)
- **Day 290** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Agentic Workflows (`LangGraph` / `PydanticAI`) & Giao Thức `A2A` (Agent2Agent)
- **Day 291** [concept · 60p · 🖼️ `diagram_mermaid`]: Sandbox Thực Thi Code An Toàn & Đánh Giá Trajectory Của Agent
- **Day 292** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giám Sát Ứng Dụng AI Production: Truy Vết Gọi Tool (`OpenTelemetry` GenAI), Đệm Ngữ Nghĩa & Tối Ưu Chi Phí Token
### Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 (14 ngày · chiến lược `component`)
- **Day 293** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 1/14: Thiết Kế Kiến Trúc `VietMiniLLM`, Ngân Sách Tham Số & Kế Hoạch Dữ Liệu
- **Day 294** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 2/14: Xây Đường Ống Làm Sạch & Khử Trùng Dữ Liệu Tiếng Việt (`MinHash`)
- **Day 295** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 3/14: Huấn Luyện Bộ Tách Từ `VietBPE` (8K–16K Vocab) & Đóng Gói Memmap Shards
- **Day 296** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 4/14: Cài Đặt Lõi `VietMiniLLM` (RMSNorm + RoPE + GQA + SwiGLU + Tùy Chọn MLA/MoE)
- **Day 297** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 5/14: Xây Trainer Pretraining (AdamW, WSD LR, BF16, Grad Accum, Resume Checkpoint)
- **Day 298** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 6/14: Chạy Pretraining Thực Tế & Phân Tích Biểu Đồ Hội Tụ Perplexity
- **Day 299** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 7/14: Chuẩn Hóa Tập Dữ Liệu SFT Hội Thoại & Lọc Mẫu Chất Lượng
- **Day 300** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 8/14: Fine-Tune SFT + `LoRA` Tự Viết Để Mô Hình Biết Trả Lời Theo Lệnh
- **Day 301** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 9/14: Căn Chỉnh Ưu Tiên Với `DPO` & Thử Nghiệm `GRPO` Có Hàm Thưởng Kiểm Chứng
- **Day 302** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 10/14: Mổ Xẻ Mô Hình Tự Train Bằng Logit Lens & Bản Đồ Attention
- **Day 303** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 11/14: Lượng Tử Hóa INT8/INT4 & Xuất Trọng Số Gọn Nhẹ Chạy CPU Nhanh
- **Day 304** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 12/14: Nối `VietMiniLLM` Với Hybrid Search RAG & 1 MCP Tool Cục Bộ
- **Day 305** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 13/14: Chạy Bộ Đánh Giá Tự Động (Perplexity, Accuracy, Latency) & Server API Cục Bộ
- **Day 306** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 14/14: Đóng Gói Model Card, Tài Liệu Tái Lập (Reproducibility) & Tổng Kết Khóa 2

## Chương 17: Chương 17: Nền Tảng Web (HTML5/CSS3/JS Tối Thiểu) & Full-Stack Thuần Python (Day 307–318 · Độ khó 2/5)
> **Mục tiêu:** Nắm giao diện web tối thiểu phía trình duyệt và xây web tương tác hiện đại hoàn toàn bằng Python.
### Unit: HTML5, CSS3, JavaScript Tối Thiểu & HTTP Client Hiện Đại (12 ngày · chiến lược `component`)
- **Day 307** [concept · 60p · 🖼️ `diagram_mermaid`]: HTML5 Ngữ Nghĩa, Form, Accessibility & Cấu Trúc DOM Cho Python Dev
- **Day 308** [worked_example · 60p · 🖼️ `diagram_mermaid`]: CSS3 Hiện Đại: Box Model, Flexbox, CSS Grid, Biến CSS & Responsive Mobile
- **Day 309** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: JavaScript Tối Thiểu — Phần 1/2: DOM Events, Delegation, LocalStorage & Chống XSS `textContent`
- **Day 310** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: JavaScript Tối Thiểu — Phần 2/2: `fetch()` Async JSON, `EventSource` (SSE) & `WebSocket` Client
- **Day 311** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gọi API Từ Python Chuẩn Sản Xuất Với `httpx` (Async, HTTP/2, Retry & Connection Pool)
- **Day 312** [concept · 60p · 🖼️ `diagram_mermaid`]: Template Động Phía Server Với `Jinja2`: Kế Thừa Layout, Macros, Filters & Auto-Escaping
- **Day 313** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Web Mượt Không Cần SPA Nặng Với `HTMX` (`hx-get`/`hx-post`, Swap, Polling & Boost)
- **Day 314** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Micro-Framework `Flask`: Application Factory, Blueprints, Sessions & WSGI
- **Day 315** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Web App Tương Tác Thuần Python: `NiceGUI` & `FastHTML`
- **Day 316** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Giao Diện Demo Dữ Liệu & AI Trong 15 Phút Với `Streamlit` & `Gradio` (`Session State`, Caching)
- **Day 317** [concept · 60p · 🖼️ `diagram_mermaid`]: Full-Stack Reactive Thuần Python Biên Dịch Sang React Với `Reflex` (State, Event Handlers & Routing)
- **Day 318** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: So Sánh 5 Kiến Trúc Giao Diện Web Bằng Python

## Chương 18: Chương 18: Cơ Sở Dữ Liệu Chuyên Sâu (PostgreSQL, SQLAlchemy 2.0, Redis & NoSQL) (Day 319–333 · Độ khó 2/5)
> **Mục tiêu:** Thiết kế lược đồ dữ liệu chuẩn hóa, tối ưu truy vấn SQL, chạy migration an toàn và kết hợp bộ đệm phân tán.
### Unit: SQL Nâng Cao & PostgreSQL Thực Chiến (6 ngày · chiến lược `component`)
- **Day 319** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Cơ Sở Dữ Liệu Quan Hệ: Chuẩn Hóa 3NF, Khóa Ngoại, Ràng Buộc & Chống Dị Thường
- **Day 320** [worked_example · 60p · 🖼️ `diagram_mermaid`]: SQL Phân Tích Nâng Cao: `JOIN`, `CTE` Đệ Quy & Window Functions (`ROW_NUMBER`, `RANK`, LAG)
- **Day 321** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chỉ Mục B-Tree, Composite Index, `EXPLAIN ANALYZE` & Tối Ưu Truy Vấn Chậm
- **Day 322** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Dịch `ACID`, Mức Cô Lập (Isolation Levels) & Chống Race Condition (`SELECT FOR UPDATE`)
- **Day 323** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tính Năng Vượt Trội Của `PostgreSQL` — Phần 1/2: `JSONB` GIN Index & Full-Text Search Tiếng Việt (`pg_trgm`)
- **Day 324** [concept · 60p · 🖼️ `diagram_mermaid`]: `PostgreSQL` — Phần 2/2: `pgvector` (HNSW Index), Table Partitioning & `Connection Pooling` (`PgBouncer`)
### Unit: SQLAlchemy 2.0 Async, Alembic Migration, Redis & MongoDB (9 ngày · chiến lược `component`)
- **Day 325** [concept · 60p · 🖼️ `diagram_mermaid`]: `SQLAlchemy 2.0` Hiện Đại — Phần 1/2: `Mapped[T]`, `mapped_column`, Quan Hệ 1-N / N-N & Async Session
- **Day 326** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `SQLAlchemy 2.0` — Phần 2/2: Repository Pattern, Unit of Work & Bulk Upsert Tốc Độ Cao
- **Day 327** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Triệt Tiêu Lỗi `N+1 Queries`: `selectinload`, `joinedload`, `subqueryload` & Profiling SQL
- **Day 328** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tiến Hóa Schema An Toàn Với `Alembic` & Zero-Downtime Migration (Expand-Contract)
- **Day 329** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `Redis` — Phần 1/2: Cache-Aside, Write-Through, Chống Cache Stampede (Singleflight) & TTL Jitter
- **Day 330** [concept · 60p · 🖼️ `diagram_mermaid`]: `Redis` — Phần 2/2: Sliding Window Rate Limiter (`Lua` Script), Distributed Lock & `Redis Streams`
- **Day 331** [worked_example · 60p · 🖼️ `diagram_mermaid`]: NoSQL Document Store Với `MongoDB` (`PyMongo Async` / `Beanie ODM`): Aggregation Pipeline
- **Day 332** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sao Lưu, Phục Hồi Tại Thời Điểm (`PITR`) & Diễn Tập Thảm Họa CSDL
- **Day 333** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiến Trúc Lưu Trữ Đa Tầng (Postgres + Redis + Vector)

## Chương 19: Chương 19: FastAPI, Litestar & Thiết Kế API Hiện Đại (REST, GraphQL, gRPC, Realtime) (Day 334–349 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng backend bất đồng bộ hiệu năng cao, bảo mật chuẩn OAuth2/JWT, hỗ trợ WebSocket/SSE và đa giao thức API.
### Unit: FastAPI & Litestar Thực Chiến Chuẩn Sản Xuất (12 ngày · chiến lược `component`)
- **Day 334** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế REST API Chuẩn Công Nghiệp: Tài Nguyên, Idempotency, Cursor Pagination & RFC 9457 Error
- **Day 335** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `FastAPI` & `Pydantic v2`: Xác Thực Dữ Liệu Tốc Độ Rust, Custom Validators & `pydantic-settings`
- **Day 336** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `FastAPI` Chuẩn Kiến Trúc: Router Phân Tách, `Depends` Injection & `lifespan` Quản Lý Pool
- **Day 337** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xác Thực & Phân Quyền An Toàn: `Argon2` Password Hashing, Access/Refresh JWT & RBAC
- **Day 338** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: OAuth2 / OIDC (Đăng Nhập Google/GitHub), API Key & Nhập Môn Passkeys (WebAuthn)
- **Day 339** [concept · 60p · 🖼️ `diagram_mermaid`]: Middleware, CORS An Toàn, Request-ID Correlation, Nén GZip & Giới Hạn Tốc Độ
- **Day 340** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Upload/Download Tệp Lớn Dạng Luồng (`StreamingResponse`) & Lưu Trữ Đối Tượng `S3`/`MinIO` Presigned URL
- **Day 341** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đẩy Dữ Liệu Một Chiều Thời Gian Thực Với `Server-Sent Events (SSE)` & Tích Hợp Luồng AI Token
- **Day 342** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Hai Chiều Thời Gian Thực Với `WebSocket` & Pub/Sub Đa Worker
- **Day 343** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Multi-Tenant SaaS` (Row-Level Security, Tenant Context & Quota Theo Tổ Chức)
- **Day 344** [concept · 60p · 🖼️ `diagram_mermaid`]: So Sánh `FastAPI` vs `Litestar` & Tầng Máy Chủ `ASGI` (`Uvicorn`, Granian Rust)
- **Day 345** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Toàn Diện API Với `pytest-asyncio`, `httpx.ASGITransport` & Override Dependencies
### Unit: GraphQL (`Strawberry`) & gRPC (`Protobuf`) Cho Microservices (4 ngày · chiến lược `component`)
- **Day 346** [concept · 60p · 🖼️ `diagram_mermaid`]: API `GraphQL` Chuẩn Type Hints Với `Strawberry` + DataLoader Chống N+1
- **Day 347** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `gRPC` & Protocol Buffers (`protobuf`): Định Nghĩa `.proto`, Unary & Bidirectional Streaming
- **Day 348** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hệ Thống `Webhooks` Tin Cậy: Chữ Ký `HMAC-SHA256`, Chống Replay & Retry Hàng Đợi
- **Day 349** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiến Trúc API Đa Giao Thức (REST + WS + GraphQL + gRPC)

## Chương 20: Chương 20: Django & Django REST Framework (DRF) Quy Mô Doanh Nghiệp (Day 350–359 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ framework 'đầy đủ pin' mạnh nhất Python cho quản trị nội bộ, cổng thương mại và hệ thống nghiệp vụ phức tạp.
### Unit: Django ORM, Admin Tùy Biến, Auth & Views (5 ngày · chiến lược `component`)
- **Day 350** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Django` MTV, Tổ Chức Multi-App & Cấu Hình Đa Môi Trường (Dev/Prod)
- **Day 351** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Django ORM Chuyên Sâu: `Q`/`F` Objects, `annotate`, `Subquery`, select_related & prefetch_related
- **Day 352** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tùy Biến `AbstractUser` (Đăng Nhập Email), Permissions, Groups & Bảo Mật CSRF/XSS
- **Day 353** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biến `Django Admin` Thành Hệ Quản Trị Doanh Nghiệp: Inlines, Actions, Filters & Tối Ưu Query
- **Day 354** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Django Forms, `ModelForm`, Formsets, Class-Based Views (CBV) & Signals An Toàn
### Unit: Django REST Framework (DRF), Channels & Kiểm Thử Django (5 ngày · chiến lược `component`)
- **Day 355** [concept · 60p · 🖼️ `diagram_mermaid`]: DRF `Serializer`, `ModelSerializer`, Nested Validation & `ViewSet`/`Router`
- **Day 356** [worked_example · 60p · 🖼️ `diagram_mermaid`]: DRF Bảo Mật: SimpleJWT, Object-Level Permissions, Throttling & Tài Liệu `drf-spectacular`
- **Day 357** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Django Channels` (ASGI WebSocket) & Chiến Lược Cache Tầng View/Template/Low-Level
- **Day 358** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Django Với `pytest-django` + `factory_boy` & Checklist Triển Khai Production
- **Day 359** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Khi Nào Chọn Django + DRF vs FastAPI

## Chương 21: Chương 21: Hệ Thống Phân Tán, Hàng Đợi, Docker, Kubernetes, Observability & Capstone Khóa 3 (Day 360–380 · Độ khó 2/5)
> **Mục tiêu:** Đưa ứng dụng web Python lên quy mô chịu tải thực tế với tác vụ nền, container, giám sát toàn diện và dự án tổng kết.
### Unit: Tác vụ nền & Kiến trúc Hướng Sự Kiện (Celery, Kafka, Event-Driven) (5 ngày · chiến lược `component`)
- **Day 360** [concept · 60p · 🖼️ `diagram_mermaid`]: Hàng Đợi Tác Vụ Nền Với `Celery` / `TaskIQ` — Phần 1/2: Broker, Retry Backoff, Idempotency & Result Backend
- **Day 361** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hàng Đợi Nâng Cao — Phần 2/2: Chuỗi Công Việc (`Chain`/`Chord`), Lịch `Beat`, Hàng Đợi Ưu Tiên & Giám Sát `Flower`
- **Day 362** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Luồng Sự Kiện Với `Apache Kafka` & `FastStream` (Producer, Consumer Groups, Partition & DLQ)
- **Day 363** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Hướng Sự Kiện: Transactional Outbox, Idempotent Consumer & Saga Pattern
- **Day 364** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Phân Tán Chịu Lỗi: `Circuit Breaker`, `Bulkhead`, `Retry Budget` & `Graceful Shutdown`
### Unit: Docker, Kubernetes, CI/CD, Observability & Load Testing (8 ngày · chiến lược `component`)
- **Day 365** [concept · 60p · 🖼️ `diagram_mermaid`]: `Docker` Tối Ưu Cho Python: Multi-Stage Build Với `uv`, Non-Root User & Giảm Size Image 5×
- **Day 366** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Docker Compose` Đa Dịch Vụ & `Nginx`/`Caddy` Reverse Proxy + HTTPS Tự Động
- **Day 367** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Kubernetes` Thực Dụng — Phần 1/2: Pod, `Deployment`, `Service`, `ConfigMap`, Secret & Liveness/Readiness Probes
- **Day 368** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Kubernetes` — Phần 2/2: `Ingress`, Tự Mở Rộng `HPA`, `Helm Chart` & Chiến Lược Blue-Green/Canary
- **Day 369** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: CI/CD Tự Động Với `GitHub Actions`: Lint → Test → Build Container → Deploy An Toàn
- **Day 370** [concept · 60p · 🖼️ `diagram_mermaid`]: Quan Sát Hệ Thống — Phần 1/2: Nhật Ký Cấu Trúc `structlog` JSON & Chỉ Số `Prometheus` (RED Method)
- **Day 371** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quan Sát Hệ Thống — Phần 2/2: Truy Vết Phân Tán `OpenTelemetry` Xuyên Suốt API → DB → Worker
- **Day 372** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Chịu Tải Với `Locust` & Phân Tích Độ Trễ P95/P99
### Unit: Capstone Khóa 3 (8 Ngày): Nền Tảng Thương Mại & Cộng Tác Realtime Đa Dịch Vụ (8 ngày · chiến lược `component`)
- **Day 373** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 1/8: Thiết Kế Kiến Trúc, Sơ Đồ ER & Đặc Tả API OpenAPI
- **Day 374** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 2/8: Tầng Lưu Trữ SQLAlchemy 2.0 + Alembic + Hệ Thống Auth JWT/RBAC
- **Day 375** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 3/8: Nghiệp Vụ Đơn Hàng Chống Overselling & Cursor Pagination
- **Day 376** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 4/8: Tích Hợp Redis Cache, Rate Limit & WebSocket Thông Báo Realtime
- **Day 377** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 5/8: Worker Nền (Celery/FastStream) + Outbox Xuất Hóa Đơn & Email
- **Day 378** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 6/8: Giao Diện Người Dùng (`Jinja2`+`HTMX`) & Bảng Điều Khiển Quản Trị
- **Day 379** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 7/8: Đóng Gói `Docker Compose` + Prometheus/Structlog + CI Workflow
- **Day 380** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 — Ngày 8/8: Kiểm Thử Tích Hợp, Chịu Tải `Locust` & Tổng Kết Khóa 3

## Chương 22: Chương 22: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) (Day 381–389 · Độ khó 2/5)
> **Mục tiêu:** Xây ứng dụng dòng lệnh giàu đồ họa (TUI) và ứng dụng desktop mượt không giật lag bằng Tkinter/CustomTkinter.
### Unit: CLI/TUI Hiện Đại Với `Typer`, `Rich` & `Textual` (4 ngày · chiến lược `component`)
- **Day 381** [concept · 60p · 🖼️ `diagram_mermaid`]: Ứng Dụng CLI Đẹp Mắt Với `Typer` & `Rich`: Bảng, Progress Bar, Tree & Highlight Lỗi
- **Day 382** [worked_example · 60p · 🖼️ `diagram_mermaid`]: TUI Toàn Màn Hình Với `Textual` — Phần 1/3: Widget, TCSS Layout & Phím Tắt
- **Day 383** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: TUI Với `Textual` — Phần 2/3: Reactive Attributes, Workers Bất Đồng Bộ & DataTable
- **Day 384** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: TUI Với `Textual` — Phần 3/3: Modal Screen, Command Palette & Kiểm Thử Tự Động `Pilot`
### Unit: Desktop Nhanh Gọn & Chống Lag Với `Tkinter` / `CustomTkinter` (5 ngày · chiến lược `component`)
- **Day 385** [concept · 60p · 🖼️ `diagram_mermaid`]: `CustomTkinter`: Grid Responsive, Chế Độ Sáng/Tối & Thiết Kế Đa Khung Hiện Đại
- **Day 386** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật UI 60fps Không Treo: Danh Sách 10.000 Mục Với `ttk.Treeview` & Lọc Tức Thì
- **Day 387** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đa Luồng An Toàn Trong GUI: Worker Thread + `queue.Queue` + `root.after()`
- **Day 388** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vẽ Tương Tác Trên `Canvas`: Biểu Đồ, Kéo Thả & Khung Cắt Ảnh (Crop Box)
- **Day 389** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: So Sánh Kiến Trúc TUI vs Tkinter/CustomTkinter

## Chương 23: Chương 23: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành (Day 390–404 · Độ khó 2/5)
> **Mục tiêu:** Xây ứng dụng desktop chuẩn thương mại bằng Qt6, ứng dụng chạy được trên Android/Desktop/Web và đóng gói bộ cài hoàn chỉnh.
### Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện (9 ngày · chiến lược `component`)
- **Day 390** [concept · 60p · 🖼️ `diagram_mermaid`]: `PySide6` Cốt Lõi — Phần 1/2: `QMainWindow`, Layout Linh Hoạt, Menu/Toolbar & Signal/Slot An Toàn Kiểu
- **Day 391** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `PySide6` — Phần 2/2: Thiết Kế Giao Diện Hiện Đại Với `QSS`, `QIcon` SVG & Biến Đổi Dark/Light Theme
- **Day 392** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Model/View` (`QAbstractTableModel` + `QSortFilterProxyModel`)
- **Day 393** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tùy Biến Ô Hiển Thị (`QStyledItemDelegate`), Kéo Thả Tệp (`Drag & Drop`) & Clipboard Đa Định Dạng
- **Day 394** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đa Luồng Chuẩn Qt: `QThreadPool`, `QRunnable`, Worker Signals & Tích Hợp `qasync`
- **Day 395** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Giao Diện Desktop Tự Động Với `pytest-qt` (`qtbot` Mô Phỏng Click, Phím & Chờ Signal)
- **Day 396** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồ Họa Tùy Chỉnh Với `QPainter` & `QGraphicsView` (Sóng Âm, Thanh Tua & Nút Chuyên Dụng)
- **Day 397** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Diện Mượt Kiểu Ứng Dụng Hiện Đại Với `Qt Quick / QML` + Python Backend
- **Day 398** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nhúng Giao Diện Web Vào App Desktop (`QWebEngineView` / `pywebview` + `QWebChannel`)
### Unit: Ứng Dụng Đa Nền Tảng Mobile/Desktop (`Flet`/`Kivy`) & Đóng Gói `.exe`/`.apk` (6 ngày · chiến lược `component`)
- **Day 399** [concept · 60p · 🖼️ `diagram_mermaid`]: `Flet` (Flutter Bằng Python) — Phần 1/2: Controls, Navigation, Responsive Mobile/Desktop/Web
- **Day 400** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Flet` — Phần 2/2: Quản Lý Trạng Thái, Lưu Trữ Cục Bộ, FilePicker & Đóng Gói `flet build`
- **Day 401** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Kivy` & `KivyMD`: KV Language, Cảm Ứng Đa Điểm (Multi-Touch) & Quy Trình `Buildozer` APK
- **Day 402** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Chuyên Nghiệp: `PyInstaller`, `Nuitka` (Biên Dịch C++), Asset Path & Giảm Nhận Nhầm Antivirus
- **Day 403** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Động Cập Nhật Ứng Dụng Desktop, Quản Lý Cấu Hình Người Dùng & Crash Reporter Cục Bộ
- **Day 404** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Chọn Framework App (CTk vs PySide6 vs Flet vs Kivy vs WebView)

## Chương 24: Chương 24: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP (Day 405–418 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu cấu trúc tệp phim/nhạc (Container, Codec, Frame, PTS/DTS) và tự xử lý âm thanh số, bộ lọc EQ, MIDI.
### Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` (8 ngày · chiến lược `component`)
- **Day 405** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Phim/Nhạc Số: Container (`MP4/MKV/FLAC`), Codec (`H.264/H.265/AV1/Opus`) & `ffprobe`
- **Day 406** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `FFmpeg` Filtergraph Nâng Cao: Chèn Logo/Watermark, Cắt Khung, Ghép Phụ Đề Cứng & Chuẩn Hóa Âm Lượng `loudnorm`
- **Day 407** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyển Mã, Cắt Ghép Không Giảm Chất Lượng (`-c copy`) & Tăng Tốc GPU (`NVENC`/`QSV`/`VAAPI`)
- **Day 408** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Mã Từng Khung Hình & Gói Âm Thanh Ở Tầng Thấp Với `PyAV` (Binding Của libav)
- **Day 409** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Lại (Remux) & Tự Mã Hóa Khung Hình NumPy/OpenCV Thành Video MP4 Có Tiếng Bằng `PyAV`
- **Day 410** [concept · 60p · 🖼️ `diagram_mermaid`]: Đồng Bộ Hóa Hình & Tiếng (`PTS`/`DTS`, Timebase & Audio Master Clock)
- **Day 411** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Siêu Dữ Liệu Nhạc/Phim (`mutagen`: ID3v2, Vorbis, MP4) & Ảnh Bìa Album Nhúng
- **Day 412** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cân Bằng Độ Lớn Giữa Các Bài Nhạc (`ReplayGain`) & Nhận Diện Dấu Vân Tay Âm Thanh (`Audio Fingerprinting`)
### Unit: Xử Lý Tín Hiệu Âm Thanh Số (Audio DSP), FFT Visualizer, Equalizer & MIDI (6 ngày · chiến lược `component`)
- **Day 413** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát & Thu Âm Thanh Độ Trễ Thấp Với `sounddevice` + `soundfile` (Ring Buffer Callback)
- **Day 414** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biến Đổi Fourier Nhanh (`FFT`), Cửa Sổ Hann & Dựng Thanh Phổ Nhạc 60fps (Spectrum Visualizer)
- **Day 415** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Bộ Lọc Âm Thanh Biquad IIR & Equalizer 10 Băng Tần (Bass/Mid/Treble)
- **Day 416** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Nhạc Với `librosa`: Dò Nhịp BPM, Hợp Âm, Đổi Tốc Độ Không Méo Giọng (Time-Stretch)
- **Day 417** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tổng Hợp Âm Thanh Số (Sine/Saw/Square + ADSR Envelope), `MIDI` (`mido`) & Tách Nhạc AI
- **Day 418** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Toàn Cảnh Chuỗi Xử Lý Media & Audio DSP

## Chương 25: Chương 25: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) (Day 419–430 · Độ khó 2/5)
> **Mục tiêu:** Ghép giao diện PySide6 với lõi phát media thực chiến để tự tạo ứng dụng nghe nhạc và xem phim như Spotify/VLC thu nhỏ.
### Unit: Xây Ứng Dụng Nghe Nhạc Desktop Hoàn Chỉnh (`PyTune Player`) (5 ngày · chiến lược `component`)
- **Day 419** [concept · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 1/5: Kiến Trúc MVC, Quét Thư Viện SQLite & Danh Sách Phát (Playlist/Queue)
- **Day 420** [worked_example · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 2/5: Lõi Phát Đa Định Dạng (MP3/FLAC/OGG), Phát Liền Mạch (Gapless) & Crossfade
- **Day 421** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 3/5: Giao Diện PySide6, Bìa Album, Sóng Âm & Thanh Trượt Equalizer 10 Băng
- **Day 422** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 4/5: Phân Tích Lời Bài Hát Đồng Bộ `.lrc` & Tự Cuộn Karaoke Theo Nhạc
- **Day 423** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 5/5: Thu Nhỏ Khay Hệ Thống (System Tray), Phím Media & Mini-Player
### Unit: Xây Ứng Dụng Xem Phim Chuyên Nghiệp (`PyCinema Player`) (7 ngày · chiến lược `component`)
- **Day 424** [concept · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 1/6: Nhúng Lõi Phát Phần Cứng `libmpv` / `python-vlc` Vào Cửa Sổ PySide6
- **Day 425** [worked_example · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 2/6: Thanh Điều Khiển Tự Ẩn (OSD), Phím Tắt Tua ±5s & Xem Trước Thumbnail Khi Rê Chuột
- **Day 426** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 3/6: Bộ Xử Lý Phụ Đề `SRT`/`ASS`/`VTT`, Chỉnh Lệch Giờ (±ms) & Song Ngữ
- **Day 427** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 4/6: Tích Hợp Tự Động Tạo Phụ Đề Offline Bằng `faster-whisper` (Không Cần Mạng)
- **Day 428** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 5/6: Nhớ Đúng Giây Đang Xem, Đánh Dấu Cảnh Phim & Thư Viện Poster
- **Day 429** [concept · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 6/6: Chuyển Kênh Âm Thanh (Thuyết Minh/Gốc), Khuyếch Đại Thoại & A-B Loop Học Ngoại Ngữ
- **Day 430** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiến Trúc Ứng Dụng Nghe Nhạc & Xem Phim Desktop

## Chương 26: Chương 26: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 (Day 431–449 · Độ khó 2/5)
> **Mục tiêu:** Tự dựng máy chủ phát phim/nhạc qua mạng nội bộ/Web như Netflix/Spotify mini và tự động hóa video/3D bằng Python.
### Unit: Máy Chủ Phát Phim & Nhạc Trực Tuyến (`HTTP Range`, `HLS`/`DASH` ABR & `WebRTC`) (5 ngày · chiến lược `component`)
- **Day 431** [concept · 60p · 🖼️ `diagram_mermaid`]: Truyền Phát Video/Nhạc Chuẩn `HTTP 206 Partial Content` (Range Requests) Với `FastAPI`
- **Day 432** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Phim Đa Độ Phân Giải `HLS` (`.m3u8` + `.ts`/fMP4) & Adaptive Bitrate (`360p/720p/1080p`)
- **Day 433** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Tạo Kênh Livestream Cục Bộ (Low-Latency HLS / RTMP Ingest) & Quản Lý Băng Thông
- **Day 434** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Truyền Video/Âm Thanh Độ Trễ Siêu Thấp (< 200ms) Với `WebRTC` (`aiortc`)
- **Day 435** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Xem Phim Chung Đồng Bộ Nhiều Thiết Bị (Watch-Party WebSocket Sync)
### Unit: Tạo Video, Hoạt Hình Toán Học & Đồ Họa 3D Bằng Code (`MoviePy`, `Manim`, `Blender bpy`) (4 ngày · chiến lược `component`)
- **Day 436** [concept · 60p · 🖼️ `diagram_mermaid`]: Tạo Đồ Họa, Poster, Watermark & Thẻ Học Tự Động Với `Pillow` (`PIL`)
- **Day 437** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Dựng Video Tự Động Bằng Code Với `MoviePy` / `FFmpeg-python`
- **Day 438** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hoạt Hình Giải Thích Toán Học & AI (Kiểu 3Blue1Brown) Với `Manim`
- **Day 439** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển Đồ Họa 3D Chuyên Nghiệp Với `Blender Python API` (`bpy`)
### Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) (10 ngày · chiến lược `component`)
- **Day 440** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 1/10: Thiết Kế Kiến Trúc `HomeStream Studio` (Server + Desktop + Web Mobile)
- **Day 441** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 2/10: Bộ Quét Thư Mục Media Tự Động (`ffprobe` + `mutagen` + Thumbnail PyAV)
- **Day 442** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 3/10: Máy Chủ Streaming `FastAPI` (HTTP 206 Range + HLS ABR + Signed Token)
- **Day 443** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 4/10: Ứng Dụng Desktop `PySide6` — Giao Diện Thư Viện Phim & Nhạc 60fps
- **Day 444** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 5/10: Tích Hợp Trình Phát Phim (`libmpv`/`VLC`) + Trình Nghe Nhạc (EQ + FFT + LRC)
- **Day 445** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 6/10: Tích Hợp Tự Tạo Phụ Đề AI Offline (`Whisper`) & Phụ Đề Song Ngữ
- **Day 446** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 7/10: Giao Diện Web/Mobile Responsive (`Flet` Hoặc HTML5+HTMX) + Watch-Party
- **Day 447** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 8/10: Đồng Bộ Vị Trí Đang Xem Giữa Desktop & Điện Thoại + Playlist Thông Minh
- **Day 448** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 9/10: Kiểm Thử Toàn Diện (API Range, Subtitles, LRC, UI) & Tối Ưu RAM
- **Day 449** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 10/10: Đóng Gói Thành Ứng Dụng `.exe` Độc Lập & Tổng Kết Khóa 4

## Chương 27: Chương 27: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS (Day 450–464 · Độ khó 2/5)
> **Mục tiêu:** Nắm vững nền tảng toán học 2D/3D, cố định bước thời gian vật lý, thuật toán tìm đường và kiến trúc Entity Component System không phụ thuộc engine.
### Unit: Toán Học 2D/3D & Vòng Lặp Thời Gian Thực (Game Loop) (5 ngày · chiến lược `component`)
- **Day 450** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Game Loop Chuyên Nghiệp: Fixed Timestep, Delta Time & Accumulator Chống Giật Vật Lý
- **Day 451** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Vector 2D, Tích Vô Hướng (Dot Product), Góc Quay & Bắn Đạn Theo Con Trỏ Chuột
- **Day 452** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nội Suy Tuyến Tính (`Lerp`), Hàm `Easing` & Chuyển Động Lò Xo (Spring Damper) Cho Game Cảm Giác Đã Tay
- **Day 453** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ma Trận Biến Đổi 3D (Model-View-Projection) & Tự Viết Bộ Render Khung Dây 3D Thuần Python
- **Day 454** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `Quaternion` Xoay 3D Không Bị Khóa Trục (`Gimbal Lock`) & Camera Quỹ Đạo (`Orbit`/`Slerp`)
### Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS (10 ngày · chiến lược `component`)
- **Day 455** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát Hiện & Giải Quyết Va Chạm AABB, Hình Tròn & Trượt Tường (Swept AABB)
- **Day 456** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chiếu Tia (`Raycasting` 2D DDA) Cho Đạn Tức Thì (`Hitscan`), Ánh Sáng & Kiểm Tra Tầm Nhìn (`Line of Sight`)
- **Day 457** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thuật Toán Trục Phân Tách (SAT — Separating Axis Theorem) Cho Đa Giác Xoay Tự Do
- **Day 458** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tăng Tốc Va Chạm $O(N^2) \to O(N)$ Với `Spatial Hash Grid` & `Quadtree`
- **Day 459** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hành Vi Lái Tự Nhiên (Steering Behaviors): Seek, Flee, Arrive, Obstacle Avoidance & Bầy Đàn `Boids`
- **Day 460** [concept · 60p · 🖼️ `diagram_mermaid`]: Tìm Đường Lưới `A*` (A-Star) Có Trọng Số Địa Hình & Làm Mượt Quỹ Đạo (`String Pulling`)
- **Day 461** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tìm Đường Cho Hàng Trăm Đơn Vị Cùng Lúc Bằng `Dijkstra Map` & `Flow Field` (Game RTS/Thủ Thành)
- **Day 462** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Entity Component System (ECS)` — Giải Quyết Vấn Đề Kế Thừa Phình To Trong Game
- **Day 463** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mẫu Thiết Kế Game Kinh Điển: `Event Bus`, `Command Pattern` (Replay/Undo) & `Object Pooling` Chống Rác GC
- **Day 464** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Tổng Hợp Toán Game, Va Chạm, Tìm Đường & ECS

## Chương 28: Chương 28: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) (Day 465–476 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ toàn bộ quy trình phát triển game 2D từ hoạt ảnh sprite, bản đồ Tiled, hạt hiệu ứng, âm thanh, vật lý Pymunk đến sinh màn chơi tự động.
### Unit: Game 2D Chuyên Sâu Với `Pygame-CE` (Community Edition) (6 ngày · chiến lược `component`)
- **Day 465** [concept · 60p · 🖼️ `diagram_mermaid`]: `Pygame-CE`: `Surface`, `convert_alpha`, Quản Lý Cảnh (Scene Manager) & Nhập Liệu Phím/Gamepad
- **Day 466** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hoạt Ảnh `Sprite Sheet` & Máy Trạng Thái Nhân Vật (Idle, Run, Jump, Coyote Time, Jump Buffer)
- **Day 467** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đọc Bản Đồ `Tiled` (`.tmx`/`pytmx`), Camera Theo Dõi Mượt & Nền Cuộn Đa Lớp (`Parallax`)
- **Day 468** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nghệ Thuật `Game Juice`: Hệ Thống Hạt (Particle System), Rung Màn Hình, Hitstop & Flash Trắng
- **Day 469** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Âm Thanh Game 2D: Kênh SFX Đa Âm, Nhạc Nền Chuyển Đoạn (Crossfade) & Âm Lượng Theo Khoảng Cách
- **Day 470** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Diện Game (HUD, Hộp Thoại Đánh Chữ, Túi Đồ Inventory) & Lưu Tiến Trình Chống Hỏng File
### Unit: `Arcade` OpenGL 2D, Vật Lý Khối Cứng `Pymunk` & Sinh Màn Chơi Tự Động (PCG) (6 ngày · chiến lược `component`)
- **Day 471** [concept · 60p · 🖼️ `diagram_mermaid`]: Thư Viện `Arcade` (OpenGL): Vẽ Hàng Chục Nghìn Sprite GPU, Ánh Sáng 2D & Shader Màn Hình
- **Day 472** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Vật Lý Khối Cứng 2D Với `Pymunk`: Lực Đẩy, Ma Sát, Khớp Nối (Joints) & Phá Hủy Công Trình
- **Day 473** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Màn Chơi Tự Động (PCG) — Phần 1/2: Hầm Ngục `BSP Tree` & Hang Động `Cellular Automata`
- **Day 474** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Thế Giới Tự Động (PCG) — Phần 2/2: `Perlin/Simplex Noise` Sinh Quần Xã & `Wave Function Collapse`
- **Day 475** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Dự Án Nhỏ Giữa Khóa: Game 2D Top-Down Roguelite Hoàn Chỉnh (Sinh Phòng + Chiến Đấu + Nâng Cấp)
- **Day 476** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Tối Ưu Hiệu Năng Game 2D & Thiết Kế Vòng Lặp Trò Chơi

## Chương 29: Chương 29: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) (Day 477–487 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ đồ họa 3D từ engine cấp cao đến lập trình trực tiếp ống dẫn đồ họa GPU hiện đại bằng GLSL và WebGPU (WGSL).
### Unit: Game 3D Thực Chiến Với `Ursina` & `Panda3D` (4 ngày · chiến lược `component`)
- **Day 477** [concept · 60p · 🖼️ `diagram_mermaid`]: `Ursina Engine` — Phần 1/2: Không Gian 3D, `Entity`, `FirstPersonController` & Raycasting Chọn Vật Thể
- **Day 478** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Ursina Engine` — Phần 2/2: Địa Hình Heightmap, Ánh Sáng Hướng/Bóng Đổ & Bầu Trời Skybox
- **Day 479** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Panda3D` — Phần 1/2: Cây Cảnh Scene Graph, `TaskManager`, Nạp Mô Hình `glTF` Từ Blender & Xương (Skeletal Animation)
- **Day 480** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Panda3D` — Phần 2/2: Vật Lý 3D `Bullet Physics`, Xe 4 Bánh, Cò Bẫy Trigger & Tối Ưu Occlusion
### Unit: Lập Trình GPU Trực Tiếp: Shaders `ModernGL` (GLSL) & `wgpu-py` (WebGPU Hiện Đại) (7 ngày · chiến lược `component`)
- **Day 481** [concept · 60p · 🖼️ `diagram_mermaid`]: `ModernGL` & OpenGL Hiện Đại: VBO, VAO, IBO, Vertex Shader & Fragment Shader (GLSL)
- **Day 482** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ánh Sáng 3D Thực Tế Trong GLSL: Blinn-Phong, Normal Mapping, Khái Niệm PBR & Đổ Bóng `Shadow Mapping`
- **Day 483** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hậu Kỳ Khung Hình (`Framebuffer / FBO`): Hiệu Ứng Phát Sáng `Bloom`, Nhòe Gaussian, Viền Outline & Màn Hình CRT
- **Day 484** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `wgpu-py` (WebGPU Thế Hệ Mới Cho Python) — Phần 1/2: Device, Surface, WGSL Shader & Render Pass
- **Day 485** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `wgpu-py` — Phần 2/2: `Compute Shader` Cập Nhật 100.000 Hạt Vật Lý Trực Tiếp Trên GPU
- **Day 486** [concept · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Thế Giới 3D Kiểu Voxel: Chia `Chunk`, Loại Bỏ Mặt Khuất (Face Culling) & `Greedy Meshing`
- **Day 487** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiến Trúc Engine 3D & Ống Dẫn Shader GLSL/WGSL

## Chương 30: Chương 30: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots (Day 488–501 · Độ khó 2/5)
> **Mục tiêu:** Mở rộng sang thể loại game cốt truyện tương tác, hệ thống mạng nhiều người chơi chống giật/chống gian lận và AI tự học chơi game.
### Unit: Game Cốt Truyện & Visual Novel Với `Ren'Py` (2 ngày · chiến lược `component`)
- **Day 488** [concept · 60p · 🖼️ `diagram_mermaid`]: `Ren'Py` — Phần 1/2: Kịch Bản Hội Thoại, Biến Cờ Cốt Truyện, Đa Kết Thúc & Nhúng Mã Python
- **Day 489** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Ren'Py` — Phần 2/2: Hoạt Ảnh `ATL`, Thiết Kế `Screen Language` (Bản Đồ/Túi Đồ) & Xuất Đa Nền Tảng
### Unit: Lập Trình Game Multiplayer Thời Gian Thực & Netcode Chống Lag (5 ngày · chiến lược `component`)
- **Day 490** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Authoritative Server`: Tại Sao Client Không Được Tự Quyết Định Máu/Vị Trí & Chống Gian Lận Cơ Bản
- **Day 491** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Thức `UDP` Cho Game Hành Động: Đóng Gói Nhị Phân `struct`, Số Thứ Tự Gói & Độ Tin Cậy Tùy Chọn
- **Day 492** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Phòng Chơi (`Lobby`), Ghép Trận (`Matchmaking`) & Trò Chuyện Thời Gian Thực Với `WebSocket`
- **Day 493** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Netcode Đỉnh Cao — Phần 1/2: `Client-Side Prediction` & `Server Reconciliation` Chống Trễ Điều Khiển
- **Day 494** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Netcode Đỉnh Cao — Phần 2/2: `Entity Interpolation`, `Delta Compression` & `Lag Compensation` (Tua Thời Gian Hitbox)
### Unit: Game AI (Behavior Tree, GOAP, MCTS, RL Bot) & Quy Trình Phát Hành Thương Mại (7 ngày · chiến lược `component`)
- **Day 495** [concept · 60p · 🖼️ `diagram_mermaid`]: Trí Tuệ Nhân Tạo NPC Với `Behavior Tree` (Sequence, Selector, Decorator) & `Blackboard` Dùng Chung
- **Day 496** [worked_example · 60p · 🖼️ `diagram_mermaid`]: AI Chiến Thuật Sinh Động Với `Utility AI` & Lập Kế Hoạch Mục Tiêu (`GOAP` — Goal-Oriented Action Planning)
- **Day 497** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: AI Game Chiến Thuật & Bàn Cờ: `Minimax` Cắt Tỉa `Alpha-Beta` & Tìm Kiếm Cây `Monte Carlo (MCTS)`
- **Day 498** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Huấn Luyện Bot Tự Học Chơi Game 2D Của Chính Bạn Với `Gymnasium` + `Stable-Baselines3` (PPO)
- **Day 499** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cân Bằng Game (`Game Balancing`) Bằng Mô Phỏng Monte Carlo & Phân Tích Dữ Liệu Thử Nghiệm
- **Day 500** [concept · 60p · 🖼️ `diagram_mermaid`]: Đo Hiệu Năng Khung Hình, Sửa Rò Rỉ Bộ Nhớ, Bản Địa Hóa (i18n) & Đóng Gói Phát Hành `Itch.io`/`Steam`
- **Day 501** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiến Trúc Visual Novel, Multiplayer Netcode & Game AI

## Chương 31: Chương 31: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) (Day 502–510 · Độ khó 2/5)
> **Mục tiêu:** Xây hoàn chỉnh từ bản thiết kế đến bản phát hành một trò chơi hành động 2D/2.5D hỗ trợ chơi đơn với AI Boss và chơi mạng 2–4 người qua LAN/Internet.
### Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành (9 ngày · chiến lược `component`)
- **Day 502** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 1/9: Thiết Kế Game Design Document (GDD) Gọn & Dựng Nhân `ECS` + `Fixed Timestep`
- **Day 503** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 2/9: Sinh Bản Đồ Đấu Trường PCG, Va Chạm Trượt Tường & Spatial Hash Grid
- **Day 504** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 3/9: Hệ Thống Chiến Đấu, Vũ Khí, Hạt VFX, Hitstop & Âm Thanh Stereo
- **Day 505** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 4/9: Máy Chủ `Authoritative Server` UDP + Phòng Chờ WebSocket
- **Day 506** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 5/9: Tích Hợp `Client-Side Prediction` & `Entity Interpolation` Chống Giật
- **Day 507** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 6/9: Lập Trình Boss 3 Pha Bằng `Behavior Tree` + Tùy Chọn Bot Đồng Đội RL
- **Day 508** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 7/9: Giao Diện HUD, Màn Hình Cài Đặt, Bảng Xếp Hạng & Lưu Hồ Sơ An Toàn
- **Day 509** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 8/9: Kiểm Thử Chịu Tải 4 Client, Sửa Lỗi Desync & Tối Ưu Frame Time < 10ms
- **Day 510** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 9/9: Đóng Gói 1-Click, Viết Hướng Dẫn Chơi & Tổng Kết Portfolio Game

## Chương 32: Chương 32: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python (Day 511–521 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu và tự lập trình các viên gạch mật mã học cốt lõi tạo nên Blockchain, tiền mã hóa, chữ ký số và ví HD hiện đại.
### Unit: Hàm Băm Mật Mã, Xác Thực Thông Điệp & Mã Hóa Đối Xứng An Toàn (4 ngày · chiến lược `component`)
- **Day 511** [concept · 60p · 🖼️ `diagram_mermaid`]: Hàm Băm Mật Mã (`SHA-256`, `SHA-3/Keccak-256`, `BLAKE2`): Hiệu Ứng Tuyết Lở & Kháng Va Chạm
- **Day 512** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Tin Nhắn `HMAC` (Chống Timing Attack) & Dẫn Xuất Khóa `PBKDF2`/`scrypt`/`Argon2id`
- **Day 513** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mã Hóa Xác Thực Hiện Đại `AEAD` (`AES-256-GCM` & `ChaCha20-Poly1305`) & Nguyên Tắc Không Tái Dùng Nonce
- **Day 514** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Số Học Đồng Dư, Định Lý Fermat/Euler & Tự Lập Trình `RSA` (Kèm Cảnh Báo Padding `OAEP`/`PSS`)
### Unit: Mật Mã Đường Cong Elliptic (`secp256k1`), Ví HD (`BIP-39/32`) & Cấu Trúc Dữ Liệu `Merkle` (7 ngày · chiến lược `component`)
- **Day 515** [concept · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Đường Cong Elliptic (`ECC` Trên `secp256k1`) — Tự Viết Phép Cộng Điểm & Nhân Vô Hướng Thuần Python
- **Day 516** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chữ Ký Số `ECDSA` (RFC 6979 Deterministic Nonce) & `Ed25519`: Ký, Xác Minh & Lỗi Lộ Khóa Khi Trùng `k`
- **Day 517** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Từ Khóa Công Khai Đến Địa Chỉ Ví: `Base58Check` (Bitcoin), `Bech32` & Checksum `EIP-55` (Ethereum)
- **Day 518** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ví Phân Cấp Xác Định (`HD Wallet`): 12–24 Từ Ghi Nhớ `BIP-39`, Seed & Nhánh Dẫn Xuất `BIP-32`/`BIP-44`
- **Day 519** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cây Băm `Merkle Tree` & Chứng Minh Thành Viên (`Merkle Proof`) Trong Độ Phức Tạp $O(\log N)$
- **Day 520** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Lưu Trạng Thái `Merkle Patricia Trie (MPT)` Của Ethereum & Định Hướng `Verkle Tree`
- **Day 521** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Tổng Hợp Mật Mã Học Nền Tảng Cho Blockchain

## Chương 33: Chương 33: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python (Day 522–534 · Độ khó 2/5)
> **Mục tiêu:** Tự tay lập trình đầy đủ các thành phần lõi của một mạng Blockchain chạy thực tế: UTXO, Account, PoW, PoS, Mempool, P2P Gossip và Light Client.
### Unit: Sổ Cái Phân Tán, Mô Hình Giao Dịch & Cơ Chế Đồng Thuận (`PoW` / `PoS`) (6 ngày · chiến lược `component`)
- **Day 522** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc `Block Header`, Liên Kết Chuỗi Băm, Khối Nguyên Thủy (Genesis) & Kiểm Định Toàn Vẹn Chuỗi
- **Day 523** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Giao Dịch `UTXO` Kiểu Bitcoin: Đầu Vào/Đầu Ra, Tiền Thối (Change) & Chống Chi Tiêu Hai Lần (Double-Spend)
- **Day 524** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mô Hình `Account-Balance` Kiểu Ethereum: `Nonce` Chống Phát Lại (Replay) & Tính Phí Gas
- **Day 525** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đồng Thuận `Proof-of-Work (PoW)` & Thuật Toán Tự Điều Chỉnh Độ Khó (`Difficulty Retargeting`)
- **Day 526** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đồng Thuận `Proof-of-Stake (PoS)` Mô Phỏng: Đặt Cọc (Stake), Chọn Đề Xuất VRF, Bỏ Phiếu & Phạt (`Slashing`)
- **Day 527** [concept · 60p · 🖼️ `diagram_mermaid`]: Hàng Đợi Giao Dịch Chờ (`Mempool`), Ưu Tiên Phí (`Fee Market`) & Thay Thế Phí Cao Hơn (`RBF`)
### Unit: Mạng Đồng Đẳng `P2P Gossip`, Xử Lý Phân Nhánh (`Fork/Reorg`), Light Client `SPV` & Ngôn Ngữ `Script` (7 ngày · chiến lược `component`)
- **Day 528** [concept · 60p · 🖼️ `diagram_mermaid`]: Mạng Đồng Đẳng `P2P Gossip` Với `asyncio`: Khám Phá Nút (Peer Discovery), Handshake & Lan Truyền Khối/Giao Dịch
- **Day 529** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Phân Nhánh Tạm Thời (`Fork`), Quy Tắc Chuỗi Dài Nhất (`Heavy Chain`) & Tái Tổ Chức Sổ Cái (`Chain Reorg`)
- **Day 530** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ví Nhẹ `SPV Light Client`: Chỉ Tải Header Khối & Xác Minh Giao Dịch Bằng `Merkle Proof`
- **Day 531** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Máy Ảo Ngăn Xếp `Mini-Script` Kiểu Bitcoin: `P2PKH`, Đa Chữ Ký (`Multisig 2-of-3`) & Khóa Thời Gian (`Timelock`)
- **Day 532** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Lớp 2 (`Layer 2`): Hợp Đồng `HTLC` & Kênh Thanh Toán Hai Chiều (Nguyên Lý `Lightning Network`)
- **Day 533** [concept · 60p · 🖼️ `diagram_mermaid`]: Ví Lạnh Ký Ngoại Tuyến (`Air-Gapped Signing`), Xuất Giao Dịch PSBT & Trình Duyệt Khối (`Block Explorer`)
- **Day 534** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Đánh Đổi Tam Nan Blockchain (Phi Tập Trung — Bảo Mật — Mở Rộng)

## Chương 34: Chương 34: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) (Day 535–542 · Độ khó 2/5)
> **Mục tiêu:** Giải mã bí ẩn đằng sau công nghệ mật mã nóng nhất thế giới Web3/Quyền riêng tư bằng cách tự lập trình toán học ZK từng bước trên Python.
### Unit: Trực Giác ZK, Giao Thức `Schnorr` & Chuyển Đổi Sang `R1CS` / `QAP` (4 ngày · chiến lược `component`)
- **Day 535** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Thức `Schnorr` Không Tiết Lộ & Biến Đổi `Fiat-Shamir` (Chứng Minh Biết Khóa Riêng Không Lộ Khóa)
- **Day 536** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đa Thức Trên Trường Hữu Hạn $F_p$, Định Lý `Schwartz-Zippel` & Nội Suy `Lagrange`
- **Day 537** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Diễn Bài Toán Thành Mạch Số Học & Hệ Ràng Buộc `R1CS` (Rank-1 Constraint System)
- **Day 538** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biến Đổi `R1CS` Sang `QAP` (Quadratic Arithmetic Program) & Kiểm Tra Chia Hết Cho Đa Thức Mục Tiêu $Z(x)$
### Unit: Cặp Song Tuyến (`Bilinear Pairing`), Mô Phỏng `Groth16` & Ứng Dụng ZK Thực Tế (4 ngày · chiến lược `component`)
- **Day 539** [concept · 60p · 🖼️ `diagram_mermaid`]: Ghép Cặp Đường Cong Elliptic (`Bilinear Pairing` Trên `BN128`/`BLS12-381` Với `py_ecc`)
- **Day 540** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cài Đặt `Groth16` Tối Giản Bằng Python: `Trusted Setup`, Sinh Bằng Chứng (`Prover`) & Xác Minh (`Verifier`)
- **Day 541** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ứng Dụng ZK Thực Chiến: Chứng Minh Thành Viên Trong `Merkle Tree`, Kiểm Chứng Tuổi/Số Dư & Khái Niệm `ZK-Rollup`
- **Day 542** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Luồng Đầy Đủ `Bài Toán → R1CS → QAP → Pairing → Groth16`

## Chương 35: Chương 35: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ (Day 543–556 · Độ khó 2/5)
> **Mục tiêu:** Lập trình hợp đồng thông minh bằng ngôn ngữ Vyper đậm chất Python, kết nối Ethereum/Solana và phòng thủ lỗ hổng bảo mật Web3.
### Unit: Hợp Đồng Thông Minh Bằng `Vyper` & Kiểm Thử Siêu Tốc Với `Titanoboa` / `Ape` (6 ngày · chiến lược `component`)
- **Day 543** [concept · 60p · 🖼️ `diagram_mermaid`]: Bên Trong Máy Ảo `EVM`: Stack/Memory/Storage Slot, Chi Phí Gas, `ABI Encoding` & Function Selector 4-Byte
- **Day 544** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ngôn Ngữ Hợp Đồng `Vyper` (Pythonic Smart Contract): Biến Trạng Thái, `HashMap`, `@external`, `Event` & Bảo Vệ Tràn Số
- **Day 545** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Triển Khai Chuẩn Token `ERC-20` Bằng `Vyper`: `transfer`, `approve/transferFrom` & Giới Hạn Quyền Đúc (Mint/Burn)
- **Day 546** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Triển Khai Tài Sản Số `ERC-721` (NFT) Bằng `Vyper`: `tokenURI`, Metadata IPFS & Chuẩn Bản Quyền `ERC-2981`
- **Day 547** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Sàn Phi Tập Trung (`AMM` $x \cdot y = k$) & Quản Trị `DAO` Bỏ Phiếu Khóa Thời Gian (`Timelock`) Bằng `Vyper`
- **Day 548** [concept · 60p · 🖼️ `diagram_mermaid`]: Framework `Ape` + Kiểm Thử Bất Biến (`Stateful Fuzzing`) Với `Hypothesis` Tìm Lỗi Logic Hợp Đồng
### Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ (8 ngày · chiến lược `component`)
- **Day 549** [concept · 60p · 🖼️ `diagram_mermaid`]: `Web3.py`: Kết Nối Node Cục Bộ (`Anvil`/`Hardhat`), Giao Dịch `EIP-1559`, Ước Lượng Gas & Ký Offline
- **Day 550** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Bộ Lập Chỉ Mục Sự Kiện (`Event Indexer`) Lưu PostgreSQL/SQLite & Chịu Đựng Reorg
- **Day 551** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trải Nghiệm Ví Thế Hệ Mới (`EIP-712` Typed Data Signing & Khái Niệm `Account Abstraction ERC-4337`)
- **Day 552** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Sinh Thái `Solana` Bằng Python (`solders` & `solana-py`): Account Model, PDA & Giao Dịch Tốc Độ Cao
- **Day 553** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Không Mật Khẩu `Sign-In With Ethereum (SIWE)` Cho Ứng Dụng Web `FastAPI`
- **Day 554** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Phòng Thủ Smart Contract — Phần 1/2: Chặn `Reentrancy`, Sai Phân Quyền & Lỗi Gọi Ngoài (Lab Cục Bộ)
- **Day 555** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Phòng Thủ Smart Contract — Phần 2/2: Bảo Vệ `Oracle` (TWAP), Chống Trượt Giá & Phòng Thủ `MEV` (Lab Cục Bộ)
- **Day 556** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Quy Trình Phát Triển & Kiểm Định Hợp Đồng Thông Minh An Toàn

## Chương 36: Chương 36: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) (Day 557–564 · Độ khó 2/5)
> **Mục tiêu:** Tích hợp toàn bộ mật mã học, mạng Blockchain tự xây, mô-đun ZK và ứng dụng Web3 thành một hệ sinh thái giáo dục chạy hoàn chỉnh 100% trên máy cá nhân.
### Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ (8 ngày · chiến lược `component`)
- **Day 557** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 1/8: Thư Viện Mật Mã `pychain_crypto` (HD Wallet BIP-39, ECDSA, Keystore Argon2id)
- **Day 558** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 2/8: Nhân Sổ Cái `UTXO` + `Mempool` + `PoW` Điều Chỉnh Độ Khó & Lưu Trữ SQLite
- **Day 559** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 3/8: Cụm Mạng `P2P Gossip` 4 Nút + Tự Động Đồng Bộ & Xử Lý Phân Nhánh (`Reorg`)
- **Day 560** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 4/8: Ví Nhẹ `SPV Light Client` & Giao Diện Tra Cứu Khối (`Block Explorer`)
- **Day 561** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 5/8: Tích Hợp Mô-Đun `ZK Proof` Xác Minh Quyền Bỏ Phiếu/Thành Viên Ẩn Danh
- **Day 562** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 6/8: Hợp Đồng Ký Quỹ (`Escrow`) & Chứng Chỉ Số Bằng `Vyper` Trên Anvil Cục Bộ
- **Day 563** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 7/8: Backend `Web3.py` Event Indexer + Đăng Nhập Ví `SIWE`
- **Day 564** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 8/8: Kiểm Toán Phòng Thủ Toàn Hệ Thống, Diễn Tập Sự Cố & Tài Liệu Portfolio

## Chương 37: Chương 37: Tự Động Hóa Hệ Điều Hành, Văn Phòng, PDF, OCR & RPA Desktop (Day 565–574 · Độ khó 2/5)
> **Mục tiêu:** Biến các công việc lặp lại hàng giờ trên máy tính, bảng tính Excel, tài liệu PDF và ứng dụng văn phòng thành quy trình tự chạy chính xác 100%.
### Unit: Tự Động Hóa Tệp Tin, Excel Chuyên Sâu, Word/PowerPoint & PDF Chính Xác Từng Điểm Ảnh (6 ngày · chiến lược `component`)
- **Day 565** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Tệp Tin Với `pathlib`, `shutil` & Giám Sát Thư Mục Thời Gian Thực (`watchdog`)
- **Day 566** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Báo Cáo Excel Doanh Nghiệp Với `openpyxl` & `xlsxwriter`: Công Thức Động, Biểu Đồ, Định Dạng Có Điều Kiện
- **Day 567** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Sinh Hợp Đồng Word (`python-docx`) & Bản Trình Chiếu (`python-pptx`) Từ Dữ Liệu Mẫu
- **Day 568** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý PDF — Phần 1/2: Trích Văn Bản, Bảng Biểu, Ảnh & Tách/Ghép Hàng Loạt Với `PyMuPDF` (`fitz`)
- **Day 569** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Xử Lý PDF — Phần 2/2: Hệ Tọa Độ Vector (72 DPI Points) & Đóng Dấu/Chèn Chữ Ký Chính Xác Từng Pixel
- **Day 570** [concept · 60p · 🖼️ `diagram_mermaid`]: Nhận Dạng Ký Tự Tiếng Việt (OCR) Trên Ảnh Scan/Hóa Đơn Với `PaddleOCR`/`Tesseract` & Trích Xuất Có Cấu Trúc
### Unit: Bot Thông Báo, Tự Động Hóa GUI Desktop (RPA) & Lập Lịch Chạy Bền Bỉ (4 ngày · chiến lược `component`)
- **Day 571** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Email (`smtplib`/`imaplib`) & Xây Bot `Telegram`/`Discord` Bất Đồng Bộ Gửi Báo Cáo
- **Day 572** [worked_example · 60p · 🖼️ `diagram_mermaid`]: RPA Desktop Với `PyAutoGUI` & `pywinauto`: Điều Khiển Cửa Sổ, Nhận Diện Nút Ảnh & Chốt Dừng Khẩn Cấp (`FAILSAFE`)
- **Day 573** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Lịch Tác Vụ Bền Bỉ (`APScheduler`, Windows Task Scheduler/`cron`), Khóa Chống Chạy Trùng & Cảnh Báo Lỗi
- **Day 574** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Thiết Kế Dây Chuyền Tự Động Hóa Văn Phòng Không Vỡ Khi Dữ Liệu Lạ

## Chương 38: Chương 38: Thu Thập Dữ Liệu Web Chuẩn Mực & Tự Động Hóa Trình Duyệt (`BS4`, `Scrapy`, `Playwright`) (Day 575–582 · Độ khó 2/5)
> **Mục tiêu:** Xây hệ thống thu thập dữ liệu công khai có đạo đức, tôn trọng giới hạn máy chủ và tự động hóa mọi trang web động hiện đại.
### Unit: Phân Tích HTML Siêu Nhanh & Framework `Scrapy` Quy Mô Lớn (4 ngày · chiến lược `component`)
- **Day 575** [concept · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Trang Web Tĩnh Với `httpx`, `BeautifulSoup4` & `selectolax`: CSS Selector, XPath & Làm Sạch HTML
- **Day 576** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nguyên Tắc Thu Thập Dữ Liệu Hợp Pháp: `robots.txt`, Giới Hạn Tốc Độ (`Rate Limiting`), `ETag` & Cache Cục Bộ
- **Day 577** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Scrapy` — Phần 1/2: Spider, `ItemLoader`, Pipeline Làm Sạch & Khử Trùng Lặp Tự Động
- **Day 578** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Scrapy` — Phần 2/2: Crawl Gia Tăng (`Delta Crawl`), Lưu Con Trỏ Tiếp Tục (`JOBDIR`) & Xuất Thẳng Parquet
### Unit: Tự Động Hóa Trình Duyệt Hiện Đại Với `Playwright` (4 ngày · chiến lược `component`)
- **Day 579** [concept · 60p · 🖼️ `diagram_mermaid`]: `Playwright` — Phần 1/3: Tự Động Chờ (`Auto-Wait`), `Locator` Bền Vững Theo Vai Trò (`get_by_role`) & Chụp Ảnh/PDF
- **Day 580** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Playwright` — Phần 2/3: Tái Sử Dụng Phiên (`storage_state`), Chặn Tài Nguyên Nặng & Bắt Thẳng JSON Từ Network
- **Day 581** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Playwright` — Phần 3/3: Kiểm Thử Giao Diện E2E Với `pytest-playwright`, `Trace Viewer` & So Sánh Hình Ảnh
- **Day 582** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Chọn Đúng Công Cụ (`httpx` API vs `Scrapy` vs `Playwright`)

## Chương 39: Chương 39: Lập Trình Mạng Cấp Thấp & An Toàn Thông Tin Phòng Thủ (100% Lab Cục Bộ) (Day 583–591 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu cách dữ liệu di chuyển qua TCP/UDP/TLS và nắm vững kỹ thuật lập trình phòng thủ, phát hiện bất thường và bảo vệ hệ thống Python.
### Unit: Lập Trình Mạng Cấp Thấp (`socket`, `ssl`, `asyncio` Streams & `Scapy` Lab Cục Bộ) (4 ngày · chiến lược `component`)
- **Day 583** [concept · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `socket` TCP Từ Con Số 0: Giải Quyết Lỗi Dính/Cắt Gói (`Length-Prefixed Framing`) & Timeout
- **Day 584** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảo Mật Kênh Truyền `TLS 1.3` Với Module `ssl` & Kiểm Tra Hạn Chứng Chỉ `X.509`
- **Day 585** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Máy Chủ Proxy Ngược (`Reverse Proxy`) & Bộ Cân Bằng Tải Vòng Tròn Bằng `asyncio` Streams
- **Day 586** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Gói Tin Mạng Phòng Thủ Trên Tệp `.pcap` / Giao Diện Cục Bộ Với `Scapy`
### Unit: Lập Trình Phòng Thủ `OWASP Top 10`, Quản Lý Bí Mật & Giám Sát An Ninh (`SIEM` Mini) (5 ngày · chiến lược `component`)
- **Day 587** [concept · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ `OWASP` Trong Python — Phần 1/2: Chặn SQL Injection, Command Injection (`subprocess` List) & SSRF
- **Day 588** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ `OWASP` Trong Python — Phần 2/2: Rủi Ro `pickle`/`yaml.load`, Chặn `Path Traversal` & Xác Thực Tệp Tải Lên
- **Day 589** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Bí Mật An Toàn, Quét Rò Rỉ API Key & Kiểm Tra Lỗ Hổng Chuỗi Cung Ứng (`pip-audit`, `bandit`, SBOM)
- **Day 590** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bộ Phân Tích Nhật Ký An Ninh (`Mini-SIEM`): Phát Hiện Đăng Nhập Bất Thường & Cảnh Báo Ngưỡng Tự Động
- **Day 591** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiến Trúc Mạng Bền Vững & Checklist Bảo Mật Phòng Thủ Python

## Chương 40: Chương 40: IoT, Phần Cứng Nhúng & Robotics Thông Minh (`MicroPython`, `Raspberry Pi`, `ROS 2`, `LeRobot` VLA) (Day 592–603 · Độ khó 2/5)
> **Mục tiêu:** Đưa Python ra thế giới vật lý một cách an toàn tuyệt đối (điện áp thấp 3.3V/5V + trình giả lập không cần phần cứng đắt tiền), đến tận robot thông minh VLA 2025–2026.
### Unit: IoT Thực Hành An Toàn Với `MicroPython` (ESP32 / Giả Lập Wokwi), `MQTT` & `Raspberry Pi` (6 ngày · chiến lược `component`)
- **Day 592** [concept · 60p · 🖼️ `diagram_mermaid`]: An Toàn Điện Áp Thấp (3.3V/5V), Chống Ngắn Mạch & Lập Trình `MicroPython` ESP32 (Có Giả Lập `Wokwi`)
- **Day 593** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Bus `I2C` Trong `MicroPython`: Quét Địa Chỉ Thiết Bị, Đọc Cảm Biến Nhiệt-Ẩm & Màn Hình OLED
- **Day 594** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Tốc Độ Cao `SPI`, Đọc Tín Hiệu Tương Tự `ADC` & Bộ Lọc Nhiễu Trung Bình Trượt/Kalman 1D
- **Day 595** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Thức `MQTT` Cho Mạng IoT (`paho-mqtt` + Broker Cục Bộ): Topic, QoS 0/1/2, Retained & Last Will
- **Day 596** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Đội Thiết Bị IoT: Trạng Thái `Device Shadow`, Cập Nhật Từ Xa `OTA` Có Kiểm Tra Chữ Ký & Tiết Kiệm Pin `Deep Sleep`
- **Day 597** [concept · 60p · 🖼️ `diagram_mermaid`]: Thị Giác Máy Tính Biên (Edge AI) Trên `Raspberry Pi` / Webcam PC Với `OpenCV` & `ONNX Runtime`
### Unit: Robotics Hiện Đại: `ROS 2` (`rclpy`) & AI Điều Khiển Robot (`LeRobot` + VLA 2025–2026) (6 ngày · chiến lược `component`)
- **Day 598** [concept · 60p · 🖼️ `diagram_mermaid`]: `ROS 2` (`rclpy`) — Phần 1/3: Kiến Trúc DDS Phân Tán, `Node`, `Topic` Pub/Sub & Giả Lập Robot Không Cần Phần Cứng
- **Day 599** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `ROS 2` (`rclpy`) — Phần 2/3: `Service/Action`, Hệ Quy Chiếu `TF2` & Bộ Điều Khiển Vòng Kín PID
- **Day 600** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `ROS 2` (`rclpy`) — Phần 3/3: Cảm Biến Quét Tia `Lidar` 2D, Bản Đồ Lưới Chiếm Dụng & Lập Kế Hoạch `Nav2`
- **Day 601** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Robotics AI 2025–2026 Với `LeRobot` (Hugging Face) — Phần 1/2: Dữ Liệu Quỹ Đạo, Giả Lập `Gym/MuJoCo` & `ACT/Diffusion Policy`
- **Day 602** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `LeRobot` & `VLA` (Vision-Language-Action) — Phần 2/2: Kiến Trúc `SmolVLA`/`OpenVLA`, Ra Lệnh Ngôn Ngữ Tự Nhiên & Chốt An Toàn E-Stop
- **Day 603** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Từ Cảm Biến 3.3V Đến Robot Tự Hành ROS 2 & VLA

## Chương 41: Chương 41: Tự Viết Ngôn Ngữ Lập Trình & Compiler/VM Từ Con Số 0 + Python WebAssembly (`Pyodide` & `marimo`) (Day 604–614 · Độ khó 2/5)
> **Mục tiêu:** Đạt đẳng cấp sâu về khoa học máy tính khi tự xây trình biên dịch và máy ảo của riêng bạn, đồng thời chạy Python trực tiếp trên trình duyệt không cần server.
### Unit: Tự Xây Dựng Ngôn Ngữ Lập Trình, Trình Biên Dịch & Máy Ảo (`Stack VM`) Bằng Python (8 ngày · chiến lược `component`)
- **Day 604** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 1/7: Bộ Tách Từ (`Lexer / Tokenizer`) Có Theo Dõi Dòng-Cột & Báo Lỗi Đẹp
- **Day 605** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 2/7: Bộ Phân Tích Cú Pháp `Recursive Descent` & `Pratt Parser` Xử Lý Ưu Tiên Toán Tử
- **Day 606** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 3/7: Trình Thông Dịch `Tree-Walk Interpreter`, Môi Trường Biến (`Scope`) & `Closure`
- **Day 607** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 4/8: Bộ Kiểm Tra Kiểu Tĩnh (`Static Type Checker`) & Suy Luận Kiểu Cơ Bản
- **Day 608** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 5/8: Biểu Diễn Trung Gian (`IR`) & Tối Ưu Hóa (`Constant Folding`, Loại Mã Chết `DCE`)
- **Day 609** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 6/8: Thiết Kế Tập Lệnh `Bytecode` & Biên Dịch AST/IR Sang Mã Máy Ảo
- **Day 610** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 7/8: Máy Ảo Ngăn Xếp (`Stack VM`), Call Frame & Bộ Gom Rác `Mark-Sweep GC`
- **Day 611** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Trình Biên Dịch — Phần 8/8: Tạo Ngôn Ngữ Chuyên Biệt (`DSL`) Siêu Nhanh Với `Lark` (EBNF Grammar)
### Unit: Python Trên Trình Duyệt (`Pyodide` WebAssembly) & Reactive Notebook (`marimo`) (3 ngày · chiến lược `component`)
- **Day 612** [concept · 60p · 🖼️ `diagram_mermaid`]: WebAssembly Python (`Pyodide`): Chạy Mã Python + `NumPy` Trực Tiếp Trong Trình Duyệt & Giao Tiếp DOM JS
- **Day 613** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Notebook Phản Ứng Thế Hệ Mới `marimo`: Tệp `.py` Thuần Thân Thiện Git, Đồ Thị Phụ Thuộc & Xuất Web App WASM
- **Day 614** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Trình Biên Dịch, Máy Ảo & Hệ Sinh Thái WebAssembly Python

## Chương 42: Chương 42: Đồ Án Tổng Hợp Khóa 7 — `AutoFlowLang`: Ngôn Ngữ DSL Tự Động Hóa + Máy Ảo Sandbox + Bảng Điều Khiển `marimo` (8 Ngày) (Day 615–622 · Độ khó 2/5)
> **Mục tiêu:** Tự viết một ngôn ngữ kịch bản nhỏ chuyên để điều phối tự động hóa tệp/PDF/trình duyệt/IoT MQTT chạy trong máy ảo giới hạn tài nguyên an toàn.
### Unit: Đồ Án `AutoFlowLang` — Kết Hợp Compiler, Tự Động Hóa, Bảo Mật & Giao Diện Phản Ứng (8 ngày · chiến lược `component`)
- **Day 615** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 1/8: Thiết Kế Cú Pháp `AutoFlowLang` & Cài Đặt `Lexer` + `Parser` Báo Lỗi Rõ Ràng
- **Day 616** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 2/8: Kiểm Tra Kiểu Tĩnh & Biên Dịch Kịch Bản Sang Bytecode Nhỏ Gọn
- **Day 617** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 3/8: Máy Ảo `Sandbox VM` Có Giới Hạn Bước Chạy, Danh Sách Thư Mục Cho Phép & Chặn SSRF
- **Day 618** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 4/8: Tích Hợp Hành Động Văn Phòng (Excel `openpyxl`, PDF `PyMuPDF`, Giám Sát `watchdog`)
- **Day 619** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 5/8: Tích Hợp Hành Động Trình Duyệt (`Playwright` Cục Bộ) & Cảnh Báo `MQTT`/Log
- **Day 620** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 6/8: Bảng Điều Khiển Tương Tác `marimo` Chỉnh Sửa, Chạy Thử & Xem Cây AST/Bytecode
- **Day 621** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 7/8: Kiểm Định Bảo Mật Phòng Thủ (`bandit`/`pip-audit`) & Kiểm Thử Tải Liên Hoàn
- **Day 622** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 8/8: Đóng Gói CLI `autoflow`, Viết Tài Liệu Ngôn Ngữ & Tổng Kết Portfolio

## Chương 43: Chương 43: Kỹ Thuật Dữ Liệu Hiện Đại & Lakehouse (`Polars`, `DuckDB + Apache Iceberg`, `PySpark`, `Dagster`, `dbt`) (Day 623–635 · Độ khó 2/5)
> **Mục tiêu:** Xử lý dữ liệu hàng chục đến hàng trăm triệu dòng siêu tốc trên cả máy cá nhân lẫn cụm phân tán theo kiến trúc Lakehouse hiện đại 2025–2026.
### Unit: Phân Tích & Xử Lý Dữ Liệu Tốc Độ Cao (`Pandas 2.x`, `Polars` & `DuckDB`) (5 ngày · chiến lược `component`)
- **Day 623** [concept · 60p · 🖼️ `diagram_mermaid`]: `Pandas 2.x` Apache Arrow Backend: Giảm 70% RAM, Kiểu `Categorical` & Tránh Lỗi `SettingWithCopy`
- **Day 624** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Trực Quan Hóa Dữ Liệu Tương Tác Với `Plotly` & Ngữ Pháp Đồ Thị `Altair` (Xuất HTML Offline)
- **Day 625** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Polars` (Nhân Rust) — Phần 1/2: Biểu Thức Cột (`Expr`), `LazyFrame` & Bộ Tối Ưu Truy Vấn (`Predicate Pushdown`)
- **Day 626** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Polars` — Phần 2/2: Xử Lý Dữ Liệu Lớn Hơn RAM (`Streaming Engine`), `Window Functions` & Tích Hợp `Arrow` Zero-Copy
- **Day 627** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `DuckDB` — Động Cơ OLAP Nhúng Siêu Tốc: Truy Vấn SQL Trực Tiếp Trên Thư Mục `Parquet`/`JSON` Nhiều GB
### Unit: Kiến Trúc Lakehouse (`Apache Iceberg`), Cụm Phân Tán `PySpark`, Điều Phối `Dagster` & `dbt` (8 ngày · chiến lược `component`)
- **Day 628** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Lakehouse` 2025–2026 Với `Apache Iceberg` — Phần 1/2: Metadata Tree, Giao Dịch ACID & Ghi Dữ Liệu (`PyIceberg`)
- **Day 629** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Apache Iceberg` — Phần 2/2: `Schema Evolution`, `Hidden Partitioning`, `Time-Travel` & Nén Tệp Nhỏ Compaction
- **Day 630** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `PySpark` Xử Lý Phân Tán — Phần 1/2: Kiến Trúc Driver/Executor, `Catalyst Optimizer` & Biến Đổi DataFrame
- **Day 631** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `PySpark` — Phần 2/2: Tối Ưu `Shuffle`, `Broadcast Join`, `AQE` & Kỹ Thuật Salting Chống Data Skew
- **Day 632** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Luồng Dữ Liệu Hiện Đại Với `Dagster` (So Sánh `Airflow`): `Software-Defined Assets`, Backfill & Tự Thử Lại
- **Day 633** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Hóa Kho Dữ Liệu (`Star Schema` / `Medallion`) Với `dbt-duckdb` & Kiểm Định Chất Lượng `Pandera`
- **Day 634** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Dữ Liệu Thời Gian Thực (`Streaming ETL` & `CDC` — Change Data Capture) Đẩy Thẳng Vào `DuckDB`/`Iceberg`
- **Day 635** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Chọn Đúng Kiến Trúc Dữ Liệu (`Polars`/`DuckDB` vs `Iceberg` vs `PySpark`)

## Chương 44: Chương 44: Tài Chính Định Lượng (`Quant`) & Giao Dịch Thuật Toán (Backtest, Quản Trị Rủi Ro & Phái Sinh) (Day 636–644 · Độ khó 2/5)
> **Mục tiêu:** Áp dụng thống kê, tối ưu hóa và mô phỏng chặt chẽ vào dữ liệu thị trường tài chính — nhấn mạnh khoa học quản trị rủi ro và kiểm chứng không thiên lệch.
### Unit: Dữ Liệu Thị Trường, Phân Tích Chuỗi Thời Gian & Kiểm Thử Ngược (`Backtest`) Chống Thiên Lệch (4 ngày · chiến lược `component`)
- **Day 636** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Dữ Liệu Thị Trường (`yfinance/CCXT`), Chuẩn Hóa OHLCV & Phát Hiện 3 Cạm Bẫy: `Look-Ahead`, `Survivorship` & Overfitting
- **Day 637** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thống Kê Chuỗi Thời Gian Tài Chính: Lợi Suất Log, Biến Động (`Volatility`), Kiểm Định Dừng (`ADF`) & Đồng Liên Kết (`Cointegration`)
- **Day 638** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Chiến Lược Vector Hóa Bằng `Polars/NumPy`: Bám Xu Hướng, Đảo Chiều (`Mean-Reversion`) & `Pairs Trading`
- **Day 639** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Backtest Theo Sự Kiện Chính Xác (`Backtrader` / Engine Tự Viết): Phí Giao Dịch, Trượt Giá (`Slippage`) & `Walk-Forward Validation`
### Unit: Quản Trị Rủi Ro Danh Mục, Định Giá Phái Sinh (`QuantLib`) & Giả Lập `Paper-Trading` (5 ngày · chiến lược `component`)
- **Day 640** [concept · 60p · 🖼️ `diagram_mermaid`]: Đo Lường Hiệu Quả & Tối Ưu Danh Mục: `Sharpe/Sortino`, `Max Drawdown`, `Markowitz Efficient Frontier` & `Risk Parity`
- **Day 641** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Rủi Ro Nâng Cao: `VaR` / `CVaR`, Công Thức `Kelly` Phân Đoạn & Mô Phỏng `Monte Carlo` Chịu Áp Lực
- **Day 642** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Định Giá Quyền Chọn & Phái Sinh: Mô Hình `Black-Scholes`, Các Hệ Số Hy Lạp (`Delta/Gamma/Vega`) & `QuantLib-Python`
- **Day 643** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống `Paper-Trading` Giả Lập 100%: Máy Trạng Thái Lệnh, Cầu Dao Cắt Lỗ (`Circuit Breaker`) & Kiểm Toán Nhật Ký
- **Day 644** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Khoa Học Tài Chính Định Lượng & 12 Sai Lầm Gây Mất Vốn Trong Mô Hình Hóa

## Chương 45: Chương 45: Bản Đồ Số `GIS`, Khoa Học Tính Toán (`SciPy`/`SymPy`), Tin Sinh Học & Máy Tính Lượng Tử (`Qiskit`/`PennyLane`) (Day 645–654 · Độ khó 2/5)
> **Mục tiêu:** Khám phá sức mạnh vượt biên giới của Python trong không gian địa lý, toán học kỹ thuật, sinh học phân tử và lập trình mạch lượng tử.
### Unit: Hệ Thống Thông Tin Địa Lý (`GIS`) & Tính Toán Khoa Học/Đồ Thị (5 ngày · chiến lược `component`)
- **Day 645** [concept · 60p · 🖼️ `diagram_mermaid`]: Bản Đồ Vector Với `GeoPandas` & `Shapely`: Hệ Quy Chiếu `CRS` (WGS84 vs UTM), Buffer & `Spatial Join`
- **Day 646** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ảnh Vệ Tinh `Rasterio` (Tính Chỉ Số Thực Vật `NDVI` / Độ Cao `DEM`) & Bản Đồ Web Tương Tác `Folium`
- **Day 647** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tính Toán Khoa Học Với `SciPy`: Tối Ưu Hóa Phi Tuyến, Giải Hệ Phương Trình Vi Phân (`ODE`) & Biến Đổi Tín Hiệu
- **Day 648** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đại Số Ký Hiệu Với `SymPy`: Đạo Hàm, Tích Phân Giải Tích, Đại Số Tuyến Tính & Tự Sinh Mã `NumPy`/`C` (`lambdify`)
- **Day 649** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Khoa Học Mạng Lưới Với `NetworkX`: `PageRank`, Phát Hiện Cộng Đồng (`Louvain`) & Tối Ưu Định Tuyến Vận Tải
### Unit: Tin Sinh Học (`Biopython`) & Lập Trình Máy Tính Lượng Tử (`Qiskit` / `PennyLane`) (5 ngày · chiến lược `component`)
- **Day 650** [concept · 60p · 🖼️ `diagram_mermaid`]: Tin Sinh Học Với `Biopython`: Xử Lý Chuỗi `DNA/RNA/Protein` (FASTA), Phiên Mã Dịch Mã & So Khớp Trình Tự (`Alignment`)
- **Day 651** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Lượng Tử (`Qiskit`) — Phần 1/3: `Qubit`, Chồng Chập `Hadamard`, Vướng Víu `CNOT`/Bell & Mô Phỏng Aer
- **Day 652** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Lượng Tử (`Qiskit`) — Phần 2/3: Thuật Toán Tìm Kiếm `Grover` $O(\sqrt{N})$ & Khuếch Đại Biên Độ
- **Day 653** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Lượng Tử (`Qiskit` / `PennyLane`) — Phần 3/3: Biến Đổi Fourier Lượng Tử (`QFT`) & Mạch Biến Phân `VQE`/QML
- **Day 654** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Hệ Sinh Thái Python Khoa Học (GIS — SciPy/SymPy — Bio — Quantum)

## Chương 46: Chương 46: Siêu Đồ Án Tổng Hợp Toàn Học Viện (25 Ngày) — `OmniPy Platform`: Kết Nối Tinh Hoa Cả 8 Khóa Học (Day 655–679 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng một hệ thống phần mềm hoàn chỉnh tầm cỡ kỹ sư trưởng kết hợp: Thư viện Rust/PyO3 (K1) + Mini-LLM & RAG/MCP (K2) + FastAPI/Docker/Redis (K3) + Desktop Media & Streaming (K4) + Mini-Game Ôn Tập (K5) + Xác Thực Mật Mã & Merkle Proof (K6) + Tự Động Hóa DSL & Phòng Thủ OWASP (K7) + Lakehouse DuckDB/Iceberg & Phân Tích (K8).
### Unit: Tuần 1 (Ngày 1–6): Kiến Trúc Monorepo, Thư Viện Lõi Tốc Độ Cao (`PyO3` Rust) & Kho `Lakehouse` (`DuckDB + Iceberg`) (6 ngày · chiến lược `component`)
- **Day 655** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 1/25: Bản Thiết Kế Kiến Trúc Toàn Hệ Thống `OmniPy`, Sơ Đồ Dịch Vụ & Khởi Tạo `uv` Monorepo
- **Day 656** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 2/25: Thư Viện Lõi `omnipy_fastidx` Bằng Rust (`PyO3` + `maturin`) Tìm Kiếm Toàn Văn & BM25 (Khóa 1)
- **Day 657** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 3/25: Tầng Dữ Liệu `Lakehouse` (`Polars` + `DuckDB` + `Apache Iceberg`) Lưu Nhật Ký Học & Media (Khóa 8)
- **Day 658** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 4/25: Xác Thực Toàn Vẹn Gói Tri Thức Bằng Chữ Ký `Ed25519` & Cây `Merkle Proof` (Khóa 6)
- **Day 659** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 5/25: Tự Động Hóa Chuẩn Hóa Dữ Liệu Với `Dagster` Assets & Kiểm Định `Pandera` (Khóa 8)
- **Day 660** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 6/25: Kiểm Thử Tích Hợp Tầng Lõi (Tuần 1) & Tối Ưu Bộ Nhớ
### Unit: Tuần 2 (Ngày 7–13): Trợ Lý AI Cục Bộ (`Mini-LLM` GGUF + Hybrid RAG + `MCP`), Phụ Đề `Whisper` & Máy Chủ Streaming (7 ngày · chiến lược `component`)
- **Day 661** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 7/25: Tích Hợp Mô Hình Ngôn Ngữ Lượng Tử Hóa (`GGUF`/`llama.cpp` Hoặc `vLLM`) Phục Vụ Streaming (Khóa 2)
- **Day 662** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 8/25: Động Cơ `Hybrid RAG` Kết Hợp `omnipy_fastidx` (BM25 Rust) + Vector Embedding + Reranker (Khóa 2)
- **Day 663** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 9/25: Máy Chủ Công Cụ `MCP` (Model Context Protocol) Cho Trợ Lý AI Tra Cứu Kho & Điều Khiển App (Khóa 2)
- **Day 664** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 10/25: Trích Xuất Âm Thanh `FFmpeg` + Tạo Phụ Đề Tự Động `faster-whisper` & Đánh Chỉ Mục Tìm Kiếm Phim (Khóa 4)
- **Day 665** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 11/25: Máy Chủ Phát Phim/Nhạc Thích Ứng `HLS ABR` + Hỗ Trợ `HTTP 206 Range` Tua Tức Thì (Khóa 4)
- **Day 666** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 12/25: Đồng Bộ Xem Chung (`Watch-Party`) Qua WebSocket & Gọi Thoại Nhóm `WebRTC` (`aiortc`) (Khóa 3+4)
- **Day 667** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 13/25: Kiểm Thử Tích Hợp AI + Media (Tuần 2) & Đánh Giá Trả Lời RAG + Chất Lượng Phát
### Unit: Tuần 3 (Ngày 14–19): Backend Phân Tán (`FastAPI`+`Redis`+`Docker`), App Desktop `PySide6`, Mini-Game Ôn Tập & Tự Động Hóa (6 ngày · chiến lược `component`)
- **Day 668** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 14/25: Cổng API `FastAPI` Hoàn Chỉnh: Xác Thực `JWT`/`Argon2id` + Tùy Chọn Đăng Nhập Ví `SIWE` (Khóa 3+6)
- **Day 669** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 15/25: Hàng Đợi Tác Vụ Nền (`Celery`/Redis Hoặc `Dramatiq`) Chuyển Mã Video & Đánh Chỉ Mục Tự Động (Khóa 3)
- **Day 670** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 16/25: Ứng Dụng Desktop `PySide6` (Qt6): Phát Nhạc/Phim `libmpv` + Bảng Hỏi Đáp AI + Biểu Đồ Học (Khóa 4)
- **Day 671** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 17/25: Mini-Game Ôn Tập Kiến Thức 2D (`Pygame-CE`) Sinh Câu Hỏi Tự Động Từ Kho Tri Thức (Khóa 5)
- **Day 672** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 18/25: Tích Hợp Kịch Bản Tự Động Hóa (`AutoFlowLang` / `Playwright`) & Báo Cáo Excel/PDF Định Kỳ (Khóa 7)
- **Day 673** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 19/25: Bảng Phân Tích Chuyên Sâu Bằng `marimo` + Biểu Đồ `Plotly`/Bản Đồ `Folium` Từ Kho `DuckDB` (Khóa 7+8)
### Unit: Tuần 4 (Ngày 20–25): Kiểm Toán Bảo Mật Phòng Thủ, Tối Ưu Hiệu Năng, Đóng Gói `Docker`/Executable & Phát Hành Portfolio (6 ngày · chiến lược `component`)
- **Day 674** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 20/25: Quan Sát Toàn Hệ Thống (`OpenTelemetry`, Log Cấu Trúc JSON & Bảng Đo Chỉ Số `Prometheus`)
- **Day 675** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 21/25: Kiểm Toán Bảo Mật Phòng Thủ Toàn Diện (`OWASP`, `bandit`, `pip-audit`, Chống SSRF/Path Traversal)
- **Day 676** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 22/25: Kiểm Thử Chịu Tải (`Locust`) & Diễn Tập Lỗi (`Chaos`: Ngắt Redis/Worker Đột Ngột)
- **Day 677** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 23/25: Đóng Gói Đa Tầng `Docker Compose` Cho Backend & `PyInstaller`/`Nuitka` Cho App Desktop
- **Day 678** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 24/25: Kiểm Thử Toàn Luồng E2E Tự Động (`Playwright` + `pytest`) Trên Môi Trường Sạch
- **Day 679** [capstone · 60p · 🖼️ `diagram_mermaid`]: Siêu Đồ Án Ngày 25/25: Tổng Kết Kiến Trúc, Viết Hồ Sơ Portfolio Kỹ Sư Toàn Năng & Định Hướng Chuyên Sâu Tiếp Theo

## Chương 47: Chương 47: Agentic Frameworks, Tối Ưu Prompt Toán Học & Giao Thức MCP Thực Chiến 2026 (Day 680–699 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ kỹ nghệ xây dựng tác tử AI chuẩn sản xuất 2026: kiểm tra kiểu tĩnh với PydanticAI, biên dịch prompt tự động bằng DSPy, triển khai máy chủ/trình khách FastMCP đa kênh và giám sát chi phí/độ trễ theo chuẩn OpenTelemetry GenAI.
### Unit: Tác Tử Kiểu Tĩnh Chuẩn Sản Xuất Với `PydanticAI` (5 ngày · chiến lược `component`)
- **Day 680** [concept · 60p · 🖼️ `diagram_mermaid`]: `PydanticAI` Cốt Lõi: `Agent[DepsT, OutputT]`, `RunContext` & Dependency Injection Kiểu Tĩnh
- **Day 681** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `PydanticAI` Streaming Structured Outputs, Partial Validation & Cơ Chế Tự Sửa `ModelRetry`
- **Day 682** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Công Cụ Động Trong `PydanticAI`: Dynamic System Prompts, `prepare` Tool Hooks & Phê Duyệt Hành Động
- **Day 683** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đồ Thị Trạng Thái Kiểu Tĩnh Với `pydantic-graph`: `BaseNode`, Liên Kết Cạnh & Lưu Vết Phiên
- **Day 684** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tác Tử Tất Định Với `TestModel`, `FunctionModel` & Bộ Đánh Giá `pydantic-evals`
### Unit: Biên Dịch & Tối Ưu Hóa Prompt Toán Học Với `DSPy` (5 ngày · chiến lược `component`)
- **Day 685** [concept · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Khai Báo `DSPy`: `Signature`, `InputField`/`OutputField`, Predict & ChainOfThought
- **Day 686** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ràng Buộc Đầu Ra Trong `DSPy`: `TypedPredictor` & Cơ Chế Tự Quay Lui Kiểm Tra Điều Kiện
- **Day 687** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trình Biên Dịch `BootstrapFewShot` & Tìm Kiếm Ngẫu Nhiên Tự Chọn Bộ Ví Dụ Mẫu Tối Ưu
- **Day 688** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Hóa Đa Tầng Với `MIPROv2`: Kết Hợp Đề Xuất Chỉ Thị & Lựa Chọn Ví Dụ Bằng Bayesian Optimization
- **Day 689** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Giữa Chương: Đối Chiếu `PydanticAI` Type-Safe Agents & Biên Dịch `DSPy`
### Unit: Giao Thức `MCP` Chuẩn Công Nghiệp Với Python `mcp` SDK (`FastMCP` 2026) (5 ngày · chiến lược `component`)
- **Day 690** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `FastMCP` Lifespan, Typed Context & Giao Vận `stdio` JSON-RPC 2.0 Chuẩn Xác
- **Day 691** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Vận `Streamable HTTP` Trong Python `mcp` SDK, Phục Hồi Phiên & Xác Thực Bearer/OAuth 2.1
- **Day 692** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tương Tác Hai Chiều Trong MCP: `Sampling`, Workspace `Roots`, `Elicitation` & Báo Tiến Độ
- **Day 693** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng `MCP Host Client` Đa Máy Chủ Với `AsyncExitStack`, Phân Vùng Tên Công Cụ & Chính Sách Quyền
- **Day 694** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ Giao Thức MCP: Chống Giả Mạo Mô Tả Công Cụ (`Tool Poisoning`), Ràng Buộc Schema & Fuzz Test
### Unit: Chuẩn Giám Sát `OpenTelemetry GenAI` & Kiểm Soát Chi Phí / Độ Trễ Thực Chiến (5 ngày · chiến lược `component`)
- **Day 695** [concept · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `OpenTelemetry GenAI` Semantic Conventions (`gen_ai.*` Attributes, Spans & Metrics)
- **Day 696** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ẩn Danh Hóa Thông Tin Nhạy Cảm (`PII Redaction` SpanProcessor) & Xuất Luồng OTLP
- **Day 697** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bộ Điều Tiết Ngân Sách AI Thời Gian Thực: Sổ Cái Token Theo Tổ Chức, Hạn Ngạch Cứng & Cầu Dao Ngắt
- **Day 698** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Trị Độ Trễ Chuẩn SLA: Timeout Theo Từng Pha, `Hedged Requests` & Hạ Bậc Mô Hình Tự Động
- **Day 699** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiến Trúc Tác Tử Doanh Nghiệp (`PydanticAI` + `DSPy` + `FastMCP` + `OTel`)

## Chương 48: Chương 48: Quy Trình Bền Vững & Hệ Thống Phân Tán Chịu Lỗi Với `Temporal.io` Python SDK (Day 700–718 · Độ khó 2/5)
> **Mục tiêu:** Xóa bỏ hoàn toàn nỗi ám ảnh mất trạng thái giữa chừng khi mạng đứt hoặc tiến trình sập bằng mô hình thực thi bền vững (Durable Execution) của Temporal.io trên Python.
### Unit: Mô Hình Thực Thi Bền Vững, Luật Tất Định Workflow & Thiết Kế Activity An Toàn (5 ngày · chiến lược `component`)
- **Day 700** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Temporal.io`: Event History, Task Queues & Cơ Chế Worker Long-Polling
- **Day 701** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Luật Tất Định Trong `@workflow.defn`: Sandbox Cô Lập, `workflow.now()`, `workflow.uuid4()` & Import An Toàn
- **Day 702** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `@activity.defn` (Async/Thread/Multiprocess), Khóa Bất Biến & `Pydantic` DataConverter
- **Day 703** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ma Trận 4 Loại Timeout (`StartToClose`, `ScheduleToClose`, `ScheduleToStart`, `Heartbeat`) & RetryPolicy
- **Day 704** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tác Vụ Nặng Dài Hạn Với `activity.heartbeat()` & Tiếp Tục Từ Điểm Dừng (`heartbeat_details`)
### Unit: Tương Tác Trạng Thái Sống (`Signals`, `Queries`, `Updates`) & Giao Dịch Bù Trừ `Saga` (5 ngày · chiến lược `component`)
- **Day 705** [concept · 60p · 🖼️ `diagram_mermaid`]: Nhận Sự Kiện Ngoài Với `@workflow.signal` & Chờ Có Hạn Giờ `workflow.wait_condition`
- **Day 706** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đọc Trạng Thái `@workflow.query` & Cập Nhật Đồng Bộ Có Kiểm Tra `@workflow.update` (`validator`)
- **Day 707** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Giao Dịch Phân Tán `Saga` Bằng Temporal: Ngăn Xếp Hoàn Tác Ngược Thứ Tự Chịu Lỗi
- **Day 708** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quy Trình Phê Duyệt Đa Cấp & Leo Thang Tự Động Bằng `Durable Timers` (`workflow.sleep`)
- **Day 709** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Giữa Chương: Luật Tất Định, Timeout 4 Tầng, `Update` & Mẫu Bù Trừ `Saga`
### Unit: Mở Rộng Quy Mô Lớn: `Child Workflows`, `Continue-As-New`, Lịch Chạy & Mã Hóa Đầu-Cuối (4 ngày · chiến lược `component`)
- **Day 710** [concept · 60p · 🖼️ `diagram_mermaid`]: Phân Rã Quy Trình Lớn Với `execute_child_workflow`, `ParentClosePolicy` & Chia Nhánh Song Song
- **Day 711** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Thực Thể Sống Dài Hạn & Tránh Tràn Lịch Sử Với `workflow.continue_as_new`
- **Day 712** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Lịch Doanh Nghiệp Với `Temporal Schedules` (Overlap Policy, Backfill) & `Search Attributes`
- **Day 713** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mã Hóa Đầu-Cuối Dữ Liệu Workflow Với Custom `PayloadCodec` (`AES-256-GCM` & Xoay Khóa)
### Unit: Tiến Hóa Phiên Bản Không Gián Đoạn, Kiểm Thử Tua Thời Gian & Vận Hành Sản Xuất (5 ngày · chiến lược `component`)
- **Day 714** [concept · 60p · 🖼️ `diagram_mermaid`]: Nâng Cấp Quy Trình Đang Chạy: `workflow.patched`, `deprecate_patch` & Worker Versioning
- **Day 715** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tự Động Với `WorkflowEnvironment.start_time_skipping()` & `Replayer` Lịch Sử JSON
- **Day 716** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tinh Chỉnh Worker Chuẩn Sản Xuất: `Sticky Execution`, Giới Hạn Khe Thực Thi, `OpenTelemetry` & Deadlock
- **Day 717** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Liên Kết Quy Trình Xuyên Ranh Giới Hệ Thống Với `Temporal Nexus` & Hợp Đồng Dịch Vụ Bền Vững
- **Day 718** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiến Trúc & Vận Hành Hệ Thống `Temporal.io` Chịu Lỗi Toàn Diện

## Chương 49: Chương 49: Giao Diện Web & AI/Data Dashboard Thuần Python Thế Hệ Mới (Day 719–736 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng các hệ thống giao diện quản trị dữ liệu, bàn làm việc AI đa phương thức và ứng dụng nội bộ tốc độ cao viết hoàn toàn bằng Python với kiến trúc trạng thái chuẩn sản xuất.
### Unit: Kiến Trúc `Streamlit` Chuẩn Sản Xuất: Fragment Cô Lập, Đa Trang RBAC & Kiểm Thử `AppTest` (4 ngày · chiến lược `component`)
- **Day 719** [concept · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Thực Thi Của `Streamlit` & Cô Lập Vùng Cập Nhật Tức Thì Với `@st.fragment(run_every=...)`
- **Day 720** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Đa Trang `st.navigation` / `st.Page`, Phân Quyền Vai Trò & Custom `st.connection`
- **Day 721** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bàn Làm Việc Dữ Liệu Với `st.data_editor` (Kiểm Định Thay Đổi), `st.write_stream` & PyArrow
- **Day 722** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Giao Diện Không Cần Trình Duyệt Với `streamlit.testing.v1.AppTest` Trong `pytest`
### Unit: Ứng Dụng AI Đa Phương Thức & Điều Tiết Hàng Đợi Chịu Tải Với `Gradio` (4 ngày · chiến lược `component`)
- **Day 723** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `gr.Blocks` Chuyên Sâu: Đồ Thị Sự Kiện Đa Nhánh, `gr.State` Cô Lập Phiên & `@gr.render`
- **Day 724** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Streaming Đa Phương Thức Trong `Gradio`: Generator Văn Bản/Âm Thanh Tức Thì & Hủy Tác Vụ `cancels`
- **Day 725** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Tiết Hàng Đợi `app.queue(default_concurrency_limit=...)`, Nhúng `mount_gradio_app` & `gradio_client`
- **Day 726** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Giữa Chương: Kiến Trúc `Streamlit` Fragments & Hàng Đợi Đa Luồng `Gradio`
### Unit: Điều Khiển Thời Gian Thực & Telemetry Phần Cứng / IoT Với `NiceGUI` AsyncIO (4 ngày · chiến lược `component`)
- **Day 727** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `NiceGUI` Chuyên Sâu: Phân Tầng `app.storage`, `@ui.refreshable` & Cô Lập Phiên Theo Client
- **Day 728** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảng Tốc Độ Cao `ui.aggrid` & Biểu Đồ `ui.echart` Đẩy Dữ Liệu Trực Tiếp Qua `asyncio` Không Giật
- **Day 729** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Buồng Lái Giám Sát Thiết Bị & IoT Thời Gian Thực Với `NiceGUI` (Mô Phỏng An Toàn Điện Áp Thấp 3.3V)
- **Day 730** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chạy Tác Vụ Nặng Với `run.cpu_bound`/`io_bound`, Chế Độ Cửa Sổ Native & Kiểm Thử `nicegui.testing.User`
### Unit: Quản Trị State Phức Tạp Trong `Reflex` & Kiến Trúc Hypermedia `FastHTML` + `HTMX` (6 ngày · chiến lược `component`)
- **Day 731** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc State Lớn Trong `Reflex`: Chia Nhỏ `Substate`, `@rx.var(cache=True)` & `@rx.event(background=True)`
- **Day 732** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bọc Component React Chuyên Dụng Trong `Reflex` (`rx.Component`) & Bảo Vệ Tuyến Đường Phía Backend
- **Day 733** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Hypermedia Chuẩn Sản Xuất Với `FastHTML`: Cây Thẻ `FT`, Đa Vùng `hx-swap-oob` & Luồng `SSE`
- **Day 734** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mẫu UX Bền Vững Với `FastHTML` + `HTMX`: Đồng Bộ URL (`hx-push-url`), Kiểm Tra Form Tại Chỗ & Chống CSRF
- **Day 735** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đo Đạc RAM/Độ Trễ & Ma Trận Kiến Trúc 5 Framework Web UI Thuần Python Cho Doanh Nghiệp
- **Day 736** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Làm Chủ Toàn Diện Giao Diện Dữ Liệu, AI & Quản Trị Thuần Python

## Chương 50: Chương 50: Kỹ Thuật Sổ Cái FinTech, Đối Soát Thanh Toán & Xuất Báo Cáo Doanh Nghiệp In Ấn (Day 737–755 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng lõi tài chính kế toán chính xác từng xu không bao giờ lệch số dư, giải mã chuẩn thanh toán VietQR EMVCo, đối soát tự động 3 chiều, xuất báo cáo Excel/PDF ký số mật mã và hoàn thành Capstone FinOps tự hành.
### Unit: Sổ Cái Kế Toán Kép Bất Biến (`Double-Entry Ledger`) Chuẩn TT200 / IFRS 2025–2026 (4 ngày · chiến lược `component`)
- **Day 737** [concept · 60p · 🖼️ `diagram_mermaid`]: Số Học Tiền Tệ Đa Ngoại Tệ (`ISO 4217`): Làm Tròn `ROUND_HALF_EVEN` & Chia Xu Lẻ Không Mất Tổng
- **Day 738** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Sổ Cái Kế Toán Kép Bất Biến (`Append-Only Ledger`): Bút Toán Nợ/Có & Đảo Bút Toán `Reversal`
- **Day 739** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tạm Giữ Số Dư (`Pending Hold -> Capture/Void`) & Chống Nghẽn Khóa Tài Khoản Nóng (`Sub-Ledger`)
- **Day 740** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuỗi Băm Kiểm Toán Sổ Cái (`Ledger Hash-Chain`), Khóa Sổ Kỳ Kế Toán & Kiểm Thử Bất Biến `Hypothesis`
### Unit: Chuẩn Mã `VietQR` EMVCo, Cổng Webhook Thanh Toán Bất Biến & Đối Soát 3 Chiều (5 ngày · chiến lược `component`)
- **Day 741** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Mã & Tạo Chuỗi `VietQR` (`EMVCo` TLV): Định Danh `NAPAS 247` & Kiểm Định `CRC-16/CCITT-FALSE`
- **Day 742** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cổng Nhận Webhook Thanh Toán Chịu Lỗi: Khóa `Idempotency`, Máy Trạng Thái Đơn & Sự Kiện Đến Ngược Thứ Tự
- **Day 743** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Đối Soát Tự Động 3 Chiều (`Đơn Hàng ↔ Cổng Thanh Toán ↔ Sao Kê Ngân Hàng`) & Xử Lý Lệch T+1
- **Day 744** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Tính Biểu Phí Bậc Thang, Thuế GTGT & Sinh Dữ Liệu Hóa Đơn Điện Tử XML (Nghị Định 70/2025/NĐ-CP)
- **Day 745** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Giữa Chương: Sổ Cái Kép TT200/IFRS 2025–2026, `VietQR` EMVCo & Đối Soát 3 Chiều
### Unit: Xuất Sổ Tài Chính Excel Lớn, Dàn Trang PDF Vector Sắc Nét & Chữ Ký Số Mật Mã `pyHanko` (5 ngày · chiến lược `component`)
- **Day 746** [concept · 60p · 🖼️ `diagram_mermaid`]: Xuất Báo Cáo Tài Chính & Sổ Cái Lớn Ra Excel Với `XlsxWriter` (`constant_memory`), Named Styles & Khóa Ô
- **Day 747** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biểu Đồ Cầu Thang Dòng Tiền (`Waterfall`), Bảng Chéo & Kiểm Toán Sai Khác Công Thức Sổ Excel (`OpenPyXL`)
- **Day 748** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Dàn Trang Sao Kê & Báo Cáo Quản Trị Chuẩn In Ấn Với `WeasyPrint` (CSS `@page`, Ngắt Bảng & Vector SVG)
- **Day 749** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Hàng Loạt Chứng Từ Tốc Độ Cao Với `ReportLab Platypus` (`Flowables`, Bảng Đa Trang & Lưu Trữ `PDF/A`)
- **Day 750** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Ký Số Mật Mã Tài Liệu PDF Chuẩn `PAdES` Với `pyHanko`: Chứng Thư `X.509`, Dấu Thời Gian & Đa Chữ Ký
### Unit: Capstone Khóa 9 (5 Ngày): Nền Tảng Sổ Cái, Đối Soát Bền Vững & Trợ Lý Kiểm Toán Tự Hành `AegisFinOps` (5 ngày · chiến lược `component`)
- **Day 751** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 1/5: Nhân Sổ Cái Kép Bất Biến `AegisFinOps`, Tạo Mã `VietQR` & Cổng Webhook Bất Biến
- **Day 752** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 2/5: Điều Phối Đối Soát Cuối Ngày T+1 & Quy Trình Hoàn Tiền `Saga` Bằng `Temporal.io`
- **Day 753** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 3/5: Trợ Lý Kiểm Toán `PydanticAI` + Prompt Biên Dịch `DSPy` Qua `FastMCP` & `OTel GenAI`
- **Day 754** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 4/5: Buồng Lái Điều Hành (`NiceGUI` / `FastHTML`) + Xuất Sổ Excel & Sao Kê PDF Ký Số `pyHanko`
- **Day 755** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 9 — Ngày 5/5: Kiểm Thử Fuzzing Bất Biến Tài Chính, Replay Lịch Sử `Temporal` & Đóng Gói `AegisFinOps`
