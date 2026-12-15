# Giáo trình: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày

- **Lĩnh vực:** In-Browser AI/WebLLM, Agentic AI/RAG/MCP, WebAssembly (Rust/C++/SIMD), Cryptography/Web3/ZK & 25-Day Full-Spectrum Mega Capstone
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 5 Chương · 70 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Tích hợp suy luận AI chạy trực tiếp trên trình duyệt (WebLLM, Whisper, Embeddings, MediaPipe) không rò rỉ VRAM và hoạt động 100% ngoại tuyến.
- Xây dựng hệ thống AI doanh nghiệp bằng TypeScript với Vercel AI SDK, Hybrid RRF RAG, đồ thị tác tử LangGraph.js, cặp MCP Server/Client và bộ kiểm định AI Evals.
- Biên dịch và đóng gói các nhân tính toán Rust và C/C++ sang WebAssembly SIMD chia sẻ bộ nhớ Zero-Copy với JavaScript.
- Ứng dụng mật mã học cây Merkle, chữ ký số, kiểm toán hợp đồng thông minh trên nút cục bộ, bằng chứng ZK-SNARK và hoàn thành Đại Đồ Án 25 ngày `OmniStudio JS`.

## Chương 1: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` (Day 1–12 · Độ khó 2/5)
> **Mục tiêu:** Biến thiết bị của người dùng thành trạm suy luận AI riêng tư, hoạt động ngoại tuyến hoàn toàn với 0 đồng chi phí máy chủ đám mây.
### Unit: Quản lý bộ nhớ Tensor, Tăng tốc ONNX Runtime Web, Lưu đệm trọng số OPFS, Nhúng ngữ nghĩa & Gỡ băng giọng nói Whisper bằng Transformers.js v3 (6 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Nền Tảng Học Máy Trên Trình Duyệt Với `TensorFlow.js`: Toán Học Tensor, Backend Tăng Tốc & Quản Lý Bộ Nhớ Bằng `tf.tidy()`
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Suy Luận Lượng Tử Hóa Tốc Độ Cao Trên Trình Duyệt Với `ONNX Runtime Web` (`WASM SIMD` & Tăng Tốc Đồ Họa `WebGPU`)
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Tải Phân Mảnh & Lưu Đệm Trọng Số Mô Hình Hàng Trăm MB Vào `OPFS` Có Kiểm Tra Toàn Vẹn Mã Băm
- **Day 4** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Transformers.js v3` (Phần 1): Sinh Vector Nhúng Đa Ngôn Ngữ & Xây Dựng Tìm Kiếm Ngữ Nghĩa Tiếng Việt Ngoại Tuyến
- **Day 5** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Transformers.js v3` (Phần 2): Gỡ Băng Giọng Nói Tiếng Việt Thời Gian Thực Với `Whisper WebGPU` & Bộ Cắt Khoảng Lặng `VAD`
- **Day 6** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Transformers.js v3` (Phần 3): Thị Giác Máy Tính Cục Bộ — Tách Nền Ảnh Sắc Nét, Mô Tả Ảnh Tự Động & Nhận Diện Tài Liệu
### Unit: Chạy LLM cục bộ với WebLLM (MLC WebGPU), Đầu ra JSON có cấu trúc, Thị giác 60fps với MediaPipe & Gỡ bẫy mất ngữ cảnh GPU (6 ngày · chiến lược `component`)
- **Day 7** [concept · 60p · 🖼️ `diagram_mermaid`]: Chạy Mô Hình Ngôn Ngữ Lớn Cục Bộ Với `WebLLM` (Phần 1): Khám Phá Hạn Mức `WebGPU`, Chọn Bản Lượng Tử Hóa & Giữ `KV-Cache`
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chạy `WebLLM` Cục Bộ (Phần 2): Ép Đầu Ra JSON Tuân Thủ Lược Đồ Nghiêm Ngặt & Gọi Công Cụ Trình Duyệt Ngoại Tuyến
- **Day 9** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thị Giác Máy Tính 60fps Với `MediaPipe` (Phần 1): Nhận Diện Khớp Bàn Tay 3D & Lưới Khuôn Mặt Thời Gian Thực Trên GPU
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thị Giác Máy Tính `MediaPipe` (Phần 2): Phân Vùng Tách Người Khỏi Nền Webcam & Hòa Trộn Phông Ảo Mượt Trên Shader
- **Day 11** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Khi Chạy AI Phía Trình Duyệt: Sập `GPU Device Lost`, Nóng Máy Di Động & Chiến Lược Hạ Cấp Mượt
- **Day 12** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `ONNX`, `Transformers.js v3`, `WebLLM` & `MediaPipe` Trên Trình Duyệt

## Chương 2: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn (Day 13–27 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng hệ thống AI doanh nghiệp bằng TypeScript theo chuẩn kỹ nghệ nghiêm ngặt: có kiểu dữ liệu chặt, dẫn chứng nguồn gốc rõ ràng, đo kiểm định lượng và tuân thủ chuẩn mở MCP.
### Unit: Vercel AI SDK, Đầu ra có lược đồ Zod & Generative UI, Định tuyến dự phòng đa nhà cung cấp & Hệ thống Hybrid RRF RAG có trích dẫn (7 ngày · chiến lược `component`)
- **Day 13** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Vercel AI SDK` (Phần 1): Đẩy Luồng Văn Bản, Đối Tượng Khóa Lược Đồ `Zod` Từng Phần & Gọi Hàm Có Kiểm Tra Kiểu
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Vercel AI SDK` (Phần 2): Dựng Giao Diện Tương Tác Động (`Generative UI`) Từ Kết Quả Công Cụ Máy Chủ
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `Full-Stack AI` (Phần 3): Xoay Vòng Khóa & Chuyển Nhà Cung Cấp Dự Phòng Khi Quá Tải `429`/`503` Kèm Ngân Sách Token
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `Hybrid RAG` (Phần 1): Cắt Nhỏ Tài Liệu Theo Cấu Trúc Đề Mục/AST & Tối Ưu Chỉ Mục Tìm Kiếm `pgvector HNSW`
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `Hybrid RAG` (Phần 2): Hợp Nhất Xếp Hạng `Reciprocal Rank Fusion (RRF)` Giữa Tìm Kiếm Vector Ngữ Nghĩa Và Từ Khóa `BM25`
- **Day 18** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `Hybrid RAG` (Phần 3): Xếp Hạng Lại Độ Liên Quan Bằng `Cross-Encoder` & Bắt Buộc Gắn Trích Dẫn Đoạn Gốc Kiểm Chứng
- **Day 19** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ `Hybrid RAG` (Phần 4): Bộ Nhớ Đệm Ngữ Nghĩa (`Semantic Cache`) Giảm 50% Chi Phí & Phân Quyền Đoạn Trích Theo Người Dùng
### Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh (8 ngày · chiến lược `component`)
- **Day 20** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hệ Đa Tác Tử Với `LangGraph.js` (Phần 1): Đồ Thị Máy Trạng Thái Có Chu Trình Lập Kế Hoạch – Thực Thi – Tự Kiểm Tra Sửa Lỗi
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Đa Tác Tử `LangGraph.js` (Phần 2): Lưu Bền Trạng Thái `Checkpointer` & Đóng Băng Chờ Con Người Phê Duyệt (`Human-in-the-Loop`)
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `Model Context Protocol` (Phần 1): Xây Dựng `MCP Server` Cục Bộ Qua `stdio` Cung Cấp Công Cụ, Tài Nguyên & Khung Lời Nhắc
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `MCP` (Phần 2): Triển Khai Máy Chủ `MCP` Từ Xa Qua `Streamable HTTP`, Xác Thực Phiên Tổ Chức & Phân Trang Tài Nguyên
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuẩn `MCP` (Phần 3): Tự Viết `MCP Client` Khám Phá Năng Lực Đa Máy Chủ, Quản Lý Thời Gian Chờ & Thu Hồi Tiến Trình Con Sạch
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đo Lường Định Lượng Chất Lượng Hệ Thống AI Với `AI Evals`: Bộ Đề Chuẩn Vàng, Chấm Điểm Tất Định & So Sánh Phiên Bản Trên CI
- **Day 26** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Lá Chắn An Toàn Cho Ứng Dụng AI: Lọc Dữ Liệu Nhạy Cảm `PII`, Phòng Chống `Indirect Prompt Injection` & Truy Vết `OpenTelemetry GenAI`
- **Day 27** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `Vercel AI SDK`, `Hybrid RRF RAG`, `LangGraph.js`, Cặp `MCP` Server–Client & `AI Evals`

## Chương 3: Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` (Day 28–35 · Độ khó 2/5)
> **Mục tiêu:** Kết hợp sự linh hoạt của giao diện TypeScript với tốc độ tính toán số học sát phần cứng của mã biên dịch Rust và C/C++.
### Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới (8 ngày · chiến lược `component`)
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Máy Ảo `WebAssembly`: Định Dạng Văn Bản `.wat`, Nạp Luồng `instantiateStreaming` & Chia Sẻ Bộ Nhớ Tuyến Tính Zero-Copy
- **Day 29** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết Nhân Tính Toán Số Học Bằng Cú Pháp Gần TypeScript Với `AssemblyScript`: Cấp Phát Tĩnh & Xử Lý Ảnh/Âm Thanh Thời Gian Thực
- **Day 30** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biên Dịch `Rust` Sang `WebAssembly` (Phần 1): Quản Lý Quyền Sở Hữu Bộ Nhớ, Truyền Cấu Trúc & Xử Lý Lỗi `Result` Qua `wasm-bindgen`
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biên Dịch `Rust` Sang `WebAssembly` (Phần 2): Đóng Gói Đa Đích Với `wasm-pack` & Xuất Bản Thư Viện Kèm Chữ Ký `.d.ts`
- **Day 32** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đưa Thư Viện `C/C++` Hiệu Năng Cao Lên Web Với `Emscripten`: Quản Lý Đống Bộ Nhớ, Xuất Hàm & Đóng Gói Mô-đun ES
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tăng Tốc Tính Toán Vector Bằng Tập Lệnh `WASM SIMD 128-Bit` Đa Luồng & Chuẩn Giao Diện Hệ Thống `WASI`
- **Day 34** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hiệu Năng `JS ↔ WASM`: Thảm Họa Gọi Qua Ranh Giới Triệu Lần Lắt Nhắt, Quên Giải Phóng Con Trỏ Rust & Lệch Vùng Nhớ Khi Mở Rộng
- **Day 35** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Ranh Giới Zero-Copy `JS ↔ WASM`, Đóng Gói `Rust` & Tăng Tốc `WASM SIMD`

## Chương 4: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ (Day 36–45 · Độ khó 2/5)
> **Mục tiêu:** Thấu hiểu nền tảng toán học của chữ ký số, cây Merkle, kiểm toán phòng thủ hợp đồng thông minh trên nút mô phỏng cục bộ miễn phí và mật mã Zero-Knowledge.
### Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK (10 ngày · chiến lược `component`)
- **Day 36** [concept · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học Ứng Dụng (Phần 1): Tự Cài Đặt Cây Băm `Merkle Tree` & Bằng Chứng Bao Hàm $O(\log n)$ Xác Minh Dữ Liệu Lớn
- **Day 37** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học Ứng Dụng (Phần 2): Chữ Ký Số Đường Cong Elliptic (`secp256k1` & `Ed25519`) Và Khôi Phục Khóa Công Khai
- **Day 38** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Trên Mạng `EVM` Cục Bộ (`Anvil`): Đọc Trạng Thái, Mô Phỏng Giao Dịch Trước Khi Ký & Lắng Nghe Sự Kiện Với `viem`
- **Day 39** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kết Nối Giao Diện Với `wagmi` & Xác Minh Chữ Ký Dữ Liệu Có Cấu Trúc Rõ Nghĩa Theo Chuẩn `EIP-712` Trên Mạng Cục Bộ
- **Day 40** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Phòng Thủ Hợp Đồng Thông Minh Trên Nút Cục Bộ: Chống Gọi Lại Đệ Quy (`Reentrancy`), Kiểm Tra Quyền & Kiểm Thử Mờ
- **Day 41** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Tài Khoản Thực Thi Song Song Trên Bộ Mô Phỏng `Solana` Cục Bộ & Địa Chỉ Dẫn Xuất Chương Trình (`PDA`)
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lưu Trữ Định Danh Theo Nội Dung Bất Biến Với `IPFS CID` & Đồ Thị Có Hướng Không Chu Trình `Merkle DAG`
- **Day 43** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học Bằng Chứng Không Tiết Lộ `ZK-SNARK` (Phần 1): Thiết Kế Mạch Ràng Buộc Đại Số Với `Circom`
- **Day 44** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Học `ZK-SNARK` (Phần 2): Sinh Bằng Chứng Trên Trình Duyệt Bằng `SnarkJS` & Gỡ Bẫy Tái Phát Bằng Chứng Với `Nullifier`
- **Day 45** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Cây `Merkle`, Giao Tiếp Có Kiểu `viem`, Định Danh `CID` & Bằng Chứng Riêng Tư `ZK-SNARK`

## Chương 5: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) (Day 46–70 · Độ khó 2/5)
> **Mục tiêu:** Đỉnh cao thực chiến kết hợp toàn bộ kiến thức HTML/CSS, JS/TS 7, Multi-Framework/Local-First, Backend/FinTech/Temporal, Media/3D/WebGPU, Mobile/Desktop/MiniApp, Extension/LSP và AI/MCP/WASM vào một siêu sản phẩm duy nhất.
### Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc Monorepo TS 7, Lõi Miền Hexagonal, CSDL Đa Thuê Bao PostgreSQL RLS, Passkeys/E2EE & Thanh Toán VietQR (5 ngày · chiến lược `component`)
- **Day 46** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 1/25: Thiết Kế Kiến Trúc Tổng Thể `OmniStudio JS` & Khởi Tạo Monorepo 8 Gói Với `pnpm` + `Turborepo` + `TypeScript 7 (tsgo)` + `Biome`
- **Day 47** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 2/25: Cài Đặt Tầng Nghiệp Vụ Lõi `@omni/domain` Theo `Hexagonal Architecture`, `DDD Aggregates` & Đường Ray Lỗi Có Kiểu `Result<T, E>`
- **Day 48** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 3/25: Lược Đồ `PostgreSQL` + `Drizzle ORM`, Cô Lập Đa Tổ Chức `Row-Level Security` & Động Cơ Phân Quyền Quan Hệ `ReBAC` Kèm Nhật Ký Nối Băm
- **Day 49** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 4/25: Đăng Nhập Không Mật Khẩu `Passkeys` (`WebAuthn`), Luân Chuyển Họ Phiên & Két Tài Liệu Riêng Tư Mã Hóa Đầu-Cuối `Web Crypto AES-256-GCM`
- **Day 50** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 5/25: Phân Hệ Gói Cước & Hạch Toán Doanh Nghiệp — Sổ Cái Kép `BigInt` (Chuẩn IFRS / TT200 Năm 2026), `Idempotency` & Thanh Toán `Stripe` + `VietQR`
### Unit: Giai đoạn 2 (Ngày 6–10): Giao diện Web React 19 + Storybook, Động cơ Local-First (SQLite WASM + CRDT Yjs), Soạn thảo ProseMirror, Bảng trắng Canvas 2D & Rust WASM SIMD (5 ngày · chiến lược `component`)
- **Day 51** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 6/25: Giao Diện Web `@omni/web` (`Next.js`/`React 19`), Design System `Tailwind v4` + `Storybook 8`, Bảng Lệnh `WAI-ARIA` & Chuẩn Tiếng Việt `Intl`
- **Day 52** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 7/25: Trái Tim `Local-First` Kết Hợp Cơ Sở Dữ Liệu `SQLite WASM` Trên `OPFS` Cùng Đồng Bộ Cộng Tác Đa Thiết Bị Không Xung Đột `CRDT Yjs`
- **Day 53** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 8/25: Trình Biên Tập Tri Thức Đa Con Trỏ (`ProseMirror`/`TipTap`) Kết Hợp Đường Ống `Unified`/`Remark`/`Shiki`, Toán `KaTeX` & So Sánh Lịch Sử `Myers Diff`
- **Day 54** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 9/25: Khung Vẽ Kiến Trúc Vô Cực (`Canvas 2D` + Chỉ Mục `R-Tree` + Hoạt Ảnh `FLIP`) & Khối Bảng Tính Công Thức `DAG` Nhúng Giữa Trang Tài Liệu
- **Day 55** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 10/25: Gói Tăng Tốc `@omni/wasm-accel` Biên Dịch Từ `Rust` Sang `WASM SIMD` Cho Tìm Kiếm Tương Đồng Vector Ngoại Tuyến, Nén Nhanh & Băm Khối
### Unit: Giai đoạn 3 (Ngày 11–15): Phòng họp WebRTC, Ghi hình phần cứng WebCodecs + AudioWorklet, Đồ thị 3D WebGPU, Phân tích DuckDB-WASM/GIS & Xuất PDF/Merkle (5 ngày · chiến lược `component`)
- **Day 56** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 11/25: Kênh Đàm Thoại Nhóm & Chia Sẻ Màn Hình Tức Thì (`WebRTC` `SFU`/`P2P`) Kèm Truyền Tệp Thiết Kế Dung Lượng Lớn Qua `RTCDataChannel`
- **Day 57** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 12/25: Quay Bản Tin Video Giải Thích Màn Hình Kết Hợp Khử Ồn Thời Gian Thực `AudioWorklet` & Đóng Gói `.mp4` Tốc Độ Phần Cứng Bằng `WebCodecs`
- **Day 58** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 13/25: Chế Độ Khám Phá Đồ Thị Tri Thức 3D & Duyệt Mô Hình Kỹ Thuật `.glb` Tăng Tốc Bằng `Three.js` / `WebGPU Compute Shader` + Vật Lý `Rapier3D`
- **Day 59** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 14/25: Khối Phân Tích Tệp `Parquet`/CSV Triệu Dòng Với `DuckDB-WASM` + `Apache Arrow`, Biểu Đồ `ECharts` & Bản Đồ Không Gian `MapLibre` + `Deck.gl`
- **Day 60** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 15/25: Kết Xuất Bộ Hồ Sơ Dự Án Ra `PDF` (Đóng Dấu Tọa Độ Chuẩn Xác), `Excel` (`.xlsx` Năm 2026), `Word` (`.docx`) Kèm Bằng Chứng Cây `Merkle`
### Unit: Giai đoạn 4 (Ngày 16–20): Bộ não AI Lai (WebLLM Offline + Hybrid RAG/LangGraph + MCP), Desktop Tauri, Mobile/MiniApp, Extension MV3/LSP & Cầu nối IoT/Sheets (5 ngày · chiến lược `component`)
- **Day 61** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 16/25: Kiến Trúc AI Lai — Chạy `WebLLM` (`WebGPU`) Ngoại Tuyến Cho Két Riêng Tư + `Hybrid RRF RAG` Có Trích Dẫn, `LangGraph.js` & Cặp `MCP` Server/Client
- **Day 62** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 17/25: Đóng Gói Ứng Dụng Máy Trạm `@omni/desktop` Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL, Khay Hệ Thống, Phím Tắt Toàn Cục) & Bảng Điều Khiển `Ink TUI`
- **Day 63** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 18/25: Ứng Dụng Đồng Hành `@omni/mobile` (`React Native` 120fps, Ghi Âm `Whisper` Ngoại Tuyến, Khóa Sinh Trắc Học) & Thẻ Duyệt Nhanh `Zalo`/`Telegram Mini App`
- **Day 64** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 19/25: Cặp Tiện Ích Mở Rộng — `Chrome MV3 Clipper` Lưu Trang Web Sạch Vào Dự Án & `VS Code Extension + LSP` Hiển Thị Đặc Tả Ngay Khi Lập Trình
- **Day 65** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 20/25: Cầu Nối Thu Nhận Dữ Liệu Trạm Thực Địa Qua `WebSerial`/`MQTT` (Kèm Mô Phỏng) & Đồng Bộ Hai Chiều Với `Google Sheets` / `Excel Office.js`
### Unit: Giai đoạn 5 (Ngày 21–25): Hạ tầng Phân tán Temporal/Outbox, Quan sát Đầu-Cuối OpenTelemetry/RUM, Kiểm toán Bảo mật OWASP, Kiểm thử Tổng lực & Phát hành v1.0 (5 ngày · chiến lược `component`)
- **Day 66** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 21/25: Cổng `API Gateway` Ngắt Mạch, Điều Phối Quy Trình Dài Ngày `Temporal.io` + `Transactional Outbox`/`BullMQ` & Đồng Bộ Cụm `WebSocket` Qua `Redis`
- **Day 67** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 22/25: Hệ Quan Sát Xuyên Suốt — Nối Mã Truy Vết Từ `RUM SDK` (`INP`/`LoAF` + Giải Mã `SourceMap` VLQ) Xuống `OpenTelemetry` Traces, Metrics & Nhật Ký `Pino`
- **Day 68** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 23/25: Kiểm Toán & Gia Cố Phòng Thủ Chủ Động Toàn Hệ Sinh Thái — `Trusted Types` CSP, Chống `CSRF`/`SSRF`/`Prototype Pollution`, Cô Lập IPC Desktop & Rào Chắn AI
- **Day 69** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 24/25: Chiến Dịch Kiểm Thử Tổng Lực — Cộng Tác Đa Trình Duyệt Với `Playwright` + `axe-core`, Hợp Đồng `Pact`, Bất Biến `fast-check` & Chịu Tải `Grafana k6`
- **Day 70** [capstone · 60p · 🖼️ `diagram_mermaid`]: Đại Đồ Án Ngày 25/25: Đóng Gói `Docker` Multi-Stage, Hạ Tầng `SST v3` IaC, Đường Ống `CI/CD` Phát Hành Đa Nền Tảng Có Ký Chứng Thực, Hồ Sơ `ADR` & Lễ Tốt Nghiệp
