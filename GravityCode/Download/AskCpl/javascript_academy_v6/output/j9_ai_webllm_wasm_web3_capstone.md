# Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày

> **Mã khóa:** `j9_ai_webllm_wasm_web3_capstone` · **Tổng số ngày:** 70 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** j1_js_core_v8_internals, j2_typescript_architecture_testing, j3_modern_frontend_motion_pwa, j4_backend_fintech_saas_distributed
> **Mục tiêu:** Chinh phục dàn trải các biên giới công nghệ tiên tiến nhất của JavaScript/TypeScript năm 2026 và hội tụ toàn bộ 9 khóa học vào Đại Đồ Án 25 ngày: chạy mô hình LLM, Whisper và thị giác máy tính 100% ngoại tuyến trên trình duyệt bằng `WebLLM`/`Transformers.js v3`/`ONNX` + `WebGPU`; xây dựng hệ thống `Hybrid RRF RAG` có trích dẫn, đa tác tử `LangGraph.js` có con người kiểm duyệt, cặp `MCP Server` + `MCP Client`, `AI Evals` và rào chắn an toàn; tăng tốc tính toán bằng `WebAssembly` (`AssemblyScript`, `Rust wasm-bindgen`, `C++ SIMD`); làm chủ mật mã học, `dApp` `EVM`/`Solana` trên mạng mô phỏng cục bộ và bằng chứng `ZK-SNARK` (`SnarkJS`); trước khi tổng hợp tất cả vào siêu dự án `OmniStudio JS` kéo dài 25 ngày.

> **Lưu ý phần cứng / môi trường:** Các bài WebLLM chọn mô hình lượng tử hóa gọn nhẹ (`0.5B–3B q4f16`) chạy tốt trên GPU tích hợp/rời phổ thông và có chế độ dự phòng CPU/WASM; các bài Web3 chạy 100% trên nút mô phỏng localhost miễn phí.

# Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe`

## Day 1 — Nền Tảng Học Máy Trên Trình Duyệt Với `TensorFlow.js`: Toán Học Tensor, Backend Tăng Tốc & Quản Lý Bộ Nhớ Bằng `tf.tidy()`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Quản lý bộ nhớ Tensor, Tăng tốc ONNX Runtime Web, Lưu đệm trọng số OPFS, Nhúng ngữ nghĩa & Gỡ băng giọng nói Whisper bằng Transformers.js v3 | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Theo dõi chặt bộ đếm vùng nhớ đồ họa đảm bảo 0 rò rỉ VRAM sau hàng vạn lượt dự đoán liên tục trên Web Worker.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Suy Luận Lượng Tử Hóa Tốc Độ Cao Trên Trình Duyệt Với `ONNX Runtime Web` (`WASM SIMD` & Tăng Tốc Đồ Họa `WebGPU`) (Chuyển đổi mô hình học máy sang định dạng INT8 gọn nhẹ chạy mượt ngay trong luồng phụ mà không làm khựng khung hình tran)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun phân loại và phát hiện bất thường số liệu trực tiếp trên trình duyệt `tfjs_clean_memory_predictor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun phân loại và phát hiện bất thường số liệu trực tiếp trên trình duyệt `tfjs_clean_memory_predictor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Theo dõi chặt bộ đếm vùng nhớ đồ họa đảm bảo 0 rò rỉ VRAM sau hàng vạn lượt dự đoán liên tục tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Nền Tảng Học Máy Trên Trình Duyệt Với `TensorFlow.js`: Toán Học Tensor, Backend Tăng Tốc & Quản Lý Bộ Nhớ Bằng `tf.tidy()`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Theo dõi chặt bộ đếm vùng nhớ đồ họa đảm bảo 0 rò rỉ VRAM sau hàng vạn lượt dự đoán liên tục trên Web Worker.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun phân loại và phát hiện bất thường số liệu trực tiếp trên trình duyệt `tfjs_clean_memory_predictor.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun phân loại và phát hiện bất thường số liệu trực tiếp trên trình duyệt `tfjs_clean_memory_predictor.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day1 #tensorflow_js #tensor_lifecycle #browser_ml_basics

---

## Day 2 — Suy Luận Lượng Tử Hóa Tốc Độ Cao Trên Trình Duyệt Với `ONNX Runtime Web` (`WASM SIMD` & Tăng Tốc Đồ Họa `WebGPU`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Quản lý bộ nhớ Tensor, Tăng tốc ONNX Runtime Web, Lưu đệm trọng số OPFS, Nhúng ngữ nghĩa & Gỡ băng giọng nói Whisper bằng Transformers.js v3 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển đổi mô hình học máy sang định dạng INT8 gọn nhẹ chạy mượt ngay trong luồng phụ mà không làm khựng khung hình trang web.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Nền Tảng Học Máy Trên Trình Duyệt Với `TensorFlow.js`: Toán Học Tensor, Backend Tăng Tốc & Quản Lý Bộ Nhớ Bằng `tf.tidy()`): Theo dõi chặt bộ đếm vùng nhớ đồ họa đảm bảo 0 rò rỉ VRAM sau hàng vạn lượt dự đoán liên tục trên We
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Quản Lý Tải Phân Mảnh & Lưu Đệm Trọng Số Mô Hình Hàng Trăm MB Vào `OPFS` Có Kiểm Tra Toàn Vẹn Mã Băm (Tải mô hình có thanh tiến độ nối tiếp khi rớt mạng và mở lại trong 300ms ở các phiên làm việc tiếp theo không tốn băng t)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nhân chạy mô hình `ONNX` đa chế độ phần cứng `onnx_web_inference_worker.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Nhân chạy mô hình `ONNX` đa chế độ phần cứng `onnx_web_inference_worker.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chuyển đổi mô hình học máy sang định dạng INT8 gọn nhẹ chạy mượt ngay trong luồng phụ mà không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Suy Luận Lượng Tử Hóa Tốc Độ Cao Trên Trình Duyệt Với `ONNX Runtime Web` (`WASM SIMD` & Tăng Tốc Đồ Họa `WebGPU`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển đổi mô hình học máy sang định dạng INT8 gọn nhẹ chạy mượt ngay trong luồng phụ mà không làm khựng khung hình trang web.
- Bài 2: Triển khai & kiểm chứng tự động Nhân chạy mô hình `ONNX` đa chế độ phần cứng `onnx_web_inference_worker.ts`
- Sản phẩm đầu ra kiểm chứng: Nhân chạy mô hình `ONNX` đa chế độ phần cứng `onnx_web_inference_worker.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day2 #onnx_runtime_web #model_quantization #browser_inference

---

## Day 3 — Quản Lý Tải Phân Mảnh & Lưu Đệm Trọng Số Mô Hình Hàng Trăm MB Vào `OPFS` Có Kiểm Tra Toàn Vẹn Mã Băm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Quản lý bộ nhớ Tensor, Tăng tốc ONNX Runtime Web, Lưu đệm trọng số OPFS, Nhúng ngữ nghĩa & Gỡ băng giọng nói Whisper bằng Transformers.js v3 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tải mô hình có thanh tiến độ nối tiếp khi rớt mạng và mở lại trong 300ms ở các phiên làm việc tiếp theo không tốn băng thông.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Nền Tảng Học Máy Trên Trình Duyệt Với `TensorFlow.js`: Toán Học Tensor, Backend Tăng Tốc & Quản Lý Bộ Nhớ Bằng `tf.tidy()`): Theo dõi chặt bộ đếm vùng nhớ đồ họa đảm bảo 0 rò rỉ VRAM sau hàng vạn lượt dự đoán liên tục trên We; Day 2 (Suy Luận Lượng Tử Hóa Tốc Độ Cao Trên Trình Duyệt Với `ONNX Runtime Web` (`WASM SIMD` & Tăng Tốc Đồ Họa `WebGPU`)): Chuyển đổi mô hình học máy sang định dạng INT8 gọn nhẹ chạy mượt ngay trong luồng phụ mà không làm k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: `Transformers.js v3` (Phần 1): Sinh Vector Nhúng Đa Ngôn Ngữ & Xây Dựng Tìm Kiếm Ngữ Nghĩa Tiếng Việt Ngoại Tuyến (Tìm đúng ghi chú liên quan theo ý nghĩa ngay cả khi không trùng từ khóa mà dữ liệu cá nhân không bao giờ rời khỏi máy tí)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình quản lý kho mô hình AI cục bộ tự kiểm tra dung lượng đĩa `opfs_ai_model_vault.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình quản lý kho mô hình AI cục bộ tự kiểm tra dung lượng đĩa `opfs_ai_model_vault.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tải mô hình có thanh tiến độ nối tiếp khi rớt mạng và mở lại trong 300ms ở các phiên làm việc t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Quản Lý Tải Phân Mảnh & Lưu Đệm Trọng Số Mô Hình Hàng Trăm MB Vào `OPFS` Có Kiểm Tra Toàn Vẹn Mã Băm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tải mô hình có thanh tiến độ nối tiếp khi rớt mạng và mở lại trong 300ms ở các phiên làm việc tiếp theo không tốn băng thông.
- Bài 2: Triển khai & kiểm chứng tự động Trình quản lý kho mô hình AI cục bộ tự kiểm tra dung lượng đĩa `opfs_ai_model_vault.ts`
- Sản phẩm đầu ra kiểm chứng: Trình quản lý kho mô hình AI cục bộ tự kiểm tra dung lượng đĩa `opfs_ai_model_vault.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day3 #opfs_model_cache #resumable_model_download #storage_quota_ai

---

## Day 4 — `Transformers.js v3` (Phần 1): Sinh Vector Nhúng Đa Ngôn Ngữ & Xây Dựng Tìm Kiếm Ngữ Nghĩa Tiếng Việt Ngoại Tuyến
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Quản lý bộ nhớ Tensor, Tăng tốc ONNX Runtime Web, Lưu đệm trọng số OPFS, Nhúng ngữ nghĩa & Gỡ băng giọng nói Whisper bằng Transformers.js v3 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tìm đúng ghi chú liên quan theo ý nghĩa ngay cả khi không trùng từ khóa mà dữ liệu cá nhân không bao giờ rời khỏi máy tính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Nền Tảng Học Máy Trên Trình Duyệt Với `TensorFlow.js`: Toán Học Tensor, Backend Tăng Tốc & Quản Lý Bộ Nhớ Bằng `tf.tidy()`): Theo dõi chặt bộ đếm vùng nhớ đồ họa đảm bảo 0 rò rỉ VRAM sau hàng vạn lượt dự đoán liên tục trên We; Day 2 (Suy Luận Lượng Tử Hóa Tốc Độ Cao Trên Trình Duyệt Với `ONNX Runtime Web` (`WASM SIMD` & Tăng Tốc Đồ Họa `WebGPU`)): Chuyển đổi mô hình học máy sang định dạng INT8 gọn nhẹ chạy mượt ngay trong luồng phụ mà không làm k; Day 3 (Quản Lý Tải Phân Mảnh & Lưu Đệm Trọng Số Mô Hình Hàng Trăm MB Vào `OPFS` Có Kiểm Tra Toàn Vẹn Mã Băm): Tải mô hình có thanh tiến độ nối tiếp khi rớt mạng và mở lại trong 300ms ở các phiên làm việc tiếp t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: `Transformers.js v3` (Phần 2): Gỡ Băng Giọng Nói Tiếng Việt Thời Gian Thực Với `Whisper WebGPU` & Bộ Cắt Khoảng Lặng `VAD` (Tách tự động từng câu nói từ luồng micro để chuyển thành văn bản liên tục ngay trên máy người dùng 0 chi phí đám mây.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ lập chỉ mục và tìm kiếm ngữ nghĩa tiếng Việt trên trình duyệt `local_viet_semantic_search.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Động cơ lập chỉ mục và tìm kiếm ngữ nghĩa tiếng Việt trên trình duyệt `local_viet_semantic_search.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tìm đúng ghi chú liên quan theo ý nghĩa ngay cả khi không trùng từ khóa mà dữ liệu cá nhân khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: `Transformers.js v3` (Phần 1): Sinh Vector Nhúng Đa Ngôn Ngữ & Xây Dựng Tìm Kiếm Ngữ Nghĩa Tiếng Việt Ngoại Tuyến
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tìm đúng ghi chú liên quan theo ý nghĩa ngay cả khi không trùng từ khóa mà dữ liệu cá nhân không bao giờ rời khỏi máy tính.
- Bài 2: Triển khai & kiểm chứng tự động Động cơ lập chỉ mục và tìm kiếm ngữ nghĩa tiếng Việt trên trình duyệt `local_viet_semantic_search.ts`
- Sản phẩm đầu ra kiểm chứng: Động cơ lập chỉ mục và tìm kiếm ngữ nghĩa tiếng Việt trên trình duyệt `local_viet_semantic_search.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day4 #transformers_js_v3 #multilingual_embeddings #cosine_similarity

---

## Day 5 — `Transformers.js v3` (Phần 2): Gỡ Băng Giọng Nói Tiếng Việt Thời Gian Thực Với `Whisper WebGPU` & Bộ Cắt Khoảng Lặng `VAD`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Quản lý bộ nhớ Tensor, Tăng tốc ONNX Runtime Web, Lưu đệm trọng số OPFS, Nhúng ngữ nghĩa & Gỡ băng giọng nói Whisper bằng Transformers.js v3 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách tự động từng câu nói từ luồng micro để chuyển thành văn bản liên tục ngay trên máy người dùng 0 chi phí đám mây.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Nền Tảng Học Máy Trên Trình Duyệt Với `TensorFlow.js`: Toán Học Tensor, Backend Tăng Tốc & Quản Lý Bộ Nhớ Bằng `tf.tidy()`): Theo dõi chặt bộ đếm vùng nhớ đồ họa đảm bảo 0 rò rỉ VRAM sau hàng vạn lượt dự đoán liên tục trên We; Day 2 (Suy Luận Lượng Tử Hóa Tốc Độ Cao Trên Trình Duyệt Với `ONNX Runtime Web` (`WASM SIMD` & Tăng Tốc Đồ Họa `WebGPU`)): Chuyển đổi mô hình học máy sang định dạng INT8 gọn nhẹ chạy mượt ngay trong luồng phụ mà không làm k; Day 3 (Quản Lý Tải Phân Mảnh & Lưu Đệm Trọng Số Mô Hình Hàng Trăm MB Vào `OPFS` Có Kiểm Tra Toàn Vẹn Mã Băm): Tải mô hình có thanh tiến độ nối tiếp khi rớt mạng và mở lại trong 300ms ở các phiên làm việc tiếp t; Day 4 (`Transformers.js v3` (Phần 1): Sinh Vector Nhúng Đa Ngôn Ngữ & Xây Dựng Tìm Kiếm Ngữ Nghĩa Tiếng Việt Ngoại Tuyến): Tìm đúng ghi chú liên quan theo ý nghĩa ngay cả khi không trùng từ khóa mà dữ liệu cá nhân không bao
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: `Transformers.js v3` (Phần 3): Thị Giác Máy Tính Cục Bộ — Tách Nền Ảnh Sắc Nét, Mô Tả Ảnh Tự Động & Nhận Diện Tài Liệu (Xử lý hàng loạt ảnh sản phẩm ngay trên trình duyệt của người bán mà không phải tải ảnh gốc nặng nề lên máy chủ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng ghi biên bản cuộc họp ngoại tuyến bằng `Whisper` `whisper_vad_transcriber.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng ghi biên bản cuộc họp ngoại tuyến bằng `Whisper` `whisper_vad_transcriber.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tách tự động từng câu nói từ luồng micro để chuyển thành văn bản liên tục ngay trên máy người d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: `Transformers.js v3` (Phần 2): Gỡ Băng Giọng Nói Tiếng Việt Thời Gian Thực Với `Whisper WebGPU` & Bộ Cắt Khoảng Lặng `VAD`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách tự động từng câu nói từ luồng micro để chuyển thành văn bản liên tục ngay trên máy người dùng 0 chi phí đám mây.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng ghi biên bản cuộc họp ngoại tuyến bằng `Whisper` `whisper_vad_transcriber.tsx`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng ghi biên bản cuộc họp ngoại tuyến bằng `Whisper` `whisper_vad_transcriber.tsx`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day5 #whisper_webgpu #voice_activity_detection #offline_speech_to_text

---

## Day 6 — `Transformers.js v3` (Phần 3): Thị Giác Máy Tính Cục Bộ — Tách Nền Ảnh Sắc Nét, Mô Tả Ảnh Tự Động & Nhận Diện Tài Liệu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Quản lý bộ nhớ Tensor, Tăng tốc ONNX Runtime Web, Lưu đệm trọng số OPFS, Nhúng ngữ nghĩa & Gỡ băng giọng nói Whisper bằng Transformers.js v3 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý hàng loạt ảnh sản phẩm ngay trên trình duyệt của người bán mà không phải tải ảnh gốc nặng nề lên máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 2 (Suy Luận Lượng Tử Hóa Tốc Độ Cao Trên Trình Duyệt Với `ONNX Runtime Web` (`WASM SIMD` & Tăng Tốc Đồ Họa `WebGPU`)): Chuyển đổi mô hình học máy sang định dạng INT8 gọn nhẹ chạy mượt ngay trong luồng phụ mà không làm k; Day 3 (Quản Lý Tải Phân Mảnh & Lưu Đệm Trọng Số Mô Hình Hàng Trăm MB Vào `OPFS` Có Kiểm Tra Toàn Vẹn Mã Băm): Tải mô hình có thanh tiến độ nối tiếp khi rớt mạng và mở lại trong 300ms ở các phiên làm việc tiếp t; Day 4 (`Transformers.js v3` (Phần 1): Sinh Vector Nhúng Đa Ngôn Ngữ & Xây Dựng Tìm Kiếm Ngữ Nghĩa Tiếng Việt Ngoại Tuyến): Tìm đúng ghi chú liên quan theo ý nghĩa ngay cả khi không trùng từ khóa mà dữ liệu cá nhân không bao; Day 5 (`Transformers.js v3` (Phần 2): Gỡ Băng Giọng Nói Tiếng Việt Thời Gian Thực Với `Whisper WebGPU` & Bộ Cắt Khoảng Lặng `VAD`): Tách tự động từng câu nói từ luồng micro để chuyển thành văn bản liên tục ngay trên máy người dùng 0
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phòng xử lý và tách nền ảnh tự động ngoại tuyến `local_vision_background_studio.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phòng xử lý và tách nền ảnh tự động ngoại tuyến `local_vision_background_studio.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xử lý hàng loạt ảnh sản phẩm ngay trên trình duyệt của người bán mà không phải tải ảnh gốc nặng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: `Transformers.js v3` (Phần 3): Thị Giác Máy Tính Cục Bộ — Tách Nền Ảnh Sắc Nét, Mô Tả Ảnh Tự Động & Nhận Diện Tài Liệu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý hàng loạt ảnh sản phẩm ngay trên trình duyệt của người bán mà không phải tải ảnh gốc nặng nề lên máy chủ.
- Bài 2: Triển khai & kiểm chứng tự động Phòng xử lý và tách nền ảnh tự động ngoại tuyến `local_vision_background_studio.tsx`
- Sản phẩm đầu ra kiểm chứng: Phòng xử lý và tách nền ảnh tự động ngoại tuyến `local_vision_background_studio.tsx`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day6 #local_image_segmentation #vision_transformers_web #client_image_ai

---

## Day 7 — Chạy Mô Hình Ngôn Ngữ Lớn Cục Bộ Với `WebLLM` (Phần 1): Khám Phá Hạn Mức `WebGPU`, Chọn Bản Lượng Tử Hóa & Giữ `KV-Cache`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Chạy LLM cục bộ với WebLLM (MLC WebGPU), Đầu ra JSON có cấu trúc, Thị giác 60fps với MediaPipe & Gỡ bẫy mất ngữ cảnh GPU | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giữ nóng ngữ cảnh lời nhắc hệ thống trong bộ nhớ đồ họa để các lượt hỏi tiếp theo phản hồi chữ đầu tiên dưới 150ms.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Chạy `WebLLM` Cục Bộ (Phần 2): Ép Đầu Ra JSON Tuân Thủ Lược Đồ Nghiêm Ngặt & Gọi Công Cụ Trình Duyệt Ngoại Tuyến (Biến mô hình nhỏ chạy trên máy khách thành trợ lý trích xuất thông tin hóa đơn và phân loại dữ liệu chính xác 100% cú ph)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ trò chuyện `WebLLM` chạy trong Worker không làm đơ giao diện `webllm_worker_chat.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Động cơ trò chuyện `WebLLM` chạy trong Worker không làm đơ giao diện `webllm_worker_chat.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giữ nóng ngữ cảnh lời nhắc hệ thống trong bộ nhớ đồ họa để các lượt hỏi tiếp theo phản hồi chữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chạy Mô Hình Ngôn Ngữ Lớn Cục Bộ Với `WebLLM` (Phần 1): Khám Phá Hạn Mức `WebGPU`, Chọn Bản Lượng Tử Hóa & Giữ `KV-Cache`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ nóng ngữ cảnh lời nhắc hệ thống trong bộ nhớ đồ họa để các lượt hỏi tiếp theo phản hồi chữ đầu tiên dưới 150ms.
- Bài 2: Triển khai & kiểm chứng tự động Động cơ trò chuyện `WebLLM` chạy trong Worker không làm đơ giao diện `webllm_worker_chat.ts`
- Sản phẩm đầu ra kiểm chứng: Động cơ trò chuyện `WebLLM` chạy trong Worker không làm đơ giao diện `webllm_worker_chat.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day7 #webllm_mlc #kv_cache_reuse #local_llm_inference

---

## Day 8 — Chạy `WebLLM` Cục Bộ (Phần 2): Ép Đầu Ra JSON Tuân Thủ Lược Đồ Nghiêm Ngặt & Gọi Công Cụ Trình Duyệt Ngoại Tuyến
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Chạy LLM cục bộ với WebLLM (MLC WebGPU), Đầu ra JSON có cấu trúc, Thị giác 60fps với MediaPipe & Gỡ bẫy mất ngữ cảnh GPU | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến mô hình nhỏ chạy trên máy khách thành trợ lý trích xuất thông tin hóa đơn và phân loại dữ liệu chính xác 100% cú pháp JSON.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Chạy Mô Hình Ngôn Ngữ Lớn Cục Bộ Với `WebLLM` (Phần 1): Khám Phá Hạn Mức `WebGPU`, Chọn Bản Lượng Tử Hóa & Giữ `KV-Cache`): Giữ nóng ngữ cảnh lời nhắc hệ thống trong bộ nhớ đồ họa để các lượt hỏi tiếp theo phản hồi chữ đầu t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Thị Giác Máy Tính 60fps Với `MediaPipe` (Phần 1): Nhận Diện Khớp Bàn Tay 3D & Lưới Khuôn Mặt Thời Gian Thực Trên GPU (Ánh xạ tọa độ 21 khớp ngón tay từ webcam sang cử chỉ chụm/vuốt điều khiển bản vẽ hoặc trang trình chiếu không cần chạm c)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trạm tóm tắt & trích xuất dữ liệu tài liệu nội bộ ngoại tuyến `webllm_structured_assistant.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trạm tóm tắt & trích xuất dữ liệu tài liệu nội bộ ngoại tuyến `webllm_structured_assistant.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Biến mô hình nhỏ chạy trên máy khách thành trợ lý trích xuất thông tin hóa đơn và phân loại dữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chạy `WebLLM` Cục Bộ (Phần 2): Ép Đầu Ra JSON Tuân Thủ Lược Đồ Nghiêm Ngặt & Gọi Công Cụ Trình Duyệt Ngoại Tuyến
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến mô hình nhỏ chạy trên máy khách thành trợ lý trích xuất thông tin hóa đơn và phân loại dữ liệu chính xác 100% cú pháp JSON.
- Bài 2: Triển khai & kiểm chứng tự động Trạm tóm tắt & trích xuất dữ liệu tài liệu nội bộ ngoại tuyến `webllm_structured_assistant.ts`
- Sản phẩm đầu ra kiểm chứng: Trạm tóm tắt & trích xuất dữ liệu tài liệu nội bộ ngoại tuyến `webllm_structured_assistant.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day8 #constrained_json_decoding #local_function_calling #private_doc_extractor

---

## Day 9 — Thị Giác Máy Tính 60fps Với `MediaPipe` (Phần 1): Nhận Diện Khớp Bàn Tay 3D & Lưới Khuôn Mặt Thời Gian Thực Trên GPU
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Chạy LLM cục bộ với WebLLM (MLC WebGPU), Đầu ra JSON có cấu trúc, Thị giác 60fps với MediaPipe & Gỡ bẫy mất ngữ cảnh GPU | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ánh xạ tọa độ 21 khớp ngón tay từ webcam sang cử chỉ chụm/vuốt điều khiển bản vẽ hoặc trang trình chiếu không cần chạm chuột.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Chạy Mô Hình Ngôn Ngữ Lớn Cục Bộ Với `WebLLM` (Phần 1): Khám Phá Hạn Mức `WebGPU`, Chọn Bản Lượng Tử Hóa & Giữ `KV-Cache`): Giữ nóng ngữ cảnh lời nhắc hệ thống trong bộ nhớ đồ họa để các lượt hỏi tiếp theo phản hồi chữ đầu t; Day 8 (Chạy `WebLLM` Cục Bộ (Phần 2): Ép Đầu Ra JSON Tuân Thủ Lược Đồ Nghiêm Ngặt & Gọi Công Cụ Trình Duyệt Ngoại Tuyến): Biến mô hình nhỏ chạy trên máy khách thành trợ lý trích xuất thông tin hóa đơn và phân loại dữ liệu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Thị Giác Máy Tính `MediaPipe` (Phần 2): Phân Vùng Tách Người Khỏi Nền Webcam & Hòa Trộn Phông Ảo Mượt Trên Shader (Làm mờ hậu cảnh phòng làm việc ở độ phân giải HD mà vẫn giữ viền tóc mềm mại và tiết kiệm pin laptop.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun điều khiển giao diện không chạm bằng cử chỉ bàn tay `mediapipe_gesture_controller.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun điều khiển giao diện không chạm bằng cử chỉ bàn tay `mediapipe_gesture_controller.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Ánh xạ tọa độ 21 khớp ngón tay từ webcam sang cử chỉ chụm/vuốt điều khiển bản vẽ hoặc trang trì
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Thị Giác Máy Tính 60fps Với `MediaPipe` (Phần 1): Nhận Diện Khớp Bàn Tay 3D & Lưới Khuôn Mặt Thời Gian Thực Trên GPU
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ánh xạ tọa độ 21 khớp ngón tay từ webcam sang cử chỉ chụm/vuốt điều khiển bản vẽ hoặc trang trình chiếu không cần chạm chuột.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun điều khiển giao diện không chạm bằng cử chỉ bàn tay `mediapipe_gesture_controller.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun điều khiển giao diện không chạm bằng cử chỉ bàn tay `mediapipe_gesture_controller.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day9 #mediapipe_vision #hand_landmarks_3d #touchless_ui_control

---

## Day 10 — Thị Giác Máy Tính `MediaPipe` (Phần 2): Phân Vùng Tách Người Khỏi Nền Webcam & Hòa Trộn Phông Ảo Mượt Trên Shader
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Chạy LLM cục bộ với WebLLM (MLC WebGPU), Đầu ra JSON có cấu trúc, Thị giác 60fps với MediaPipe & Gỡ bẫy mất ngữ cảnh GPU | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Làm mờ hậu cảnh phòng làm việc ở độ phân giải HD mà vẫn giữ viền tóc mềm mại và tiết kiệm pin laptop.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Chạy Mô Hình Ngôn Ngữ Lớn Cục Bộ Với `WebLLM` (Phần 1): Khám Phá Hạn Mức `WebGPU`, Chọn Bản Lượng Tử Hóa & Giữ `KV-Cache`): Giữ nóng ngữ cảnh lời nhắc hệ thống trong bộ nhớ đồ họa để các lượt hỏi tiếp theo phản hồi chữ đầu t; Day 8 (Chạy `WebLLM` Cục Bộ (Phần 2): Ép Đầu Ra JSON Tuân Thủ Lược Đồ Nghiêm Ngặt & Gọi Công Cụ Trình Duyệt Ngoại Tuyến): Biến mô hình nhỏ chạy trên máy khách thành trợ lý trích xuất thông tin hóa đơn và phân loại dữ liệu ; Day 9 (Thị Giác Máy Tính 60fps Với `MediaPipe` (Phần 1): Nhận Diện Khớp Bàn Tay 3D & Lưới Khuôn Mặt Thời Gian Thực Trên GPU): Ánh xạ tọa độ 21 khớp ngón tay từ webcam sang cử chỉ chụm/vuốt điều khiển bản vẽ hoặc trang trình ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Gỡ Bẫy Thực Tế Khi Chạy AI Phía Trình Duyệt: Sập `GPU Device Lost`, Nóng Máy Di Động & Chiến Lược Hạ Cấp Mượt (Tự động giải phóng mô hình không dùng khỏi VRAM sau 2 phút nhàn rỗi và chuyển dự phòng êm ái khi máy yếu thiếu bộ nhớ đồ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ xử lý phông nền cuộc họp trực tiếp tốc độ cao `webcam_background_blur_gpu.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ xử lý phông nền cuộc họp trực tiếp tốc độ cao `webcam_background_blur_gpu.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Làm mờ hậu cảnh phòng làm việc ở độ phân giải HD mà vẫn giữ viền tóc mềm mại và tiết kiệm pin l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Thị Giác Máy Tính `MediaPipe` (Phần 2): Phân Vùng Tách Người Khỏi Nền Webcam & Hòa Trộn Phông Ảo Mượt Trên Shader
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Làm mờ hậu cảnh phòng làm việc ở độ phân giải HD mà vẫn giữ viền tóc mềm mại và tiết kiệm pin laptop.
- Bài 2: Triển khai & kiểm chứng tự động Bộ xử lý phông nền cuộc họp trực tiếp tốc độ cao `webcam_background_blur_gpu.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ xử lý phông nền cuộc họp trực tiếp tốc độ cao `webcam_background_blur_gpu.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day10 #webcam_segmentation #realtime_video_matting #shader_background_blend

---

## Day 11 — Gỡ Bẫy Thực Tế Khi Chạy AI Phía Trình Duyệt: Sập `GPU Device Lost`, Nóng Máy Di Động & Chiến Lược Hạ Cấp Mượt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Chạy LLM cục bộ với WebLLM (MLC WebGPU), Đầu ra JSON có cấu trúc, Thị giác 60fps với MediaPipe & Gỡ bẫy mất ngữ cảnh GPU | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động giải phóng mô hình không dùng khỏi VRAM sau 2 phút nhàn rỗi và chuyển dự phòng êm ái khi máy yếu thiếu bộ nhớ đồ họa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Chạy Mô Hình Ngôn Ngữ Lớn Cục Bộ Với `WebLLM` (Phần 1): Khám Phá Hạn Mức `WebGPU`, Chọn Bản Lượng Tử Hóa & Giữ `KV-Cache`): Giữ nóng ngữ cảnh lời nhắc hệ thống trong bộ nhớ đồ họa để các lượt hỏi tiếp theo phản hồi chữ đầu t; Day 8 (Chạy `WebLLM` Cục Bộ (Phần 2): Ép Đầu Ra JSON Tuân Thủ Lược Đồ Nghiêm Ngặt & Gọi Công Cụ Trình Duyệt Ngoại Tuyến): Biến mô hình nhỏ chạy trên máy khách thành trợ lý trích xuất thông tin hóa đơn và phân loại dữ liệu ; Day 9 (Thị Giác Máy Tính 60fps Với `MediaPipe` (Phần 1): Nhận Diện Khớp Bàn Tay 3D & Lưới Khuôn Mặt Thời Gian Thực Trên GPU): Ánh xạ tọa độ 21 khớp ngón tay từ webcam sang cử chỉ chụm/vuốt điều khiển bản vẽ hoặc trang trình ch; Day 10 (Thị Giác Máy Tính `MediaPipe` (Phần 2): Phân Vùng Tách Người Khỏi Nền Webcam & Hòa Trộn Phông Ảo Mượt Trên Shader): Làm mờ hậu cảnh phòng làm việc ở độ phân giải HD mà vẫn giữ viền tóc mềm mại và tiết kiệm pin laptop
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `ONNX`, `Transformers.js v3`, `WebLLM` & `MediaPipe` Trên Trình Duyệt (Kết hợp trọn vẹn gỡ băng giọng nói, tìm kiếm ngữ nghĩa và tóm tắt bằng LLM chạy hoàn toàn ngoại tuyến.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ điều phối AI phía khách tự thích ứng phần cứng và thu hồi VRAM `adaptive_browser_ai_router.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ điều phối AI phía khách tự thích ứng phần cứng và thu hồi VRAM `adaptive_browser_ai_router.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động giải phóng mô hình không dùng khỏi VRAM sau 2 phút nhàn rỗi và chuyển dự phòng êm ái kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Thực Tế Khi Chạy AI Phía Trình Duyệt: Sập `GPU Device Lost`, Nóng Máy Di Động & Chiến Lược Hạ Cấp Mượt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động giải phóng mô hình không dùng khỏi VRAM sau 2 phút nhàn rỗi và chuyển dự phòng êm ái khi máy yếu thiếu bộ nhớ đồ họa.
- Bài 2: Triển khai & kiểm chứng tự động Bộ điều phối AI phía khách tự thích ứng phần cứng và thu hồi VRAM `adaptive_browser_ai_router.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ điều phối AI phía khách tự thích ứng phần cứng và thu hồi VRAM `adaptive_browser_ai_router.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day11 #gpu_device_lost #vram_eviction #graceful_ai_fallback

---

## Day 12 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `ONNX`, `Transformers.js v3`, `WebLLM` & `MediaPipe` Trên Trình Duyệt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 1: Trí Tuệ Nhân Tạo Chạy 100% Ngay Trong Trình Duyệt — `TensorFlow.js`, `ONNX Runtime Web`, `Transformers.js v3`, `WebLLM` (`WebGPU`) & `MediaPipe` | Unit: Chạy LLM cục bộ với WebLLM (MLC WebGPU), Đầu ra JSON có cấu trúc, Thị giác 60fps với MediaPipe & Gỡ bẫy mất ngữ cảnh GPU | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp trọn vẹn gỡ băng giọng nói, tìm kiếm ngữ nghĩa và tóm tắt bằng LLM chạy hoàn toàn ngoại tuyến.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (Chạy `WebLLM` Cục Bộ (Phần 2): Ép Đầu Ra JSON Tuân Thủ Lược Đồ Nghiêm Ngặt & Gọi Công Cụ Trình Duyệt Ngoại Tuyến): Biến mô hình nhỏ chạy trên máy khách thành trợ lý trích xuất thông tin hóa đơn và phân loại dữ liệu ; Day 9 (Thị Giác Máy Tính 60fps Với `MediaPipe` (Phần 1): Nhận Diện Khớp Bàn Tay 3D & Lưới Khuôn Mặt Thời Gian Thực Trên GPU): Ánh xạ tọa độ 21 khớp ngón tay từ webcam sang cử chỉ chụm/vuốt điều khiển bản vẽ hoặc trang trình ch; Day 10 (Thị Giác Máy Tính `MediaPipe` (Phần 2): Phân Vùng Tách Người Khỏi Nền Webcam & Hòa Trộn Phông Ảo Mượt Trên Shader): Làm mờ hậu cảnh phòng làm việc ở độ phân giải HD mà vẫn giữ viền tóc mềm mại và tiết kiệm pin laptop; Day 11 (Gỡ Bẫy Thực Tế Khi Chạy AI Phía Trình Duyệt: Sập `GPU Device Lost`, Nóng Máy Di Động & Chiến Lược Hạ Cấp Mượt): Tự động giải phóng mô hình không dùng khỏi VRAM sau 2 phút nhàn rỗi và chuyển dự phòng êm ái khi máy
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói SDK suy luận AI phía khách tự thích ứng phần cứng `ch01_edge_browser_ai_sdk`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Gói SDK suy luận AI phía khách tự thích ứng phần cứng `ch01_edge_browser_ai_sdk`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết hợp trọn vẹn gỡ băng giọng nói, tìm kiếm ngữ nghĩa và tóm tắt bằng LLM chạy hoàn toàn ngoại
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `ONNX`, `Transformers.js v3`, `WebLLM` & `MediaPipe` Trên Trình Duyệt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp trọn vẹn gỡ băng giọng nói, tìm kiếm ngữ nghĩa và tóm tắt bằng LLM chạy hoàn toàn ngoại tuyến.
- Bài 2: Triển khai & kiểm chứng tự động Gói SDK suy luận AI phía khách tự thích ứng phần cứng `ch01_edge_browser_ai_sdk`
- Sản phẩm đầu ra kiểm chứng: Gói SDK suy luận AI phía khách tự thích ứng phần cứng `ch01_edge_browser_ai_sdk`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day12 #review #in_browser_ai #webllm #transformers_js

---

# Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn

## Day 13 — Làm Chủ `Vercel AI SDK` (Phần 1): Đẩy Luồng Văn Bản, Đối Tượng Khóa Lược Đồ `Zod` Từng Phần & Gọi Hàm Có Kiểm Tra Kiểu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Vercel AI SDK, Đầu ra có lược đồ Zod & Generative UI, Định tuyến dự phòng đa nhà cung cấp & Hệ thống Hybrid RRF RAG có trích dẫn | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiển thị cấu trúc dữ liệu hợp lệ từng trường ngay khi đang sinh luồng và xử lý hủy yêu cầu sạch sẽ khi người dùng bấm dừng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Làm Chủ `Vercel AI SDK` (Phần 2): Dựng Giao Diện Tương Tác Động (`Generative UI`) Từ Kết Quả Công Cụ Máy Chủ (Cho phép trợ lý trả về trực tiếp biểu đồ so sánh, thẻ phê duyệt hoặc bảng lọc tương tác thay vì chỉ in văn bản thuần.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tầng gọi mô hình ngôn ngữ đẩy luồng có lược đồ chặt `typed_streaming_ai_client.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tầng gọi mô hình ngôn ngữ đẩy luồng có lược đồ chặt `typed_streaming_ai_client.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiển thị cấu trúc dữ liệu hợp lệ từng trường ngay khi đang sinh luồng và xử lý hủy yêu cầu sạch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Làm Chủ `Vercel AI SDK` (Phần 1): Đẩy Luồng Văn Bản, Đối Tượng Khóa Lược Đồ `Zod` Từng Phần & Gọi Hàm Có Kiểm Tra Kiểu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị cấu trúc dữ liệu hợp lệ từng trường ngay khi đang sinh luồng và xử lý hủy yêu cầu sạch sẽ khi người dùng bấm dừng.
- Bài 2: Triển khai & kiểm chứng tự động Tầng gọi mô hình ngôn ngữ đẩy luồng có lược đồ chặt `typed_streaming_ai_client.ts`
- Sản phẩm đầu ra kiểm chứng: Tầng gọi mô hình ngôn ngữ đẩy luồng có lược đồ chặt `typed_streaming_ai_client.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day13 #vercel_ai_sdk #stream_object_zod #typed_tool_calling

---

## Day 14 — Làm Chủ `Vercel AI SDK` (Phần 2): Dựng Giao Diện Tương Tác Động (`Generative UI`) Từ Kết Quả Công Cụ Máy Chủ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Vercel AI SDK, Đầu ra có lược đồ Zod & Generative UI, Định tuyến dự phòng đa nhà cung cấp & Hệ thống Hybrid RRF RAG có trích dẫn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép trợ lý trả về trực tiếp biểu đồ so sánh, thẻ phê duyệt hoặc bảng lọc tương tác thay vì chỉ in văn bản thuần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Làm Chủ `Vercel AI SDK` (Phần 1): Đẩy Luồng Văn Bản, Đối Tượng Khóa Lược Đồ `Zod` Từng Phần & Gọi Hàm Có Kiểm Tra Kiểu): Hiển thị cấu trúc dữ liệu hợp lệ từng trường ngay khi đang sinh luồng và xử lý hủy yêu cầu sạch sẽ k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Làm Chủ `Full-Stack AI` (Phần 3): Xoay Vòng Khóa & Chuyển Nhà Cung Cấp Dự Phòng Khi Quá Tải `429`/`503` Kèm Ngân Sách Token (Đánh dấu nghỉ tạm thời khóa bị chạm hạn mức và chuyển luồng dự phòng trong nền mà người dùng không hề thấy gián đoạn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trợ lý phân tích nghiệp vụ trả về giao diện sống `typed_generative_ui_copilot.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trợ lý phân tích nghiệp vụ trả về giao diện sống `typed_generative_ui_copilot.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cho phép trợ lý trả về trực tiếp biểu đồ so sánh, thẻ phê duyệt hoặc bảng lọc tương tác thay vì
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Làm Chủ `Vercel AI SDK` (Phần 2): Dựng Giao Diện Tương Tác Động (`Generative UI`) Từ Kết Quả Công Cụ Máy Chủ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép trợ lý trả về trực tiếp biểu đồ so sánh, thẻ phê duyệt hoặc bảng lọc tương tác thay vì chỉ in văn bản thuần.
- Bài 2: Triển khai & kiểm chứng tự động Trợ lý phân tích nghiệp vụ trả về giao diện sống `typed_generative_ui_copilot.tsx`
- Sản phẩm đầu ra kiểm chứng: Trợ lý phân tích nghiệp vụ trả về giao diện sống `typed_generative_ui_copilot.tsx`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day14 #generative_ui #interactive_ai_cards #streaming_ui_state

---

## Day 15 — Làm Chủ `Full-Stack AI` (Phần 3): Xoay Vòng Khóa & Chuyển Nhà Cung Cấp Dự Phòng Khi Quá Tải `429`/`503` Kèm Ngân Sách Token
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Vercel AI SDK, Đầu ra có lược đồ Zod & Generative UI, Định tuyến dự phòng đa nhà cung cấp & Hệ thống Hybrid RRF RAG có trích dẫn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đánh dấu nghỉ tạm thời khóa bị chạm hạn mức và chuyển luồng dự phòng trong nền mà người dùng không hề thấy gián đoạn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Làm Chủ `Vercel AI SDK` (Phần 1): Đẩy Luồng Văn Bản, Đối Tượng Khóa Lược Đồ `Zod` Từng Phần & Gọi Hàm Có Kiểm Tra Kiểu): Hiển thị cấu trúc dữ liệu hợp lệ từng trường ngay khi đang sinh luồng và xử lý hủy yêu cầu sạch sẽ k; Day 14 (Làm Chủ `Vercel AI SDK` (Phần 2): Dựng Giao Diện Tương Tác Động (`Generative UI`) Từ Kết Quả Công Cụ Máy Chủ): Cho phép trợ lý trả về trực tiếp biểu đồ so sánh, thẻ phê duyệt hoặc bảng lọc tương tác thay vì chỉ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Kỹ Nghệ `Hybrid RAG` (Phần 1): Cắt Nhỏ Tài Liệu Theo Cấu Trúc Đề Mục/AST & Tối Ưu Chỉ Mục Tìm Kiếm `pgvector HNSW` (Giữ trọn vẹn ngữ cảnh khối mã và bảng biểu trong cùng một đoạn cắt kèm siêu dữ liệu phân quyền tổ chức.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cổng điều phối đa nhà cung cấp AI chịu lỗi và kiểm soát chi phí `resilient_ai_model_router.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Cổng điều phối đa nhà cung cấp AI chịu lỗi và kiểm soát chi phí `resilient_ai_model_router.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đánh dấu nghỉ tạm thời khóa bị chạm hạn mức và chuyển luồng dự phòng trong nền mà người dùng kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Làm Chủ `Full-Stack AI` (Phần 3): Xoay Vòng Khóa & Chuyển Nhà Cung Cấp Dự Phòng Khi Quá Tải `429`/`503` Kèm Ngân Sách Token
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đánh dấu nghỉ tạm thời khóa bị chạm hạn mức và chuyển luồng dự phòng trong nền mà người dùng không hề thấy gián đoạn.
- Bài 2: Triển khai & kiểm chứng tự động Cổng điều phối đa nhà cung cấp AI chịu lỗi và kiểm soát chi phí `resilient_ai_model_router.ts`
- Sản phẩm đầu ra kiểm chứng: Cổng điều phối đa nhà cung cấp AI chịu lỗi và kiểm soát chi phí `resilient_ai_model_router.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day15 #provider_failover #token_budgeting #rate_limit_cooldown

---

## Day 16 — Kỹ Nghệ `Hybrid RAG` (Phần 1): Cắt Nhỏ Tài Liệu Theo Cấu Trúc Đề Mục/AST & Tối Ưu Chỉ Mục Tìm Kiếm `pgvector HNSW`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Vercel AI SDK, Đầu ra có lược đồ Zod & Generative UI, Định tuyến dự phòng đa nhà cung cấp & Hệ thống Hybrid RRF RAG có trích dẫn | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giữ trọn vẹn ngữ cảnh khối mã và bảng biểu trong cùng một đoạn cắt kèm siêu dữ liệu phân quyền tổ chức.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Làm Chủ `Vercel AI SDK` (Phần 1): Đẩy Luồng Văn Bản, Đối Tượng Khóa Lược Đồ `Zod` Từng Phần & Gọi Hàm Có Kiểm Tra Kiểu): Hiển thị cấu trúc dữ liệu hợp lệ từng trường ngay khi đang sinh luồng và xử lý hủy yêu cầu sạch sẽ k; Day 14 (Làm Chủ `Vercel AI SDK` (Phần 2): Dựng Giao Diện Tương Tác Động (`Generative UI`) Từ Kết Quả Công Cụ Máy Chủ): Cho phép trợ lý trả về trực tiếp biểu đồ so sánh, thẻ phê duyệt hoặc bảng lọc tương tác thay vì chỉ ; Day 15 (Làm Chủ `Full-Stack AI` (Phần 3): Xoay Vòng Khóa & Chuyển Nhà Cung Cấp Dự Phòng Khi Quá Tải `429`/`503` Kèm Ngân Sách Token): Đánh dấu nghỉ tạm thời khóa bị chạm hạn mức và chuyển luồng dự phòng trong nền mà người dùng không h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Kỹ Nghệ `Hybrid RAG` (Phần 2): Hợp Nhất Xếp Hạng `Reciprocal Rank Fusion (RRF)` Giữa Tìm Kiếm Vector Ngữ Nghĩa Và Từ Khóa `BM25` (Khắc phục triệt để điểm mù của tìm kiếm vector khi người dùng tra cứu chính xác mã lỗi, tên hàm hoặc số hiệu văn bản.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Đường ống băm nhỏ cấu trúc tài liệu và lập chỉ mục vector `structured_pgvector_ingestor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Đường ống băm nhỏ cấu trúc tài liệu và lập chỉ mục vector `structured_pgvector_ingestor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giữ trọn vẹn ngữ cảnh khối mã và bảng biểu trong cùng một đoạn cắt kèm siêu dữ liệu phân quyền
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kỹ Nghệ `Hybrid RAG` (Phần 1): Cắt Nhỏ Tài Liệu Theo Cấu Trúc Đề Mục/AST & Tối Ưu Chỉ Mục Tìm Kiếm `pgvector HNSW`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ trọn vẹn ngữ cảnh khối mã và bảng biểu trong cùng một đoạn cắt kèm siêu dữ liệu phân quyền tổ chức.
- Bài 2: Triển khai & kiểm chứng tự động Đường ống băm nhỏ cấu trúc tài liệu và lập chỉ mục vector `structured_pgvector_ingestor.ts`
- Sản phẩm đầu ra kiểm chứng: Đường ống băm nhỏ cấu trúc tài liệu và lập chỉ mục vector `structured_pgvector_ingestor.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day16 #ast_doc_chunking #pgvector_hnsw #embedding_pipelines

---

## Day 17 — Kỹ Nghệ `Hybrid RAG` (Phần 2): Hợp Nhất Xếp Hạng `Reciprocal Rank Fusion (RRF)` Giữa Tìm Kiếm Vector Ngữ Nghĩa Và Từ Khóa `BM25`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Vercel AI SDK, Đầu ra có lược đồ Zod & Generative UI, Định tuyến dự phòng đa nhà cung cấp & Hệ thống Hybrid RRF RAG có trích dẫn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khắc phục triệt để điểm mù của tìm kiếm vector khi người dùng tra cứu chính xác mã lỗi, tên hàm hoặc số hiệu văn bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Làm Chủ `Vercel AI SDK` (Phần 1): Đẩy Luồng Văn Bản, Đối Tượng Khóa Lược Đồ `Zod` Từng Phần & Gọi Hàm Có Kiểm Tra Kiểu): Hiển thị cấu trúc dữ liệu hợp lệ từng trường ngay khi đang sinh luồng và xử lý hủy yêu cầu sạch sẽ k; Day 14 (Làm Chủ `Vercel AI SDK` (Phần 2): Dựng Giao Diện Tương Tác Động (`Generative UI`) Từ Kết Quả Công Cụ Máy Chủ): Cho phép trợ lý trả về trực tiếp biểu đồ so sánh, thẻ phê duyệt hoặc bảng lọc tương tác thay vì chỉ ; Day 15 (Làm Chủ `Full-Stack AI` (Phần 3): Xoay Vòng Khóa & Chuyển Nhà Cung Cấp Dự Phòng Khi Quá Tải `429`/`503` Kèm Ngân Sách Token): Đánh dấu nghỉ tạm thời khóa bị chạm hạn mức và chuyển luồng dự phòng trong nền mà người dùng không h; Day 16 (Kỹ Nghệ `Hybrid RAG` (Phần 1): Cắt Nhỏ Tài Liệu Theo Cấu Trúc Đề Mục/AST & Tối Ưu Chỉ Mục Tìm Kiếm `pgvector HNSW`): Giữ trọn vẹn ngữ cảnh khối mã và bảng biểu trong cùng một đoạn cắt kèm siêu dữ liệu phân quyền tổ ch
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Kỹ Nghệ `Hybrid RAG` (Phần 3): Xếp Hạng Lại Độ Liên Quan Bằng `Cross-Encoder` & Bắt Buộc Gắn Trích Dẫn Đoạn Gốc Kiểm Chứng (Đối chiếu từng câu trả lời với đoạn tài liệu nguồn để triệt tiêu hiện tượng tự suy diễn ngoài văn bản cho phép.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ truy xuất lai kết hợp ngữ nghĩa và từ khóa tốc độ cao `hybrid_rrf_retriever.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Động cơ truy xuất lai kết hợp ngữ nghĩa và từ khóa tốc độ cao `hybrid_rrf_retriever.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Khắc phục triệt để điểm mù của tìm kiếm vector khi người dùng tra cứu chính xác mã lỗi, tên hàm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kỹ Nghệ `Hybrid RAG` (Phần 2): Hợp Nhất Xếp Hạng `Reciprocal Rank Fusion (RRF)` Giữa Tìm Kiếm Vector Ngữ Nghĩa Và Từ Khóa `BM25`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khắc phục triệt để điểm mù của tìm kiếm vector khi người dùng tra cứu chính xác mã lỗi, tên hàm hoặc số hiệu văn bản.
- Bài 2: Triển khai & kiểm chứng tự động Động cơ truy xuất lai kết hợp ngữ nghĩa và từ khóa tốc độ cao `hybrid_rrf_retriever.ts`
- Sản phẩm đầu ra kiểm chứng: Động cơ truy xuất lai kết hợp ngữ nghĩa và từ khóa tốc độ cao `hybrid_rrf_retriever.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day17 #hybrid_rag #reciprocal_rank_fusion #bm25_lexical_search

---

## Day 18 — Kỹ Nghệ `Hybrid RAG` (Phần 3): Xếp Hạng Lại Độ Liên Quan Bằng `Cross-Encoder` & Bắt Buộc Gắn Trích Dẫn Đoạn Gốc Kiểm Chứng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Vercel AI SDK, Đầu ra có lược đồ Zod & Generative UI, Định tuyến dự phòng đa nhà cung cấp & Hệ thống Hybrid RRF RAG có trích dẫn | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đối chiếu từng câu trả lời với đoạn tài liệu nguồn để triệt tiêu hiện tượng tự suy diễn ngoài văn bản cho phép.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Làm Chủ `Vercel AI SDK` (Phần 2): Dựng Giao Diện Tương Tác Động (`Generative UI`) Từ Kết Quả Công Cụ Máy Chủ): Cho phép trợ lý trả về trực tiếp biểu đồ so sánh, thẻ phê duyệt hoặc bảng lọc tương tác thay vì chỉ ; Day 15 (Làm Chủ `Full-Stack AI` (Phần 3): Xoay Vòng Khóa & Chuyển Nhà Cung Cấp Dự Phòng Khi Quá Tải `429`/`503` Kèm Ngân Sách Token): Đánh dấu nghỉ tạm thời khóa bị chạm hạn mức và chuyển luồng dự phòng trong nền mà người dùng không h; Day 16 (Kỹ Nghệ `Hybrid RAG` (Phần 1): Cắt Nhỏ Tài Liệu Theo Cấu Trúc Đề Mục/AST & Tối Ưu Chỉ Mục Tìm Kiếm `pgvector HNSW`): Giữ trọn vẹn ngữ cảnh khối mã và bảng biểu trong cùng một đoạn cắt kèm siêu dữ liệu phân quyền tổ ch; Day 17 (Kỹ Nghệ `Hybrid RAG` (Phần 2): Hợp Nhất Xếp Hạng `Reciprocal Rank Fusion (RRF)` Giữa Tìm Kiếm Vector Ngữ Nghĩa Và Từ Khóa `BM25`): Khắc phục triệt để điểm mù của tìm kiếm vector khi người dùng tra cứu chính xác mã lỗi, tên hàm hoặc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Kỹ Nghệ `Hybrid RAG` (Phần 4): Bộ Nhớ Đệm Ngữ Nghĩa (`Semantic Cache`) Giảm 50% Chi Phí & Phân Quyền Đoạn Trích Theo Người Dùng (Đảm bảo bộ đệm và truy vấn vector luôn áp bộ lọc quyền hạn trước khi trả kết quả, không bao giờ lộ tài liệu phòng ban kh)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống hỏi đáp tài liệu có liên kết nhảy thẳng tới đoạn trích gốc `citation_grounded_rag.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ thống hỏi đáp tài liệu có liên kết nhảy thẳng tới đoạn trích gốc `citation_grounded_rag.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đối chiếu từng câu trả lời với đoạn tài liệu nguồn để triệt tiêu hiện tượng tự suy diễn ngoài v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kỹ Nghệ `Hybrid RAG` (Phần 3): Xếp Hạng Lại Độ Liên Quan Bằng `Cross-Encoder` & Bắt Buộc Gắn Trích Dẫn Đoạn Gốc Kiểm Chứng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đối chiếu từng câu trả lời với đoạn tài liệu nguồn để triệt tiêu hiện tượng tự suy diễn ngoài văn bản cho phép.
- Bài 2: Triển khai & kiểm chứng tự động Hệ thống hỏi đáp tài liệu có liên kết nhảy thẳng tới đoạn trích gốc `citation_grounded_rag.ts`
- Sản phẩm đầu ra kiểm chứng: Hệ thống hỏi đáp tài liệu có liên kết nhảy thẳng tới đoạn trích gốc `citation_grounded_rag.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day18 #cross_encoder_rerank #grounded_citations #faithfulness_check

---

## Day 19 — Kỹ Nghệ `Hybrid RAG` (Phần 4): Bộ Nhớ Đệm Ngữ Nghĩa (`Semantic Cache`) Giảm 50% Chi Phí & Phân Quyền Đoạn Trích Theo Người Dùng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Vercel AI SDK, Đầu ra có lược đồ Zod & Generative UI, Định tuyến dự phòng đa nhà cung cấp & Hệ thống Hybrid RRF RAG có trích dẫn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo bộ đệm và truy vấn vector luôn áp bộ lọc quyền hạn trước khi trả kết quả, không bao giờ lộ tài liệu phòng ban khác.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (Làm Chủ `Full-Stack AI` (Phần 3): Xoay Vòng Khóa & Chuyển Nhà Cung Cấp Dự Phòng Khi Quá Tải `429`/`503` Kèm Ngân Sách Token): Đánh dấu nghỉ tạm thời khóa bị chạm hạn mức và chuyển luồng dự phòng trong nền mà người dùng không h; Day 16 (Kỹ Nghệ `Hybrid RAG` (Phần 1): Cắt Nhỏ Tài Liệu Theo Cấu Trúc Đề Mục/AST & Tối Ưu Chỉ Mục Tìm Kiếm `pgvector HNSW`): Giữ trọn vẹn ngữ cảnh khối mã và bảng biểu trong cùng một đoạn cắt kèm siêu dữ liệu phân quyền tổ ch; Day 17 (Kỹ Nghệ `Hybrid RAG` (Phần 2): Hợp Nhất Xếp Hạng `Reciprocal Rank Fusion (RRF)` Giữa Tìm Kiếm Vector Ngữ Nghĩa Và Từ Khóa `BM25`): Khắc phục triệt để điểm mù của tìm kiếm vector khi người dùng tra cứu chính xác mã lỗi, tên hàm hoặc; Day 18 (Kỹ Nghệ `Hybrid RAG` (Phần 3): Xếp Hạng Lại Độ Liên Quan Bằng `Cross-Encoder` & Bắt Buộc Gắn Trích Dẫn Đoạn Gốc Kiểm Chứng): Đối chiếu từng câu trả lời với đoạn tài liệu nguồn để triệt tiêu hiện tượng tự suy diễn ngoài văn bả
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tầng đệm ngữ nghĩa có cô lập quyền truy cập chặt chẽ `acl_semantic_rag_cache.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tầng đệm ngữ nghĩa có cô lập quyền truy cập chặt chẽ `acl_semantic_rag_cache.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đảm bảo bộ đệm và truy vấn vector luôn áp bộ lọc quyền hạn trước khi trả kết quả, không bao giờ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kỹ Nghệ `Hybrid RAG` (Phần 4): Bộ Nhớ Đệm Ngữ Nghĩa (`Semantic Cache`) Giảm 50% Chi Phí & Phân Quyền Đoạn Trích Theo Người Dùng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo bộ đệm và truy vấn vector luôn áp bộ lọc quyền hạn trước khi trả kết quả, không bao giờ lộ tài liệu phòng ban khác.
- Bài 2: Triển khai & kiểm chứng tự động Tầng đệm ngữ nghĩa có cô lập quyền truy cập chặt chẽ `acl_semantic_rag_cache.ts`
- Sản phẩm đầu ra kiểm chứng: Tầng đệm ngữ nghĩa có cô lập quyền truy cập chặt chẽ `acl_semantic_rag_cache.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day19 #semantic_caching #permission_filtered_rag #latency_cost_opt

---

## Day 20 — Hệ Đa Tác Tử Với `LangGraph.js` (Phần 1): Đồ Thị Máy Trạng Thái Có Chu Trình Lập Kế Hoạch – Thực Thi – Tự Kiểm Tra Sửa Lỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giới hạn số vòng lặp tự sửa tối đa và chuyển trạng thái tường minh giữa các tác tử chuyên trách có kiểm tra kiểu.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Hệ Đa Tác Tử `LangGraph.js` (Phần 2): Lưu Bền Trạng Thái `Checkpointer` & Đóng Băng Chờ Con Người Phê Duyệt (`Human-in-the-Loop`) (Tạm dừng luồng trước thao tác nhạy cảm (gửi thư đối tác, sửa dữ liệu sản xuất) chờ người quản lý bấm duyệt rồi mới chạy )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Đồ thị tác tử tự viết và tự chạy kiểm thử xác minh kết quả `langgraph_self_correcting_agent.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Đồ thị tác tử tự viết và tự chạy kiểm thử xác minh kết quả `langgraph_self_correcting_agent.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giới hạn số vòng lặp tự sửa tối đa và chuyển trạng thái tường minh giữa các tác tử chuyên trách
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Hệ Đa Tác Tử Với `LangGraph.js` (Phần 1): Đồ Thị Máy Trạng Thái Có Chu Trình Lập Kế Hoạch – Thực Thi – Tự Kiểm Tra Sửa Lỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giới hạn số vòng lặp tự sửa tối đa và chuyển trạng thái tường minh giữa các tác tử chuyên trách có kiểm tra kiểu.
- Bài 2: Triển khai & kiểm chứng tự động Đồ thị tác tử tự viết và tự chạy kiểm thử xác minh kết quả `langgraph_self_correcting_agent.ts`
- Sản phẩm đầu ra kiểm chứng: Đồ thị tác tử tự viết và tự chạy kiểm thử xác minh kết quả `langgraph_self_correcting_agent.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day20 #langgraph_js #cyclic_agent_graphs #multi_agent_routing

---

## Day 21 — Hệ Đa Tác Tử `LangGraph.js` (Phần 2): Lưu Bền Trạng Thái `Checkpointer` & Đóng Băng Chờ Con Người Phê Duyệt (`Human-in-the-Loop`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạm dừng luồng trước thao tác nhạy cảm (gửi thư đối tác, sửa dữ liệu sản xuất) chờ người quản lý bấm duyệt rồi mới chạy tiếp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Hệ Đa Tác Tử Với `LangGraph.js` (Phần 1): Đồ Thị Máy Trạng Thái Có Chu Trình Lập Kế Hoạch – Thực Thi – Tự Kiểm Tra Sửa Lỗi): Giới hạn số vòng lặp tự sửa tối đa và chuyển trạng thái tường minh giữa các tác tử chuyên trách có k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Chuẩn `Model Context Protocol` (Phần 1): Xây Dựng `MCP Server` Cục Bộ Qua `stdio` Cung Cấp Công Cụ, Tài Nguyên & Khung Lời Nhắc (Thiết kế lược đồ công cụ rõ nghĩa và khóa phạm vi đọc tệp an toàn để mọi IDE và trợ lý AI kết nối sử dụng ngay lập tức.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống điều phối tác tử có cổng phê duyệt an toàn `langgraph_hitl_orchestrator.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ thống điều phối tác tử có cổng phê duyệt an toàn `langgraph_hitl_orchestrator.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tạm dừng luồng trước thao tác nhạy cảm (gửi thư đối tác, sửa dữ liệu sản xuất) chờ người quản l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Hệ Đa Tác Tử `LangGraph.js` (Phần 2): Lưu Bền Trạng Thái `Checkpointer` & Đóng Băng Chờ Con Người Phê Duyệt (`Human-in-the-Loop`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạm dừng luồng trước thao tác nhạy cảm (gửi thư đối tác, sửa dữ liệu sản xuất) chờ người quản lý bấm duyệt rồi mới chạy tiếp.
- Bài 2: Triển khai & kiểm chứng tự động Hệ thống điều phối tác tử có cổng phê duyệt an toàn `langgraph_hitl_orchestrator.ts`
- Sản phẩm đầu ra kiểm chứng: Hệ thống điều phối tác tử có cổng phê duyệt an toàn `langgraph_hitl_orchestrator.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day21 #stateful_checkpointer #human_in_the_loop #agent_time_travel

---

## Day 22 — Chuẩn `Model Context Protocol` (Phần 1): Xây Dựng `MCP Server` Cục Bộ Qua `stdio` Cung Cấp Công Cụ, Tài Nguyên & Khung Lời Nhắc
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế lược đồ công cụ rõ nghĩa và khóa phạm vi đọc tệp an toàn để mọi IDE và trợ lý AI kết nối sử dụng ngay lập tức.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Hệ Đa Tác Tử Với `LangGraph.js` (Phần 1): Đồ Thị Máy Trạng Thái Có Chu Trình Lập Kế Hoạch – Thực Thi – Tự Kiểm Tra Sửa Lỗi): Giới hạn số vòng lặp tự sửa tối đa và chuyển trạng thái tường minh giữa các tác tử chuyên trách có k; Day 21 (Hệ Đa Tác Tử `LangGraph.js` (Phần 2): Lưu Bền Trạng Thái `Checkpointer` & Đóng Băng Chờ Con Người Phê Duyệt (`Human-in-the-Loop`)): Tạm dừng luồng trước thao tác nhạy cảm (gửi thư đối tác, sửa dữ liệu sản xuất) chờ người quản lý bấm
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Chuẩn `MCP` (Phần 2): Triển Khai Máy Chủ `MCP` Từ Xa Qua `Streamable HTTP`, Xác Thực Phiên Tổ Chức & Phân Trang Tài Nguyên (Phục vụ công cụ doanh nghiệp tập trung cho nhiều phòng ban qua HTTP chuẩn có kiểm soát quyền hạn và giới hạn tốc độ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy chủ `MCP` tra cứu kho tài liệu và cơ sở dữ liệu chỉ đọc `local_knowledge_mcp_server.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Máy chủ `MCP` tra cứu kho tài liệu và cơ sở dữ liệu chỉ đọc `local_knowledge_mcp_server.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thiết kế lược đồ công cụ rõ nghĩa và khóa phạm vi đọc tệp an toàn để mọi IDE và trợ lý AI kết n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chuẩn `Model Context Protocol` (Phần 1): Xây Dựng `MCP Server` Cục Bộ Qua `stdio` Cung Cấp Công Cụ, Tài Nguyên & Khung Lời Nhắc
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế lược đồ công cụ rõ nghĩa và khóa phạm vi đọc tệp an toàn để mọi IDE và trợ lý AI kết nối sử dụng ngay lập tức.
- Bài 2: Triển khai & kiểm chứng tự động Máy chủ `MCP` tra cứu kho tài liệu và cơ sở dữ liệu chỉ đọc `local_knowledge_mcp_server.ts`
- Sản phẩm đầu ra kiểm chứng: Máy chủ `MCP` tra cứu kho tài liệu và cơ sở dữ liệu chỉ đọc `local_knowledge_mcp_server.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day22 #model_context_protocol #mcp_server_sdk #stdio_jsonrpc_mcp

---

## Day 23 — Chuẩn `MCP` (Phần 2): Triển Khai Máy Chủ `MCP` Từ Xa Qua `Streamable HTTP`, Xác Thực Phiên Tổ Chức & Phân Trang Tài Nguyên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phục vụ công cụ doanh nghiệp tập trung cho nhiều phòng ban qua HTTP chuẩn có kiểm soát quyền hạn và giới hạn tốc độ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Hệ Đa Tác Tử Với `LangGraph.js` (Phần 1): Đồ Thị Máy Trạng Thái Có Chu Trình Lập Kế Hoạch – Thực Thi – Tự Kiểm Tra Sửa Lỗi): Giới hạn số vòng lặp tự sửa tối đa và chuyển trạng thái tường minh giữa các tác tử chuyên trách có k; Day 21 (Hệ Đa Tác Tử `LangGraph.js` (Phần 2): Lưu Bền Trạng Thái `Checkpointer` & Đóng Băng Chờ Con Người Phê Duyệt (`Human-in-the-Loop`)): Tạm dừng luồng trước thao tác nhạy cảm (gửi thư đối tác, sửa dữ liệu sản xuất) chờ người quản lý bấm; Day 22 (Chuẩn `Model Context Protocol` (Phần 1): Xây Dựng `MCP Server` Cục Bộ Qua `stdio` Cung Cấp Công Cụ, Tài Nguyên & Khung Lời Nhắc): Thiết kế lược đồ công cụ rõ nghĩa và khóa phạm vi đọc tệp an toàn để mọi IDE và trợ lý AI kết nối sử
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Chuẩn `MCP` (Phần 3): Tự Viết `MCP Client` Khám Phá Năng Lực Đa Máy Chủ, Quản Lý Thời Gian Chờ & Thu Hồi Tiến Trình Con Sạch (Kết nối đồng thời nhiều máy chủ MCP độc lập, chuyển đổi danh mục công cụ sang định dạng gọi hàm của LLM không rò rỉ tài )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `Streamable HTTP MCP` đa người dùng bảo mật `remote_streamable_mcp_server.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Dịch vụ `Streamable HTTP MCP` đa người dùng bảo mật `remote_streamable_mcp_server.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Phục vụ công cụ doanh nghiệp tập trung cho nhiều phòng ban qua HTTP chuẩn có kiểm soát quyền hạ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chuẩn `MCP` (Phần 2): Triển Khai Máy Chủ `MCP` Từ Xa Qua `Streamable HTTP`, Xác Thực Phiên Tổ Chức & Phân Trang Tài Nguyên
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phục vụ công cụ doanh nghiệp tập trung cho nhiều phòng ban qua HTTP chuẩn có kiểm soát quyền hạn và giới hạn tốc độ.
- Bài 2: Triển khai & kiểm chứng tự động Dịch vụ `Streamable HTTP MCP` đa người dùng bảo mật `remote_streamable_mcp_server.ts`
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `Streamable HTTP MCP` đa người dùng bảo mật `remote_streamable_mcp_server.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day23 #streamable_http_mcp #remote_mcp_auth #mcp_resource_paging

---

## Day 24 — Chuẩn `MCP` (Phần 3): Tự Viết `MCP Client` Khám Phá Năng Lực Đa Máy Chủ, Quản Lý Thời Gian Chờ & Thu Hồi Tiến Trình Con Sạch
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối đồng thời nhiều máy chủ MCP độc lập, chuyển đổi danh mục công cụ sang định dạng gọi hàm của LLM không rò rỉ tài nguyên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Hệ Đa Tác Tử Với `LangGraph.js` (Phần 1): Đồ Thị Máy Trạng Thái Có Chu Trình Lập Kế Hoạch – Thực Thi – Tự Kiểm Tra Sửa Lỗi): Giới hạn số vòng lặp tự sửa tối đa và chuyển trạng thái tường minh giữa các tác tử chuyên trách có k; Day 21 (Hệ Đa Tác Tử `LangGraph.js` (Phần 2): Lưu Bền Trạng Thái `Checkpointer` & Đóng Băng Chờ Con Người Phê Duyệt (`Human-in-the-Loop`)): Tạm dừng luồng trước thao tác nhạy cảm (gửi thư đối tác, sửa dữ liệu sản xuất) chờ người quản lý bấm; Day 22 (Chuẩn `Model Context Protocol` (Phần 1): Xây Dựng `MCP Server` Cục Bộ Qua `stdio` Cung Cấp Công Cụ, Tài Nguyên & Khung Lời Nhắc): Thiết kế lược đồ công cụ rõ nghĩa và khóa phạm vi đọc tệp an toàn để mọi IDE và trợ lý AI kết nối sử; Day 23 (Chuẩn `MCP` (Phần 2): Triển Khai Máy Chủ `MCP` Từ Xa Qua `Streamable HTTP`, Xác Thực Phiên Tổ Chức & Phân Trang Tài Nguyên): Phục vụ công cụ doanh nghiệp tập trung cho nhiều phòng ban qua HTTP chuẩn có kiểm soát quyền hạn và 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Đo Lường Định Lượng Chất Lượng Hệ Thống AI Với `AI Evals`: Bộ Đề Chuẩn Vàng, Chấm Điểm Tất Định & So Sánh Phiên Bản Trên CI (Chạy tự động 50 ca kiểm định thực tế mỗi khi sửa lời nhắc hoặc đổi mô hình để đảm bảo độ chính xác không bao giờ suy giả)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ máy khách điều phối đa máy chủ `MCP` bền bỉ `multi_server_mcp_client.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ máy khách điều phối đa máy chủ `MCP` bền bỉ `multi_server_mcp_client.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết nối đồng thời nhiều máy chủ MCP độc lập, chuyển đổi danh mục công cụ sang định dạng gọi hàm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chuẩn `MCP` (Phần 3): Tự Viết `MCP Client` Khám Phá Năng Lực Đa Máy Chủ, Quản Lý Thời Gian Chờ & Thu Hồi Tiến Trình Con Sạch
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối đồng thời nhiều máy chủ MCP độc lập, chuyển đổi danh mục công cụ sang định dạng gọi hàm của LLM không rò rỉ tài nguyên.
- Bài 2: Triển khai & kiểm chứng tự động Bộ máy khách điều phối đa máy chủ `MCP` bền bỉ `multi_server_mcp_client.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ máy khách điều phối đa máy chủ `MCP` bền bỉ `multi_server_mcp_client.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day24 #mcp_client_host #tool_discovery_rpc #agent_tool_router

---

## Day 25 — Đo Lường Định Lượng Chất Lượng Hệ Thống AI Với `AI Evals`: Bộ Đề Chuẩn Vàng, Chấm Điểm Tất Định & So Sánh Phiên Bản Trên CI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy tự động 50 ca kiểm định thực tế mỗi khi sửa lời nhắc hoặc đổi mô hình để đảm bảo độ chính xác không bao giờ suy giảm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 21 (Hệ Đa Tác Tử `LangGraph.js` (Phần 2): Lưu Bền Trạng Thái `Checkpointer` & Đóng Băng Chờ Con Người Phê Duyệt (`Human-in-the-Loop`)): Tạm dừng luồng trước thao tác nhạy cảm (gửi thư đối tác, sửa dữ liệu sản xuất) chờ người quản lý bấm; Day 22 (Chuẩn `Model Context Protocol` (Phần 1): Xây Dựng `MCP Server` Cục Bộ Qua `stdio` Cung Cấp Công Cụ, Tài Nguyên & Khung Lời Nhắc): Thiết kế lược đồ công cụ rõ nghĩa và khóa phạm vi đọc tệp an toàn để mọi IDE và trợ lý AI kết nối sử; Day 23 (Chuẩn `MCP` (Phần 2): Triển Khai Máy Chủ `MCP` Từ Xa Qua `Streamable HTTP`, Xác Thực Phiên Tổ Chức & Phân Trang Tài Nguyên): Phục vụ công cụ doanh nghiệp tập trung cho nhiều phòng ban qua HTTP chuẩn có kiểm soát quyền hạn và ; Day 24 (Chuẩn `MCP` (Phần 3): Tự Viết `MCP Client` Khám Phá Năng Lực Đa Máy Chủ, Quản Lý Thời Gian Chờ & Thu Hồi Tiến Trình Con Sạch): Kết nối đồng thời nhiều máy chủ MCP độc lập, chuyển đổi danh mục công cụ sang định dạng gọi hàm của 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Lá Chắn An Toàn Cho Ứng Dụng AI: Lọc Dữ Liệu Nhạy Cảm `PII`, Phòng Chống `Indirect Prompt Injection` & Truy Vết `OpenTelemetry GenAI` (Cách ly nội dung bên ngoài không đáng tin cậy khỏi quyền gọi công cụ nhạy cảm và giám sát chi phí từng bước suy luận.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung chấm điểm hồi quy tự động cho ứng dụng RAG và Agent `ai_evals_regression_runner.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung chấm điểm hồi quy tự động cho ứng dụng RAG và Agent `ai_evals_regression_runner.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chạy tự động 50 ca kiểm định thực tế mỗi khi sửa lời nhắc hoặc đổi mô hình để đảm bảo độ chính
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đo Lường Định Lượng Chất Lượng Hệ Thống AI Với `AI Evals`: Bộ Đề Chuẩn Vàng, Chấm Điểm Tất Định & So Sánh Phiên Bản Trên CI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy tự động 50 ca kiểm định thực tế mỗi khi sửa lời nhắc hoặc đổi mô hình để đảm bảo độ chính xác không bao giờ suy giảm.
- Bài 2: Triển khai & kiểm chứng tự động Khung chấm điểm hồi quy tự động cho ứng dụng RAG và Agent `ai_evals_regression_runner.ts`
- Sản phẩm đầu ra kiểm chứng: Khung chấm điểm hồi quy tự động cho ứng dụng RAG và Agent `ai_evals_regression_runner.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day25 #ai_evals_ci #golden_dataset_testing #rag_quality_metrics

---

## Day 26 — Lá Chắn An Toàn Cho Ứng Dụng AI: Lọc Dữ Liệu Nhạy Cảm `PII`, Phòng Chống `Indirect Prompt Injection` & Truy Vết `OpenTelemetry GenAI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cách ly nội dung bên ngoài không đáng tin cậy khỏi quyền gọi công cụ nhạy cảm và giám sát chi phí từng bước suy luận.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 22 (Chuẩn `Model Context Protocol` (Phần 1): Xây Dựng `MCP Server` Cục Bộ Qua `stdio` Cung Cấp Công Cụ, Tài Nguyên & Khung Lời Nhắc): Thiết kế lược đồ công cụ rõ nghĩa và khóa phạm vi đọc tệp an toàn để mọi IDE và trợ lý AI kết nối sử; Day 23 (Chuẩn `MCP` (Phần 2): Triển Khai Máy Chủ `MCP` Từ Xa Qua `Streamable HTTP`, Xác Thực Phiên Tổ Chức & Phân Trang Tài Nguyên): Phục vụ công cụ doanh nghiệp tập trung cho nhiều phòng ban qua HTTP chuẩn có kiểm soát quyền hạn và ; Day 24 (Chuẩn `MCP` (Phần 3): Tự Viết `MCP Client` Khám Phá Năng Lực Đa Máy Chủ, Quản Lý Thời Gian Chờ & Thu Hồi Tiến Trình Con Sạch): Kết nối đồng thời nhiều máy chủ MCP độc lập, chuyển đổi danh mục công cụ sang định dạng gọi hàm của ; Day 25 (Đo Lường Định Lượng Chất Lượng Hệ Thống AI Với `AI Evals`: Bộ Đề Chuẩn Vàng, Chấm Điểm Tất Định & So Sánh Phiên Bản Trên CI): Chạy tự động 50 ca kiểm định thực tế mỗi khi sửa lời nhắc hoặc đổi mô hình để đảm bảo độ chính xác k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `Vercel AI SDK`, `Hybrid RRF RAG`, `LangGraph.js`, Cặp `MCP` Server–Client & `AI Evals` (Tổng hợp kiến trúc trợ lý AI cấp doanh nghiệp minh bạch trích dẫn, có con người kiểm soát và đo lường được.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cổng rào chắn bảo mật đầu vào/đầu ra và quan sát hệ thống AI `ai_guardrails_otel_shield.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Cổng rào chắn bảo mật đầu vào/đầu ra và quan sát hệ thống AI `ai_guardrails_otel_shield.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cách ly nội dung bên ngoài không đáng tin cậy khỏi quyền gọi công cụ nhạy cảm và giám sát chi p
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Lá Chắn An Toàn Cho Ứng Dụng AI: Lọc Dữ Liệu Nhạy Cảm `PII`, Phòng Chống `Indirect Prompt Injection` & Truy Vết `OpenTelemetry GenAI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cách ly nội dung bên ngoài không đáng tin cậy khỏi quyền gọi công cụ nhạy cảm và giám sát chi phí từng bước suy luận.
- Bài 2: Triển khai & kiểm chứng tự động Cổng rào chắn bảo mật đầu vào/đầu ra và quan sát hệ thống AI `ai_guardrails_otel_shield.ts`
- Sản phẩm đầu ra kiểm chứng: Cổng rào chắn bảo mật đầu vào/đầu ra và quan sát hệ thống AI `ai_guardrails_otel_shield.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day26 #prompt_injection_shield #otel_genai_tracing #pii_output_filter

---

## Day 27 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `Vercel AI SDK`, `Hybrid RRF RAG`, `LangGraph.js`, Cặp `MCP` Server–Client & `AI Evals`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 2: Kỹ Nghệ `Full-Stack AI`, `Hybrid RAG`, Hệ Đa Tác Tử `LangGraph.js`, Giao Thức `MCP` (Server & Client), `AI Evals` & Lá Chắn An Toàn | Unit: Đồ thị tác tử có trạng thái LangGraph.js, Xây dựng cả MCP Server lẫn MCP Client, Khung chấm điểm AI Evals & Lá chắn chống tiêm lệnh | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp kiến trúc trợ lý AI cấp doanh nghiệp minh bạch trích dẫn, có con người kiểm soát và đo lường được.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Chuẩn `MCP` (Phần 2): Triển Khai Máy Chủ `MCP` Từ Xa Qua `Streamable HTTP`, Xác Thực Phiên Tổ Chức & Phân Trang Tài Nguyên): Phục vụ công cụ doanh nghiệp tập trung cho nhiều phòng ban qua HTTP chuẩn có kiểm soát quyền hạn và ; Day 24 (Chuẩn `MCP` (Phần 3): Tự Viết `MCP Client` Khám Phá Năng Lực Đa Máy Chủ, Quản Lý Thời Gian Chờ & Thu Hồi Tiến Trình Con Sạch): Kết nối đồng thời nhiều máy chủ MCP độc lập, chuyển đổi danh mục công cụ sang định dạng gọi hàm của ; Day 25 (Đo Lường Định Lượng Chất Lượng Hệ Thống AI Với `AI Evals`: Bộ Đề Chuẩn Vàng, Chấm Điểm Tất Định & So Sánh Phiên Bản Trên CI): Chạy tự động 50 ca kiểm định thực tế mỗi khi sửa lời nhắc hoặc đổi mô hình để đảm bảo độ chính xác k; Day 26 (Lá Chắn An Toàn Cho Ứng Dụng AI: Lọc Dữ Liệu Nhạy Cảm `PII`, Phòng Chống `Indirect Prompt Injection` & Truy Vết `OpenTelemetry GenAI`): Cách ly nội dung bên ngoài không đáng tin cậy khỏi quyền gọi công cụ nhạy cảm và giám sát chi phí từ
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung nền tảng trợ lý AI kiểm chứng nguồn & hệ sinh thái MCP `ch02_enterprise_ai_backbone`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung nền tảng trợ lý AI kiểm chứng nguồn & hệ sinh thái MCP `ch02_enterprise_ai_backbone`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tổng hợp kiến trúc trợ lý AI cấp doanh nghiệp minh bạch trích dẫn, có con người kiểm soát và đo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `Vercel AI SDK`, `Hybrid RRF RAG`, `LangGraph.js`, Cặp `MCP` Server–Client & `AI Evals`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp kiến trúc trợ lý AI cấp doanh nghiệp minh bạch trích dẫn, có con người kiểm soát và đo lường được.
- Bài 2: Triển khai & kiểm chứng tự động Khung nền tảng trợ lý AI kiểm chứng nguồn & hệ sinh thái MCP `ch02_enterprise_ai_backbone`
- Sản phẩm đầu ra kiểm chứng: Khung nền tảng trợ lý AI kiểm chứng nguồn & hệ sinh thái MCP `ch02_enterprise_ai_backbone`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day27 #review #hybrid_rag #langgraph_js #mcp_protocol #ai_evals

---

# Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD`

## Day 28 — Giải Phẫu Máy Ảo `WebAssembly`: Định Dạng Văn Bản `.wat`, Nạp Luồng `instantiateStreaming` & Chia Sẻ Bộ Nhớ Tuyến Tính Zero-Copy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` | Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc/ghi trực tiếp vùng đệm `WebAssembly.Memory` qua góc nhìn mảng nhị phân để truyền ảnh lớn một lần không sao chép qua lại.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Viết Nhân Tính Toán Số Học Bằng Cú Pháp Gần TypeScript Với `AssemblyScript`: Cấp Phát Tĩnh & Xử Lý Ảnh/Âm Thanh Thời Gian Thực (Chuyển đổi nhanh các vòng lặp xử lý điểm ảnh và lọc tín hiệu nặng từ JS sang tệp `.wasm` gọn nhẹ chỉ vài kilobyte.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phòng thí nghiệm giao tiếp bộ nhớ tuyến tính Zero-Copy `wasm_linear_memory_lab.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phòng thí nghiệm giao tiếp bộ nhớ tuyến tính Zero-Copy `wasm_linear_memory_lab.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đọc/ghi trực tiếp vùng đệm `WebAssembly.Memory` qua góc nhìn mảng nhị phân để truyền ảnh lớn mộ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giải Phẫu Máy Ảo `WebAssembly`: Định Dạng Văn Bản `.wat`, Nạp Luồng `instantiateStreaming` & Chia Sẻ Bộ Nhớ Tuyến Tính Zero-Copy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc/ghi trực tiếp vùng đệm `WebAssembly.Memory` qua góc nhìn mảng nhị phân để truyền ảnh lớn một lần không sao chép qua lại.
- Bài 2: Triển khai & kiểm chứng tự động Phòng thí nghiệm giao tiếp bộ nhớ tuyến tính Zero-Copy `wasm_linear_memory_lab.ts`
- Sản phẩm đầu ra kiểm chứng: Phòng thí nghiệm giao tiếp bộ nhớ tuyến tính Zero-Copy `wasm_linear_memory_lab.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day28 #webassembly_memory #wat_bytecode #zero_copy_wasm

---

## Day 29 — Viết Nhân Tính Toán Số Học Bằng Cú Pháp Gần TypeScript Với `AssemblyScript`: Cấp Phát Tĩnh & Xử Lý Ảnh/Âm Thanh Thời Gian Thực
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` | Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển đổi nhanh các vòng lặp xử lý điểm ảnh và lọc tín hiệu nặng từ JS sang tệp `.wasm` gọn nhẹ chỉ vài kilobyte.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Giải Phẫu Máy Ảo `WebAssembly`: Định Dạng Văn Bản `.wat`, Nạp Luồng `instantiateStreaming` & Chia Sẻ Bộ Nhớ Tuyến Tính Zero-Copy): Đọc/ghi trực tiếp vùng đệm `WebAssembly.Memory` qua góc nhìn mảng nhị phân để truyền ảnh lớn một lần
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Biên Dịch `Rust` Sang `WebAssembly` (Phần 1): Quản Lý Quyền Sở Hữu Bộ Nhớ, Truyền Cấu Trúc & Xử Lý Lỗi `Result` Qua `wasm-bindgen` (Kết nối hàm an toàn bộ nhớ của Rust với TypeScript không phát sinh lỗi giải phóng nhầm con trỏ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ nhân lọc ảnh, dò cạnh và biến đổi tín hiệu bằng `AssemblyScript` `assemblyscript_dsp_image_wasm`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ nhân lọc ảnh, dò cạnh và biến đổi tín hiệu bằng `AssemblyScript` `assemblyscript_dsp_image_wasm`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chuyển đổi nhanh các vòng lặp xử lý điểm ảnh và lọc tín hiệu nặng từ JS sang tệp `.wasm` gọn nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Viết Nhân Tính Toán Số Học Bằng Cú Pháp Gần TypeScript Với `AssemblyScript`: Cấp Phát Tĩnh & Xử Lý Ảnh/Âm Thanh Thời Gian Thực
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển đổi nhanh các vòng lặp xử lý điểm ảnh và lọc tín hiệu nặng từ JS sang tệp `.wasm` gọn nhẹ chỉ vài kilobyte.
- Bài 2: Triển khai & kiểm chứng tự động Bộ nhân lọc ảnh, dò cạnh và biến đổi tín hiệu bằng `AssemblyScript` `assemblyscript_dsp_image_wasm`
- Sản phẩm đầu ra kiểm chứng: Bộ nhân lọc ảnh, dò cạnh và biến đổi tín hiệu bằng `AssemblyScript` `assemblyscript_dsp_image_wasm`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day29 #assemblyscript #image_kernels_wasm #deterministic_perf

---

## Day 30 — Biên Dịch `Rust` Sang `WebAssembly` (Phần 1): Quản Lý Quyền Sở Hữu Bộ Nhớ, Truyền Cấu Trúc & Xử Lý Lỗi `Result` Qua `wasm-bindgen`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` | Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối hàm an toàn bộ nhớ của Rust với TypeScript không phát sinh lỗi giải phóng nhầm con trỏ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Giải Phẫu Máy Ảo `WebAssembly`: Định Dạng Văn Bản `.wat`, Nạp Luồng `instantiateStreaming` & Chia Sẻ Bộ Nhớ Tuyến Tính Zero-Copy): Đọc/ghi trực tiếp vùng đệm `WebAssembly.Memory` qua góc nhìn mảng nhị phân để truyền ảnh lớn một lần; Day 29 (Viết Nhân Tính Toán Số Học Bằng Cú Pháp Gần TypeScript Với `AssemblyScript`: Cấp Phát Tĩnh & Xử Lý Ảnh/Âm Thanh Thời Gian Thực): Chuyển đổi nhanh các vòng lặp xử lý điểm ảnh và lọc tín hiệu nặng từ JS sang tệp `.wasm` gọn nhẹ chỉ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Biên Dịch `Rust` Sang `WebAssembly` (Phần 2): Đóng Gói Đa Đích Với `wasm-pack` & Xuất Bản Thư Viện Kèm Chữ Ký `.d.ts` (Đảm bảo một gói thư viện WASM nạp mượt đồng thời trên cả Vite/Next trình duyệt, Node.js 24 và Cloudflare Workers.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nhân phân tích và nén dữ liệu viết bằng Rust chạy trên Web `rust_wasm_core_lib`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Nhân phân tích và nén dữ liệu viết bằng Rust chạy trên Web `rust_wasm_core_lib`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết nối hàm an toàn bộ nhớ của Rust với TypeScript không phát sinh lỗi giải phóng nhầm con trỏ.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Biên Dịch `Rust` Sang `WebAssembly` (Phần 1): Quản Lý Quyền Sở Hữu Bộ Nhớ, Truyền Cấu Trúc & Xử Lý Lỗi `Result` Qua `wasm-bindgen`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối hàm an toàn bộ nhớ của Rust với TypeScript không phát sinh lỗi giải phóng nhầm con trỏ.
- Bài 2: Triển khai & kiểm chứng tự động Nhân phân tích và nén dữ liệu viết bằng Rust chạy trên Web `rust_wasm_core_lib`
- Sản phẩm đầu ra kiểm chứng: Nhân phân tích và nén dữ liệu viết bằng Rust chạy trên Web `rust_wasm_core_lib`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day30 #rust_wasm_bindgen #rust_ts_interop #memory_safe_wasm

---

## Day 31 — Biên Dịch `Rust` Sang `WebAssembly` (Phần 2): Đóng Gói Đa Đích Với `wasm-pack` & Xuất Bản Thư Viện Kèm Chữ Ký `.d.ts`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` | Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo một gói thư viện WASM nạp mượt đồng thời trên cả Vite/Next trình duyệt, Node.js 24 và Cloudflare Workers.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Giải Phẫu Máy Ảo `WebAssembly`: Định Dạng Văn Bản `.wat`, Nạp Luồng `instantiateStreaming` & Chia Sẻ Bộ Nhớ Tuyến Tính Zero-Copy): Đọc/ghi trực tiếp vùng đệm `WebAssembly.Memory` qua góc nhìn mảng nhị phân để truyền ảnh lớn một lần; Day 29 (Viết Nhân Tính Toán Số Học Bằng Cú Pháp Gần TypeScript Với `AssemblyScript`: Cấp Phát Tĩnh & Xử Lý Ảnh/Âm Thanh Thời Gian Thực): Chuyển đổi nhanh các vòng lặp xử lý điểm ảnh và lọc tín hiệu nặng từ JS sang tệp `.wasm` gọn nhẹ chỉ; Day 30 (Biên Dịch `Rust` Sang `WebAssembly` (Phần 1): Quản Lý Quyền Sở Hữu Bộ Nhớ, Truyền Cấu Trúc & Xử Lý Lỗi `Result` Qua `wasm-bindgen`): Kết nối hàm an toàn bộ nhớ của Rust với TypeScript không phát sinh lỗi giải phóng nhầm con trỏ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Đưa Thư Viện `C/C++` Hiệu Năng Cao Lên Web Với `Emscripten`: Quản Lý Đống Bộ Nhớ, Xuất Hàm & Đóng Gói Mô-đun ES (Biên dịch các thuật toán hình học và nén dữ liệu C++ lâu đời thành mô-đun chạy gọn trong cả Trình duyệt và Node.js.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói thư viện đa môi trường xuất bản từ Rust sang TypeScript `rust_wasm_npm_bridge`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Gói thư viện đa môi trường xuất bản từ Rust sang TypeScript `rust_wasm_npm_bridge`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đảm bảo một gói thư viện WASM nạp mượt đồng thời trên cả Vite/Next trình duyệt, Node.js 24 và C
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Biên Dịch `Rust` Sang `WebAssembly` (Phần 2): Đóng Gói Đa Đích Với `wasm-pack` & Xuất Bản Thư Viện Kèm Chữ Ký `.d.ts`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo một gói thư viện WASM nạp mượt đồng thời trên cả Vite/Next trình duyệt, Node.js 24 và Cloudflare Workers.
- Bài 2: Triển khai & kiểm chứng tự động Gói thư viện đa môi trường xuất bản từ Rust sang TypeScript `rust_wasm_npm_bridge`
- Sản phẩm đầu ra kiểm chứng: Gói thư viện đa môi trường xuất bản từ Rust sang TypeScript `rust_wasm_npm_bridge`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day31 #wasm_pack #universal_wasm_pkg #typed_wasm_exports

---

## Day 32 — Đưa Thư Viện `C/C++` Hiệu Năng Cao Lên Web Với `Emscripten`: Quản Lý Đống Bộ Nhớ, Xuất Hàm & Đóng Gói Mô-đun ES
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` | Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biên dịch các thuật toán hình học và nén dữ liệu C++ lâu đời thành mô-đun chạy gọn trong cả Trình duyệt và Node.js.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (Giải Phẫu Máy Ảo `WebAssembly`: Định Dạng Văn Bản `.wat`, Nạp Luồng `instantiateStreaming` & Chia Sẻ Bộ Nhớ Tuyến Tính Zero-Copy): Đọc/ghi trực tiếp vùng đệm `WebAssembly.Memory` qua góc nhìn mảng nhị phân để truyền ảnh lớn một lần; Day 29 (Viết Nhân Tính Toán Số Học Bằng Cú Pháp Gần TypeScript Với `AssemblyScript`: Cấp Phát Tĩnh & Xử Lý Ảnh/Âm Thanh Thời Gian Thực): Chuyển đổi nhanh các vòng lặp xử lý điểm ảnh và lọc tín hiệu nặng từ JS sang tệp `.wasm` gọn nhẹ chỉ; Day 30 (Biên Dịch `Rust` Sang `WebAssembly` (Phần 1): Quản Lý Quyền Sở Hữu Bộ Nhớ, Truyền Cấu Trúc & Xử Lý Lỗi `Result` Qua `wasm-bindgen`): Kết nối hàm an toàn bộ nhớ của Rust với TypeScript không phát sinh lỗi giải phóng nhầm con trỏ.; Day 31 (Biên Dịch `Rust` Sang `WebAssembly` (Phần 2): Đóng Gói Đa Đích Với `wasm-pack` & Xuất Bản Thư Viện Kèm Chữ Ký `.d.ts`): Đảm bảo một gói thư viện WASM nạp mượt đồng thời trên cả Vite/Next trình duyệt, Node.js 24 và Cloudf
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Tăng Tốc Tính Toán Vector Bằng Tập Lệnh `WASM SIMD 128-Bit` Đa Luồng & Chuẩn Giao Diện Hệ Thống `WASI` (Tính tích vô hướng hàng vạn vector nhúng song song 4 số thực mỗi chu kỳ lệnh ngay trên máy người dùng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói cầu nối thư viện xử lý hình học C++ sang TypeScript `emscripten_cpp_wasm_pkg`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Gói cầu nối thư viện xử lý hình học C++ sang TypeScript `emscripten_cpp_wasm_pkg`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Biên dịch các thuật toán hình học và nén dữ liệu C++ lâu đời thành mô-đun chạy gọn trong cả Trì
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đưa Thư Viện `C/C++` Hiệu Năng Cao Lên Web Với `Emscripten`: Quản Lý Đống Bộ Nhớ, Xuất Hàm & Đóng Gói Mô-đun ES
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biên dịch các thuật toán hình học và nén dữ liệu C++ lâu đời thành mô-đun chạy gọn trong cả Trình duyệt và Node.js.
- Bài 2: Triển khai & kiểm chứng tự động Gói cầu nối thư viện xử lý hình học C++ sang TypeScript `emscripten_cpp_wasm_pkg`
- Sản phẩm đầu ra kiểm chứng: Gói cầu nối thư viện xử lý hình học C++ sang TypeScript `emscripten_cpp_wasm_pkg`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day32 #emscripten_cpp #cpp_wasm_porting #native_library_web

---

## Day 33 — Tăng Tốc Tính Toán Vector Bằng Tập Lệnh `WASM SIMD 128-Bit` Đa Luồng & Chuẩn Giao Diện Hệ Thống `WASI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` | Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính tích vô hướng hàng vạn vector nhúng song song 4 số thực mỗi chu kỳ lệnh ngay trên máy người dùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Viết Nhân Tính Toán Số Học Bằng Cú Pháp Gần TypeScript Với `AssemblyScript`: Cấp Phát Tĩnh & Xử Lý Ảnh/Âm Thanh Thời Gian Thực): Chuyển đổi nhanh các vòng lặp xử lý điểm ảnh và lọc tín hiệu nặng từ JS sang tệp `.wasm` gọn nhẹ chỉ; Day 30 (Biên Dịch `Rust` Sang `WebAssembly` (Phần 1): Quản Lý Quyền Sở Hữu Bộ Nhớ, Truyền Cấu Trúc & Xử Lý Lỗi `Result` Qua `wasm-bindgen`): Kết nối hàm an toàn bộ nhớ của Rust với TypeScript không phát sinh lỗi giải phóng nhầm con trỏ.; Day 31 (Biên Dịch `Rust` Sang `WebAssembly` (Phần 2): Đóng Gói Đa Đích Với `wasm-pack` & Xuất Bản Thư Viện Kèm Chữ Ký `.d.ts`): Đảm bảo một gói thư viện WASM nạp mượt đồng thời trên cả Vite/Next trình duyệt, Node.js 24 và Cloudf; Day 32 (Đưa Thư Viện `C/C++` Hiệu Năng Cao Lên Web Với `Emscripten`: Quản Lý Đống Bộ Nhớ, Xuất Hàm & Đóng Gói Mô-đun ES): Biên dịch các thuật toán hình học và nén dữ liệu C++ lâu đời thành mô-đun chạy gọn trong cả Trình du
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Gỡ Bẫy Hiệu Năng `JS ↔ WASM`: Thảm Họa Gọi Qua Ranh Giới Triệu Lần Lắt Nhắt, Quên Giải Phóng Con Trỏ Rust & Lệch Vùng Nhớ Khi Mở Rộng (Cập nhật lại góc nhìn `Uint8Array` ngay khi bộ nhớ tuyến tính mở rộng và thu hồi con trỏ WASM an toàn không rò rỉ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nhân tính khoảng cách tương đồng vector bằng `WASM SIMD` đa luồng `wasm_simd_vector_kernel`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Nhân tính khoảng cách tương đồng vector bằng `WASM SIMD` đa luồng `wasm_simd_vector_kernel`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tính tích vô hướng hàng vạn vector nhúng song song 4 số thực mỗi chu kỳ lệnh ngay trên máy ngườ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tăng Tốc Tính Toán Vector Bằng Tập Lệnh `WASM SIMD 128-Bit` Đa Luồng & Chuẩn Giao Diện Hệ Thống `WASI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính tích vô hướng hàng vạn vector nhúng song song 4 số thực mỗi chu kỳ lệnh ngay trên máy người dùng.
- Bài 2: Triển khai & kiểm chứng tự động Nhân tính khoảng cách tương đồng vector bằng `WASM SIMD` đa luồng `wasm_simd_vector_kernel`
- Sản phẩm đầu ra kiểm chứng: Nhân tính khoảng cách tương đồng vector bằng `WASM SIMD` đa luồng `wasm_simd_vector_kernel`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day33 #wasm_simd128 #wasi_component_model #simd_dot_product

---

## Day 34 — Gỡ Bẫy Hiệu Năng `JS ↔ WASM`: Thảm Họa Gọi Qua Ranh Giới Triệu Lần Lắt Nhắt, Quên Giải Phóng Con Trỏ Rust & Lệch Vùng Nhớ Khi Mở Rộng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` | Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cập nhật lại góc nhìn `Uint8Array` ngay khi bộ nhớ tuyến tính mở rộng và thu hồi con trỏ WASM an toàn không rò rỉ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Biên Dịch `Rust` Sang `WebAssembly` (Phần 1): Quản Lý Quyền Sở Hữu Bộ Nhớ, Truyền Cấu Trúc & Xử Lý Lỗi `Result` Qua `wasm-bindgen`): Kết nối hàm an toàn bộ nhớ của Rust với TypeScript không phát sinh lỗi giải phóng nhầm con trỏ.; Day 31 (Biên Dịch `Rust` Sang `WebAssembly` (Phần 2): Đóng Gói Đa Đích Với `wasm-pack` & Xuất Bản Thư Viện Kèm Chữ Ký `.d.ts`): Đảm bảo một gói thư viện WASM nạp mượt đồng thời trên cả Vite/Next trình duyệt, Node.js 24 và Cloudf; Day 32 (Đưa Thư Viện `C/C++` Hiệu Năng Cao Lên Web Với `Emscripten`: Quản Lý Đống Bộ Nhớ, Xuất Hàm & Đóng Gói Mô-đun ES): Biên dịch các thuật toán hình học và nén dữ liệu C++ lâu đời thành mô-đun chạy gọn trong cả Trình du; Day 33 (Tăng Tốc Tính Toán Vector Bằng Tập Lệnh `WASM SIMD 128-Bit` Đa Luồng & Chuẩn Giao Diện Hệ Thống `WASI`): Tính tích vô hướng hàng vạn vector nhúng song song 4 số thực mỗi chu kỳ lệnh ngay trên máy người dùn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Ranh Giới Zero-Copy `JS ↔ WASM`, Đóng Gói `Rust` & Tăng Tốc `WASM SIMD` (Xác định rõ ranh giới bài toán nào V8 TypedArray đã tối ưu và bài toán nào Rust WASM SIMD tạo bước nhảy vọt thực chất.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ đo chuẩn khách quan `V8 JIT` so với `Rust WASM SIMD` `wasm_boundary_benchmark_guard.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ đo chuẩn khách quan `V8 JIT` so với `Rust WASM SIMD` `wasm_boundary_benchmark_guard.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cập nhật lại góc nhìn `Uint8Array` ngay khi bộ nhớ tuyến tính mở rộng và thu hồi con trỏ WASM a
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Hiệu Năng `JS ↔ WASM`: Thảm Họa Gọi Qua Ranh Giới Triệu Lần Lắt Nhắt, Quên Giải Phóng Con Trỏ Rust & Lệch Vùng Nhớ Khi Mở Rộng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cập nhật lại góc nhìn `Uint8Array` ngay khi bộ nhớ tuyến tính mở rộng và thu hồi con trỏ WASM an toàn không rò rỉ.
- Bài 2: Triển khai & kiểm chứng tự động Bộ đo chuẩn khách quan `V8 JIT` so với `Rust WASM SIMD` `wasm_boundary_benchmark_guard.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ đo chuẩn khách quan `V8 JIT` so với `Rust WASM SIMD` `wasm_boundary_benchmark_guard.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day34 #wasm_boundary_overhead #memory_grow_detachment #wasm_leak_guard

---

## Day 35 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Ranh Giới Zero-Copy `JS ↔ WASM`, Đóng Gói `Rust` & Tăng Tốc `WASM SIMD`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 3: Tăng Tốc Tính Toán Cực Hạn Với `WebAssembly` (`WASM`) — Bộ Nhớ Tuyến Tính, `AssemblyScript`, `Rust` (`wasm-bindgen`), `C/C++` & `WASM SIMD` | Unit: Định dạng WAT & Bộ nhớ tuyến tính Zero-Copy, AssemblyScript, Rust wasm-bindgen đóng gói npm, C/C++ Emscripten, WASM SIMD & Gỡ bẫy ranh giới | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xác định rõ ranh giới bài toán nào V8 TypedArray đã tối ưu và bài toán nào Rust WASM SIMD tạo bước nhảy vọt thực chất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Biên Dịch `Rust` Sang `WebAssembly` (Phần 2): Đóng Gói Đa Đích Với `wasm-pack` & Xuất Bản Thư Viện Kèm Chữ Ký `.d.ts`): Đảm bảo một gói thư viện WASM nạp mượt đồng thời trên cả Vite/Next trình duyệt, Node.js 24 và Cloudf; Day 32 (Đưa Thư Viện `C/C++` Hiệu Năng Cao Lên Web Với `Emscripten`: Quản Lý Đống Bộ Nhớ, Xuất Hàm & Đóng Gói Mô-đun ES): Biên dịch các thuật toán hình học và nén dữ liệu C++ lâu đời thành mô-đun chạy gọn trong cả Trình du; Day 33 (Tăng Tốc Tính Toán Vector Bằng Tập Lệnh `WASM SIMD 128-Bit` Đa Luồng & Chuẩn Giao Diện Hệ Thống `WASI`): Tính tích vô hướng hàng vạn vector nhúng song song 4 số thực mỗi chu kỳ lệnh ngay trên máy người dùn; Day 34 (Gỡ Bẫy Hiệu Năng `JS ↔ WASM`: Thảm Họa Gọi Qua Ranh Giới Triệu Lần Lắt Nhắt, Quên Giải Phóng Con Trỏ Rust & Lệch Vùng Nhớ Khi Mở Rộng): Cập nhật lại góc nhìn `Uint8Array` ngay khi bộ nhớ tuyến tính mở rộng và thu hồi con trỏ WASM an toà
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ thư viện tính toán hiệu năng cao lai TS + Rust WASM `ch03_hybrid_compute_engine`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ thư viện tính toán hiệu năng cao lai TS + Rust WASM `ch03_hybrid_compute_engine`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xác định rõ ranh giới bài toán nào V8 TypedArray đã tối ưu và bài toán nào Rust WASM SIMD tạo b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Ranh Giới Zero-Copy `JS ↔ WASM`, Đóng Gói `Rust` & Tăng Tốc `WASM SIMD`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định rõ ranh giới bài toán nào V8 TypedArray đã tối ưu và bài toán nào Rust WASM SIMD tạo bước nhảy vọt thực chất.
- Bài 2: Triển khai & kiểm chứng tự động Bộ thư viện tính toán hiệu năng cao lai TS + Rust WASM `ch03_hybrid_compute_engine`
- Sản phẩm đầu ra kiểm chứng: Bộ thư viện tính toán hiệu năng cao lai TS + Rust WASM `ch03_hybrid_compute_engine`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day35 #review #webassembly #rust_wasm #wasm_simd

---

# Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ

## Day 36 — Mật Mã Học Ứng Dụng (Phần 1): Tự Cài Đặt Cây Băm `Merkle Tree` & Bằng Chứng Bao Hàm $O(\log n)$ Xác Minh Dữ Liệu Lớn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xác minh một văn bằng hoặc dòng nhật ký nằm trong tập triệu bản ghi chỉ bằng nhánh băm dài 20 bước không cần tải cả CSDL.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Mật Mã Học Ứng Dụng (Phần 2): Chữ Ký Số Đường Cong Elliptic (`secp256k1` & `Ed25519`) Và Khôi Phục Khóa Công Khai (Ký xác nhận chứng chỉ số ngoại tuyến và xác minh tính xác thực chỉ bằng khóa công khai gọn nhẹ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện cây `Merkle` và bằng chứng xác minh ngoại tuyến `merkle_inclusion_prover.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Thư viện cây `Merkle` và bằng chứng xác minh ngoại tuyến `merkle_inclusion_prover.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xác minh một văn bằng hoặc dòng nhật ký nằm trong tập triệu bản ghi chỉ bằng nhánh băm dài 20 b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Mật Mã Học Ứng Dụng (Phần 1): Tự Cài Đặt Cây Băm `Merkle Tree` & Bằng Chứng Bao Hàm $O(\log n)$ Xác Minh Dữ Liệu Lớn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh một văn bằng hoặc dòng nhật ký nằm trong tập triệu bản ghi chỉ bằng nhánh băm dài 20 bước không cần tải cả CSDL.
- Bài 2: Triển khai & kiểm chứng tự động Thư viện cây `Merkle` và bằng chứng xác minh ngoại tuyến `merkle_inclusion_prover.ts`
- Sản phẩm đầu ra kiểm chứng: Thư viện cây `Merkle` và bằng chứng xác minh ngoại tuyến `merkle_inclusion_prover.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day36 #merkle_tree_proof #hash_trees #tamper_evident_logs

---

## Day 37 — Mật Mã Học Ứng Dụng (Phần 2): Chữ Ký Số Đường Cong Elliptic (`secp256k1` & `Ed25519`) Và Khôi Phục Khóa Công Khai
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ký xác nhận chứng chỉ số ngoại tuyến và xác minh tính xác thực chỉ bằng khóa công khai gọn nhẹ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 36 (Mật Mã Học Ứng Dụng (Phần 1): Tự Cài Đặt Cây Băm `Merkle Tree` & Bằng Chứng Bao Hàm $O(\log n)$ Xác Minh Dữ Liệu Lớn): Xác minh một văn bằng hoặc dòng nhật ký nằm trong tập triệu bản ghi chỉ bằng nhánh băm dài 20 bước k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Phát Triển Trên Mạng `EVM` Cục Bộ (`Anvil`): Đọc Trạng Thái, Mô Phỏng Giao Dịch Trước Khi Ký & Lắng Nghe Sự Kiện Với `viem` (Suy diễn kiểu tự động trực tiếp từ chữ ký hợp đồng và bắt lỗi hoàn tác giao dịch ngay từ bước mô phỏng trên localhost.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun ký và xác minh chữ ký số học thuật chạy cục bộ `elliptic_signature_kit.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun ký và xác minh chữ ký số học thuật chạy cục bộ `elliptic_signature_kit.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Ký xác nhận chứng chỉ số ngoại tuyến và xác minh tính xác thực chỉ bằng khóa công khai gọn nhẹ.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Mật Mã Học Ứng Dụng (Phần 2): Chữ Ký Số Đường Cong Elliptic (`secp256k1` & `Ed25519`) Và Khôi Phục Khóa Công Khai
- **Cảnh báo / Lưu ý đặc thù:** Chỉ sử dụng khóa ngẫu nhiên sinh mới cho mục đích học tập cục bộ; không dùng khóa hay cụm khôi phục của ví thật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ký xác nhận chứng chỉ số ngoại tuyến và xác minh tính xác thực chỉ bằng khóa công khai gọn nhẹ.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun ký và xác minh chữ ký số học thuật chạy cục bộ `elliptic_signature_kit.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun ký và xác minh chữ ký số học thuật chạy cục bộ `elliptic_signature_kit.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day37 #secp256k1_ed25519 #applied_cryptography #digital_signatures

---

## Day 38 — Phát Triển Trên Mạng `EVM` Cục Bộ (`Anvil`): Đọc Trạng Thái, Mô Phỏng Giao Dịch Trước Khi Ký & Lắng Nghe Sự Kiện Với `viem`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Suy diễn kiểu tự động trực tiếp từ chữ ký hợp đồng và bắt lỗi hoàn tác giao dịch ngay từ bước mô phỏng trên localhost.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 36 (Mật Mã Học Ứng Dụng (Phần 1): Tự Cài Đặt Cây Băm `Merkle Tree` & Bằng Chứng Bao Hàm $O(\log n)$ Xác Minh Dữ Liệu Lớn): Xác minh một văn bằng hoặc dòng nhật ký nằm trong tập triệu bản ghi chỉ bằng nhánh băm dài 20 bước k; Day 37 (Mật Mã Học Ứng Dụng (Phần 2): Chữ Ký Số Đường Cong Elliptic (`secp256k1` & `Ed25519`) Và Khôi Phục Khóa Công Khai): Ký xác nhận chứng chỉ số ngoại tuyến và xác minh tính xác thực chỉ bằng khóa công khai gọn nhẹ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Kết Nối Giao Diện Với `wagmi` & Xác Minh Chữ Ký Dữ Liệu Có Cấu Trúc Rõ Nghĩa Theo Chuẩn `EIP-712` Trên Mạng Cục Bộ (Hiển thị rõ ràng từng trường thông tin con người đọc hiểu được khi ký xác nhận phê duyệt đa chữ ký ngoài chuỗi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ khách giao tiếp mạng mô phỏng cục bộ an toàn kiểu `viem_localnet_inspector.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ khách giao tiếp mạng mô phỏng cục bộ an toàn kiểu `viem_localnet_inspector.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Suy diễn kiểu tự động trực tiếp từ chữ ký hợp đồng và bắt lỗi hoàn tác giao dịch ngay từ bước m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển Trên Mạng `EVM` Cục Bộ (`Anvil`): Đọc Trạng Thái, Mô Phỏng Giao Dịch Trước Khi Ký & Lắng Nghe Sự Kiện Với `viem`
- **Cảnh báo / Lưu ý đặc thù:** Chạy 100% trên nút mô phỏng localhost (chainId 31337) miễn phí và cô lập hoàn toàn với mạng bên ngoài
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Suy diễn kiểu tự động trực tiếp từ chữ ký hợp đồng và bắt lỗi hoàn tác giao dịch ngay từ bước mô phỏng trên localhost.
- Bài 2: Triển khai & kiểm chứng tự động Bộ khách giao tiếp mạng mô phỏng cục bộ an toàn kiểu `viem_localnet_inspector.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ khách giao tiếp mạng mô phỏng cục bộ an toàn kiểu `viem_localnet_inspector.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day38 #viem_client #anvil_localnet #typed_contract_abi

---

## Day 39 — Kết Nối Giao Diện Với `wagmi` & Xác Minh Chữ Ký Dữ Liệu Có Cấu Trúc Rõ Nghĩa Theo Chuẩn `EIP-712` Trên Mạng Cục Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiển thị rõ ràng từng trường thông tin con người đọc hiểu được khi ký xác nhận phê duyệt đa chữ ký ngoài chuỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 36 (Mật Mã Học Ứng Dụng (Phần 1): Tự Cài Đặt Cây Băm `Merkle Tree` & Bằng Chứng Bao Hàm $O(\log n)$ Xác Minh Dữ Liệu Lớn): Xác minh một văn bằng hoặc dòng nhật ký nằm trong tập triệu bản ghi chỉ bằng nhánh băm dài 20 bước k; Day 37 (Mật Mã Học Ứng Dụng (Phần 2): Chữ Ký Số Đường Cong Elliptic (`secp256k1` & `Ed25519`) Và Khôi Phục Khóa Công Khai): Ký xác nhận chứng chỉ số ngoại tuyến và xác minh tính xác thực chỉ bằng khóa công khai gọn nhẹ.; Day 38 (Phát Triển Trên Mạng `EVM` Cục Bộ (`Anvil`): Đọc Trạng Thái, Mô Phỏng Giao Dịch Trước Khi Ký & Lắng Nghe Sự Kiện Với `viem`): Suy diễn kiểu tự động trực tiếp từ chữ ký hợp đồng và bắt lỗi hoàn tác giao dịch ngay từ bước mô phỏ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Kiểm Toán Phòng Thủ Hợp Đồng Thông Minh Trên Nút Cục Bộ: Chống Gọi Lại Đệ Quy (`Reentrancy`), Kiểm Tra Quyền & Kiểm Thử Mờ (Áp dụng quy tắc Kiểm tra – Cập nhật trạng thái – Tương tác ngoài và viết bài kiểm thử bất biến săn lỗi logic tự động.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng đăng ký chứng nhận đa chữ ký trên nút mô phỏng cục bộ `local_multisig_registry_dapp`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng đăng ký chứng nhận đa chữ ký trên nút mô phỏng cục bộ `local_multisig_registry_dapp`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiển thị rõ ràng từng trường thông tin con người đọc hiểu được khi ký xác nhận phê duyệt đa chữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kết Nối Giao Diện Với `wagmi` & Xác Minh Chữ Ký Dữ Liệu Có Cấu Trúc Rõ Nghĩa Theo Chuẩn `EIP-712` Trên Mạng Cục Bộ
- **Cảnh báo / Lưu ý đặc thù:** Chạy 100% trên nút mô phỏng localhost (chainId 31337) miễn phí và cô lập hoàn toàn với mạng bên ngoài
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị rõ ràng từng trường thông tin con người đọc hiểu được khi ký xác nhận phê duyệt đa chữ ký ngoài chuỗi.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng đăng ký chứng nhận đa chữ ký trên nút mô phỏng cục bộ `local_multisig_registry_dapp`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng đăng ký chứng nhận đa chữ ký trên nút mô phỏng cục bộ `local_multisig_registry_dapp`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day39 #wagmi_hooks #eip712_typed_data #offchain_signatures

---

## Day 40 — Kiểm Toán Phòng Thủ Hợp Đồng Thông Minh Trên Nút Cục Bộ: Chống Gọi Lại Đệ Quy (`Reentrancy`), Kiểm Tra Quyền & Kiểm Thử Mờ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Áp dụng quy tắc Kiểm tra – Cập nhật trạng thái – Tương tác ngoài và viết bài kiểm thử bất biến săn lỗi logic tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 36 (Mật Mã Học Ứng Dụng (Phần 1): Tự Cài Đặt Cây Băm `Merkle Tree` & Bằng Chứng Bao Hàm $O(\log n)$ Xác Minh Dữ Liệu Lớn): Xác minh một văn bằng hoặc dòng nhật ký nằm trong tập triệu bản ghi chỉ bằng nhánh băm dài 20 bước k; Day 37 (Mật Mã Học Ứng Dụng (Phần 2): Chữ Ký Số Đường Cong Elliptic (`secp256k1` & `Ed25519`) Và Khôi Phục Khóa Công Khai): Ký xác nhận chứng chỉ số ngoại tuyến và xác minh tính xác thực chỉ bằng khóa công khai gọn nhẹ.; Day 38 (Phát Triển Trên Mạng `EVM` Cục Bộ (`Anvil`): Đọc Trạng Thái, Mô Phỏng Giao Dịch Trước Khi Ký & Lắng Nghe Sự Kiện Với `viem`): Suy diễn kiểu tự động trực tiếp từ chữ ký hợp đồng và bắt lỗi hoàn tác giao dịch ngay từ bước mô phỏ; Day 39 (Kết Nối Giao Diện Với `wagmi` & Xác Minh Chữ Ký Dữ Liệu Có Cấu Trúc Rõ Nghĩa Theo Chuẩn `EIP-712` Trên Mạng Cục Bộ): Hiển thị rõ ràng từng trường thông tin con người đọc hiểu được khi ký xác nhận phê duyệt đa chữ ký n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Mô Hình Tài Khoản Thực Thi Song Song Trên Bộ Mô Phỏng `Solana` Cục Bộ & Địa Chỉ Dẫn Xuất Chương Trình (`PDA`) (Hiểu cách tách biệt mã chương trình không trạng thái khỏi tài khoản lưu dữ liệu giúp xử lý hàng nghìn giao dịch không đụ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ bài kiểm toán phòng thủ và kiểm thử bất biến hợp đồng mẫu `defensive_contract_audit_suite`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ bài kiểm toán phòng thủ và kiểm thử bất biến hợp đồng mẫu `defensive_contract_audit_suite`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Áp dụng quy tắc Kiểm tra – Cập nhật trạng thái – Tương tác ngoài và viết bài kiểm thử bất biến
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiểm Toán Phòng Thủ Hợp Đồng Thông Minh Trên Nút Cục Bộ: Chống Gọi Lại Đệ Quy (`Reentrancy`), Kiểm Tra Quyền & Kiểm Thử Mờ
- **Cảnh báo / Lưu ý đặc thù:** Thực hành kiểm toán phòng thủ 100% trên môi trường mô phỏng cục bộ miễn phí
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng quy tắc Kiểm tra – Cập nhật trạng thái – Tương tác ngoài và viết bài kiểm thử bất biến săn lỗi logic tự động.
- Bài 2: Triển khai & kiểm chứng tự động Bộ bài kiểm toán phòng thủ và kiểm thử bất biến hợp đồng mẫu `defensive_contract_audit_suite`
- Sản phẩm đầu ra kiểm chứng: Bộ bài kiểm toán phòng thủ và kiểm thử bất biến hợp đồng mẫu `defensive_contract_audit_suite`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day40 #reentrancy_guard #checks_effects_interactions #invariant_fuzzing

---

## Day 41 — Mô Hình Tài Khoản Thực Thi Song Song Trên Bộ Mô Phỏng `Solana` Cục Bộ & Địa Chỉ Dẫn Xuất Chương Trình (`PDA`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách tách biệt mã chương trình không trạng thái khỏi tài khoản lưu dữ liệu giúp xử lý hàng nghìn giao dịch không đụng khóa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 37 (Mật Mã Học Ứng Dụng (Phần 2): Chữ Ký Số Đường Cong Elliptic (`secp256k1` & `Ed25519`) Và Khôi Phục Khóa Công Khai): Ký xác nhận chứng chỉ số ngoại tuyến và xác minh tính xác thực chỉ bằng khóa công khai gọn nhẹ.; Day 38 (Phát Triển Trên Mạng `EVM` Cục Bộ (`Anvil`): Đọc Trạng Thái, Mô Phỏng Giao Dịch Trước Khi Ký & Lắng Nghe Sự Kiện Với `viem`): Suy diễn kiểu tự động trực tiếp từ chữ ký hợp đồng và bắt lỗi hoàn tác giao dịch ngay từ bước mô phỏ; Day 39 (Kết Nối Giao Diện Với `wagmi` & Xác Minh Chữ Ký Dữ Liệu Có Cấu Trúc Rõ Nghĩa Theo Chuẩn `EIP-712` Trên Mạng Cục Bộ): Hiển thị rõ ràng từng trường thông tin con người đọc hiểu được khi ký xác nhận phê duyệt đa chữ ký n; Day 40 (Kiểm Toán Phòng Thủ Hợp Đồng Thông Minh Trên Nút Cục Bộ: Chống Gọi Lại Đệ Quy (`Reentrancy`), Kiểm Tra Quyền & Kiểm Thử Mờ): Áp dụng quy tắc Kiểm tra – Cập nhật trạng thái – Tương tác ngoài và viết bài kiểm thử bất biến săn l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Lưu Trữ Định Danh Theo Nội Dung Bất Biến Với `IPFS CID` & Đồ Thị Có Hướng Không Chu Trình `Merkle DAG` (Đảm bảo mọi tệp hồ sơ lưu trữ phân tán đều được định danh trực tiếp bằng mã băm mật mã của chính nội dung bên trong.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bàn thử nghiệm mô hình tài khoản trên trình mô phỏng `Solana` cục bộ `local_solana_pda_lab.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bàn thử nghiệm mô hình tài khoản trên trình mô phỏng `Solana` cục bộ `local_solana_pda_lab.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiểu cách tách biệt mã chương trình không trạng thái khỏi tài khoản lưu dữ liệu giúp xử lý hàng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Mô Hình Tài Khoản Thực Thi Song Song Trên Bộ Mô Phỏng `Solana` Cục Bộ & Địa Chỉ Dẫn Xuất Chương Trình (`PDA`)
- **Cảnh báo / Lưu ý đặc thù:** Thực hành hoàn toàn trên trình mô phỏng cục bộ miễn phí phục vụ nghiên cứu kỹ thuật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách tách biệt mã chương trình không trạng thái khỏi tài khoản lưu dữ liệu giúp xử lý hàng nghìn giao dịch không đụng khóa.
- Bài 2: Triển khai & kiểm chứng tự động Bàn thử nghiệm mô hình tài khoản trên trình mô phỏng `Solana` cục bộ `local_solana_pda_lab.ts`
- Sản phẩm đầu ra kiểm chứng: Bàn thử nghiệm mô hình tài khoản trên trình mô phỏng `Solana` cục bộ `local_solana_pda_lab.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day41 #solana_web3_v2 #program_derived_address #parallel_account_model

---

## Day 42 — Lưu Trữ Định Danh Theo Nội Dung Bất Biến Với `IPFS CID` & Đồ Thị Có Hướng Không Chu Trình `Merkle DAG`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo mọi tệp hồ sơ lưu trữ phân tán đều được định danh trực tiếp bằng mã băm mật mã của chính nội dung bên trong.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 38 (Phát Triển Trên Mạng `EVM` Cục Bộ (`Anvil`): Đọc Trạng Thái, Mô Phỏng Giao Dịch Trước Khi Ký & Lắng Nghe Sự Kiện Với `viem`): Suy diễn kiểu tự động trực tiếp từ chữ ký hợp đồng và bắt lỗi hoàn tác giao dịch ngay từ bước mô phỏ; Day 39 (Kết Nối Giao Diện Với `wagmi` & Xác Minh Chữ Ký Dữ Liệu Có Cấu Trúc Rõ Nghĩa Theo Chuẩn `EIP-712` Trên Mạng Cục Bộ): Hiển thị rõ ràng từng trường thông tin con người đọc hiểu được khi ký xác nhận phê duyệt đa chữ ký n; Day 40 (Kiểm Toán Phòng Thủ Hợp Đồng Thông Minh Trên Nút Cục Bộ: Chống Gọi Lại Đệ Quy (`Reentrancy`), Kiểm Tra Quyền & Kiểm Thử Mờ): Áp dụng quy tắc Kiểm tra – Cập nhật trạng thái – Tương tác ngoài và viết bài kiểm thử bất biến săn l; Day 41 (Mô Hình Tài Khoản Thực Thi Song Song Trên Bộ Mô Phỏng `Solana` Cục Bộ & Địa Chỉ Dẫn Xuất Chương Trình (`PDA`)): Hiểu cách tách biệt mã chương trình không trạng thái khỏi tài khoản lưu dữ liệu giúp xử lý hàng nghì
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Mật Mã Học Bằng Chứng Không Tiết Lộ `ZK-SNARK` (Phần 1): Thiết Kế Mạch Ràng Buộc Đại Số Với `Circom` (Biểu diễn điều kiện kiểm tra quyền hạn hoặc độ tuổi thành hệ phương trình ràng buộc toán học không tiết lộ giá trị bí mậ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ đóng gói và kiểm chứng tài liệu định danh bằng `CID` `content_addressed_dag_store.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Dịch vụ đóng gói và kiểm chứng tài liệu định danh bằng `CID` `content_addressed_dag_store.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đảm bảo mọi tệp hồ sơ lưu trữ phân tán đều được định danh trực tiếp bằng mã băm mật mã của chín
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Lưu Trữ Định Danh Theo Nội Dung Bất Biến Với `IPFS CID` & Đồ Thị Có Hướng Không Chu Trình `Merkle DAG`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo mọi tệp hồ sơ lưu trữ phân tán đều được định danh trực tiếp bằng mã băm mật mã của chính nội dung bên trong.
- Bài 2: Triển khai & kiểm chứng tự động Dịch vụ đóng gói và kiểm chứng tài liệu định danh bằng `CID` `content_addressed_dag_store.ts`
- Sản phẩm đầu ra kiểm chứng: Dịch vụ đóng gói và kiểm chứng tài liệu định danh bằng `CID` `content_addressed_dag_store.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day42 #ipfs_cid_dag #content_addressing #immutable_archiving

---

## Day 43 — Mật Mã Học Bằng Chứng Không Tiết Lộ `ZK-SNARK` (Phần 1): Thiết Kế Mạch Ràng Buộc Đại Số Với `Circom`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biểu diễn điều kiện kiểm tra quyền hạn hoặc độ tuổi thành hệ phương trình ràng buộc toán học không tiết lộ giá trị bí mật.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (Kết Nối Giao Diện Với `wagmi` & Xác Minh Chữ Ký Dữ Liệu Có Cấu Trúc Rõ Nghĩa Theo Chuẩn `EIP-712` Trên Mạng Cục Bộ): Hiển thị rõ ràng từng trường thông tin con người đọc hiểu được khi ký xác nhận phê duyệt đa chữ ký n; Day 40 (Kiểm Toán Phòng Thủ Hợp Đồng Thông Minh Trên Nút Cục Bộ: Chống Gọi Lại Đệ Quy (`Reentrancy`), Kiểm Tra Quyền & Kiểm Thử Mờ): Áp dụng quy tắc Kiểm tra – Cập nhật trạng thái – Tương tác ngoài và viết bài kiểm thử bất biến săn l; Day 41 (Mô Hình Tài Khoản Thực Thi Song Song Trên Bộ Mô Phỏng `Solana` Cục Bộ & Địa Chỉ Dẫn Xuất Chương Trình (`PDA`)): Hiểu cách tách biệt mã chương trình không trạng thái khỏi tài khoản lưu dữ liệu giúp xử lý hàng nghì; Day 42 (Lưu Trữ Định Danh Theo Nội Dung Bất Biến Với `IPFS CID` & Đồ Thị Có Hướng Không Chu Trình `Merkle DAG`): Đảm bảo mọi tệp hồ sơ lưu trữ phân tán đều được định danh trực tiếp bằng mã băm mật mã của chính nội
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Mật Mã Học `ZK-SNARK` (Phần 2): Sinh Bằng Chứng Trên Trình Duyệt Bằng `SnarkJS` & Gỡ Bẫy Tái Phát Bằng Chứng Với `Nullifier` (Tạo bằng chứng trong Web Worker vài trăm mili-giây và dùng mã định danh hủy một lần ngăn người dùng nộp lại bằng chứng c)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ mạch ràng buộc kiểm chứng điều kiện riêng tư bằng `Circom` `private_eligibility_circuit`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ mạch ràng buộc kiểm chứng điều kiện riêng tư bằng `Circom` `private_eligibility_circuit`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Biểu diễn điều kiện kiểm tra quyền hạn hoặc độ tuổi thành hệ phương trình ràng buộc toán học kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Mật Mã Học Bằng Chứng Không Tiết Lộ `ZK-SNARK` (Phần 1): Thiết Kế Mạch Ràng Buộc Đại Số Với `Circom`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biểu diễn điều kiện kiểm tra quyền hạn hoặc độ tuổi thành hệ phương trình ràng buộc toán học không tiết lộ giá trị bí mật.
- Bài 2: Triển khai & kiểm chứng tự động Bộ mạch ràng buộc kiểm chứng điều kiện riêng tư bằng `Circom` `private_eligibility_circuit`
- Sản phẩm đầu ra kiểm chứng: Bộ mạch ràng buộc kiểm chứng điều kiện riêng tư bằng `Circom` `private_eligibility_circuit`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day43 #zero_knowledge_proofs #circom_circuits #r1cs_constraints

---

## Day 44 — Mật Mã Học `ZK-SNARK` (Phần 2): Sinh Bằng Chứng Trên Trình Duyệt Bằng `SnarkJS` & Gỡ Bẫy Tái Phát Bằng Chứng Với `Nullifier`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo bằng chứng trong Web Worker vài trăm mili-giây và dùng mã định danh hủy một lần ngăn người dùng nộp lại bằng chứng cũ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Kiểm Toán Phòng Thủ Hợp Đồng Thông Minh Trên Nút Cục Bộ: Chống Gọi Lại Đệ Quy (`Reentrancy`), Kiểm Tra Quyền & Kiểm Thử Mờ): Áp dụng quy tắc Kiểm tra – Cập nhật trạng thái – Tương tác ngoài và viết bài kiểm thử bất biến săn l; Day 41 (Mô Hình Tài Khoản Thực Thi Song Song Trên Bộ Mô Phỏng `Solana` Cục Bộ & Địa Chỉ Dẫn Xuất Chương Trình (`PDA`)): Hiểu cách tách biệt mã chương trình không trạng thái khỏi tài khoản lưu dữ liệu giúp xử lý hàng nghì; Day 42 (Lưu Trữ Định Danh Theo Nội Dung Bất Biến Với `IPFS CID` & Đồ Thị Có Hướng Không Chu Trình `Merkle DAG`): Đảm bảo mọi tệp hồ sơ lưu trữ phân tán đều được định danh trực tiếp bằng mã băm mật mã của chính nội; Day 43 (Mật Mã Học Bằng Chứng Không Tiết Lộ `ZK-SNARK` (Phần 1): Thiết Kế Mạch Ràng Buộc Đại Số Với `Circom`): Biểu diễn điều kiện kiểm tra quyền hạn hoặc độ tuổi thành hệ phương trình ràng buộc toán học không t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Cây `Merkle`, Giao Tiếp Có Kiểu `viem`, Định Danh `CID` & Bằng Chứng Riêng Tư `ZK-SNARK` (Tổng hợp ứng dụng mật mã học hiện đại để chống làm giả hồ sơ, xác minh nguồn gốc dữ liệu và bảo vệ quyền riêng tư người )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống xác minh tư cách thành viên bảo vệ quyền riêng tư `zk_private_membership_prover.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hệ thống xác minh tư cách thành viên bảo vệ quyền riêng tư `zk_private_membership_prover.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tạo bằng chứng trong Web Worker vài trăm mili-giây và dùng mã định danh hủy một lần ngăn người
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Mật Mã Học `ZK-SNARK` (Phần 2): Sinh Bằng Chứng Trên Trình Duyệt Bằng `SnarkJS` & Gỡ Bẫy Tái Phát Bằng Chứng Với `Nullifier`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo bằng chứng trong Web Worker vài trăm mili-giây và dùng mã định danh hủy một lần ngăn người dùng nộp lại bằng chứng cũ.
- Bài 2: Triển khai & kiểm chứng tự động Hệ thống xác minh tư cách thành viên bảo vệ quyền riêng tư `zk_private_membership_prover.ts`
- Sản phẩm đầu ra kiểm chứng: Hệ thống xác minh tư cách thành viên bảo vệ quyền riêng tư `zk_private_membership_prover.ts`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day44 #snarkjs_prover #zk_nullifier_guard #privacy_preserving_auth

---

## Day 45 — Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Cây `Merkle`, Giao Tiếp Có Kiểu `viem`, Định Danh `CID` & Bằng Chứng Riêng Tư `ZK-SNARK`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 4: Mật Mã Học Ứng Dụng, `Blockchain / Web3` (`EVM` `viem`/`wagmi`, `Solana` v2, `IPFS`) & Bằng Chứng `ZK-SNARK` (`SnarkJS`) Trên Mạng Lab Cục Bộ | Unit: Cây Merkle & Chữ ký secp256k1/Ed25519, EVM cục bộ Anvil + viem/wagmi/EIP-712, Solana v2 + IPFS CID & Bằng chứng ZK-SNARK | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp ứng dụng mật mã học hiện đại để chống làm giả hồ sơ, xác minh nguồn gốc dữ liệu và bảo vệ quyền riêng tư người dùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Mô Hình Tài Khoản Thực Thi Song Song Trên Bộ Mô Phỏng `Solana` Cục Bộ & Địa Chỉ Dẫn Xuất Chương Trình (`PDA`)): Hiểu cách tách biệt mã chương trình không trạng thái khỏi tài khoản lưu dữ liệu giúp xử lý hàng nghì; Day 42 (Lưu Trữ Định Danh Theo Nội Dung Bất Biến Với `IPFS CID` & Đồ Thị Có Hướng Không Chu Trình `Merkle DAG`): Đảm bảo mọi tệp hồ sơ lưu trữ phân tán đều được định danh trực tiếp bằng mã băm mật mã của chính nội; Day 43 (Mật Mã Học Bằng Chứng Không Tiết Lộ `ZK-SNARK` (Phần 1): Thiết Kế Mạch Ràng Buộc Đại Số Với `Circom`): Biểu diễn điều kiện kiểm tra quyền hạn hoặc độ tuổi thành hệ phương trình ràng buộc toán học không t; Day 44 (Mật Mã Học `ZK-SNARK` (Phần 2): Sinh Bằng Chứng Trên Trình Duyệt Bằng `SnarkJS` & Gỡ Bẫy Tái Phát Bằng Chứng Với `Nullifier`): Tạo bằng chứng trong Web Worker vài trăm mili-giây và dùng mã định danh hủy một lần ngăn người dùng 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ khung xác thực văn bằng số chống giả mạo trên mạng lab cục bộ `ch04_crypto_verification_suite`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ khung xác thực văn bằng số chống giả mạo trên mạng lab cục bộ `ch04_crypto_verification_suite`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tổng hợp ứng dụng mật mã học hiện đại để chống làm giả hồ sơ, xác minh nguồn gốc dữ liệu và bảo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Cây `Merkle`, Giao Tiếp Có Kiểu `viem`, Định Danh `CID` & Bằng Chứng Riêng Tư `ZK-SNARK`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp ứng dụng mật mã học hiện đại để chống làm giả hồ sơ, xác minh nguồn gốc dữ liệu và bảo vệ quyền riêng tư người dùng.
- Bài 2: Triển khai & kiểm chứng tự động Bộ khung xác thực văn bằng số chống giả mạo trên mạng lab cục bộ `ch04_crypto_verification_suite`
- Sản phẩm đầu ra kiểm chứng: Bộ khung xác thực văn bằng số chống giả mạo trên mạng lab cục bộ `ch04_crypto_verification_suite`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day45 #review #merkle_crypto #viem_localnet #zk_snarkjs

---

# Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học)

## Day 46 — Đại Đồ Án Ngày 1/25: Thiết Kế Kiến Trúc Tổng Thể `OmniStudio JS` & Khởi Tạo Monorepo 8 Gói Với `pnpm` + `Turborepo` + `TypeScript 7 (tsgo)` + `Biome`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc Monorepo TS 7, Lõi Miền Hexagonal, CSDL Đa Thuê Bao PostgreSQL RLS, Passkeys/E2EE & Thanh Toán VietQR | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết lập đồ thị phụ thuộc một chiều có kiểm tra ranh giới tự động và gói hợp đồng `Standard Schema` dùng chung xuyên suốt mọi nền tảng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Đại Đồ Án Ngày 2/25: Cài Đặt Tầng Nghiệp Vụ Lõi `@omni/domain` Theo `Hexagonal Architecture`, `DDD Aggregates` & Đường Ray Lỗi Có Kiểu `Result<T, E>` (Mô hình hóa Không gian làm việc, Tài liệu, Bảng vẽ, Kênh họp và Gói thuê bao bằng Branded Types chạy kiểm thử 100% trong)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung Monorepo `OmniStudio` biên dịch kiểm tra kiểu song song dưới 1 giây
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung Monorepo `OmniStudio` biên dịch kiểm tra kiểu song song dưới 1 giây; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thiết lập đồ thị phụ thuộc một chiều có kiểm tra ranh giới tự động và gói hợp đồng `Standard Sc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 1/25: Thiết Kế Kiến Trúc Tổng Thể `OmniStudio JS` & Khởi Tạo Monorepo 8 Gói Với `pnpm` + `Turborepo` + `TypeScript 7 (tsgo)` + `Biome`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập đồ thị phụ thuộc một chiều có kiểm tra ranh giới tự động và gói hợp đồng `Standard Schema` dùng chung xuyên suốt mọi nền tảng.
- Bài 2: Triển khai & kiểm chứng tự động Khung Monorepo `OmniStudio` biên dịch kiểm tra kiểu song song dưới 1 giây
- Sản phẩm đầu ra kiểm chứng: Khung Monorepo `OmniStudio` biên dịch kiểm tra kiểu song song dưới 1 giây

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day46 #omnistudio_arch #monorepo_ts7 #boundary_contracts #mega_phase1

---

## Day 47 — Đại Đồ Án Ngày 2/25: Cài Đặt Tầng Nghiệp Vụ Lõi `@omni/domain` Theo `Hexagonal Architecture`, `DDD Aggregates` & Đường Ray Lỗi Có Kiểu `Result<T, E>`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc Monorepo TS 7, Lõi Miền Hexagonal, CSDL Đa Thuê Bao PostgreSQL RLS, Passkeys/E2EE & Thanh Toán VietQR | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mô hình hóa Không gian làm việc, Tài liệu, Bảng vẽ, Kênh họp và Gói thuê bao bằng Branded Types chạy kiểm thử 100% trong bộ nhớ không cần hạ tầng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Đại Đồ Án Ngày 1/25: Thiết Kế Kiến Trúc Tổng Thể `OmniStudio JS` & Khởi Tạo Monorepo 8 Gói Với `pnpm` + `Turborepo` + `TypeScript 7 (tsgo)` + `Biome`): Thiết lập đồ thị phụ thuộc một chiều có kiểm tra ranh giới tự động và gói hợp đồng `Standard Schema`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Đại Đồ Án Ngày 3/25: Lược Đồ `PostgreSQL` + `Drizzle ORM`, Cô Lập Đa Tổ Chức `Row-Level Security` & Động Cơ Phân Quyền Quan Hệ `ReBAC` Kèm Nhật Ký Nối Băm (Tự động khóa ngữ cảnh thuê bao qua `AsyncLocalStorage` và kiểm tra quyền thừa kế theo cây thư mục dự án trong thời gian )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói `@omni/domain` vượt qua toàn bộ kiểm thử đơn vị và bất biến `fast-check`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Gói `@omni/domain` vượt qua toàn bộ kiểm thử đơn vị và bất biến `fast-check`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Mô hình hóa Không gian làm việc, Tài liệu, Bảng vẽ, Kênh họp và Gói thuê bao bằng Branded Types
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 2/25: Cài Đặt Tầng Nghiệp Vụ Lõi `@omni/domain` Theo `Hexagonal Architecture`, `DDD Aggregates` & Đường Ray Lỗi Có Kiểu `Result<T, E>`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mô hình hóa Không gian làm việc, Tài liệu, Bảng vẽ, Kênh họp và Gói thuê bao bằng Branded Types chạy kiểm thử 100% trong bộ nhớ không cần hạ tầng.
- Bài 2: Triển khai & kiểm chứng tự động Gói `@omni/domain` vượt qua toàn bộ kiểm thử đơn vị và bất biến `fast-check`
- Sản phẩm đầu ra kiểm chứng: Gói `@omni/domain` vượt qua toàn bộ kiểm thử đơn vị và bất biến `fast-check`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day47 #omnistudio_domain #hexagonal_ports #ddd_invariants #mega_phase1

---

## Day 48 — Đại Đồ Án Ngày 3/25: Lược Đồ `PostgreSQL` + `Drizzle ORM`, Cô Lập Đa Tổ Chức `Row-Level Security` & Động Cơ Phân Quyền Quan Hệ `ReBAC` Kèm Nhật Ký Nối Băm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc Monorepo TS 7, Lõi Miền Hexagonal, CSDL Đa Thuê Bao PostgreSQL RLS, Passkeys/E2EE & Thanh Toán VietQR | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động khóa ngữ cảnh thuê bao qua `AsyncLocalStorage` và kiểm tra quyền thừa kế theo cây thư mục dự án trong thời gian mili-giây.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Đại Đồ Án Ngày 1/25: Thiết Kế Kiến Trúc Tổng Thể `OmniStudio JS` & Khởi Tạo Monorepo 8 Gói Với `pnpm` + `Turborepo` + `TypeScript 7 (tsgo)` + `Biome`): Thiết lập đồ thị phụ thuộc một chiều có kiểm tra ranh giới tự động và gói hợp đồng `Standard Schema`; Day 47 (Đại Đồ Án Ngày 2/25: Cài Đặt Tầng Nghiệp Vụ Lõi `@omni/domain` Theo `Hexagonal Architecture`, `DDD Aggregates` & Đường Ray Lỗi Có Kiểu `Result<T, E>`): Mô hình hóa Không gian làm việc, Tài liệu, Bảng vẽ, Kênh họp và Gói thuê bao bằng Branded Types chạy
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Đại Đồ Án Ngày 4/25: Đăng Nhập Không Mật Khẩu `Passkeys` (`WebAuthn`), Luân Chuyển Họ Phiên & Két Tài Liệu Riêng Tư Mã Hóa Đầu-Cuối `Web Crypto AES-256-GCM` (Cho phép người dùng khóa mật các trang tài liệu chiến lược bằng khóa dẫn xuất phía khách mà quản trị viên máy chủ cũng k)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tầng lưu trữ & phân quyền đa tổ chức chống rò rỉ dữ liệu chéo
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Tầng lưu trữ & phân quyền đa tổ chức chống rò rỉ dữ liệu chéo; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động khóa ngữ cảnh thuê bao qua `AsyncLocalStorage` và kiểm tra quyền thừa kế theo cây thư m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 3/25: Lược Đồ `PostgreSQL` + `Drizzle ORM`, Cô Lập Đa Tổ Chức `Row-Level Security` & Động Cơ Phân Quyền Quan Hệ `ReBAC` Kèm Nhật Ký Nối Băm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động khóa ngữ cảnh thuê bao qua `AsyncLocalStorage` và kiểm tra quyền thừa kế theo cây thư mục dự án trong thời gian mili-giây.
- Bài 2: Triển khai & kiểm chứng tự động Tầng lưu trữ & phân quyền đa tổ chức chống rò rỉ dữ liệu chéo
- Sản phẩm đầu ra kiểm chứng: Tầng lưu trữ & phân quyền đa tổ chức chống rò rỉ dữ liệu chéo

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day48 #omnistudio_db #rls_tenancy #rebac_zanzibar #mega_phase1

---

## Day 49 — Đại Đồ Án Ngày 4/25: Đăng Nhập Không Mật Khẩu `Passkeys` (`WebAuthn`), Luân Chuyển Họ Phiên & Két Tài Liệu Riêng Tư Mã Hóa Đầu-Cuối `Web Crypto AES-256-GCM`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc Monorepo TS 7, Lõi Miền Hexagonal, CSDL Đa Thuê Bao PostgreSQL RLS, Passkeys/E2EE & Thanh Toán VietQR | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép người dùng khóa mật các trang tài liệu chiến lược bằng khóa dẫn xuất phía khách mà quản trị viên máy chủ cũng không thể giải mã.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Đại Đồ Án Ngày 1/25: Thiết Kế Kiến Trúc Tổng Thể `OmniStudio JS` & Khởi Tạo Monorepo 8 Gói Với `pnpm` + `Turborepo` + `TypeScript 7 (tsgo)` + `Biome`): Thiết lập đồ thị phụ thuộc một chiều có kiểm tra ranh giới tự động và gói hợp đồng `Standard Schema`; Day 47 (Đại Đồ Án Ngày 2/25: Cài Đặt Tầng Nghiệp Vụ Lõi `@omni/domain` Theo `Hexagonal Architecture`, `DDD Aggregates` & Đường Ray Lỗi Có Kiểu `Result<T, E>`): Mô hình hóa Không gian làm việc, Tài liệu, Bảng vẽ, Kênh họp và Gói thuê bao bằng Branded Types chạy; Day 48 (Đại Đồ Án Ngày 3/25: Lược Đồ `PostgreSQL` + `Drizzle ORM`, Cô Lập Đa Tổ Chức `Row-Level Security` & Động Cơ Phân Quyền Quan Hệ `ReBAC` Kèm Nhật Ký Nối Băm): Tự động khóa ngữ cảnh thuê bao qua `AsyncLocalStorage` và kiểm tra quyền thừa kế theo cây thư mục dự
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Đại Đồ Án Ngày 5/25: Phân Hệ Gói Cước & Hạch Toán Doanh Nghiệp — Sổ Cái Kép `BigInt` (Chuẩn IFRS / TT200 Năm 2026), `Idempotency` & Thanh Toán `Stripe` + `VietQR` (Sinh mã QR chuyển khoản chuẩn EMVCo theo từng hóa đơn, đối soát Webhook lũy đẳng và mở khóa hạn mức lưu trữ/AI ngay tức )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ định danh `Passkeys` & két sắt đầu-cuối của `OmniStudio`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ định danh `Passkeys` & két sắt đầu-cuối của `OmniStudio`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cho phép người dùng khóa mật các trang tài liệu chiến lược bằng khóa dẫn xuất phía khách mà quả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 4/25: Đăng Nhập Không Mật Khẩu `Passkeys` (`WebAuthn`), Luân Chuyển Họ Phiên & Két Tài Liệu Riêng Tư Mã Hóa Đầu-Cuối `Web Crypto AES-256-GCM`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người dùng khóa mật các trang tài liệu chiến lược bằng khóa dẫn xuất phía khách mà quản trị viên máy chủ cũng không thể giải mã.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ định danh `Passkeys` & két sắt đầu-cuối của `OmniStudio`
- Sản phẩm đầu ra kiểm chứng: Phân hệ định danh `Passkeys` & két sắt đầu-cuối của `OmniStudio`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day49 #omnistudio_auth #webauthn_login #envelope_e2ee #mega_phase1

---

## Day 50 — Đại Đồ Án Ngày 5/25: Phân Hệ Gói Cước & Hạch Toán Doanh Nghiệp — Sổ Cái Kép `BigInt` (Chuẩn IFRS / TT200 Năm 2026), `Idempotency` & Thanh Toán `Stripe` + `VietQR`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc Monorepo TS 7, Lõi Miền Hexagonal, CSDL Đa Thuê Bao PostgreSQL RLS, Passkeys/E2EE & Thanh Toán VietQR | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Sinh mã QR chuyển khoản chuẩn EMVCo theo từng hóa đơn, đối soát Webhook lũy đẳng và mở khóa hạn mức lưu trữ/AI ngay tức khắc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Đại Đồ Án Ngày 1/25: Thiết Kế Kiến Trúc Tổng Thể `OmniStudio JS` & Khởi Tạo Monorepo 8 Gói Với `pnpm` + `Turborepo` + `TypeScript 7 (tsgo)` + `Biome`): Thiết lập đồ thị phụ thuộc một chiều có kiểm tra ranh giới tự động và gói hợp đồng `Standard Schema`; Day 47 (Đại Đồ Án Ngày 2/25: Cài Đặt Tầng Nghiệp Vụ Lõi `@omni/domain` Theo `Hexagonal Architecture`, `DDD Aggregates` & Đường Ray Lỗi Có Kiểu `Result<T, E>`): Mô hình hóa Không gian làm việc, Tài liệu, Bảng vẽ, Kênh họp và Gói thuê bao bằng Branded Types chạy; Day 48 (Đại Đồ Án Ngày 3/25: Lược Đồ `PostgreSQL` + `Drizzle ORM`, Cô Lập Đa Tổ Chức `Row-Level Security` & Động Cơ Phân Quyền Quan Hệ `ReBAC` Kèm Nhật Ký Nối Băm): Tự động khóa ngữ cảnh thuê bao qua `AsyncLocalStorage` và kiểm tra quyền thừa kế theo cây thư mục dự; Day 49 (Đại Đồ Án Ngày 4/25: Đăng Nhập Không Mật Khẩu `Passkeys` (`WebAuthn`), Luân Chuyển Họ Phiên & Két Tài Liệu Riêng Tư Mã Hóa Đầu-Cuối `Web Crypto AES-256-GCM`): Cho phép người dùng khóa mật các trang tài liệu chiến lược bằng khóa dẫn xuất phía khách mà quản trị
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ tài chính & thuê bao cân bằng sổ cái chính xác từng đồng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ tài chính & thuê bao cân bằng sổ cái chính xác từng đồng; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Sinh mã QR chuyển khoản chuẩn EMVCo theo từng hóa đơn, đối soát Webhook lũy đẳng và mở khóa hạn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 5/25: Phân Hệ Gói Cước & Hạch Toán Doanh Nghiệp — Sổ Cái Kép `BigInt` (Chuẩn IFRS / TT200 Năm 2026), `Idempotency` & Thanh Toán `Stripe` + `VietQR`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sinh mã QR chuyển khoản chuẩn EMVCo theo từng hóa đơn, đối soát Webhook lũy đẳng và mở khóa hạn mức lưu trữ/AI ngay tức khắc.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ tài chính & thuê bao cân bằng sổ cái chính xác từng đồng
- Sản phẩm đầu ra kiểm chứng: Phân hệ tài chính & thuê bao cân bằng sổ cái chính xác từng đồng

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day50 #omnistudio_billing #ledger_accounting #emvco_vietqr #mega_phase1

---

## Day 51 — Đại Đồ Án Ngày 6/25: Giao Diện Web `@omni/web` (`Next.js`/`React 19`), Design System `Tailwind v4` + `Storybook 8`, Bảng Lệnh `WAI-ARIA` & Chuẩn Tiếng Việt `Intl`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 2 (Ngày 6–10): Giao diện Web React 19 + Storybook, Động cơ Local-First (SQLite WASM + CRDT Yjs), Soạn thảo ProseMirror, Bảng trắng Canvas 2D & Rust WASM SIMD | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây dựng không gian đa khung điều khiển trọn vẹn bằng bàn phím, sắp xếp/tìm kiếm không dấu tiếng Việt chuẩn xác và đạt chỉ số `INP < 40ms`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Đại Đồ Án Ngày 7/25: Trái Tim `Local-First` Kết Hợp Cơ Sở Dữ Liệu `SQLite WASM` Trên `OPFS` Cùng Đồng Bộ Cộng Tác Đa Thiết Bị Không Xung Đột `CRDT Yjs` (Mở mọi trang dự án trong 0ms từ ổ đĩa ảo trình duyệt, làm việc ngoại tuyến nhiều giờ và tự hợp nhất delta nhị phân ngay )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung giao diện ứng dụng chính mượt mà đạt chuẩn tiếp cận WCAG 2.2
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung giao diện ứng dụng chính mượt mà đạt chuẩn tiếp cận WCAG 2.2; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xây dựng không gian đa khung điều khiển trọn vẹn bằng bàn phím, sắp xếp/tìm kiếm không dấu tiến
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 6/25: Giao Diện Web `@omni/web` (`Next.js`/`React 19`), Design System `Tailwind v4` + `Storybook 8`, Bảng Lệnh `WAI-ARIA` & Chuẩn Tiếng Việt `Intl`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng không gian đa khung điều khiển trọn vẹn bằng bàn phím, sắp xếp/tìm kiếm không dấu tiếng Việt chuẩn xác và đạt chỉ số `INP < 40ms`.
- Bài 2: Triển khai & kiểm chứng tự động Khung giao diện ứng dụng chính mượt mà đạt chuẩn tiếp cận WCAG 2.2
- Sản phẩm đầu ra kiểm chứng: Khung giao diện ứng dụng chính mượt mà đạt chuẩn tiếp cận WCAG 2.2

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day51 #omnistudio_ui #design_tokens_v4 #command_palette #mega_phase2

---

## Day 52 — Đại Đồ Án Ngày 7/25: Trái Tim `Local-First` Kết Hợp Cơ Sở Dữ Liệu `SQLite WASM` Trên `OPFS` Cùng Đồng Bộ Cộng Tác Đa Thiết Bị Không Xung Đột `CRDT Yjs`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 2 (Ngày 6–10): Giao diện Web React 19 + Storybook, Động cơ Local-First (SQLite WASM + CRDT Yjs), Soạn thảo ProseMirror, Bảng trắng Canvas 2D & Rust WASM SIMD | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mở mọi trang dự án trong 0ms từ ổ đĩa ảo trình duyệt, làm việc ngoại tuyến nhiều giờ và tự hợp nhất delta nhị phân ngay khi có mạng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Đại Đồ Án Ngày 6/25: Giao Diện Web `@omni/web` (`Next.js`/`React 19`), Design System `Tailwind v4` + `Storybook 8`, Bảng Lệnh `WAI-ARIA` & Chuẩn Tiếng Việt `Intl`): Xây dựng không gian đa khung điều khiển trọn vẹn bằng bàn phím, sắp xếp/tìm kiếm không dấu tiếng Việ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Đại Đồ Án Ngày 8/25: Trình Biên Tập Tri Thức Đa Con Trỏ (`ProseMirror`/`TipTap`) Kết Hợp Đường Ống `Unified`/`Remark`/`Shiki`, Toán `KaTeX` & So Sánh Lịch Sử `Myers Diff` (Hỗ trợ soạn thảo cộng tác thời gian thực có khối mã nguồn sáng tối, sơ đồ Mermaid trực tiếp và thanh trượt tua xem lại l)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ lưu trữ & đồng bộ Local-First chịu mất mạng hoàn toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Động cơ lưu trữ & đồng bộ Local-First chịu mất mạng hoàn toàn; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Mở mọi trang dự án trong 0ms từ ổ đĩa ảo trình duyệt, làm việc ngoại tuyến nhiều giờ và tự hợp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 7/25: Trái Tim `Local-First` Kết Hợp Cơ Sở Dữ Liệu `SQLite WASM` Trên `OPFS` Cùng Đồng Bộ Cộng Tác Đa Thiết Bị Không Xung Đột `CRDT Yjs`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mở mọi trang dự án trong 0ms từ ổ đĩa ảo trình duyệt, làm việc ngoại tuyến nhiều giờ và tự hợp nhất delta nhị phân ngay khi có mạng.
- Bài 2: Triển khai & kiểm chứng tự động Động cơ lưu trữ & đồng bộ Local-First chịu mất mạng hoàn toàn
- Sản phẩm đầu ra kiểm chứng: Động cơ lưu trữ & đồng bộ Local-First chịu mất mạng hoàn toàn

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day52 #omnistudio_sync #opfs_sqlite #yjs_delta #mega_phase2

---

## Day 53 — Đại Đồ Án Ngày 8/25: Trình Biên Tập Tri Thức Đa Con Trỏ (`ProseMirror`/`TipTap`) Kết Hợp Đường Ống `Unified`/`Remark`/`Shiki`, Toán `KaTeX` & So Sánh Lịch Sử `Myers Diff`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 2 (Ngày 6–10): Giao diện Web React 19 + Storybook, Động cơ Local-First (SQLite WASM + CRDT Yjs), Soạn thảo ProseMirror, Bảng trắng Canvas 2D & Rust WASM SIMD | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hỗ trợ soạn thảo cộng tác thời gian thực có khối mã nguồn sáng tối, sơ đồ Mermaid trực tiếp và thanh trượt tua xem lại lịch sử sửa đổi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Đại Đồ Án Ngày 6/25: Giao Diện Web `@omni/web` (`Next.js`/`React 19`), Design System `Tailwind v4` + `Storybook 8`, Bảng Lệnh `WAI-ARIA` & Chuẩn Tiếng Việt `Intl`): Xây dựng không gian đa khung điều khiển trọn vẹn bằng bàn phím, sắp xếp/tìm kiếm không dấu tiếng Việ; Day 52 (Đại Đồ Án Ngày 7/25: Trái Tim `Local-First` Kết Hợp Cơ Sở Dữ Liệu `SQLite WASM` Trên `OPFS` Cùng Đồng Bộ Cộng Tác Đa Thiết Bị Không Xung Đột `CRDT Yjs`): Mở mọi trang dự án trong 0ms từ ổ đĩa ảo trình duyệt, làm việc ngoại tuyến nhiều giờ và tự hợp nhất 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Đại Đồ Án Ngày 9/25: Khung Vẽ Kiến Trúc Vô Cực (`Canvas 2D` + Chỉ Mục `R-Tree` + Hoạt Ảnh `FLIP`) & Khối Bảng Tính Công Thức `DAG` Nhúng Giữa Trang Tài Liệu (Kéo thả sơ đồ 20.000 nút mượt 60fps liên kết trực tiếp với bảng số liệu tự động tính lại theo đồ thị phụ thuộc ô.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình soạn thảo tài liệu kỹ thuật cộng tác của `OmniStudio`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình soạn thảo tài liệu kỹ thuật cộng tác của `OmniStudio`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hỗ trợ soạn thảo cộng tác thời gian thực có khối mã nguồn sáng tối, sơ đồ Mermaid trực tiếp và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 8/25: Trình Biên Tập Tri Thức Đa Con Trỏ (`ProseMirror`/`TipTap`) Kết Hợp Đường Ống `Unified`/`Remark`/`Shiki`, Toán `KaTeX` & So Sánh Lịch Sử `Myers Diff`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hỗ trợ soạn thảo cộng tác thời gian thực có khối mã nguồn sáng tối, sơ đồ Mermaid trực tiếp và thanh trượt tua xem lại lịch sử sửa đổi.
- Bài 2: Triển khai & kiểm chứng tự động Trình soạn thảo tài liệu kỹ thuật cộng tác của `OmniStudio`
- Sản phẩm đầu ra kiểm chứng: Trình soạn thảo tài liệu kỹ thuật cộng tác của `OmniStudio`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day53 #omnistudio_editor #collab_cursors #markdown_ast #mega_phase2

---

## Day 54 — Đại Đồ Án Ngày 9/25: Khung Vẽ Kiến Trúc Vô Cực (`Canvas 2D` + Chỉ Mục `R-Tree` + Hoạt Ảnh `FLIP`) & Khối Bảng Tính Công Thức `DAG` Nhúng Giữa Trang Tài Liệu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 2 (Ngày 6–10): Giao diện Web React 19 + Storybook, Động cơ Local-First (SQLite WASM + CRDT Yjs), Soạn thảo ProseMirror, Bảng trắng Canvas 2D & Rust WASM SIMD | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kéo thả sơ đồ 20.000 nút mượt 60fps liên kết trực tiếp với bảng số liệu tự động tính lại theo đồ thị phụ thuộc ô.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Đại Đồ Án Ngày 6/25: Giao Diện Web `@omni/web` (`Next.js`/`React 19`), Design System `Tailwind v4` + `Storybook 8`, Bảng Lệnh `WAI-ARIA` & Chuẩn Tiếng Việt `Intl`): Xây dựng không gian đa khung điều khiển trọn vẹn bằng bàn phím, sắp xếp/tìm kiếm không dấu tiếng Việ; Day 52 (Đại Đồ Án Ngày 7/25: Trái Tim `Local-First` Kết Hợp Cơ Sở Dữ Liệu `SQLite WASM` Trên `OPFS` Cùng Đồng Bộ Cộng Tác Đa Thiết Bị Không Xung Đột `CRDT Yjs`): Mở mọi trang dự án trong 0ms từ ổ đĩa ảo trình duyệt, làm việc ngoại tuyến nhiều giờ và tự hợp nhất ; Day 53 (Đại Đồ Án Ngày 8/25: Trình Biên Tập Tri Thức Đa Con Trỏ (`ProseMirror`/`TipTap`) Kết Hợp Đường Ống `Unified`/`Remark`/`Shiki`, Toán `KaTeX` & So Sánh Lịch Sử `Myers Diff`): Hỗ trợ soạn thảo cộng tác thời gian thực có khối mã nguồn sáng tối, sơ đồ Mermaid trực tiếp và thanh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Đại Đồ Án Ngày 10/25: Gói Tăng Tốc `@omni/wasm-accel` Biên Dịch Từ `Rust` Sang `WASM SIMD` Cho Tìm Kiếm Tương Đồng Vector Ngoại Tuyến, Nén Nhanh & Băm Khối (Thực hiện quét tương đồng ngữ nghĩa trên 50.000 đoạn ghi chú cục bộ trong 3ms ngay trên Web Worker không tốn máy chủ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ bảng trắng vô cực & bảng tính sống tích hợp liền mạch
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ bảng trắng vô cực & bảng tính sống tích hợp liền mạch; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kéo thả sơ đồ 20.000 nút mượt 60fps liên kết trực tiếp với bảng số liệu tự động tính lại theo đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 9/25: Khung Vẽ Kiến Trúc Vô Cực (`Canvas 2D` + Chỉ Mục `R-Tree` + Hoạt Ảnh `FLIP`) & Khối Bảng Tính Công Thức `DAG` Nhúng Giữa Trang Tài Liệu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kéo thả sơ đồ 20.000 nút mượt 60fps liên kết trực tiếp với bảng số liệu tự động tính lại theo đồ thị phụ thuộc ô.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ bảng trắng vô cực & bảng tính sống tích hợp liền mạch
- Sản phẩm đầu ra kiểm chứng: Phân hệ bảng trắng vô cực & bảng tính sống tích hợp liền mạch

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day54 #omnistudio_canvas #spatial_rtree #reactive_cells #mega_phase2

---

## Day 55 — Đại Đồ Án Ngày 10/25: Gói Tăng Tốc `@omni/wasm-accel` Biên Dịch Từ `Rust` Sang `WASM SIMD` Cho Tìm Kiếm Tương Đồng Vector Ngoại Tuyến, Nén Nhanh & Băm Khối
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 2 (Ngày 6–10): Giao diện Web React 19 + Storybook, Động cơ Local-First (SQLite WASM + CRDT Yjs), Soạn thảo ProseMirror, Bảng trắng Canvas 2D & Rust WASM SIMD | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thực hiện quét tương đồng ngữ nghĩa trên 50.000 đoạn ghi chú cục bộ trong 3ms ngay trên Web Worker không tốn máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 51 (Đại Đồ Án Ngày 6/25: Giao Diện Web `@omni/web` (`Next.js`/`React 19`), Design System `Tailwind v4` + `Storybook 8`, Bảng Lệnh `WAI-ARIA` & Chuẩn Tiếng Việt `Intl`): Xây dựng không gian đa khung điều khiển trọn vẹn bằng bàn phím, sắp xếp/tìm kiếm không dấu tiếng Việ; Day 52 (Đại Đồ Án Ngày 7/25: Trái Tim `Local-First` Kết Hợp Cơ Sở Dữ Liệu `SQLite WASM` Trên `OPFS` Cùng Đồng Bộ Cộng Tác Đa Thiết Bị Không Xung Đột `CRDT Yjs`): Mở mọi trang dự án trong 0ms từ ổ đĩa ảo trình duyệt, làm việc ngoại tuyến nhiều giờ và tự hợp nhất ; Day 53 (Đại Đồ Án Ngày 8/25: Trình Biên Tập Tri Thức Đa Con Trỏ (`ProseMirror`/`TipTap`) Kết Hợp Đường Ống `Unified`/`Remark`/`Shiki`, Toán `KaTeX` & So Sánh Lịch Sử `Myers Diff`): Hỗ trợ soạn thảo cộng tác thời gian thực có khối mã nguồn sáng tối, sơ đồ Mermaid trực tiếp và thanh; Day 54 (Đại Đồ Án Ngày 9/25: Khung Vẽ Kiến Trúc Vô Cực (`Canvas 2D` + Chỉ Mục `R-Tree` + Hoạt Ảnh `FLIP`) & Khối Bảng Tính Công Thức `DAG` Nhúng Giữa Trang Tài Liệu): Kéo thả sơ đồ 20.000 nút mượt 60fps liên kết trực tiếp với bảng số liệu tự động tính lại theo đồ thị
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun tăng tốc số học và nén nhị phân bằng `Rust WASM SIMD`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun tăng tốc số học và nén nhị phân bằng `Rust WASM SIMD`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thực hiện quét tương đồng ngữ nghĩa trên 50.000 đoạn ghi chú cục bộ trong 3ms ngay trên Web Wor
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 10/25: Gói Tăng Tốc `@omni/wasm-accel` Biên Dịch Từ `Rust` Sang `WASM SIMD` Cho Tìm Kiếm Tương Đồng Vector Ngoại Tuyến, Nén Nhanh & Băm Khối
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực hiện quét tương đồng ngữ nghĩa trên 50.000 đoạn ghi chú cục bộ trong 3ms ngay trên Web Worker không tốn máy chủ.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun tăng tốc số học và nén nhị phân bằng `Rust WASM SIMD`
- Sản phẩm đầu ra kiểm chứng: Mô-đun tăng tốc số học và nén nhị phân bằng `Rust WASM SIMD`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day55 #omnistudio_wasm #simd_vectors #rust_accel #mega_phase2

---

## Day 56 — Đại Đồ Án Ngày 11/25: Kênh Đàm Thoại Nhóm & Chia Sẻ Màn Hình Tức Thì (`WebRTC` `SFU`/`P2P`) Kèm Truyền Tệp Thiết Kế Dung Lượng Lớn Qua `RTCDataChannel`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 3 (Ngày 11–15): Phòng họp WebRTC, Ghi hình phần cứng WebCodecs + AudioWorklet, Đồ thị 3D WebGPU, Phân tích DuckDB-WASM/GIS & Xuất PDF/Merkle | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Trò chuyện trực tiếp ngay bên lề bản vẽ đang cùng chỉnh sửa và bắn tệp nguyên gốc nhiều GB ngang hàng có kiểm tra toàn vẹn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Đại Đồ Án Ngày 12/25: Quay Bản Tin Video Giải Thích Màn Hình Kết Hợp Khử Ồn Thời Gian Thực `AudioWorklet` & Đóng Gói `.mp4` Tốc Độ Phần Cứng Bằng `WebCodecs` (Ghi lại báo cáo tiến độ hoặc tái hiện lỗi phần mềm kèm giọng nói trong trẻo, cắt bỏ đoạn thừa và xuất tệp MP4 ngay trên )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ phòng họp nhanh & truyền tệp trực tiếp của `OmniStudio`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ phòng họp nhanh & truyền tệp trực tiếp của `OmniStudio`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Trò chuyện trực tiếp ngay bên lề bản vẽ đang cùng chỉnh sửa và bắn tệp nguyên gốc nhiều GB ngan
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 11/25: Kênh Đàm Thoại Nhóm & Chia Sẻ Màn Hình Tức Thì (`WebRTC` `SFU`/`P2P`) Kèm Truyền Tệp Thiết Kế Dung Lượng Lớn Qua `RTCDataChannel`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trò chuyện trực tiếp ngay bên lề bản vẽ đang cùng chỉnh sửa và bắn tệp nguyên gốc nhiều GB ngang hàng có kiểm tra toàn vẹn.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ phòng họp nhanh & truyền tệp trực tiếp của `OmniStudio`
- Sản phẩm đầu ra kiểm chứng: Phân hệ phòng họp nhanh & truyền tệp trực tiếp của `OmniStudio`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day56 #omnistudio_huddle #live_screenshare #direct_filedrop #mega_phase3

---

## Day 57 — Đại Đồ Án Ngày 12/25: Quay Bản Tin Video Giải Thích Màn Hình Kết Hợp Khử Ồn Thời Gian Thực `AudioWorklet` & Đóng Gói `.mp4` Tốc Độ Phần Cứng Bằng `WebCodecs`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 3 (Ngày 11–15): Phòng họp WebRTC, Ghi hình phần cứng WebCodecs + AudioWorklet, Đồ thị 3D WebGPU, Phân tích DuckDB-WASM/GIS & Xuất PDF/Merkle | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghi lại báo cáo tiến độ hoặc tái hiện lỗi phần mềm kèm giọng nói trong trẻo, cắt bỏ đoạn thừa và xuất tệp MP4 ngay trên trình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Đại Đồ Án Ngày 11/25: Kênh Đàm Thoại Nhóm & Chia Sẻ Màn Hình Tức Thì (`WebRTC` `SFU`/`P2P`) Kèm Truyền Tệp Thiết Kế Dung Lượng Lớn Qua `RTCDataChannel`): Trò chuyện trực tiếp ngay bên lề bản vẽ đang cùng chỉnh sửa và bắn tệp nguyên gốc nhiều GB ngang hàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Đại Đồ Án Ngày 13/25: Chế Độ Khám Phá Đồ Thị Tri Thức 3D & Duyệt Mô Hình Kỹ Thuật `.glb` Tăng Tốc Bằng `Three.js` / `WebGPU Compute Shader` + Vật Lý `Rapier3D` (Mô phỏng lực hút/đẩy hàng vạn nút tài liệu liên kết trên nhân tính toán của GPU giúp nhìn tổng quan toàn bộ tri thức tổ )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình quay & biên tập bản tin video bất đồng bộ tích hợp sẵn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình quay & biên tập bản tin video bất đồng bộ tích hợp sẵn; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Ghi lại báo cáo tiến độ hoặc tái hiện lỗi phần mềm kèm giọng nói trong trẻo, cắt bỏ đoạn thừa v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 12/25: Quay Bản Tin Video Giải Thích Màn Hình Kết Hợp Khử Ồn Thời Gian Thực `AudioWorklet` & Đóng Gói `.mp4` Tốc Độ Phần Cứng Bằng `WebCodecs`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi lại báo cáo tiến độ hoặc tái hiện lỗi phần mềm kèm giọng nói trong trẻo, cắt bỏ đoạn thừa và xuất tệp MP4 ngay trên trình duyệt.
- Bài 2: Triển khai & kiểm chứng tự động Trình quay & biên tập bản tin video bất đồng bộ tích hợp sẵn
- Sản phẩm đầu ra kiểm chứng: Trình quay & biên tập bản tin video bất đồng bộ tích hợp sẵn

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day57 #omnistudio_loom #hardware_video_encode #dsp_denoise #mega_phase3

---

## Day 58 — Đại Đồ Án Ngày 13/25: Chế Độ Khám Phá Đồ Thị Tri Thức 3D & Duyệt Mô Hình Kỹ Thuật `.glb` Tăng Tốc Bằng `Three.js` / `WebGPU Compute Shader` + Vật Lý `Rapier3D`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 3 (Ngày 11–15): Phòng họp WebRTC, Ghi hình phần cứng WebCodecs + AudioWorklet, Đồ thị 3D WebGPU, Phân tích DuckDB-WASM/GIS & Xuất PDF/Merkle | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mô phỏng lực hút/đẩy hàng vạn nút tài liệu liên kết trên nhân tính toán của GPU giúp nhìn tổng quan toàn bộ tri thức tổ chức.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Đại Đồ Án Ngày 11/25: Kênh Đàm Thoại Nhóm & Chia Sẻ Màn Hình Tức Thì (`WebRTC` `SFU`/`P2P`) Kèm Truyền Tệp Thiết Kế Dung Lượng Lớn Qua `RTCDataChannel`): Trò chuyện trực tiếp ngay bên lề bản vẽ đang cùng chỉnh sửa và bắn tệp nguyên gốc nhiều GB ngang hàn; Day 57 (Đại Đồ Án Ngày 12/25: Quay Bản Tin Video Giải Thích Màn Hình Kết Hợp Khử Ồn Thời Gian Thực `AudioWorklet` & Đóng Gói `.mp4` Tốc Độ Phần Cứng Bằng `WebCodecs`): Ghi lại báo cáo tiến độ hoặc tái hiện lỗi phần mềm kèm giọng nói trong trẻo, cắt bỏ đoạn thừa và xuấ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Đại Đồ Án Ngày 14/25: Khối Phân Tích Tệp `Parquet`/CSV Triệu Dòng Với `DuckDB-WASM` + `Apache Arrow`, Biểu Đồ `ECharts` & Bản Đồ Không Gian `MapLibre` + `Deck.gl` (Nhúng trực tiếp truy vấn SQL phân tích dữ liệu lớn và bản đồ mật độ địa lý triệu điểm chạy mượt ngay bên trong trang báo)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Không gian trực quan hóa đồ thị 3D & xem mô hình sản phẩm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Không gian trực quan hóa đồ thị 3D & xem mô hình sản phẩm; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Mô phỏng lực hút/đẩy hàng vạn nút tài liệu liên kết trên nhân tính toán của GPU giúp nhìn tổng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 13/25: Chế Độ Khám Phá Đồ Thị Tri Thức 3D & Duyệt Mô Hình Kỹ Thuật `.glb` Tăng Tốc Bằng `Three.js` / `WebGPU Compute Shader` + Vật Lý `Rapier3D`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mô phỏng lực hút/đẩy hàng vạn nút tài liệu liên kết trên nhân tính toán của GPU giúp nhìn tổng quan toàn bộ tri thức tổ chức.
- Bài 2: Triển khai & kiểm chứng tự động Không gian trực quan hóa đồ thị 3D & xem mô hình sản phẩm
- Sản phẩm đầu ra kiểm chứng: Không gian trực quan hóa đồ thị 3D & xem mô hình sản phẩm

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day58 #omnistudio_graph3d #gpu_force_layout #glb_inspector #mega_phase3

---

## Day 59 — Đại Đồ Án Ngày 14/25: Khối Phân Tích Tệp `Parquet`/CSV Triệu Dòng Với `DuckDB-WASM` + `Apache Arrow`, Biểu Đồ `ECharts` & Bản Đồ Không Gian `MapLibre` + `Deck.gl`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 3 (Ngày 11–15): Phòng họp WebRTC, Ghi hình phần cứng WebCodecs + AudioWorklet, Đồ thị 3D WebGPU, Phân tích DuckDB-WASM/GIS & Xuất PDF/Merkle | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nhúng trực tiếp truy vấn SQL phân tích dữ liệu lớn và bản đồ mật độ địa lý triệu điểm chạy mượt ngay bên trong trang báo cáo.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Đại Đồ Án Ngày 11/25: Kênh Đàm Thoại Nhóm & Chia Sẻ Màn Hình Tức Thì (`WebRTC` `SFU`/`P2P`) Kèm Truyền Tệp Thiết Kế Dung Lượng Lớn Qua `RTCDataChannel`): Trò chuyện trực tiếp ngay bên lề bản vẽ đang cùng chỉnh sửa và bắn tệp nguyên gốc nhiều GB ngang hàn; Day 57 (Đại Đồ Án Ngày 12/25: Quay Bản Tin Video Giải Thích Màn Hình Kết Hợp Khử Ồn Thời Gian Thực `AudioWorklet` & Đóng Gói `.mp4` Tốc Độ Phần Cứng Bằng `WebCodecs`): Ghi lại báo cáo tiến độ hoặc tái hiện lỗi phần mềm kèm giọng nói trong trẻo, cắt bỏ đoạn thừa và xuấ; Day 58 (Đại Đồ Án Ngày 13/25: Chế Độ Khám Phá Đồ Thị Tri Thức 3D & Duyệt Mô Hình Kỹ Thuật `.glb` Tăng Tốc Bằng `Three.js` / `WebGPU Compute Shader` + Vật Lý `Rapier3D`): Mô phỏng lực hút/đẩy hàng vạn nút tài liệu liên kết trên nhân tính toán của GPU giúp nhìn tổng quan 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Đại Đồ Án Ngày 15/25: Kết Xuất Bộ Hồ Sơ Dự Án Ra `PDF` (Đóng Dấu Tọa Độ Chuẩn Xác), `Excel` (`.xlsx` Năm 2026), `Word` (`.docx`) Kèm Bằng Chứng Cây `Merkle` (Xuất chứng từ tiếng Việt chuẩn in ấn và cấp tệp bằng chứng mật mã xác nhận ngày giờ cùng nội dung hồ sơ chưa từng bị chỉ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ sổ tay phân tích dữ liệu OLAP & bản đồ GIS phía khách
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ sổ tay phân tích dữ liệu OLAP & bản đồ GIS phía khách; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Nhúng trực tiếp truy vấn SQL phân tích dữ liệu lớn và bản đồ mật độ địa lý triệu điểm chạy mượt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 14/25: Khối Phân Tích Tệp `Parquet`/CSV Triệu Dòng Với `DuckDB-WASM` + `Apache Arrow`, Biểu Đồ `ECharts` & Bản Đồ Không Gian `MapLibre` + `Deck.gl`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhúng trực tiếp truy vấn SQL phân tích dữ liệu lớn và bản đồ mật độ địa lý triệu điểm chạy mượt ngay bên trong trang báo cáo.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ sổ tay phân tích dữ liệu OLAP & bản đồ GIS phía khách
- Sản phẩm đầu ra kiểm chứng: Phân hệ sổ tay phân tích dữ liệu OLAP & bản đồ GIS phía khách

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day59 #omnistudio_analytics #parquet_queries #geospatial_layers #mega_phase3

---

## Day 60 — Đại Đồ Án Ngày 15/25: Kết Xuất Bộ Hồ Sơ Dự Án Ra `PDF` (Đóng Dấu Tọa Độ Chuẩn Xác), `Excel` (`.xlsx` Năm 2026), `Word` (`.docx`) Kèm Bằng Chứng Cây `Merkle`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 3 (Ngày 11–15): Phòng họp WebRTC, Ghi hình phần cứng WebCodecs + AudioWorklet, Đồ thị 3D WebGPU, Phân tích DuckDB-WASM/GIS & Xuất PDF/Merkle | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xuất chứng từ tiếng Việt chuẩn in ấn và cấp tệp bằng chứng mật mã xác nhận ngày giờ cùng nội dung hồ sơ chưa từng bị chỉnh sửa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Đại Đồ Án Ngày 11/25: Kênh Đàm Thoại Nhóm & Chia Sẻ Màn Hình Tức Thì (`WebRTC` `SFU`/`P2P`) Kèm Truyền Tệp Thiết Kế Dung Lượng Lớn Qua `RTCDataChannel`): Trò chuyện trực tiếp ngay bên lề bản vẽ đang cùng chỉnh sửa và bắn tệp nguyên gốc nhiều GB ngang hàn; Day 57 (Đại Đồ Án Ngày 12/25: Quay Bản Tin Video Giải Thích Màn Hình Kết Hợp Khử Ồn Thời Gian Thực `AudioWorklet` & Đóng Gói `.mp4` Tốc Độ Phần Cứng Bằng `WebCodecs`): Ghi lại báo cáo tiến độ hoặc tái hiện lỗi phần mềm kèm giọng nói trong trẻo, cắt bỏ đoạn thừa và xuấ; Day 58 (Đại Đồ Án Ngày 13/25: Chế Độ Khám Phá Đồ Thị Tri Thức 3D & Duyệt Mô Hình Kỹ Thuật `.glb` Tăng Tốc Bằng `Three.js` / `WebGPU Compute Shader` + Vật Lý `Rapier3D`): Mô phỏng lực hút/đẩy hàng vạn nút tài liệu liên kết trên nhân tính toán của GPU giúp nhìn tổng quan ; Day 59 (Đại Đồ Án Ngày 14/25: Khối Phân Tích Tệp `Parquet`/CSV Triệu Dòng Với `DuckDB-WASM` + `Apache Arrow`, Biểu Đồ `ECharts` & Bản Đồ Không Gian `MapLibre` + `Deck.gl`): Nhúng trực tiếp truy vấn SQL phân tích dữ liệu lớn và bản đồ mật độ địa lý triệu điểm chạy mượt ngay
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Đường ống xuất bản hồ sơ đa định dạng có chữ ký kiểm chứng toàn vẹn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Đường ống xuất bản hồ sơ đa định dạng có chữ ký kiểm chứng toàn vẹn; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xuất chứng từ tiếng Việt chuẩn in ấn và cấp tệp bằng chứng mật mã xác nhận ngày giờ cùng nội du
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 15/25: Kết Xuất Bộ Hồ Sơ Dự Án Ra `PDF` (Đóng Dấu Tọa Độ Chuẩn Xác), `Excel` (`.xlsx` Năm 2026), `Word` (`.docx`) Kèm Bằng Chứng Cây `Merkle`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xuất chứng từ tiếng Việt chuẩn in ấn và cấp tệp bằng chứng mật mã xác nhận ngày giờ cùng nội dung hồ sơ chưa từng bị chỉnh sửa.
- Bài 2: Triển khai & kiểm chứng tự động Đường ống xuất bản hồ sơ đa định dạng có chữ ký kiểm chứng toàn vẹn
- Sản phẩm đầu ra kiểm chứng: Đường ống xuất bản hồ sơ đa định dạng có chữ ký kiểm chứng toàn vẹn

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day60 #omnistudio_export #stamped_pdf #merkle_attestation #mega_phase3

---

## Day 61 — Đại Đồ Án Ngày 16/25: Kiến Trúc AI Lai — Chạy `WebLLM` (`WebGPU`) Ngoại Tuyến Cho Két Riêng Tư + `Hybrid RRF RAG` Có Trích Dẫn, `LangGraph.js` & Cặp `MCP` Server/Client
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 4 (Ngày 16–20): Bộ não AI Lai (WebLLM Offline + Hybrid RAG/LangGraph + MCP), Desktop Tauri, Mobile/MiniApp, Extension MV3/LSP & Cầu nối IoT/Sheets | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo ghi chú mật chỉ được tóm tắt bởi mô hình cục bộ trên máy người dùng, trong khi kho chung hỗ trợ tác tử tra cứu đa bước và chuẩn `MCP`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Đại Đồ Án Ngày 17/25: Đóng Gói Ứng Dụng Máy Trạm `@omni/desktop` Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL, Khay Hệ Thống, Phím Tắt Toàn Cục) & Bảng Điều Khiển `Ink TUI` (Gọi cửa sổ chụp nhanh ý tưởng từ bất kỳ phần mềm nào trên máy tính chỉ dưới 40MB RAM và quản trị kho tài liệu từ dòng lệ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ não trợ lý AI hai chế độ kèm bộ kiểm định chất lượng `AI Evals`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ não trợ lý AI hai chế độ kèm bộ kiểm định chất lượng `AI Evals`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đảm bảo ghi chú mật chỉ được tóm tắt bởi mô hình cục bộ trên máy người dùng, trong khi kho chun
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 16/25: Kiến Trúc AI Lai — Chạy `WebLLM` (`WebGPU`) Ngoại Tuyến Cho Két Riêng Tư + `Hybrid RRF RAG` Có Trích Dẫn, `LangGraph.js` & Cặp `MCP` Server/Client
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo ghi chú mật chỉ được tóm tắt bởi mô hình cục bộ trên máy người dùng, trong khi kho chung hỗ trợ tác tử tra cứu đa bước và chuẩn `MCP`.
- Bài 2: Triển khai & kiểm chứng tự động Bộ não trợ lý AI hai chế độ kèm bộ kiểm định chất lượng `AI Evals`
- Sản phẩm đầu ra kiểm chứng: Bộ não trợ lý AI hai chế độ kèm bộ kiểm định chất lượng `AI Evals`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day61 #omnistudio_ai_brain #privacy_routing #grounded_rag_mcp #mega_phase4

---

## Day 62 — Đại Đồ Án Ngày 17/25: Đóng Gói Ứng Dụng Máy Trạm `@omni/desktop` Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL, Khay Hệ Thống, Phím Tắt Toàn Cục) & Bảng Điều Khiển `Ink TUI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 4 (Ngày 16–20): Bộ não AI Lai (WebLLM Offline + Hybrid RAG/LangGraph + MCP), Desktop Tauri, Mobile/MiniApp, Extension MV3/LSP & Cầu nối IoT/Sheets | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gọi cửa sổ chụp nhanh ý tưởng từ bất kỳ phần mềm nào trên máy tính chỉ dưới 40MB RAM và quản trị kho tài liệu từ dòng lệnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Đại Đồ Án Ngày 16/25: Kiến Trúc AI Lai — Chạy `WebLLM` (`WebGPU`) Ngoại Tuyến Cho Két Riêng Tư + `Hybrid RRF RAG` Có Trích Dẫn, `LangGraph.js` & Cặp `MCP` Server/Client): Đảm bảo ghi chú mật chỉ được tóm tắt bởi mô hình cục bộ trên máy người dùng, trong khi kho chung hỗ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Đại Đồ Án Ngày 18/25: Ứng Dụng Đồng Hành `@omni/mobile` (`React Native` 120fps, Ghi Âm `Whisper` Ngoại Tuyến, Khóa Sinh Trắc Học) & Thẻ Duyệt Nhanh `Zalo`/`Telegram Mini App` (Ghi nhanh biên bản giọng nói khi đang di chuyển ngoài đường tự đồng bộ về dự án và bấm phê duyệt đề xuất ngay từ siêu ứn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản cài đặt Desktop siêu nhẹ & công cụ dòng lệnh TUI đồng hành
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bản cài đặt Desktop siêu nhẹ & công cụ dòng lệnh TUI đồng hành; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Gọi cửa sổ chụp nhanh ý tưởng từ bất kỳ phần mềm nào trên máy tính chỉ dưới 40MB RAM và quản tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 17/25: Đóng Gói Ứng Dụng Máy Trạm `@omni/desktop` Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL, Khay Hệ Thống, Phím Tắt Toàn Cục) & Bảng Điều Khiển `Ink TUI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gọi cửa sổ chụp nhanh ý tưởng từ bất kỳ phần mềm nào trên máy tính chỉ dưới 40MB RAM và quản trị kho tài liệu từ dòng lệnh.
- Bài 2: Triển khai & kiểm chứng tự động Bản cài đặt Desktop siêu nhẹ & công cụ dòng lệnh TUI đồng hành
- Sản phẩm đầu ra kiểm chứng: Bản cài đặt Desktop siêu nhẹ & công cụ dòng lệnh TUI đồng hành

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day62 #omnistudio_desktop #global_quick_capture #terminal_cockpit #mega_phase4

---

## Day 63 — Đại Đồ Án Ngày 18/25: Ứng Dụng Đồng Hành `@omni/mobile` (`React Native` 120fps, Ghi Âm `Whisper` Ngoại Tuyến, Khóa Sinh Trắc Học) & Thẻ Duyệt Nhanh `Zalo`/`Telegram Mini App`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 4 (Ngày 16–20): Bộ não AI Lai (WebLLM Offline + Hybrid RAG/LangGraph + MCP), Desktop Tauri, Mobile/MiniApp, Extension MV3/LSP & Cầu nối IoT/Sheets | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghi nhanh biên bản giọng nói khi đang di chuyển ngoài đường tự đồng bộ về dự án và bấm phê duyệt đề xuất ngay từ siêu ứng dụng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Đại Đồ Án Ngày 16/25: Kiến Trúc AI Lai — Chạy `WebLLM` (`WebGPU`) Ngoại Tuyến Cho Két Riêng Tư + `Hybrid RRF RAG` Có Trích Dẫn, `LangGraph.js` & Cặp `MCP` Server/Client): Đảm bảo ghi chú mật chỉ được tóm tắt bởi mô hình cục bộ trên máy người dùng, trong khi kho chung hỗ ; Day 62 (Đại Đồ Án Ngày 17/25: Đóng Gói Ứng Dụng Máy Trạm `@omni/desktop` Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL, Khay Hệ Thống, Phím Tắt Toàn Cục) & Bảng Điều Khiển `Ink TUI`): Gọi cửa sổ chụp nhanh ý tưởng từ bất kỳ phần mềm nào trên máy tính chỉ dưới 40MB RAM và quản trị kho
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Đại Đồ Án Ngày 19/25: Cặp Tiện Ích Mở Rộng — `Chrome MV3 Clipper` Lưu Trang Web Sạch Vào Dự Án & `VS Code Extension + LSP` Hiển Thị Đặc Tả Ngay Khi Lập Trình (Nối liền mạch vòng lặp từ đọc tài liệu trên trình duyệt sang viết mã trong IDE có đối chiếu trực tiếp với yêu cầu nghiệp)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ ghi chú giọng nói di động & thẻ phê duyệt công việc từ xa
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ ghi chú giọng nói di động & thẻ phê duyệt công việc từ xa; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Ghi nhanh biên bản giọng nói khi đang di chuyển ngoài đường tự đồng bộ về dự án và bấm phê duyệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 18/25: Ứng Dụng Đồng Hành `@omni/mobile` (`React Native` 120fps, Ghi Âm `Whisper` Ngoại Tuyến, Khóa Sinh Trắc Học) & Thẻ Duyệt Nhanh `Zalo`/`Telegram Mini App`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi nhanh biên bản giọng nói khi đang di chuyển ngoài đường tự đồng bộ về dự án và bấm phê duyệt đề xuất ngay từ siêu ứng dụng.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ ghi chú giọng nói di động & thẻ phê duyệt công việc từ xa
- Sản phẩm đầu ra kiểm chứng: Phân hệ ghi chú giọng nói di động & thẻ phê duyệt công việc từ xa

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day63 #omnistudio_companion #voice_memo_sync #remote_approval_flow #mega_phase4

---

## Day 64 — Đại Đồ Án Ngày 19/25: Cặp Tiện Ích Mở Rộng — `Chrome MV3 Clipper` Lưu Trang Web Sạch Vào Dự Án & `VS Code Extension + LSP` Hiển Thị Đặc Tả Ngay Khi Lập Trình
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 4 (Ngày 16–20): Bộ não AI Lai (WebLLM Offline + Hybrid RAG/LangGraph + MCP), Desktop Tauri, Mobile/MiniApp, Extension MV3/LSP & Cầu nối IoT/Sheets | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nối liền mạch vòng lặp từ đọc tài liệu trên trình duyệt sang viết mã trong IDE có đối chiếu trực tiếp với yêu cầu nghiệp vụ trong `OmniStudio`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Đại Đồ Án Ngày 16/25: Kiến Trúc AI Lai — Chạy `WebLLM` (`WebGPU`) Ngoại Tuyến Cho Két Riêng Tư + `Hybrid RRF RAG` Có Trích Dẫn, `LangGraph.js` & Cặp `MCP` Server/Client): Đảm bảo ghi chú mật chỉ được tóm tắt bởi mô hình cục bộ trên máy người dùng, trong khi kho chung hỗ ; Day 62 (Đại Đồ Án Ngày 17/25: Đóng Gói Ứng Dụng Máy Trạm `@omni/desktop` Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL, Khay Hệ Thống, Phím Tắt Toàn Cục) & Bảng Điều Khiển `Ink TUI`): Gọi cửa sổ chụp nhanh ý tưởng từ bất kỳ phần mềm nào trên máy tính chỉ dưới 40MB RAM và quản trị kho; Day 63 (Đại Đồ Án Ngày 18/25: Ứng Dụng Đồng Hành `@omni/mobile` (`React Native` 120fps, Ghi Âm `Whisper` Ngoại Tuyến, Khóa Sinh Trắc Học) & Thẻ Duyệt Nhanh `Zalo`/`Telegram Mini App`): Ghi nhanh biên bản giọng nói khi đang di chuyển ngoài đường tự đồng bộ về dự án và bấm phê duyệt đề 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 65: Đại Đồ Án Ngày 20/25: Cầu Nối Thu Nhận Dữ Liệu Trạm Thực Địa Qua `WebSerial`/`MQTT` (Kèm Mô Phỏng) & Đồng Bộ Hai Chiều Với `Google Sheets` / `Excel Office.js` (Cho phép đội kỹ thuật đổ thẳng số liệu đo đạc thiết bị vào trang nhật ký thí nghiệm và xuất tự động sang bảng tính của p)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ đôi tiện ích Trình duyệt MV3 và VS Code LSP kết nối thời gian thực
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ đôi tiện ích Trình duyệt MV3 và VS Code LSP kết nối thời gian thực; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Nối liền mạch vòng lặp từ đọc tài liệu trên trình duyệt sang viết mã trong IDE có đối chiếu trự
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 19/25: Cặp Tiện Ích Mở Rộng — `Chrome MV3 Clipper` Lưu Trang Web Sạch Vào Dự Án & `VS Code Extension + LSP` Hiển Thị Đặc Tả Ngay Khi Lập Trình
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nối liền mạch vòng lặp từ đọc tài liệu trên trình duyệt sang viết mã trong IDE có đối chiếu trực tiếp với yêu cầu nghiệp vụ trong `OmniStudio`.
- Bài 2: Triển khai & kiểm chứng tự động Bộ đôi tiện ích Trình duyệt MV3 và VS Code LSP kết nối thời gian thực
- Sản phẩm đầu ra kiểm chứng: Bộ đôi tiện ích Trình duyệt MV3 và VS Code LSP kết nối thời gian thực

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day64 #omnistudio_connectors #web_clipper_ext #ide_spec_lens #mega_phase4

---

## Day 65 — Đại Đồ Án Ngày 20/25: Cầu Nối Thu Nhận Dữ Liệu Trạm Thực Địa Qua `WebSerial`/`MQTT` (Kèm Mô Phỏng) & Đồng Bộ Hai Chiều Với `Google Sheets` / `Excel Office.js`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 4 (Ngày 16–20): Bộ não AI Lai (WebLLM Offline + Hybrid RAG/LangGraph + MCP), Desktop Tauri, Mobile/MiniApp, Extension MV3/LSP & Cầu nối IoT/Sheets | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép đội kỹ thuật đổ thẳng số liệu đo đạc thiết bị vào trang nhật ký thí nghiệm và xuất tự động sang bảng tính của phòng tài chính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 61 (Đại Đồ Án Ngày 16/25: Kiến Trúc AI Lai — Chạy `WebLLM` (`WebGPU`) Ngoại Tuyến Cho Két Riêng Tư + `Hybrid RRF RAG` Có Trích Dẫn, `LangGraph.js` & Cặp `MCP` Server/Client): Đảm bảo ghi chú mật chỉ được tóm tắt bởi mô hình cục bộ trên máy người dùng, trong khi kho chung hỗ ; Day 62 (Đại Đồ Án Ngày 17/25: Đóng Gói Ứng Dụng Máy Trạm `@omni/desktop` Siêu Nhẹ Với `Tauri v2` (`Capabilities` ACL, Khay Hệ Thống, Phím Tắt Toàn Cục) & Bảng Điều Khiển `Ink TUI`): Gọi cửa sổ chụp nhanh ý tưởng từ bất kỳ phần mềm nào trên máy tính chỉ dưới 40MB RAM và quản trị kho; Day 63 (Đại Đồ Án Ngày 18/25: Ứng Dụng Đồng Hành `@omni/mobile` (`React Native` 120fps, Ghi Âm `Whisper` Ngoại Tuyến, Khóa Sinh Trắc Học) & Thẻ Duyệt Nhanh `Zalo`/`Telegram Mini App`): Ghi nhanh biên bản giọng nói khi đang di chuyển ngoài đường tự đồng bộ về dự án và bấm phê duyệt đề ; Day 64 (Đại Đồ Án Ngày 19/25: Cặp Tiện Ích Mở Rộng — `Chrome MV3 Clipper` Lưu Trang Web Sạch Vào Dự Án & `VS Code Extension + LSP` Hiển Thị Đặc Tả Ngay Khi Lập Trình): Nối liền mạch vòng lặp từ đọc tài liệu trên trình duyệt sang viết mã trong IDE có đối chiếu trực tiế
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun tích hợp luồng cảm biến phần cứng và đồng bộ bảng tính văn phòng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun tích hợp luồng cảm biến phần cứng và đồng bộ bảng tính văn phòng; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cho phép đội kỹ thuật đổ thẳng số liệu đo đạc thiết bị vào trang nhật ký thí nghiệm và xuất tự
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 20/25: Cầu Nối Thu Nhận Dữ Liệu Trạm Thực Địa Qua `WebSerial`/`MQTT` (Kèm Mô Phỏng) & Đồng Bộ Hai Chiều Với `Google Sheets` / `Excel Office.js`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép đội kỹ thuật đổ thẳng số liệu đo đạc thiết bị vào trang nhật ký thí nghiệm và xuất tự động sang bảng tính của phòng tài chính.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun tích hợp luồng cảm biến phần cứng và đồng bộ bảng tính văn phòng
- Sản phẩm đầu ra kiểm chứng: Mô-đun tích hợp luồng cảm biến phần cứng và đồng bộ bảng tính văn phòng

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day65 #omnistudio_bridges #sensor_stream_ingest #spreadsheet_bi_sync #mega_phase4

---

## Day 66 — Đại Đồ Án Ngày 21/25: Cổng `API Gateway` Ngắt Mạch, Điều Phối Quy Trình Dài Ngày `Temporal.io` + `Transactional Outbox`/`BullMQ` & Đồng Bộ Cụm `WebSocket` Qua `Redis`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 5 (Ngày 21–25): Hạ tầng Phân tán Temporal/Outbox, Quan sát Đầu-Cuối OpenTelemetry/RUM, Kiểm toán Bảo mật OWASP, Kiểm thử Tổng lực & Phát hành v1.0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vận hành mượt hàng nghìn phiên cộng tác đồng thời qua nhiều tiến trình máy chủ mà không mất sự kiện hay nghẽn cổ chai CSDL.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 67: Đại Đồ Án Ngày 22/25: Hệ Quan Sát Xuyên Suốt — Nối Mã Truy Vết Từ `RUM SDK` (`INP`/`LoAF` + Giải Mã `SourceMap` VLQ) Xuống `OpenTelemetry` Traces, Metrics & Nhật Ký `Pino` (Chẩn đoán chính xác nguyên nhân gây chậm hoặc lỗi từ thao tác trên màn hình người dùng xuyên suốt tới từng câu truy vấn )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hạ tầng máy chủ phân tán co giãn ngang của `OmniStudio`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Hạ tầng máy chủ phân tán co giãn ngang của `OmniStudio`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Vận hành mượt hàng nghìn phiên cộng tác đồng thời qua nhiều tiến trình máy chủ mà không mất sự
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 21/25: Cổng `API Gateway` Ngắt Mạch, Điều Phối Quy Trình Dài Ngày `Temporal.io` + `Transactional Outbox`/`BullMQ` & Đồng Bộ Cụm `WebSocket` Qua `Redis`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vận hành mượt hàng nghìn phiên cộng tác đồng thời qua nhiều tiến trình máy chủ mà không mất sự kiện hay nghẽn cổ chai CSDL.
- Bài 2: Triển khai & kiểm chứng tự động Hạ tầng máy chủ phân tán co giãn ngang của `OmniStudio`
- Sản phẩm đầu ra kiểm chứng: Hạ tầng máy chủ phân tán co giãn ngang của `OmniStudio`

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day66 #omnistudio_scale #gateway_resilience #temporal_outbox #mega_phase5

---

## Day 67 — Đại Đồ Án Ngày 22/25: Hệ Quan Sát Xuyên Suốt — Nối Mã Truy Vết Từ `RUM SDK` (`INP`/`LoAF` + Giải Mã `SourceMap` VLQ) Xuống `OpenTelemetry` Traces, Metrics & Nhật Ký `Pino`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 5 (Ngày 21–25): Hạ tầng Phân tán Temporal/Outbox, Quan sát Đầu-Cuối OpenTelemetry/RUM, Kiểm toán Bảo mật OWASP, Kiểm thử Tổng lực & Phát hành v1.0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chẩn đoán chính xác nguyên nhân gây chậm hoặc lỗi từ thao tác trên màn hình người dùng xuyên suốt tới từng câu truy vấn SQL bên dưới.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 66 (Đại Đồ Án Ngày 21/25: Cổng `API Gateway` Ngắt Mạch, Điều Phối Quy Trình Dài Ngày `Temporal.io` + `Transactional Outbox`/`BullMQ` & Đồng Bộ Cụm `WebSocket` Qua `Redis`): Vận hành mượt hàng nghìn phiên cộng tác đồng thời qua nhiều tiến trình máy chủ mà không mất sự kiện 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 68: Đại Đồ Án Ngày 23/25: Kiểm Toán & Gia Cố Phòng Thủ Chủ Động Toàn Hệ Sinh Thái — `Trusted Types` CSP, Chống `CSRF`/`SSRF`/`Prototype Pollution`, Cô Lập IPC Desktop & Rào Chắn AI (Rà soát tự động toàn bộ bề mặt giao tiếp của cả 8 gói trong Monorepo theo tiêu chuẩn phòng thủ khắt khe.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trung tâm giám sát hiệu năng và truy vết lỗi đầu-cuối toàn hệ thống
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trung tâm giám sát hiệu năng và truy vết lỗi đầu-cuối toàn hệ thống; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chẩn đoán chính xác nguyên nhân gây chậm hoặc lỗi từ thao tác trên màn hình người dùng xuyên su
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 22/25: Hệ Quan Sát Xuyên Suốt — Nối Mã Truy Vết Từ `RUM SDK` (`INP`/`LoAF` + Giải Mã `SourceMap` VLQ) Xuống `OpenTelemetry` Traces, Metrics & Nhật Ký `Pino`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chẩn đoán chính xác nguyên nhân gây chậm hoặc lỗi từ thao tác trên màn hình người dùng xuyên suốt tới từng câu truy vấn SQL bên dưới.
- Bài 2: Triển khai & kiểm chứng tự động Trung tâm giám sát hiệu năng và truy vết lỗi đầu-cuối toàn hệ thống
- Sản phẩm đầu ra kiểm chứng: Trung tâm giám sát hiệu năng và truy vết lỗi đầu-cuối toàn hệ thống

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day67 #omnistudio_telemetry #end_to_end_tracing #vlq_symbolicator #mega_phase5

---

## Day 68 — Đại Đồ Án Ngày 23/25: Kiểm Toán & Gia Cố Phòng Thủ Chủ Động Toàn Hệ Sinh Thái — `Trusted Types` CSP, Chống `CSRF`/`SSRF`/`Prototype Pollution`, Cô Lập IPC Desktop & Rào Chắn AI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 5 (Ngày 21–25): Hạ tầng Phân tán Temporal/Outbox, Quan sát Đầu-Cuối OpenTelemetry/RUM, Kiểm toán Bảo mật OWASP, Kiểm thử Tổng lực & Phát hành v1.0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Rà soát tự động toàn bộ bề mặt giao tiếp của cả 8 gói trong Monorepo theo tiêu chuẩn phòng thủ khắt khe.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 66 (Đại Đồ Án Ngày 21/25: Cổng `API Gateway` Ngắt Mạch, Điều Phối Quy Trình Dài Ngày `Temporal.io` + `Transactional Outbox`/`BullMQ` & Đồng Bộ Cụm `WebSocket` Qua `Redis`): Vận hành mượt hàng nghìn phiên cộng tác đồng thời qua nhiều tiến trình máy chủ mà không mất sự kiện ; Day 67 (Đại Đồ Án Ngày 22/25: Hệ Quan Sát Xuyên Suốt — Nối Mã Truy Vết Từ `RUM SDK` (`INP`/`LoAF` + Giải Mã `SourceMap` VLQ) Xuống `OpenTelemetry` Traces, Metrics & Nhật Ký `Pino`): Chẩn đoán chính xác nguyên nhân gây chậm hoặc lỗi từ thao tác trên màn hình người dùng xuyên suốt tớ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 69: Đại Đồ Án Ngày 24/25: Chiến Dịch Kiểm Thử Tổng Lực — Cộng Tác Đa Trình Duyệt Với `Playwright` + `axe-core`, Hợp Đồng `Pact`, Bất Biến `fast-check` & Chịu Tải `Grafana k6` (Xác minh toán học tính hội tụ dữ liệu CRDT, tính cân bằng sổ cái tài chính và chứng nhận độ trễ P95 đạt chuẩn dưới tải n)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo kiểm toán bảo mật xanh 100% trên mọi thành phần hệ thống
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Báo cáo kiểm toán bảo mật xanh 100% trên mọi thành phần hệ thống; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Rà soát tự động toàn bộ bề mặt giao tiếp của cả 8 gói trong Monorepo theo tiêu chuẩn phòng thủ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 23/25: Kiểm Toán & Gia Cố Phòng Thủ Chủ Động Toàn Hệ Sinh Thái — `Trusted Types` CSP, Chống `CSRF`/`SSRF`/`Prototype Pollution`, Cô Lập IPC Desktop & Rào Chắn AI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát tự động toàn bộ bề mặt giao tiếp của cả 8 gói trong Monorepo theo tiêu chuẩn phòng thủ khắt khe.
- Bài 2: Triển khai & kiểm chứng tự động Báo cáo kiểm toán bảo mật xanh 100% trên mọi thành phần hệ thống
- Sản phẩm đầu ra kiểm chứng: Báo cáo kiểm toán bảo mật xanh 100% trên mọi thành phần hệ thống

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day68 #omnistudio_hardening #csp_sandbox_audit #zero_trust_checks #mega_phase5

---

## Day 69 — Đại Đồ Án Ngày 24/25: Chiến Dịch Kiểm Thử Tổng Lực — Cộng Tác Đa Trình Duyệt Với `Playwright` + `axe-core`, Hợp Đồng `Pact`, Bất Biến `fast-check` & Chịu Tải `Grafana k6`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 5 (Ngày 21–25): Hạ tầng Phân tán Temporal/Outbox, Quan sát Đầu-Cuối OpenTelemetry/RUM, Kiểm toán Bảo mật OWASP, Kiểm thử Tổng lực & Phát hành v1.0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xác minh toán học tính hội tụ dữ liệu CRDT, tính cân bằng sổ cái tài chính và chứng nhận độ trễ P95 đạt chuẩn dưới tải nặng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 66 (Đại Đồ Án Ngày 21/25: Cổng `API Gateway` Ngắt Mạch, Điều Phối Quy Trình Dài Ngày `Temporal.io` + `Transactional Outbox`/`BullMQ` & Đồng Bộ Cụm `WebSocket` Qua `Redis`): Vận hành mượt hàng nghìn phiên cộng tác đồng thời qua nhiều tiến trình máy chủ mà không mất sự kiện ; Day 67 (Đại Đồ Án Ngày 22/25: Hệ Quan Sát Xuyên Suốt — Nối Mã Truy Vết Từ `RUM SDK` (`INP`/`LoAF` + Giải Mã `SourceMap` VLQ) Xuống `OpenTelemetry` Traces, Metrics & Nhật Ký `Pino`): Chẩn đoán chính xác nguyên nhân gây chậm hoặc lỗi từ thao tác trên màn hình người dùng xuyên suốt tớ; Day 68 (Đại Đồ Án Ngày 23/25: Kiểm Toán & Gia Cố Phòng Thủ Chủ Động Toàn Hệ Sinh Thái — `Trusted Types` CSP, Chống `CSRF`/`SSRF`/`Prototype Pollution`, Cô Lập IPC Desktop & Rào Chắn AI): Rà soát tự động toàn bộ bề mặt giao tiếp của cả 8 gói trong Monorepo theo tiêu chuẩn phòng thủ khắt 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 70: Đại Đồ Án Ngày 25/25: Đóng Gói `Docker` Multi-Stage, Hạ Tầng `SST v3` IaC, Đường Ống `CI/CD` Phát Hành Đa Nền Tảng Có Ký Chứng Thực, Hồ Sơ `ADR` & Lễ Tốt Nghiệp (Hoàn tất quy trình tự động hóa kiểm định – đóng gói – phát hành bản `OmniStudio JS v1.0` kèm tài liệu kiến trúc tổng thể)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ chứng nhận kiểm thử tự động đa tầng 0 lỗi chập chờn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ chứng nhận kiểm thử tự động đa tầng 0 lỗi chập chờn; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xác minh toán học tính hội tụ dữ liệu CRDT, tính cân bằng sổ cái tài chính và chứng nhận độ trễ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 24/25: Chiến Dịch Kiểm Thử Tổng Lực — Cộng Tác Đa Trình Duyệt Với `Playwright` + `axe-core`, Hợp Đồng `Pact`, Bất Biến `fast-check` & Chịu Tải `Grafana k6`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh toán học tính hội tụ dữ liệu CRDT, tính cân bằng sổ cái tài chính và chứng nhận độ trễ P95 đạt chuẩn dưới tải nặng.
- Bài 2: Triển khai & kiểm chứng tự động Bộ chứng nhận kiểm thử tự động đa tầng 0 lỗi chập chờn
- Sản phẩm đầu ra kiểm chứng: Bộ chứng nhận kiểm thử tự động đa tầng 0 lỗi chập chờn

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day69 #omnistudio_verification #multi_client_e2e #stress_certification #mega_phase5

---

## Day 70 — Đại Đồ Án Ngày 25/25: Đóng Gói `Docker` Multi-Stage, Hạ Tầng `SST v3` IaC, Đường Ống `CI/CD` Phát Hành Đa Nền Tảng Có Ký Chứng Thực, Hồ Sơ `ADR` & Lễ Tốt Nghiệp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 9: In-Browser AI (WebLLM/Transformers.js), Agentic RAG/LangGraph.js/MCP, WebAssembly (Rust/C++ SIMD), Web3 Testnet & Đại Đồ Án 25 Ngày | Chương: Chương 5: Đại Đồ Án Tốt Nghiệp Liên Ngành 25 Ngày — Xây Dựng Hệ Sinh Thái Đa Nền Tảng `OmniStudio JS` (Hội Tụ Toàn Bộ 9 Khóa Học) | Unit: Giai đoạn 5 (Ngày 21–25): Hạ tầng Phân tán Temporal/Outbox, Quan sát Đầu-Cuối OpenTelemetry/RUM, Kiểm toán Bảo mật OWASP, Kiểm thử Tổng lực & Phát hành v1.0 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hoàn tất quy trình tự động hóa kiểm định – đóng gói – phát hành bản `OmniStudio JS v1.0` kèm tài liệu kiến trúc tổng thể chuẩn Kiến trúc sư Trưởng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 66 (Đại Đồ Án Ngày 21/25: Cổng `API Gateway` Ngắt Mạch, Điều Phối Quy Trình Dài Ngày `Temporal.io` + `Transactional Outbox`/`BullMQ` & Đồng Bộ Cụm `WebSocket` Qua `Redis`): Vận hành mượt hàng nghìn phiên cộng tác đồng thời qua nhiều tiến trình máy chủ mà không mất sự kiện ; Day 67 (Đại Đồ Án Ngày 22/25: Hệ Quan Sát Xuyên Suốt — Nối Mã Truy Vết Từ `RUM SDK` (`INP`/`LoAF` + Giải Mã `SourceMap` VLQ) Xuống `OpenTelemetry` Traces, Metrics & Nhật Ký `Pino`): Chẩn đoán chính xác nguyên nhân gây chậm hoặc lỗi từ thao tác trên màn hình người dùng xuyên suốt tớ; Day 68 (Đại Đồ Án Ngày 23/25: Kiểm Toán & Gia Cố Phòng Thủ Chủ Động Toàn Hệ Sinh Thái — `Trusted Types` CSP, Chống `CSRF`/`SSRF`/`Prototype Pollution`, Cô Lập IPC Desktop & Rào Chắn AI): Rà soát tự động toàn bộ bề mặt giao tiếp của cả 8 gói trong Monorepo theo tiêu chuẩn phòng thủ khắt ; Day 69 (Đại Đồ Án Ngày 24/25: Chiến Dịch Kiểm Thử Tổng Lực — Cộng Tác Đa Trình Duyệt Với `Playwright` + `axe-core`, Hợp Đồng `Pact`, Bất Biến `fast-check` & Chịu Tải `Grafana k6`): Xác minh toán học tính hội tụ dữ liệu CRDT, tính cân bằng sổ cái tài chính và chứng nhận độ trễ P95 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản phát hành hoàn chỉnh `OmniStudio JS v1.0` khép lại hành trình chinh phục toàn bộ vũ trụ JavaScript & TypeScript
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bản phát hành hoàn chỉnh `OmniStudio JS v1.0` khép lại hành trình chinh phục toàn bộ vũ trụ JavaScript & TypeScript; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hoàn tất quy trình tự động hóa kiểm định – đóng gói – phát hành bản `OmniStudio JS v1.0` kèm tà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đại Đồ Án Ngày 25/25: Đóng Gói `Docker` Multi-Stage, Hạ Tầng `SST v3` IaC, Đường Ống `CI/CD` Phát Hành Đa Nền Tảng Có Ký Chứng Thực, Hồ Sơ `ADR` & Lễ Tốt Nghiệp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn tất quy trình tự động hóa kiểm định – đóng gói – phát hành bản `OmniStudio JS v1.0` kèm tài liệu kiến trúc tổng thể chuẩn Kiến trúc sư Trưởng.
- Bài 2: Triển khai & kiểm chứng tự động Bản phát hành hoàn chỉnh `OmniStudio JS v1.0` khép lại hành trình chinh phục toàn bộ vũ trụ JavaScript & TypeScript
- Sản phẩm đầu ra kiểm chứng: Bản phát hành hoàn chỉnh `OmniStudio JS v1.0` khép lại hành trình chinh phục toàn bộ vũ trụ JavaScript & TypeScript

**Tags:** #j9_ai_webllm_wasm_web3_capstone #day70 #omnistudio_release #production_containers #architecture_handbook #mega_phase5

---
