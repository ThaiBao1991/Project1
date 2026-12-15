# Giáo trình: Khóa 1: CS0 Từ Số 0 + Python 3.14/3.15 Lõi, DSA, OOP, Internals & Tự Tạo Thư Viện C/Rust

- **Lĩnh vực:** Python Core, Software Engineering & Native Libraries
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 6 Chương · 120 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Hiểu bản chất máy tính, UTF-8, Terminal, Git, mạng TCP/HTTP và viết Python 3.14/3.15 chuẩn mực
- Làm chủ cấu trúc dữ liệu, giải thuật, OOP, kiểm tra kiểu tĩnh mypy/pyright và kiểm thử pytest/Hypothesis
- Hiểu CPython bytecode, bộ nhớ, Free-Threaded No-GIL, Subinterpreters và Structured Concurrency AsyncIO
- Tự thiết kế, tăng tốc bằng C/C++/Rust (PyO3) và đóng gói phát hành thư viện Python chuẩn PyPI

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
